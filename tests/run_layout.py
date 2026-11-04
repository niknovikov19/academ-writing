"""Single persistent workspace per run; operator records stay beside it."""
import hashlib
import re
import shutil
from pathlib import Path

from stage1 import digest, read_json, text, within, write_json

LAYOUT = "single-workspace-v3"
SIBLING_LAYOUT = "single-workspace-v2"
LEGACY_LAYOUT = "single-workspace-v1"


def paths(root, run_id):
    if not re.fullmatch(r"T(?:06|27)-[0-9]{3,}", run_id):
        raise ValueError("Invalid run ID")
    run = within(root / "tests/runs", run_id)
    return run, run / "workspace", run / "test-records"


def raw_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def provenance(root, records, sources):
    """Keep small setup/control files; reference shared fixture data by identity."""
    entries = []
    for source in dict.fromkeys(sources):
        original = within(root, source)
        item = {"origin_repo_path": source.as_posix(), "sha256_raw": raw_sha(original),
                "exposure": "operator-only preparation evidence; not manager input"}
        if source.suffix == ".py":
            destination = records / "setup-code" / source.name
        elif "cases" in source.parts:
            destination = records / "control" / source.name
        else:
            destination = None
        if destination:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, destination)
            item.update(storage="preserved_file", current_repo_path=destination.relative_to(root).as_posix())
        else:
            item.update(storage="shared_versioned_source", current_repo_path=source.as_posix())
        entries.append(item)
    write_json(records / "provenance.json", {"layout_version": LAYOUT, "files": entries,
               "policy": "Shared fixture versions remain in tests/fixtures. Hashes pin actual bytes; small setup scripts and controls are retained locally."})
    return entries


def inventory(run_id, root):
    run, workspace, records = paths(root, run_id)
    destination = records / "workspace-manifest.json"
    if destination.exists():
        raise ValueError("Refusing to overwrite an existing workspace inventory")
    inputs = {item["path"]: item for item in read_json(records / "input-manifest.json")["files"]}
    files = []
    for path in sorted(workspace.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(workspace).as_posix()
        initial = inputs.get(relative)
        sha = raw_sha(path)
        kind = "agent_created_output" if initial is None else "unchanged_initial_input" if sha == initial["sha256_raw"] else "changed_initial_input"
        files.append({"path": relative, "sha256_raw": sha, "bytes": path.stat().st_size, "kind": kind})
    write_json(destination, {"layout_version": read_json(records / "run.json")["layout_version"], "run_id": run_id,
               "workspace": workspace.relative_to(root).as_posix(),
               "preservation": "Metadata inventory of the existing workspace; no workspace copy is made.", "files": files})
    return {"run_id": run_id, "workspace_files": len(files), "workspace_copies_created": 0,
            "changed_inputs": [i["path"] for i in files if i["kind"] == "changed_initial_input"]}


def verify(run_id, root):
    run, workspace, records = paths(root, run_id)
    record = read_json(records / "run.json")
    manifest = read_json(records / "input-manifest.json")
    layout = record["layout_version"]
    if layout not in (LAYOUT, SIBLING_LAYOUT, LEGACY_LAYOUT) or within(root, record["workspace"]) != workspace.resolve():
        raise ValueError("Run workspace/layout mismatch")
    if layout in (LAYOUT, SIBLING_LAYOUT):
        materials, work = workspace / "materials", workspace / "work"
        if not materials.is_dir() or not work.is_dir() or materials.resolve().parent != work.resolve().parent:
            raise ValueError("Materials and Work must be separate sibling directories")
        if record.get("materials") != materials.relative_to(root).as_posix() or record.get("work") != work.relative_to(root).as_posix():
            raise ValueError("Declared Materials/Work directories do not match layout")
        input_folders = [materials]
        expected_folders = {"materials", "work"}
        if layout == LAYOUT:
            tools = workspace / "tools"
            if not tools.is_dir() or tools.resolve().parent != workspace.resolve():
                raise ValueError("Tools must be a separate sibling directory")
            if record.get("tools") != tools.relative_to(root).as_posix():
                raise ValueError("Declared Tools directory does not match layout")
            if (materials / "tools").exists():
                raise ValueError("Tools belong beside Materials, not inside it")
            input_folders.append(tools)
            expected_folders.add("tools")
        if {p.name for p in workspace.iterdir()} != expected_folders:
            raise ValueError("Workspace contains files outside Materials/Work/Tools")
        actual = {path.relative_to(workspace).as_posix() for folder in input_folders
                  for path in folder.rglob("*") if path.is_file()}
    else:
        actual = {path.relative_to(workspace).as_posix()
                  for folder in ("instructions", "templates", "manuscript", "tools")
                  for path in (workspace / folder).rglob("*") if path.is_file()}
        actual.add("request.md")
    if actual != {item["path"] for item in manifest["files"]}:
        raise ValueError("Undeclared/missing initial input files")
    for item in manifest["files"]:
        path = within(workspace, item["path"])
        if within(root, item["current_repo_path"]) != path or raw_sha(path) != item["sha256_raw"]:
            raise ValueError("Frozen input changed: " + item["path"])
    if digest(text(records / "launch-message.md")) != manifest["launch_sha256_lf"]:
        raise ValueError("Frozen launch changed")
    for item in read_json(records / "provenance.json")["files"]:
        path = within(root, item["current_repo_path"])
        if raw_sha(path) != item["sha256_raw"]:
            raise ValueError("Setup provenance changed: " + item["current_repo_path"])
    for name in ("input-trace.md", "interventions.md"):
        if not (records / name).is_file():
            raise ValueError("Missing trace artifact: " + name)
    inventory_path = records / "workspace-manifest.json"
    if inventory_path.is_file():
        items = read_json(inventory_path)["files"]
        actual_files = {p.relative_to(workspace).as_posix() for p in workspace.rglob("*") if p.is_file()}
        if actual_files != {i["path"] for i in items}:
            raise ValueError("Workspace inventory has undeclared/missing files")
        for item in items:
            if raw_sha(within(workspace, item["path"])) != item["sha256_raw"]:
                raise ValueError("Recorded workspace file changed: " + item["path"])
    return {"run_id": run_id, "layout_version": layout, "frozen_input_files": len(manifest["files"]),
            "management_runs_executed_by_this_check": 0}
