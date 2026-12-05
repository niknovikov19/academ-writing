"""Build and check evaluator assignments from main agent's round input."""
import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from string import Template

from assignment import fields, local, nonempty, require, text_digest
from read_evaluation_source import checked_ranges, command_arg, source_lines
from records import check_task, json_bytes, read_json, save_once, write_json
from review import REVIEW_VERSION


SHARED = (
    ("evaluator-procedure", "Evaluator procedure", "instructions/workflow/evaluator.md"),
    ("evaluator-sources", "Evaluator source boundaries", "instructions/workflow/evaluator-sources.md"),
    ("development-levels", "Development levels", "instructions/workflow/development-levels.md"),
    ("assignment-boundary", "Assignment boundaries", "instructions/workflow/assignment-boundary.md"),
    ("review-skeleton", "Review skeleton", "templates/review.json"),
    ("review-contract", "Review field contract", "templates/README.md"),
)


def _path(root, value):
    require(nonempty(value), "Missing file or folder path")
    path = Path(value)
    return path.resolve() if path.is_absolute() else local(root, value)


def _stored_path(root, path):
    return path.relative_to(root).as_posix() if root in path.parents else path.as_posix()


def _named_path(path, roots):
    for label, root in roots:
        if root in path.parents:
            return f"{label}: {path.relative_to(root).as_posix()}"
    return path.as_posix()


def _line_at(lines, marker, source_id):
    require(nonempty(marker) and "\n" not in marker and "\r" not in marker,
            f"{source_id}: use an exact, nonempty boundary line")
    require(lines.count(marker) == 1, f"{source_id}: boundary must occur once: {marker}")
    return lines.index(marker)


def _span(text, boundary, source_id):
    require(isinstance(boundary, dict), f"{source_id}: specify a reading boundary")
    lines = source_lines(text)
    require(any(line.strip() for line in lines), f"{source_id}: source is empty")
    if boundary == {"whole_file": True} and boundary["whole_file"] is True:
        return "Whole file.", [[1, len(lines)]]
    if "lines" in boundary:
        fields(boundary, ["lines"], source_id)
        ranges = checked_ranges(boundary["lines"], len(lines), source_id)
        labels = [str(first) if first == last else f"{first}–{last}" for first, last in ranges]
        return "Read only these lines (inclusive): " + ", ".join(labels) + ".", ranges
    fields(boundary, ["start", "before"], source_id)
    first = _line_at(lines, boundary["start"], source_id)
    stop = boundary["before"]
    last = len(lines) if stop is None else _line_at(lines, stop, source_id)
    require(first < last, f"{source_id}: stop must follow start")
    end = "continue to the end of the file." if stop is None else f'stop before “{stop}”.'
    return f'Include “{boundary["start"]}” and {end}', [[first + 1, last]]


@dataclass(frozen=True)
class Source:
    id: str
    title: str
    path: Path
    span: str
    lines: list
    digest: str

    def entry(self, workspace, *, guidance=False, version=None):
        entry = {"path": _stored_path(workspace, self.path), "content_sha256_lf": self.digest,
                 "reason": self.title}
        if guidance:
            return dict(entry, module_id=self.id, version=version)
        return dict(entry, source_id=self.id, location=self.span)

    def display(self, roots):
        return f"- {self.id} | {self.title} | {_named_path(self.path, roots)} | {self.span}"


def _source(source_id, title, path, boundary):
    text = path.read_text(encoding="utf-8")
    if title is None:
        title = text.split("\n", 1)[0].lstrip("# ").strip()
    require(nonempty(source_id) and nonempty(title), "Each source needs an ID and title")
    span, lines = _span(text, boundary, source_id)
    return Source(source_id, title, path, span, lines, text_digest(text))


def _guidance(workflow, profile_path, profile):
    whole = {"whole_file": True}
    scoring_path = local(profile_path.parent, profile["scoring_ref"])
    scoring = read_json(scoring_path)
    guidance = [
        (_source(sid, title, local(workflow, path),
                 {"start": "## Review", "before": None} if sid == "review-contract" else whole), None)
        for sid, title, path in SHARED
    ]
    guidance += [
        (_source(profile["id"], profile["title"], profile_path, whole), profile["version"]),
        (_source(scoring["id"], "Scoring rules", scoring_path, whole), scoring["version"]),
    ]
    for ref in profile["instruction_refs"]:
        guidance.append((_source(ref["id"], None, local(workflow, ref["path"]), whole), ref["version"]))
    return guidance


def _author_section(directions):
    require(isinstance(directions, list), "Directions must be a list")
    if not directions:
        return ""
    paragraphs = ["## Author directions — reference for assessment"]
    for entry in directions:
        fields(entry, ["text", "origin"], "Author direction")
        require(nonempty(entry["text"]) and nonempty(entry["origin"]), "Provide the direction and its origin")
        paragraphs += ["\n".join("> " + line for line in entry["text"].splitlines()), "Origin: " + entry["origin"]]
    return "\n\n".join(paragraphs) + "\n\n"


def prepare_evaluation(input_path, workspace, workflow, *, check=False):
    workspace, workflow = Path(workspace).resolve(), Path(workflow).resolve()
    input_path = Path(input_path).resolve()
    require(workspace in input_path.parents, "Round input must be inside the workspace")
    input_digest = text_digest(input_path.read_text(encoding="utf-8"))
    spec = read_json(input_path)
    required = {"task", "candidate", "round", "profiles", "target", "sources"}
    optional = {"materials", "evidence", "comparison", "current_section", "directions"}
    require(isinstance(spec, dict) and required <= spec.keys() <= required | optional,
            "Round input needs task, candidate, round, profiles, target, and sources; see the round-input contract")
    task_path, candidate_path = (local(workspace, spec[key]) for key in ("task", "candidate"))
    work = task_path.parent
    require(candidate_path != task_path and work in candidate_path.parents and input_path.parent == work,
            "Keep the round input beside task.json and the candidate record in its task folder")
    task, candidate = read_json(task_path), read_json(candidate_path)
    check_task(task_path, work / "input-candidate.json", workspace)
    require(candidate["record_type"] == "candidate" and candidate["task_id"] == task["task_id"]
            and candidate["source_id"] == task["target"]["source_id"]
            and candidate["candidate_id"] == task["progress"]["candidate_id"], "Use the selected candidate binding")
    number = spec["round"]
    require(type(number) is int and number == task["progress"]["review_round"] + 1,
            "Use the next evaluation round number in the task record")

    materials_value = spec.get("materials")
    session = work.parent / "session.json"
    if session.is_file():
        saved_materials = read_json(session)["materials_root"]
        if materials_value is not None:
            require(_path(workspace, materials_value) == _path(workspace, saved_materials),
                    "Materials differs from the confirmed session")
        materials_value = saved_materials
    require(materials_value is not None, "Supply materials for a workspace without a writing session")
    materials = _path(workspace, materials_value)
    require(materials.is_dir(), "Materials folder is missing")
    roots = (("Work", work), ("Materials", materials), ("Workflow", workflow))

    level, view = candidate["level"], candidate["view"]
    require(level in ("outline", "bullets", "statements", "prose"), "Candidate needs a supported development level")
    require(view is None or nonempty(view), "Candidate view must be named or null")
    level_label = level.capitalize()
    if view:
        view_label = view.strip()
        if not view_label.lower().endswith(" view"):
            view_label += " view"
        level_label += f", {view_label}"
    fields(spec["target"], ["title", "boundary"], "Target")
    require(nonempty(spec["target"]["title"]), "Target needs a title")
    target = _source(candidate["candidate_id"], spec["target"]["title"], _path(workspace, candidate["path"]),
                     spec["target"]["boundary"])
    require(target.digest == candidate["content_sha256_lf"], "Selected candidate identity has changed")

    profile_paths = spec["profiles"]
    require(isinstance(profile_paths, list) and profile_paths, "Select at least one evaluation profile")
    profile_paths = [local(workflow, path) for path in profile_paths]
    profiles = [(path, read_json(path)) for path in profile_paths]
    profile_ids = {profile["id"] for _, profile in profiles}
    require(len(profiles) == len(profile_ids) and all(
        nonempty(pid) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", pid) for pid in profile_ids),
        "Use a distinct, valid ID for every profile")

    require(isinstance(spec["sources"], list), "Sources must be a list")
    sources = []
    for entry in spec["sources"]:
        require(isinstance(entry, dict), "Each source must be an object")
        fields(entry, ["id", "title", "file", "boundary"] + (["profiles"] if "profiles" in entry else []), "Source")
        applies = entry.get("profiles", list(profile_ids))
        require(isinstance(applies, list) and applies and all(pid in profile_ids for pid in applies),
                "Source profiles must be selected for this round")
        require(nonempty(entry["title"]), "Each source needs a title")
        sources.append((applies, _source(entry["id"], entry["title"], _path(workspace, entry["file"]),
                                        entry["boundary"])))

    evidence = spec.get("evidence")
    require(evidence is None or nonempty(evidence), "Describe the required evidence check or omit it")
    assessment = ["Evidence support: " + (evidence if evidence else "No separate manuscript-evidence check is assigned.")]
    current = spec.get("current_section")
    if current is not None:
        fields(current, ["file", "boundary"], "Current section")
        sources.append((profile_ids, _source("current-section", "Current section. Assess the target passage in place.",
                                            _path(workspace, current["file"]), current["boundary"])))
    comparison = spec.get("comparison")
    if comparison is not None:
        fields(comparison, ["file", "boundary", "purpose", "preservation"], "Comparison")
        require(nonempty(comparison["purpose"]) and type(comparison["preservation"]) is bool,
                "Provide a comparison purpose and say whether to assess preservation")
        original = _source("original-for-comparison", "Original for comparison. " + comparison["purpose"],
                           _path(workspace, comparison["file"]), comparison["boundary"])
        require((original.path, original.span) != (target.path, target.span),
                "The target cannot be its own comparison")
        sources.append((profile_ids, original))
    preservation = ("Assess against the original for comparison." if comparison and comparison["preservation"]
                    else "No preservation comparison is required.")
    assessment.append("Preservation: " + preservation)

    template = Template((workflow / "templates/evaluator-assignment.md").read_text(encoding="utf-8"))
    author_section = _author_section(spec.get("directions", []))
    candidate_label = re.sub(r"[^a-z0-9]+", "-", target.id.lower()).strip("-") or "candidate"
    artifacts, assignments, profile_refs = {}, [], []
    for profile_path, profile in profiles:
        pid = profile["id"]
        context_id = f"evaluation-{number:02d}-{pid}"
        context_folder = work / "contexts" / context_id
        assignment_path, context_path = (context_folder / name for name in ("assignment.md", "context.json"))
        review_name = f"outputs/evaluators/{pid}/{candidate_label}-{level}-e{number:02d}-review.json"
        review_path = work / review_name
        guidance = _guidance(workflow, profile_path, profile)
        profile_source = next(item for item, _ in guidance if item.path == profile_path)
        profile_ref = {"profile_id": pid, "version": profile["version"], "path": _stored_path(workspace, profile_path),
                       "content_sha256_lf": profile_source.digest}
        profile_refs.append(profile_ref)
        context_sources = [source for applicable, source in sources if pid in applicable]
        readable = [source for source, _ in guidance] + [target] + context_sources
        require(len({source.id for source in readable}) == len(readable), f"{pid}: duplicate source ID")

        context = read_json(workflow / "templates/context.json")
        context.update(context_id=context_id, task_id=task["task_id"], role="evaluator",
                       candidate_id=target.id, operation="evaluate", output_level=level,
                       scope_ref=_stored_path(workspace, input_path) + "#/target",
                       assignment_ref=_stored_path(workspace, assignment_path),
                       guidance_refs=[source.entry(workspace, guidance=True, version=version) for source, version in guidance],
                       entries=[source.entry(workspace) for source in [target] + context_sources],
                       decision_ids=task["authority"]["decision_ids"],
                       reading={"mode": "listed", "allowed_sources": [
                           {"source_id": source.id, "span": source.span, "lines": source.lines} for source in readable]})
        reader = command_arg((workflow / "tools/read_evaluation_source.py").as_posix())
        brief = template.substitute(
            materials=materials.as_posix(), workflow=workflow.as_posix(), work=_stored_path(workspace, work),
            title=target.title, file=_named_path(target.path, roots), span=target.span,
            level=level_label,
            author_section=author_section, profile=f"{profile['title']} ({pid})", assessment="\n\n".join(assessment),
            review=review_name, review_version=REVIEW_VERSION,
            reader=f"python -B {reader} {command_arg(assignment_path.as_posix())} '<source-id>' "
                   f"--workspace {command_arg(workspace.as_posix())}",
            guidance="\n".join(source.display((("Workflow", workflow),)) for source, _ in guidance),
            sources="\n".join([f"- {target.id} | Use the file and passage under **Text to assess**."] +
                              [source.display(roots) for source in context_sources]),
            review_id=context_id, task_id=task["task_id"], candidate_id=target.id, digest=target.digest,
            profile_id=pid, profile_version=profile["version"])
        context_bytes = json_bytes(context)
        artifacts.update({assignment_path: brief.encode("utf-8"), context_path: context_bytes})
        for path in (review_path, review_path.with_suffix(".md"), assignment_path, context_path):
            require(path.resolve() == path and not path.is_symlink(), "Unexpected output path: " + str(path))
        require(not review_path.exists() and not review_path.with_suffix(".md").exists(),
                "Review destination already exists: " + str(review_path))
        assignments.append({"profile": pid, "context_id": context_id,
                            "assignment": _stored_path(workspace, assignment_path),
                            "assignment_sha256_lf": text_digest(brief),
                            "context": _stored_path(workspace, context_path),
                            "context_sha256_lf": text_digest(context_bytes.decode("utf-8")),
                            "review": _stored_path(workspace, review_path),
                            "launch_message": (f"Act as evaluator. Read {assignment_path.as_posix()} and use "
                                               f"{workspace.as_posix()} for file operations. Assess the assigned text "
                                               "under the selected profile. Read only the permitted sources and passages. "
                                               "Write the review to the assigned file. Request more context through main agent. "
                                               "Your evaluator ID follows separately.")})

    saved_profiles = task["evaluation"]["profile_refs"]
    require(not saved_profiles or {p["profile_id"]: p for p in saved_profiles} == {p["profile_id"]: p for p in profile_refs},
            "Selected profiles differ from the pinned task profiles")
    round_record = work / f"evaluation-{number:02d}-prepared.json"
    prepared = {"ready": True, "round": number, "record": _stored_path(workspace, round_record),
                "input": _stored_path(workspace, input_path), "input_sha256_lf": input_digest,
                "task": spec["task"], "candidate": spec["candidate"], "candidate_id": target.id,
                "candidate_sha256_lf": target.digest, "target_line": target.lines[0][0],
                "review_version": REVIEW_VERSION, "profile_refs": profile_refs, "assignments": assignments}
    artifacts[round_record] = json_bytes(prepared)
    for path, data in artifacts.items():
        if check or path.exists():
            require(path.is_file() and path.read_bytes() == data, "Missing or changed round artifact: " + str(path))
    if not check:
        for path, data in artifacts.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            save_once(path, data)
        for assignment in assignments:
            local(workspace, assignment["review"]).parent.mkdir(parents=True, exist_ok=True)
        if task["evaluation"].get("round") != number:
            task["evaluation"]["profile_refs"] = profile_refs
            task["context_ids"] = [entry["context_id"] for entry in assignments]
            task["status"] = "preparing"
            task["progress"]["next_action"] = "Check the prepared round and launch the evaluators."
            write_json(task_path, task, atomic=True)
            check_task(task_path, work / "input-candidate.json", workspace)
    return prepared


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--check", action="store_true", help="Check saved assignments and unused return paths")
    args = parser.parse_args()
    try:
        result = prepare_evaluation(args.input, args.workspace, Path(__file__).resolve().parents[1], check=args.check)
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"ready": False, "error": str(error)}))
        raise SystemExit(1)
    if args.check:
        print(json.dumps({"ready": True, "round": result["round"]}))
    else:
        print(json.dumps({"ready": True, "round": result["round"], "record": result["record"],
                          "launches": {a["profile"]: a["launch_message"] for a in result["assignments"]}}))


if __name__ == "__main__":
    main()
