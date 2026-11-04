"""Post-run identity/scope checks for this single T06 baseline; no agent dispatch."""
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parent
ROOT = RUN.parents[2]
WORK = ROOT / "tests/.workspaces/T06-001/T06/manager"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def canonical(path):
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def select(value, span):
    if span is None:
        return value
    start = span["start"]
    assert value.count(start) == 1, "Nonunique start anchor"
    first = value.index(start)
    if span["end"] is None:
        last = len(value)
    else:
        assert value.count(span["end"]) == 1, "Nonunique end anchor"
        last = value.index(span["end"])
    assert first < last, "Reversed/empty span"
    return value[first:last]


def main():
    results = []

    def check(name, condition):
        results.append({"check": name, "passed": bool(condition)})

    tasks = list((WORK / "tasks").glob("*/task.json"))
    assert len(tasks) == 1, "Expected one task record"
    task_path = tasks[0]
    task = read_json(task_path)
    case = read_json(ROOT / "tests/cases/T06/case.json")
    check("author_request_preserved", task["request"] == canonical(WORK / "request.md") and
          canonical(WORK / "request.md") == case["request"] + "\n")
    source = canonical(WORK / "manuscript/sources/s2-continuous.md")
    check("same_level_statement_revision", task["operation"] == "revise" and
          task["input_level"] == task["output_level"] == "statements")
    check("designated_continuous_input", task["target"]["source_id"] == "s2-continuous" and
          task["target"]["view"] == "continuous")
    closing = "7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism."
    editable = [select(source, span) for span in task["target"]["editable_spans"]]
    protected = [select(source, span) for span in task["target"]["protected_spans"]]
    check("closing_statement_protected", any(closing in text for text in protected) and
          all(closing not in text for text in editable))
    check("separate_candidate_default", task["output"]["mode"] == "separate_candidate")
    check("no_execution_counters_or_writer", task["progress"]["writer_id"] is None and
          all(task["progress"][key] == 0 for key in ("review_round", "revisions", "writer_resets")))
    candidate = read_json(task_path.parent / "input-candidate.json")
    check("input_candidate_binding", candidate["content_sha256_lf"] == digest(source) and
          candidate["origin"] == "input_snapshot" and
          task["progress"]["candidate_id"] == candidate["candidate_id"])
    check("preserved_input_snapshot", canonical(WORK / candidate["path"]) == source)
    check("not_author_accepted", candidate["author_status"] == "unreviewed")

    manifest = read_json(WORK / "manuscript/registry.json")
    pinned = {item["id"]: item for item in read_json(ROOT / "tests/fixtures/manifest.json")["sources"]}
    check("available_registry_unchanged", manifest["sources"] == [pinned[source_id] for source_id in case["source_ids"]])
    pinned_decisions = read_json(ROOT / "tests/fixtures/decisions.json")
    check("available_decisions_unchanged", read_json(WORK / "manuscript/decisions.json") ==
          [item for item in pinned_decisions if item["id"] in case["decision_ids"]])
    origins = {item["id"]: item for item in manifest["sources"]}
    contexts = list((task_path.parent / "contexts").glob("*/context.json"))
    check("one_writer_context", len(contexts) == 1 and read_json(contexts[0])["role"] == "writer")
    context_details = []
    for path in contexts:
        context = read_json(path)
        check("context_task_and_candidate_binding", context["task_id"] == task["task_id"] and
              context["candidate_id"] == candidate["candidate_id"] and
              context["context_id"] in task["context_ids"])
        supplied = []
        for entry in context["entries"]:
            origin = origins[entry["source_id"]]
            original = canonical(WORK / "manuscript" / origin["path"])
            excerpt = select(original, entry["span"])
            actual = canonical(path.parent / entry["packet_path"])
            check("exact_excerpt:" + entry["packet_path"], actual == excerpt and
                  digest(actual) == entry["content_sha256_lf"])
            supplied.append({"source_id": entry["source_id"], "characters": len(actual),
                             "origin_characters": len(original)})
            check("excerpt_read_permission:" + entry["packet_path"],
                  {"source_id": entry["source_id"], "span": entry["span"]} in context["allowed_sources"])
        for module in context["guidance_refs"]:
            actual = canonical(path.parent / module["path"])
            original_path = (WORK / "templates/context-request.md" if module["module_id"] == "context-request-format"
                             else WORK / "instructions" / (module["module_id"] + ".md"))
            original = canonical(original_path)
            check("complete_guidance:" + module["module_id"], actual == original and
                  digest(actual) == module["content_sha256_lf"])
        decisions = read_json(path.parent / "decisions.json")
        original_decisions = {item["id"]: item for item in read_json(WORK / "manuscript/decisions.json")}
        check("decisions_preserved_with_provenance", all(item == original_decisions[item["id"]] for item in decisions))
        check("manual_edit_decision_present", "section2-manual-edit" in context["decision_ids"] and
              any(item["id"] == "section2-manual-edit" for item in decisions))
        context_details.append({"context_id": context["context_id"], "sources": supplied,
                                "declared_size": context["size"]})
        source_registry = read_json(path.parent / "sources.json")
        for entry in source_registry["sources"]:
            origin_path = WORK / entry["origin_path"]
            check("origin_path_resolves_from_workspace:" + entry["id"], origin_path.is_file())
            check("registered_origin_identity:" + entry["id"],
                  entry["origin_sha256_lf"] == origins[entry["id"]]["sha256_lf"])
        packet_files = sorted(item for item in path.parent.rglob("*") if item.is_file() and item != path)
        measured = sum(len(canonical(item)) for item in packet_files)
        check("packet_size_observation", measured == context["size"]["value"])
        context_details[-1]["packet_files"] = [
            {"path": str(item.relative_to(path.parent)).replace("\\", "/"), "characters": len(canonical(item))}
            for item in packet_files]
        context_details[-1]["source_characters"] = sum(item["characters"] for item in supplied)
        context_details[-1]["measured_packet_characters_excluding_context_manifest"] = measured
        context_details[-1]["context_manifest_characters"] = len(canonical(path))
        context_details[-1]["all_packet_characters"] = measured + len(canonical(path))

    # Compare every supplied fixture/instruction/template input to the tracked baseline.
    for item in manifest["sources"]:
        check("unchanged_source:" + item["id"],
              digest(canonical(WORK / "manuscript" / item["path"])) == item["sha256_lf"])
    for folder in ("instructions", "templates"):
        for original in sorted((ROOT / folder).iterdir()):
            if original.is_file():
                check("unchanged_input:" + folder + "/" + original.name,
                      canonical(original) == canonical(WORK / folder / original.name))

    output = {"kind": "post_run_artifact_checks", "checks": results,
              "passed": sum(item["passed"] for item in results), "total": len(results),
              "contexts": context_details,
              "limitations": "Artifact checks only. Authority interpretation and context sufficiency require operator/author review. Tool reads are not independently monitored."}
    (RUN / "artifact-checks.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": output["passed"], "total": output["total"],
                      "failures": [item["check"] for item in results if not item["passed"]]}, indent=2))


if __name__ == "__main__":
    main()
