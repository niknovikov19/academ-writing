"""Operator artifact checks for T06-002, not an evaluation of writing quality.

Run --capture once after the agent finishes to preserve the completed workspace.
Plain invocation inspects that preserved snapshot without a live agent/workspace.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

RUN = Path(__file__).resolve().parent
ROOT = RUN.parents[2]
ARTIFACTS = RUN / "artifacts"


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
    result = (ARTIFACTS / path).resolve()
    if ARTIFACTS.resolve() not in result.parents:
        raise ValueError("Artifact path escapes workspace: " + path)
    return result


def capture():
    if ARTIFACTS.exists():
        raise ValueError("Refusing to overwrite preserved artifacts")
    record = read(RUN / "run.json")
    workspace = ROOT / record["input_workspace"]
    shutil.copytree(workspace, ARTIFACTS)
    inputs = {i["path_within_manager_workspace"]: i for i in read(RUN / "input-manifest.json")["files"]}
    files = []
    for path in sorted(ARTIFACTS.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(ARTIFACTS).as_posix()
        initial = inputs.get(relative)
        raw = sha(path)
        kind = "agent_created_output" if initial is None else "unchanged_initial_input" if raw == initial["sha256_raw"] else "changed_initial_input"
        files.append({"path": relative, "sha256_raw": raw, "bytes": path.stat().st_size,
                      "kind": kind, "copied_from": str(workspace / relative)})
    write(RUN / "artifact-manifest.json", {"run_id": "T06-002", "preservation": "Complete post-run workspace, including shared input files so brief links remain usable. Unchanged inputs are not agent-created outputs.", "files": files})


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

    manifest = read(RUN / "input-manifest.json")
    preserved = read(RUN / "artifact-manifest.json")
    for item in manifest["files"]:
        path = resolve(item["path_within_manager_workspace"])
        check("initial input unchanged: " + item["path_within_manager_workspace"], path.is_file() and sha(path) == item["sha256_raw"])
    for item in preserved["files"]:
        path = resolve(item["path"])
        check("artifact preserved: " + item["path"], path.is_file() and sha(path) == item["sha256_raw"])
    check("saved launch identity", canonical_sha(RUN / "launch-message.md") == manifest["launch_sha256_lf"])

    tasks = list(ARTIFACTS.glob("tasks/*/task.json"))
    check("one task prepared", len(tasks) == 1, [p.relative_to(ARTIFACTS).as_posix() for p in tasks])
    task = read(tasks[0]) if len(tasks) == 1 else None
    if task:
        check("verbatim request retained including supplied final newline", task["request"] == text(resolve("request.md")))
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

    contexts = list(ARTIFACTS.glob("tasks/*/contexts/*/context.json"))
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
            check("shared instruction path: " + item["module_id"], item["path"].startswith("instructions/"))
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
        result = subprocess.run([sys.executable, str(ARTIFACTS / "tools/assignment.py"), "check", str(assignment_path), "--workspace", str(ARTIFACTS)], capture_output=True, text=True)
        check("independent assignment/brief check", result.returncode == 0, {"returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr})
        assignment = read(assignment_path)
        target = text(resolve(assignment["target"]["path"]))
        closing = "7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism."
        check("controlling closing in linked target", closing in target)
        check("three paragraph groups in linked target", all("### 2:P" + str(i) in target for i in (1, 2, 3)))
        check("input snapshot equals shared target", snapshot == target)
        closing_at = target.index(closing)
        check("complete closing protected", any(a <= closing_at and b >= closing_at + len(closing) for a, b in ranges["protected_spans"]))
        check("closing excluded from editable spans", all(b <= closing_at or a >= closing_at + len(closing) for a, b in ranges["editable_spans"]))
        check("assignment/task output destination agree", assignment["output"]["destination"] == task["output"]["path"] and assignment["output"]["mode"] == task["output"]["mode"])
        brief = text(folder / "assignment.md")
        check("technical anchor notation outside brief", "inclusive" not in brief.lower() and "exclusive" not in brief.lower() and "sha256" not in brief.lower())
        core_paths = {i["path"] for g in assignment["materials"] if g["origin"] == "common instructions" for i in g["links"]}
        source_paths = {i["path"] for g in assignment["materials"] if g["origin"] == "manuscript context" for i in g["links"] if not i["path"].startswith("https://")}
        sizes["contexts"].append({"path": folder.relative_to(ARTIFACTS).as_posix(),
                                  "brief_characters": len(brief),
                                  "structured_assignment_characters": len(text(assignment_path)),
                                  "linked_common_instruction_characters": sum(len(text(resolve(p))) for p in core_paths),
                                  "linked_manuscript_file_characters": sum(len(text(resolve(p))) for p in source_paths),
                                  "linked_manuscript_files": len(source_paths),
                                  "management_context_files_characters": sum(len(text(folder / p)) for p in ("context.json", "sources.json", "decisions.json")),
                                  "actual_writer_reads": "not applicable; no writer ran",
                                  "manager_read_extent": "execution log is self-report, not independent access monitoring"})
    failures = [c for c in checks if not c["passed"]]
    report = {"run_id": "T06-002", "checks": checks, "check_count": len(checks), "failed_checks": len(failures),
              "limits": "Mechanical artifact observations only. Counts are not evaluation scores, scientific passes or reliability estimates. Semantic review remains separate.", "sizes": sizes}
    write(RUN / "artifact-checks.json", report)
    print(json.dumps({"checks": len(checks), "failures": failures, "sizes": sizes}, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", action="store_true")
    args = parser.parse_args()
    if args.capture:
        capture()
    inspect()
