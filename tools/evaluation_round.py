"""Record evaluator dispatches, validate returns, and close an evaluation round."""
import argparse
import json
from pathlib import Path

from assignment import fields, local, nonempty, require, text_digest
from records import check_task, json_bytes, read_json, save_once, write_json
from review import check_review, load_profile, render_chat


def digest(path):
    return text_digest(path.read_text(encoding="utf-8"))


def checked_file(workspace, path, expected):
    resolved = Path(path)
    resolved = resolved.resolve() if resolved.is_absolute() else local(workspace, path)
    require(digest(resolved) == expected, "File changed since preparation or dispatch: " + path)
    return resolved


def profile_ids(prepared):
    return {entry["profile"] for entry in prepared["assignments"]}


def dispatch(args, workspace, prepared, folder, task):
    evaluators = {}
    for binding in args.evaluator:
        profile, sep, evaluator_id = binding.partition("=")
        require(sep and profile in profile_ids(prepared) and profile not in evaluators and nonempty(evaluator_id),
                "Use one selected profile=actual-evaluator-ID per dispatch")
        evaluators[profile] = evaluator_id
    require(len(set(evaluators.values())) == len(evaluators), "Use a fresh evaluator for each launched profile")
    workflow = Path(__file__).resolve().parents[1]
    settings = read_json(workflow / "instructions/workflow/main-agent/subagent-settings.json")["evaluator"]
    settings.update(model=args.model or settings["model"], reasoning_effort=args.effort or settings["reasoning_effort"])
    for binding in prepared["assignments"]:
        for key in ("assignment", "context"):
            checked_file(workspace, binding[key], binding[key + "_sha256_lf"])
    for ref in prepared["profile_refs"]:
        checked_file(workspace, ref["path"], ref["content_sha256_lf"])
    record = {"round": prepared["round"], "prepared": prepared["record"],
              "prepared_sha256_lf": digest(local(workspace, prepared["record"])),
              "requested_settings": settings,
              "evaluators": {pid: {"id": eid, "identity_message": "evaluator_id: " + eid}
                             for pid, eid in evaluators.items()}}
    folder.mkdir(exist_ok=True)
    save_once(folder / "dispatch.json", json_bytes(record))
    if task["evaluation"].get("round") != prepared["round"]:
        task["evaluation"].update(round=prepared["round"], status="in_progress", reviews=[])
        task["status"] = "evaluating"
        task["progress"]["next_action"] = "Wait for the launched evaluators and validate their returns."
    return {"launched": list(evaluators), "unlaunched": sorted(profile_ids(prepared) - evaluators.keys())}


def receive(args, workspace, prepared, folder, task):
    dispatch_record = read_json(folder / "dispatch.json")
    require(args.profile in dispatch_record["evaluators"], "No recorded evaluator for this profile")
    evaluator_id = dispatch_record["evaluators"][args.profile]["id"]
    binding = next(entry for entry in prepared["assignments"] if entry["profile"] == args.profile)
    ref = next(entry for entry in prepared["profile_refs"] if entry["profile_id"] == args.profile)
    if args.follow_up:
        follow_up = local(workspace, args.follow_up)
        require(folder.parent in follow_up.parents, "Keep a follow-up binding in the task folder")
        revised = read_json(follow_up)
        fields(revised, ["assignment", "assignment_sha256_lf", "context", "context_sha256_lf"], "Follow-up binding")
        binding = {**binding, **revised}
    checked_file(workspace, binding["assignment"], binding["assignment_sha256_lf"])
    context = checked_file(workspace, binding["context"], binding["context_sha256_lf"])
    profile = checked_file(workspace, ref["path"], ref["content_sha256_lf"])
    review_path = local(workspace, args.review or binding["review"])
    require(review_path.parent == local(workspace, binding["review"]).parent,
            "Keep a corrected return beside the assigned review")
    completion_path = local(workspace, args.completion_file)
    require(folder.parent in completion_path.parents, "Keep the completion message in the task folder")
    completion = completion_path.read_bytes().decode("utf-8")
    require(nonempty(completion), "Save the evaluator's completion message before recording the review")
    review_context = read_json(context)
    state = task["evaluation"]
    previous = next((entry for entry in state["reviews"] if entry["profile_id"] == args.profile), None)
    relative_review = review_path.relative_to(workspace).as_posix()
    require(task["progress"]["review_round"] < prepared["round"]
            or previous and previous["content_sha256_lf"] == digest(review_path),
            "A completed round cannot accept a different review")
    if previous:
        if previous["path"] != relative_review:
            require(args.review, "An accepted review can only be replaced by an explicit corrected return")
        else:
            require(previous["content_sha256_lf"] == digest(review_path), "Keep the original review file unchanged")
    try:
        contents = read_json(review_path)
        result = check_review(review_path, local(workspace, prepared["candidate"]), profile, context, workspace,
                              evaluator_id, markdown=True, expected_version=prepared.get("review_version"))
        require("markdown_error" not in result, "Validated review could not be rendered: " + result.get("markdown_error", ""))
        if any(entry["source_id"] == "current-section" for entry in review_context["entries"]):
            require("current-section" in {entry["source_id"] for entry in contents["sources_used"]},
                    "Review must report consultation of the assembled Current section")
    except (OSError, ValueError, TypeError, KeyError) as error:
        record = {"profile_id": args.profile, "path": relative_review,
                  "evaluator_id": evaluator_id, "completion": completion, "error": str(error)}
        tag = text_digest(json_bytes(record).decode("utf-8"))[:12]
        save_once(folder / f"failed-{args.profile}-{tag}.json", json_bytes(record))
        raise
    entry = {"profile_id": args.profile, "review_id": result["review_id"], "evaluator_id": evaluator_id,
             "path": relative_review, "markdown_path": result["markdown_path"],
             "content_sha256_lf": result["review_sha256_lf"], "disposition": result["disposition"],
             "unresolved_issues": contents["unavailable_evidence"]}
    receipt = {**entry, "completion": completion, "checks": result["checks"], "binding": binding,
               "profile_ref": ref, "candidate": prepared["candidate"]}
    tag = text_digest(json_bytes(receipt).decode("utf-8"))[:12]
    path = folder / f"{args.profile}-receipt-{tag}.json"
    entry["receipt"] = path.relative_to(workspace).as_posix()
    require(task["progress"]["review_round"] < prepared["round"] or previous["receipt"] == entry["receipt"],
            "Use the same completion and bindings when retrying an accepted receipt")
    save_once(path, json_bytes(receipt))
    if task["progress"]["review_round"] < prepared["round"]:
        state["reviews"] = [item for item in state["reviews"] if item["profile_id"] != args.profile] + [entry]
        task["context_ids"] = list(dict.fromkeys(task["context_ids"] + [review_context["context_id"]]))
        task["progress"]["next_action"] = "Record the remaining reviews or close the round."
    return {"profile": args.profile, "disposition": entry["disposition"], "receipt": entry["receipt"]}


def artifact_link(workspace, path, label, line=None):
    resolved = Path(path)
    resolved = resolved.resolve() if resolved.is_absolute() else local(workspace, path)
    display_path = ("/" if resolved.drive else "") + resolved.as_posix()
    if line is not None:
        display_path += f":{line}"
    return f"[{label}](<{display_path}>)"


def author_report(workspace, prepared, reviews):
    candidate = read_json(local(workspace, prepared["candidate"]))
    sections = [artifact_link(workspace, candidate["path"], "Reviewed text", prepared.get("target_line"))]
    assignments = {entry["profile"]: entry["assignment"] for entry in prepared["assignments"]}
    for ref in prepared["profile_refs"]:
        pid = ref["profile_id"]
        entry = reviews.get(pid)
        profile = load_profile(checked_file(workspace, ref["path"], ref["content_sha256_lf"]))
        title = profile["title"]
        if entry is None:
            sections.append(artifact_link(workspace, assignments[pid], f"{title} assignment"))
            continue
        receipt = read_json(local(workspace, entry["receipt"]))
        review = read_json(checked_file(workspace, entry["path"], entry["content_sha256_lf"]))
        sections.append(artifact_link(workspace, entry["markdown_path"], f"{title} review") + " · " +
                        artifact_link(workspace, receipt["binding"]["assignment"], "Assignment"))
        rationales = render_chat(review, profile)
        if rationales:
            sections.append(rationales)
    return "\n\n".join(sections) + "\n"


def finish(args, workspace, prepared, folder, task):
    state = task["evaluation"]
    reviews = {entry["profile_id"]: entry for entry in state["reviews"]}
    pending = sorted(profile_ids(prepared) - reviews.keys())
    blocker = None
    if args.blocker_file:
        blocker = local(workspace, args.blocker_file).read_text(encoding="utf-8")
        require(nonempty(blocker), "Blocker file must explain what the round needs")
    require(not args.author_decision or blocker, "Record the author decision needed in a blocker file")
    author_questions = []
    if task["operation"] == "revise" and not pending:
        for entry in reviews.values():
            review = read_json(checked_file(workspace, entry["path"], entry["content_sha256_lf"]))
            author_questions.extend(f"{review['review_id']} {finding['id']} — {finding['author_question']}"
                                    for finding in review["findings"] if finding["author_question"])
    if author_questions:
        blocker = "\n\n".join(([blocker] if blocker else []) + author_questions)
    require(not pending or blocker, "Wait for reviews from " + ", ".join(pending) + " or record the blocker")
    incomplete = any(r["disposition"] in ("insufficient_context", "unable_to_complete") for r in reviews.values())
    if pending or incomplete or blocker:
        status = "incomplete"
        task["status"] = "waiting for author" if args.author_decision or author_questions else "waiting for context"
        next_action = "Resolve the recorded blocker before continuing."
    else:
        status = "repair_needed" if any(r["disposition"] == "repair_needed" for r in reviews.values()) else "satisfactory"
        task["status"] = "review received"
        next_action = "Wait for the author." if task["operation"] == "evaluate" else "Decide whether to repair or return."
    if not pending:
        task["progress"]["review_round"] = prepared["round"]
    report = folder / "author-evaluation.md"
    require(not report.is_symlink(), "The author report must be a file in the round folder")
    report.write_bytes(author_report(workspace, prepared, reviews).encode("utf-8"))
    state.update(status=status, pending_profiles=pending, blocker=blocker,
                 author_report=report.relative_to(workspace).as_posix())
    task["progress"]["next_action"] = next_action
    return {"outcome": status, "pending_profiles": pending, "report": state["author_report"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prepared", help="The prepared record path printed by prepare_evaluation.py")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    operations = parser.add_subparsers(dest="operation", required=True)
    launch = operations.add_parser("dispatch", help="Record the evaluators actually launched")
    launch.add_argument("--evaluator", action="append", required=True, metavar="PROFILE=ID")
    launch.add_argument("--model")
    launch.add_argument("--effort")
    accept = operations.add_parser("receive", help="Validate one review and record its receipt")
    accept.add_argument("--profile", required=True)
    accept.add_argument("--completion-file", required=True, help="Workspace-relative UTF-8 file with the completion message")
    accept.add_argument("--review", help="Workspace-relative path to a corrected review")
    accept.add_argument("--follow-up", help="Workspace-relative binding for a changed assignment and context")
    close = operations.add_parser("finish", help="Record the round outcome and write the verbatim author report")
    close.add_argument("--blocker-file", help="Workspace-relative UTF-8 note explaining a blocker")
    close.add_argument("--author-decision", action="store_true", help="The blocker needs an author decision")
    args = parser.parse_args()
    try:
        workspace = args.workspace.resolve()
        prepared_path = local(workspace, args.prepared)
        prepared = read_json(prepared_path)
        require(prepared_path == local(workspace, prepared["record"]), "Use the original prepared record")
        checked_file(workspace, prepared["input"], prepared["input_sha256_lf"])
        task_path = local(workspace, prepared["task"])
        original = task_path.parent / "input-candidate.json"
        check_task(task_path, original, workspace)
        task = read_json(task_path)
        for ref in prepared["profile_refs"]:
            if Path(ref["path"]).suffix == ".md":
                pin = task.get("ruleset") or {}
                guide_path = Path(ref["path"])
                guide_path = guide_path.resolve() if guide_path.is_absolute() else local(workspace, ref["path"])
                require(pin == {"id": ref["profile_id"], "version": ref["version"],
                                "content_sha256_lf": ref["content_sha256_lf"], "path": guide_path.as_posix()},
                        "Prepared ruleset differs from the pinned task ruleset")
        candidate = read_json(local(workspace, prepared["candidate"]))
        require(candidate["candidate_id"] == prepared["candidate_id"] == task["progress"]["candidate_id"]
                and candidate["content_sha256_lf"] == prepared["candidate_sha256_lf"], "The selected candidate changed")
        checked_file(workspace, candidate["path"], prepared["candidate_sha256_lf"])
        number = prepared["round"]
        require(task["progress"]["review_round"] in (number - 1, number), "Use the current evaluation round")
        folder = task_path.parent / f"evaluation-{number:02d}"
        require(folder.resolve() == folder, "Use a round folder inside the task")
        if args.operation != "dispatch":
            require(task["evaluation"].get("round") == number, "Record dispatch before processing reviews")
            launched = read_json(folder / "dispatch.json")
            require(launched["prepared"] == prepared["record"] and launched["prepared_sha256_lf"] == digest(prepared_path),
                    "Prepared record changed after dispatch")
        else:
            require(task["status"] == "preparing" or task["evaluation"].get("round") == number,
                    "Prepare the current round before recording dispatch")
        handler = {"dispatch": dispatch, "receive": receive, "finish": finish}[args.operation]
        result = handler(args, workspace, prepared, folder, task)
        write_json(task_path, task, atomic=True)
        check_task(task_path, original, workspace)
        print(json.dumps({"ok": True, "round": number, **result}))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"ok": False, "error": str(error)}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
