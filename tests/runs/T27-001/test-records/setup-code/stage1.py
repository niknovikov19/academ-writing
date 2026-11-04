"""Offline fixture preparation/checking. Does not execute a writing workflow."""
import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
CASES = ROOT / "tests" / "cases"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def text(path):
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def within(root, relative):
    path = (root / relative).resolve()
    if path == root.resolve() or root.resolve() not in path.parents:
        raise ValueError("Path escapes its permitted root: " + str(relative))
    return path


def unique_index(value, anchor):
    if not anchor or value.count(anchor) != 1:
        raise ValueError("Anchor must occur exactly once: " + repr(anchor))
    return value.index(anchor)


def extract(value, selector):
    offset = 0
    if selector.get("scope_start"):
        offset = unique_index(value, selector["scope_start"])
    start = offset + unique_index(value[offset:], selector["start"])
    end = len(value) if selector.get("end") is None else unique_index(value[start:], selector["end"]) + start
    if start >= end:
        raise ValueError("Empty or reversed span")
    return value[start:end], start, end


def validate_shape(template, record, location="record"):
    if isinstance(template, dict):
        if not isinstance(record, dict) or set(record) != set(template):
            raise ValueError("Record keys differ at " + location)
        for key in template:
            validate_shape(template[key], record[key], location + "." + key)
    elif template is not None and type(record) is not type(template):
        raise ValueError("Record type differs at " + location)


def resolve_link(path_map, link):
    path, _, fragment = link.partition("#")
    if path.startswith(path_map["original_root"]):
        path = path[len(path_map["original_root"]):]
    if path not in path_map["files"]:
        raise ValueError("Unregistered archive link: " + link)
    return {"source_ids": path_map["files"][path], "fragment": fragment,
            "coverage": "Selected excerpts only; verify fragment within a supplied excerpt."}


def case_paths(cases=None):
    """This utility handles focused excerpts; discovery cases have their own setup."""
    return [path for path in sorted((cases or CASES).glob("T*/case.json"))
            if read_json(path).get("fixture_kind", "focused_excerpt") == "focused_excerpt"]


def make_reference_records(case, manifest):
    entries = {entry["id"]: entry for entry in manifest["sources"]}
    task = read_json(ROOT / "templates" / "task.json")
    task.update(task_id=case["case_id"], manuscript_id="wm-osc-fixture", request=case["request"],
                operation=case["operation"], input_level="statements", output_level="statements",
                target=case["target"], output={"mode": "separate_candidate", "path": case["output_path"]})
    task["authority"]["source_ids"] = case["source_ids"]
    task["authority"]["decision_ids"] = case["decision_ids"]
    task["progress"]["candidate_id"] = case["case_id"] + "-input"
    task["progress"]["next_action"] = "prepare_context"
    source = entries[case["target"]["source_id"]]
    candidate = read_json(ROOT / "templates" / "candidate.json")
    candidate.update(candidate_id=case["case_id"] + "-input", task_id=case["case_id"],
                     origin="input_snapshot", source_id=source["id"],
                     path="manuscript/" + source["path"], content_sha256_lf=source["sha256_lf"],
                     level="statements", view="continuous")
    value = text(within(FIXTURES, source["path"]))
    protected = [{"span": span, "sha256_lf": digest(extract(value, span)[0])}
                 for span in case["target"]["protected_spans"]]
    return task, candidate, protected


def curate():
    """Explicit refresh from pinned local originals; never modify the originals."""
    selection = read_json(FIXTURES / "selection.json")
    originals = {}
    for key, original in selection["archives"].items():
        path = within(ROOT, original["path"])
        if hashlib.sha256(path.read_bytes()).hexdigest() != original["sha256"]:
            raise ValueError("Pinned archive changed: " + original["path"])
        originals[key] = text(path)
    sources, files = [], {}
    for item in selection["selections"]:
        original = selection["archives"][item["archive"]]
        value, start, end = extract(originals[item["archive"]], item)
        relative = "sources/" + item["id"] + ".md"
        destination = within(FIXTURES, relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(value.encode("utf-8"))
        entry = {"id": item["id"], "path": relative, "sha256_lf": digest(value),
                 "role": item["role"], "authority_limit": item["authority_limit"],
                 "archive_path": original["path"], "archive_sha256": original["sha256"],
                 "start_line": originals[item["archive"]][:start].count("\n") + 1,
                 "end_line": originals[item["archive"]][:end].count("\n"),
                 "selection_id": item["id"]}
        sources.append(entry)
        old_path = original["path"][len("_old/"):]
        files.setdefault(old_path, []).append(item["id"])
    manifest = {"fixture_version": "0.1", "manuscript_id": "wm-osc-fixture", "sources": sources}
    write_json(FIXTURES / "manifest.json", manifest)
    write_json(FIXTURES / "path-map.json", {"original_root": selection["original_root"], "files": files})
    for path in case_paths():
        case = read_json(path)
        task, candidate, protected = make_reference_records(case, manifest)
        write_json(path.parent / "reference-task.json", task)
        write_json(path.parent / "input-candidate.json", candidate)
        write_json(path.parent / "protected-spans.json", protected)
    print("Curated {} source excerpts and {} case records from pinned originals.".format(len(sources), len(case_paths())))


def check(fixtures=FIXTURES, cases=CASES, verify_archive=False):
    manifest = read_json(fixtures / "manifest.json")
    entries = {entry["id"]: entry for entry in manifest["sources"]}
    if len(entries) != len(manifest["sources"]):
        raise ValueError("Duplicate source IDs")
    selection = read_json(fixtures / "selection.json")
    recipes = {item["id"]: item for item in selection["selections"]}
    if set(recipes) != set(entries):
        raise ValueError("Manifest and selection inventory differ")
    for source_id, entry in entries.items():
        value = text(within(fixtures, entry["path"]))
        if digest(value) != entry["sha256_lf"]:
            raise ValueError("Fixture digest mismatch: " + source_id)
        original = selection["archives"][recipes[source_id]["archive"]]
        if entry["archive_path"] != original["path"] or entry["archive_sha256"] != original["sha256"]:
            raise ValueError("Archive provenance mismatch: " + source_id)
        if any(entry[key] != recipes[source_id][key] for key in ("role", "authority_limit")) or entry["selection_id"] != source_id:
            raise ValueError("Source role/selection mismatch: " + source_id)
        if verify_archive:
            archive_path = within(ROOT, entry["archive_path"])
            if hashlib.sha256(archive_path.read_bytes()).hexdigest() != entry["archive_sha256"]:
                raise ValueError("Original digest mismatch: " + source_id)
            selected, start, end = extract(text(archive_path), recipes[source_id])
            if selected != value or entry["start_line"] != text(archive_path)[:start].count("\n") + 1 or entry["end_line"] != text(archive_path)[:end].count("\n"):
                raise ValueError("Excerpt/provenance mismatch: " + source_id)
    path_map = read_json(fixtures / "path-map.json")
    expected_map = {}
    for entry in entries.values():
        expected_map.setdefault(entry["archive_path"][len("_old/"):], []).append(entry["id"])
    if path_map["files"] != expected_map or path_map["original_root"] != selection["original_root"]:
        raise ValueError("Archive path map differs from curated sources")
    decisions = read_json(fixtures / "decisions.json")
    decision_ids = {decision["id"] for decision in decisions}
    if len(decision_ids) != len(decisions):
        raise ValueError("Duplicate decision IDs")
    for decision in decisions:
        if decision["provenance"]["source_id"] not in entries or not decision["scope"] or not decision["limitations"]:
            raise ValueError("Unscoped or unsupported decision")
        if decision["provenance"]["quote"] not in text(within(fixtures, entries[decision["provenance"]["source_id"]]["path"])):
            raise ValueError("Decision quote does not match its source")
    found_cases = case_paths(cases)
    for case_path in found_cases:
        case = read_json(case_path)
        task = read_json(case_path.parent / "reference-task.json")
        candidate = read_json(case_path.parent / "input-candidate.json")
        for kind, record in (("task", task), ("candidate", candidate)):
            validate_shape(read_json(ROOT / "templates" / (kind + ".json")), record)
            if record["record_type"] != kind or record["record_version"] != "0.1":
                raise ValueError("Unexpected record type/version")
        if not set(case["source_ids"]).issubset(entries) or not set(case["decision_ids"]).issubset(decision_ids):
            raise ValueError("Case has unregistered source or decision")
        if any(decision["provenance"]["source_id"] not in case["source_ids"] for decision in decisions if decision["id"] in case["decision_ids"]):
            raise ValueError("Decision provenance not available in case")
        if task["task_id"] != case["case_id"] or task["request"] != case["request"] or task["target"] != case["target"]:
            raise ValueError("Task interpretation differs from reference case")
        if task["operation"] != case["operation"] or task["input_level"] != "statements" or task["output_level"] != "statements":
            raise ValueError("Unexpected operation/development level")
        if task["authority"]["source_ids"] != case["source_ids"] or task["authority"]["decision_ids"] != case["decision_ids"]:
            raise ValueError("Task authority mismatch")
        if task["output"] != {"mode": "separate_candidate", "path": case["output_path"]}:
            raise ValueError("Output placement mismatch")
        within(ROOT / "tests" / ".workspaces", case["output_path"])
        source = entries[task["target"]["source_id"]]
        value = text(within(fixtures, source["path"]))
        if candidate["task_id"] != task["task_id"] or candidate["candidate_id"] != task["progress"]["candidate_id"] or candidate["source_id"] != source["id"] or candidate["content_sha256_lf"] != digest(value):
            raise ValueError("Input candidate binding mismatch")
        if candidate["path"] != "manuscript/" + source["path"] or candidate["level"] != task["input_level"] or candidate["view"] != task["target"]["view"]:
            raise ValueError("Candidate location/representation mismatch")
        if candidate["origin"] != "input_snapshot" or candidate["author_status"] != "unreviewed" or task["context_ids"] or task["evaluation"]["status"] != "not_configured":
            raise ValueError("Stage 1 must not claim worker output, selected context, or completed review")
        if task["status"] != "scoped" or task["evaluation"]["profile_refs"] or task["progress"]["writer_id"] is not None or any(task["progress"][key] != 0 for key in ("review_round", "revisions", "writer_resets")):
            raise ValueError("Stage 1 has no executed worker or review rounds")
        spans = []
        for span in task["target"]["editable_spans"] + task["target"]["protected_spans"]:
            _, start, end = extract(value, span)
            spans.append((start, end))
        for previous, current in zip(sorted(spans), sorted(spans)[1:]):
            if previous[1] > current[0]:
                raise ValueError("Editable/protected spans overlap")
        protected = read_json(case_path.parent / "protected-spans.json")
        if [item["span"] for item in protected] != task["target"]["protected_spans"] or any(digest(extract(value, item["span"])[0]) != item["sha256_lf"] for item in protected):
            raise ValueError("Protected span identity mismatch")
    if not found_cases:
        raise ValueError("No case definitions found")
    return {"source_excerpts": len(entries), "cases": len(found_cases), "archive_verified": verify_archive,
            "management_cases_executed": 0, "optional_resources": read_json(fixtures / "optional-resources.json")}


def materialize(output, fixtures=FIXTURES, cases=CASES):
    check(fixtures, cases)
    base = ROOT / "tests" / ".workspaces"
    destination = within(base, output)
    if destination.exists():
        raise ValueError("Refusing to overwrite an existing workspace: " + str(destination))
    manifest = read_json(fixtures / "manifest.json")
    sources = {entry["id"]: entry for entry in manifest["sources"]}
    all_decisions = read_json(fixtures / "decisions.json")
    full_map = read_json(fixtures / "path-map.json")
    for case_path in case_paths(cases):
        case = read_json(case_path)
        case_root = destination / case["case_id"]
        manager = case_root / "manager"
        manager.mkdir(parents=True)
        (manager / "request.md").write_bytes((case["request"] + "\n").encode("utf-8"))
        selected = [sources[source_id] for source_id in case["source_ids"]]
        write_json(manager / "manuscript" / "registry.json", {"fixture_version": "0.1", "manuscript_id": "wm-osc-fixture", "sources": selected})
        write_json(manager / "manuscript" / "decisions.json", [item for item in all_decisions if item["id"] in case["decision_ids"]])
        case_map = {path: [item for item in ids if item in case["source_ids"]] for path, ids in full_map["files"].items()}
        write_json(manager / "manuscript" / "path-map.json", {"original_root": full_map["original_root"], "files": {path: ids for path, ids in case_map.items() if ids}})
        write_json(manager / "manuscript" / "optional-resources.json", read_json(fixtures / "optional-resources.json"))
        for source in selected:
            snapshot = manager / "manuscript" / source["path"]
            snapshot.parent.mkdir(parents=True, exist_ok=True)
            snapshot.write_bytes(text(within(fixtures, source["path"])).encode("utf-8"))
        control = case_root / "control"
        control.mkdir()
        for path in sorted(case_path.parent.glob("*.json")):
            write_json(control / path.name, read_json(path))
        (case_root / "workers").mkdir()
        (case_root / "README.md").write_bytes(b"Stage 1 fixture only. Manager input: manager/. Test expectations: control/. Workers/: intentionally empty; context selection is stage 2. Isolation is procedural, not filesystem enforcement.\n")
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("curate", "check", "materialize"))
    parser.add_argument("--verify-archive", action="store_true")
    parser.add_argument("--output", help="New directory name under tests/.workspaces/")
    args = parser.parse_args()
    if args.command == "curate":
        curate()
    elif args.command == "check":
        print(json.dumps(check(verify_archive=args.verify_archive), ensure_ascii=False, indent=2))
    elif not args.output:
        parser.error("materialize requires --output")
    else:
        print(materialize(args.output))


if __name__ == "__main__":
    main()
