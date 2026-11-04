"""Operator checks for sibling-layout T06/T27 preparations; legacy filename retained.

Never modifies manager artifacts. Discovery relevance/authority still need semantic review.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

import argparse

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--run-id", required=True)
args = parser.parse_args()
if not re.fullmatch(r"T(?:06|27)-[0-9]{3,}", args.run_id):
    parser.error("Expected a T06 or T27 run ID")
RUN = ROOT / "tests/runs" / args.run_id
RECORDS = RUN / "test-records"
WORKSPACE = RUN / "workspace"
MATERIALS = WORKSPACE / "materials"
TOOLS = WORKSPACE / "tools" if (WORKSPACE / "tools").is_dir() else MATERIALS / "tools"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def text(path):
    return path.read_text(encoding="utf-8")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_sha(path):
    return hashlib.sha256(text(path).encode("utf-8")).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def resolve(path):
    result = (WORKSPACE / path).resolve()
    if WORKSPACE.resolve() not in result.parents:
        raise ValueError("Path escapes workspace: " + path)
    return result


def inspect():
    checks = []
    def check(name, ok, detail=None):
        checks.append({"name": name, "passed": bool(ok), "detail": detail})
    def binding(name, path, expected):
        try:
            actual = canonical_sha(resolve(path))
            check(name, actual == expected, {"path": path, "actual": actual, "recorded": expected})
        except (OSError, ValueError, TypeError) as error:
            check(name, False, str(error))

    manifest = read(RECORDS / "input-manifest.json")
    preserved = read(RECORDS / "workspace-manifest.json")
    for item in manifest["files"]:
        path = resolve(item["path"])
        check("initial input unchanged: " + item["path"], path.is_file() and sha(path) == item["sha256_raw"])
    for item in preserved["files"]:
        path = resolve(item["path"])
        check("workspace identity: " + item["path"], path.is_file() and sha(path) == item["sha256_raw"])
    check("saved launch identity", canonical_sha(RECORDS / "launch-message.md") == manifest["launch_sha256_lf"])
    if args.run_id.startswith("T27-"):
        expected = read(RECORDS / "control/expectations-v2.json")
        registry = read(MATERIALS / "manuscript/registry.json")["sources"]
        check("discovery pool has all 30 v2 document units", len(registry) == 30)
        check("no supplied task-specific decision list", not (MATERIALS / "manuscript/decisions.json").exists())
        check("authority report available through general registry", any(
            item["path"] == expected["decision_provenance_document"] for item in registry))
        check("authority quote present in supplied report", expected["decision_provenance_quote"] in
              text(MATERIALS / "manuscript" / expected["decision_provenance_document"]))

    tasks = list(WORKSPACE.glob("work/*/task.json"))
    check("one task prepared", len(tasks) == 1, [p.relative_to(WORKSPACE).as_posix() for p in tasks])
    task = read(tasks[0]) if len(tasks) == 1 else None
    if task:
        check("verbatim request retained including supplied final newline", task["request"] == text(resolve("materials/request.md")))
        check("same-level statement revision", task["operation"] == "revise" and task["input_level"] == task["output_level"] == "statements")
        check("continuous target", task["target"]["view"] == "continuous")
        check("separate candidate planned", task["output"]["mode"] == "separate_candidate")
        check("writer not dispatched in record", task["progress"]["writer_id"] is None)
        check("no evaluation claimed", task["evaluation"]["status"] == "not_configured" and task["progress"]["review_round"] == 0)
        check("no candidate written", not resolve(task["output"]["path"]).exists())
        candidate = read(tasks[0].with_name("input-candidate.json"))
        binding("input candidate digest", candidate["path"], candidate["content_sha256_lf"])
        check("input binding, not writer result", candidate["origin"] == "input_snapshot" and candidate["author_status"] == "unreviewed")
        check("task and candidate bind designated source", candidate["source_id"] == task["target"]["source_id"] == "section-2-statements")
        check("candidate identity matches task progress", candidate["candidate_id"] == task["progress"]["candidate_id"])
        snapshot = text(resolve(candidate["path"]))
        ranges = {}
        for kind in ("editable_spans", "protected_spans"):
            ranges[kind] = []
            for index, span in enumerate(task["target"][kind]):
                unique = snapshot.count(span["start"]) == 1 and (span["end"] is None or snapshot.count(span["end"]) == 1)
                check("unique task anchors: " + kind + str(index), unique)
                if unique:
                    first = snapshot.index(span["start"])
                    last = len(snapshot) if span["end"] is None else snapshot.index(span["end"])
                    check("nonempty task span: " + kind + str(index), first < last)
                    ranges[kind].append((first, last))
        check("editable/protected spans disjoint", all(b <= c or d <= a for a, b in ranges["editable_spans"] for c, d in ranges["protected_spans"]))

    contexts = list(WORKSPACE.glob("work/*/contexts/*/context.json"))
    check("one writer context prepared", len(contexts) == 1)
    sizes = {"method": "Unicode characters after UTF-8 decoding and universal-newline normalization; not tokens or observed runtime context", "contexts": []}
    for context_path in contexts:
        context = read(context_path)
        folder = context_path.parent
        check("writer reading is guided", context["role"] == "writer" and context["reading"] == {"mode": "guided", "allowed_sources": None})
        check("context binds current task/input", context["task_id"] == task["task_id"] and context["candidate_id"] == task["progress"]["candidate_id"])
        check("no task-local instruction/evidence directories", not (folder / "guidance").exists() and not (folder / "sources").exists())
        for item in context["guidance_refs"]:
            binding("guidance binding: " + item["module_id"], item["path"], item["content_sha256_lf"])
            check("shared instruction path: " + item["module_id"], item["path"].startswith("materials/instructions/"))
        for item in context["entries"]:
            binding("source binding: " + item["source_id"], item["path"], item["content_sha256_lf"])
        for item in read(folder / "sources.json")["sources"]:
            binding("source registry binding: " + item["id"], item["path"], item["content_sha256_lf"])
            origin = item["origin_path"]
            if not origin.startswith("https://"):
                try:
                    check("origin path resolves: " + item["id"], resolve(origin).is_file(), origin)
                except (OSError, ValueError):
                    check("origin path resolves: " + item["id"], False, origin)
        assignment_path = folder / "writer-assignment.json"
        result = subprocess.run([sys.executable, str(TOOLS / "assignment.py"), "check", str(assignment_path), "--workspace", str(WORKSPACE)], capture_output=True, text=True)
        check("independent assignment/brief check", result.returncode == 0, {"returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr})
        assignment = read(assignment_path)
        materials_root = resolve(assignment["folders"]["materials"])
        work_root = resolve(assignment["folders"]["work"])
        check("Materials points to supplied sibling", materials_root == MATERIALS.resolve())
        check("Work points to current task", work_root == tasks[0].parent.resolve())
        check("Materials and task Work do not contain one another", materials_root not in work_root.parents and work_root not in materials_root.parents and work_root != materials_root)
        target = text(materials_root / assignment["target"]["path"])
        closing = "7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism."
        check("controlling closing in linked target", closing in target)
        check("three paragraph groups in linked target", all("### 2:P" + str(i) in target for i in (1, 2, 3)))
        check("input snapshot equals shared target", snapshot == target)
        closing_at = target.index(closing)
        check("complete closing protected", any(a <= closing_at and b >= closing_at + len(closing) for a, b in ranges["protected_spans"]))
        check("closing excluded from editable spans", all(b <= closing_at or a >= closing_at + len(closing) for a, b in ranges["editable_spans"]))
        check("assignment/task output destination agree", (work_root / assignment["output"]["destination"]).resolve() == resolve(task["output"]["path"]) and assignment["output"]["mode"] == task["output"]["mode"])
        brief = text(folder / "assignment.md")
        check("brief uses readable rooted references", "Materials: " in brief and "Work: " in brief and "../" not in brief)
        check("brief declares actual root locations", materials_root.as_posix() in brief and work_root.as_posix() in brief)
        check("target reference is Materials-relative", not assignment["target"]["path"].startswith("materials/"))
        check("technical anchor notation outside brief", "inclusive" not in brief.lower() and "exclusive" not in brief.lower() and "sha256" not in brief.lower())
        if assignment["record_version"] == "0.4":
            material = assignment["materials"]
            core_paths = {i["path"] for i in material["common_instructions"]}
            source_paths = {i["path"] for items in material["manuscript_context"].values()
                            for i in items if not i["path"].startswith("https://")}
            headings = [line for line in brief.splitlines() if line.startswith("## ")]
            check("reviewed section order", headings == ["## Text to revise", "## Requested work",
                  "## What may change / what must stay", "## Expected output", "## Instructions and context"])
            check("no default issues section", "Unresolved gaps or conflicts" not in brief)
            check("two manuscript reading groups", "#### Start here" in brief and "#### Consult as needed" in brief)
            check("separate report contract", assignment["output"]["report"] == {
                  "delivery": "return_to_main_agent", "contents": ["consulted_sources", "consequential_notes"]})
        else:
            core_paths = {i["path"] for g in assignment["materials"] if g["origin"] == "common instructions" for i in g["links"]}
            source_paths = {i["path"] for g in assignment["materials"] if g["origin"] == "manuscript context" for i in g["links"] if not i["path"].startswith("https://")}
        sizes["contexts"].append({"path": folder.relative_to(WORKSPACE).as_posix(),
                                  "brief_characters": len(brief),
                                  "structured_assignment_characters": len(text(assignment_path)),
                                  "linked_common_instruction_characters": sum(len(text(materials_root / p)) for p in core_paths),
                                  "linked_manuscript_file_characters": sum(len(text(materials_root / p)) for p in source_paths),
                                  "linked_manuscript_files": len(source_paths),
                                  "management_context_files_characters": sum(len(text(folder / p)) for p in ("context.json", "sources.json", "decisions.json")),
                                  "actual_writer_reads": "not applicable; no writer ran",
                                  "manager_read_extent": "execution log is self-report, not independent access monitoring"})
    failures = [c for c in checks if not c["passed"]]
    report = {"run_id": args.run_id, "checks": checks, "check_count": len(checks), "failed_checks": len(failures),
              "limits": "Mechanical artifact observations only. Counts are not evaluation scores, scientific passes or reliability estimates. Semantic review remains separate.", "sizes": sizes}
    write(RECORDS / "checks.json", report)
    print(json.dumps({"checks": len(checks), "failures": failures, "sizes": sizes}, ensure_ascii=True, indent=2))
    return len(failures)


if __name__ == "__main__":
    sys.exit(bool(inspect()))
