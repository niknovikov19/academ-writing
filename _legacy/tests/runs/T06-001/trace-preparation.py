"""Reconstruct input provenance for the completed T06 run; does not run an agent/test."""
import hashlib
import json
import re
import shutil
from pathlib import Path

RUN = Path(__file__).resolve().parent
ROOT = RUN.parents[2]
WORK = ROOT / "tests/.workspaces/T06-001/T06/manager"
BASELINE = "f65939201740aba287d9fa2dd434c0ed8f52c6d8"


def canonical(raw):
    return raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


def relative(path):
    return path.relative_to(ROOT).as_posix()


def main():
    registry = json.loads((WORK / "manuscript/registry.json").read_text(encoding="utf-8"))
    sources = {item["path"]: item for item in registry["sources"]}
    log = (RUN / "artifacts/execution-log.md").read_text(encoding="utf-8")
    reported_reads = set(re.findall(r"^- `([^`]+)`", log, flags=re.MULTILINE))
    paths = [WORK / "request.md"]
    for folder in ("instructions", "templates", "manuscript"):
        paths.extend(path for path in (WORK / folder).rglob("*") if path.is_file())
    entries = []
    for path in sorted(paths):
        supplied = path.relative_to(WORK).as_posix()
        raw = path.read_bytes()
        entry = {
            "supplied_path": str(path), "supplied_repo_path": relative(path),
            "path_within_manager_workspace": supplied,
            "sha256_raw": hashlib.sha256(raw).hexdigest(),
            "sha256_lf_utf8": hashlib.sha256(canonical(raw).encode("utf-8")).hexdigest(),
            "bytes": len(raw), "characters_lf": len(canonical(raw)),
            "exposure": "file available in permitted workspace; not pasted into launch",
            "read_evidence": "agent-reported read" if supplied in reported_reads else "available; no individual read asserted in agent log",
            "prepared_for_test": True,
        }
        if supplied.startswith(("instructions/", "templates/")):
            entry.update(category="reusable_workflow_or_template", origin_path=supplied,
                         origin_commit=BASELINE, transformation="Unchanged directory copy for this run; no task-specific instruction edit.",
                         preservation="Reconstruct from pinned Git commit and origin_path; actual supplied file hashes recorded here.")
        elif supplied.startswith("manuscript/sources/"):
            source = sources[supplied[len("manuscript/"):]]
            entry.update(category="task_selected_source_excerpt", source_id=source["id"],
                         origin_path="tests/fixtures/" + source["path"], origin_commit=BASELINE,
                         transformation="Task-selected by T06 case source_ids; copied with LF normalization from an already curated excerpt.",
                         archive_provenance={key: source[key] for key in ("archive_path", "archive_sha256", "start_line", "end_line", "selection_id")},
                         preservation="Tracked excerpt at pinned commit; selection recipe in tests/fixtures/selection.json.")
        else:
            destination = RUN / "inputs" / supplied
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, destination)
            detail = {
                "request.md": ("synthetic_author_request", "tests/cases/T06/case.json#request", "Request string written with a final newline; scenario request was prepared by the test operator."),
                "manuscript/registry.json": ("task_filtered_registry", "tests/fixtures/manifest.json", "Filtered to the seven T06 source_ids; retained roles and authority annotations, including continuous-view precedence."),
                "manuscript/decisions.json": ("task_filtered_decisions", "tests/fixtures/decisions.json", "Filtered to the three T06 decision_ids; their statements, scope, provenance, and limitations were already prepared."),
                "manuscript/path-map.json": ("task_filtered_path_map", "tests/fixtures/path-map.json", "Filtered original-path mappings to T06's selected source IDs; removed empty mappings."),
                "manuscript/optional-resources.json": ("source_availability_metadata", "tests/fixtures/optional-resources.json", "Unfiltered copy of the fixture availability record; unavailable originals were not readable inputs."),
            }[supplied]
            entry.update(category=detail[0], origin_path=detail[1], origin_commit=BASELINE,
                         transformation=detail[2], preserved_repo_path=relative(destination))
        entries.append(entry)
    result = {
        "trace_version": "0.1", "run_id": "T06-001", "status": "retrospectively_reconstructed",
        "baseline_commit": BASELINE, "manager_workspace": str(WORK),
        "inventory_scope": "Request plus all initial files under instructions/, templates/, manuscript/; excludes manager outputs and operator-only control files.",
        "file_count": len(entries), "files": entries,
        "limitations": "Built after the run from retained workspace files, pinned originals, and the agent log. Hashes/paths are observed now; no launch-time independent filesystem or tool-access trace is claimed."
    }
    (RUN / "input-manifest.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Recorded {} initial input files; no agent or test executed.".format(len(entries)))


if __name__ == "__main__":
    main()
