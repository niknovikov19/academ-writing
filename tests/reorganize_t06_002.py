"""One-time, hash-verified relocation of T06-002; never reruns an agent."""
from pathlib import Path
import shutil
import stat

import run_layout
from stage1 import read_json, write_json

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "tests/runs/T06-002"
OLD = ROOT / "tests/.workspaces/T06-002"
WORKSPACE = RUN / "workspace"
RECORDS = RUN / "test-records"


def safe(path):
    path = path.resolve()
    if ROOT not in path.parents:
        raise ValueError("Path outside repository: " + str(path))
    return path


def files(folder):
    return {p.relative_to(folder).as_posix(): run_layout.raw_sha(p)
            for p in folder.rglob("*") if p.is_file()}


def remove_duplicate_tree(path):
    allowed = {"tests/runs/T06-002/artifacts", "tests/runs/T06-002/inputs",
               "tests/runs/T06-002/setup", "tests/.workspaces/T06-002"}
    target = safe(path)
    if target.relative_to(ROOT).as_posix() not in allowed:
        raise ValueError("Unapproved cleanup target: " + str(target))
    def clear_readonly(function, filename, error):
        file = safe(Path(filename))
        if file.is_file() and isinstance(error[1], PermissionError):
            file.chmod(stat.S_IWRITE)
            function(file)
        else:
            raise error[1]
    shutil.rmtree(target, onerror=clear_readonly)


def main():
    if WORKSPACE.exists() or RECORDS.exists():
        raise ValueError("Already reorganized or partial destination exists; inspect before resuming")
    old_record = read_json(RUN / "run.json")
    inputs = read_json(RUN / "input-manifest.json")
    outputs = read_json(RUN / "artifact-manifest.json")
    expected = {i["path"]: i["sha256_raw"] for i in outputs["files"]}
    # Complete all source checks before moving/deleting anything.
    if files(safe(OLD / "manager")) != expected or files(safe(RUN / "artifacts")) != expected:
        raise ValueError("Completed workspace/copy differs from recorded evidence")
    initial = {i["path_within_manager_workspace"]: i["sha256_raw"] for i in inputs["files"]}
    if files(safe(RUN / "inputs/manager")) != initial or any(expected.get(p) != sha for p, sha in initial.items()):
        raise ValueError("Initial copies or completed inputs differ")
    for item in inputs["setup_files"]:
        source = safe(ROOT / item["preserved_repo_path"])
        if run_layout.raw_sha(source) != item["sha256_raw"]:
            raise ValueError("Preserved setup changed")
        origin = Path(item["origin_repo_path"])
        if origin.suffix != ".py" and "cases" not in origin.parts:
            if run_layout.raw_sha(safe(ROOT / origin)) != item["sha256_raw"]:
                raise ValueError("Shared fixture changed: " + str(origin))
    for source in (OLD / "control").iterdir():
        if source.is_file() and source.name == "case.json":
            setup_case = RUN / "setup/tests/cases/T06/case.json"
            if run_layout.raw_sha(source) != run_layout.raw_sha(setup_case):
                raise ValueError("Control case copies differ")

    before = {"workspace_files": expected, "initial_files": initial,
              "original_run": old_record,
              "old_run_file_hashes": {p.name: run_layout.raw_sha(p) for p in RUN.iterdir() if p.is_file()},
              "operation": "Relocate the actual runtime workspace; remove only verified duplicate copies; retain shared fixture references and frozen small setup/control files."}
    RECORDS.mkdir()
    write_json(RECORDS / "relocation.json", {**before, "status": "relocation_in_progress"})
    history = RECORDS / "history"
    history.mkdir()
    moves = []

    def move(source, destination):
        source, destination = safe(source), safe(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            raise ValueError("Move destination exists: " + str(destination))
        moves.append({"from": source.relative_to(ROOT).as_posix(), "to": destination.relative_to(ROOT).as_posix()})
        shutil.move(str(source), str(destination))

    move(OLD / "manager", WORKSPACE)
    for name in ("launch-message.md", "invocation.json", "input-trace.md", "interventions.md", "agent-result.md"):
        move(RUN / name, RECORDS / name)
    for source, name in (("run.json", "run-before-relocation.json"), ("input-manifest.json", "input-manifest-before-relocation.json"),
                         ("artifact-manifest.json", "artifact-manifest-before-relocation.json"), ("artifact-checks.json", "checks-before-relocation.json"),
                         ("inspect_artifacts.py", "inspect-artifacts-before-relocation.py"), ("operator-check-initial.json", "operator-check-initial.json"),
                         ("operator-check-initial.py", "operator-check-initial.py")):
        move(RUN / source, history / name)
    provenance = []
    for item in inputs["setup_files"]:
        origin = Path(item["origin_repo_path"])
        entry = {"origin_repo_path": origin.as_posix(), "sha256_raw": item["sha256_raw"], "exposure": item["exposure"]}
        if origin.suffix == ".py" or "cases" in origin.parts:
            destination = RECORDS / ("setup-code" if origin.suffix == ".py" else "control") / origin.name
            move(ROOT / item["preserved_repo_path"], destination)
            entry.update(storage="preserved_file", current_repo_path=destination.relative_to(ROOT).as_posix())
        else:
            entry.update(storage="shared_versioned_source", current_repo_path=origin.as_posix())
        provenance.append(entry)
    # One duplicate case is already preserved from setup; the other control is unique.
    for source in (OLD / "control").iterdir():
        if not source.is_file():
            continue
        destination = RECORDS / "control" / source.name
        if destination.exists():
            if run_layout.raw_sha(source) != run_layout.raw_sha(destination):
                raise ValueError("Control duplicate differs")
        else:
            move(source, destination)
            provenance.append({"origin_repo_path": source.relative_to(ROOT).as_posix(), "sha256_raw": run_layout.raw_sha(destination),
                               "exposure": "operator-only original control", "storage": "preserved_file", "current_repo_path": destination.relative_to(ROOT).as_posix()})
    write_json(RECORDS / "provenance.json", {"layout_version": run_layout.LAYOUT, "files": provenance,
               "policy": "Shared immutable fixture files are referenced once at their original repository locations. Small historical setup scripts and controls remain preserved locally."})
    new_files = []
    for item in inputs["files"]:
        updated = {k: v for k, v in item.items() if k not in ("path_within_manager_workspace", "preserved_repo_path")}
        relative = item["path_within_manager_workspace"]
        updated.update(path=relative, current_repo_path=(WORKSPACE / relative).relative_to(ROOT).as_posix())
        new_files.append(updated)
    updated_manifest = {k: v for k, v in inputs.items() if k not in ("files", "setup_files")}
    updated_manifest.update(layout_version=run_layout.LAYOUT, files=new_files, provenance="provenance.json",
                            relocation="relocation.json", note="supplied_path retains the actual historical launch location; current_repo_path locates the same bytes now")
    write_json(RECORDS / "input-manifest.json", updated_manifest)
    record = {k: v for k, v in old_record.items() if k not in ("input_workspace", "artifacts", "artifact_manifest", "operator_checks")}
    record.update(layout_version=run_layout.LAYOUT, workspace=WORKSPACE.relative_to(ROOT).as_posix(),
                  original_input_workspace=old_record["input_workspace"], control_workspace=(RECORDS / "control").relative_to(ROOT).as_posix(),
                  workspace_manifest="workspace-manifest.json", operator_checks="checks.json", relocation="relocation.json", report="../README.md")
    write_json(RECORDS / "run.json", record)
    if files(WORKSPACE) != expected:
        raise ValueError("Workspace bytes changed during move; duplicate copies retained")
    run_layout.inventory("T06-002", ROOT)
    # Each removed tree has already been checked against the retained workspace/shared sources.
    for path in (RUN / "artifacts", RUN / "inputs", RUN / "setup", OLD):
        remove_duplicate_tree(path)
    before.update(layout_version=run_layout.LAYOUT, run_id="T06-002", moves=moves,
                  path_mapping={"tests/.workspaces/T06-002/manager/": "tests/runs/T06-002/workspace/",
                                "tests/runs/T06-002/artifacts/": "tests/runs/T06-002/workspace/",
                                "tests/runs/T06-002/inputs/manager/": "tests/runs/T06-002/workspace/"},
                  all_61_workspace_files_byte_identical=files(WORKSPACE) == expected,
                  agent_outputs_rewritten=False, agent_rerun=False)
    write_json(RECORDS / "relocation.json", before)
    print(run_layout.verify("T06-002", ROOT))


def resume_cleanup():
    """Resume the verified cleanup if Windows read-only attributes interrupted it."""
    outputs = read_json(RECORDS / "history/artifact-manifest-before-relocation.json")
    expected = {i["path"]: i["sha256_raw"] for i in outputs["files"]}
    inputs = read_json(RECORDS / "history/input-manifest-before-relocation.json")
    initial = {i["path_within_manager_workspace"]: i["sha256_raw"] for i in inputs["files"]}
    if files(WORKSPACE) != expected:
        raise ValueError("Retained workspace differs; refusing cleanup")
    for folder, known in ((RUN / "artifacts", expected), (RUN / "inputs/manager", initial)):
        if folder.exists() and any(known.get(p) != sha for p, sha in files(folder).items()):
            raise ValueError("Unverified remaining duplicate: " + str(folder))
    setup_known = {i["preserved_repo_path"]: i["sha256_raw"] for i in inputs["setup_files"]}
    for path in (RUN / "setup").rglob("*"):
        if path.is_file() and setup_known.get(path.relative_to(ROOT).as_posix()) != run_layout.raw_sha(path):
            raise ValueError("Unverified remaining setup file")
    for path in (OLD / "control").glob("*"):
        destination = RECORDS / "control" / path.name
        if path.is_file() and (not destination.is_file() or run_layout.raw_sha(path) != run_layout.raw_sha(destination)):
            raise ValueError("Unverified remaining control file")
    run_layout.verify("T06-002", ROOT)
    relocation = {"layout_version": run_layout.LAYOUT, "run_id": "T06-002", "status": "verified_before_cleanup",
                  "workspace_files": expected, "initial_files": initial,
                  "original_run": read_json(RECORDS / "history/run-before-relocation.json"),
                  "path_mapping": {"tests/.workspaces/T06-002/manager/": "tests/runs/T06-002/workspace/",
                                   "tests/runs/T06-002/artifacts/": "tests/runs/T06-002/workspace/",
                                   "tests/runs/T06-002/inputs/manager/": "tests/runs/T06-002/workspace/"},
                  "operator_record_mapping": "Original run-root records moved under test-records; prior manifests/checker/results retained under test-records/history. Setup code/control files moved to setup-code/control; fixture copies replaced by verified shared-source references in provenance.json.",
                  "cleanup_note": "First cleanup encountered the agent's read-only input snapshot in a redundant copy. After checking the retained and remaining copies, cleanup clears read-only attributes only on files being removed.",
                  "all_61_workspace_files_byte_identical": True, "agent_outputs_rewritten": False, "agent_rerun": False}
    write_json(RECORDS / "relocation.json", relocation)
    for path in (RUN / "artifacts", RUN / "inputs", RUN / "setup", OLD):
        if path.exists():
            remove_duplicate_tree(path)
    relocation["status"] = "completed"
    write_json(RECORDS / "relocation.json", relocation)
    print(run_layout.verify("T06-002", ROOT))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume-cleanup", action="store_true")
    args = parser.parse_args()
    resume_cleanup() if args.resume_cleanup else main()
