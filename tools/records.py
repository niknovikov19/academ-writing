"""UTF-8 management JSON and read-only task-marker checks; no agent dispatch."""
import argparse
import json
from pathlib import Path

from assignment import AssignmentError, fields, load as read_json, local, nonempty, require, text_digest


def write_json(path, value):
    """Save JSON as explicit UTF-8 bytes, independent of the host code page."""
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    Path(path).write_bytes(text.encode("utf-8"))


def check_task(task_path, input_candidate_path, workspace):
    """Resolve saved spans against the identity-bound, immutable input snapshot."""
    root = Path(workspace).resolve()
    task_path, input_candidate_path = Path(task_path).resolve(), Path(input_candidate_path).resolve()
    require(root in task_path.parents and root in input_candidate_path.parents,
            "Task and input-candidate records must be inside the working workspace")
    task, candidate = read_json(task_path), read_json(input_candidate_path)
    require(task["record_type"] == "task" and candidate["record_type"] == "candidate",
            "Expected task and input-candidate records")
    require(candidate["origin"] == "input_snapshot", "Use the original input-snapshot binding")
    require(nonempty(task["task_id"]) and task["task_id"] == candidate["task_id"],
            "Input candidate belongs to a different task")
    require(nonempty(task["target"]["source_id"]) and task["target"]["source_id"] == candidate["source_id"],
            "Task target differs from the bound input source")
    snapshot = local(root, candidate["path"])
    text = snapshot.read_text(encoding="utf-8")
    require(text_digest(text) == candidate["content_sha256_lf"], "Input snapshot identity has changed")
    ranges = {}
    for kind in ("editable_spans", "protected_spans"):
        spans = task["target"][kind]
        require(isinstance(spans, list), kind + " must be a list")
        ranges[kind] = []
        for index, span in enumerate(spans, 1):
            label = kind + " " + str(index)
            fields(span, ["start", "end"], label)
            start, end = span["start"], span["end"]
            require(nonempty(start) and text.count(start) == 1,
                    label + ": start marker must occur exactly once in the input snapshot")
            require(end is None or (nonempty(end) and text.count(end) == 1),
                    label + ": end marker must occur exactly once in the input snapshot")
            first, last = text.index(start), len(text) if end is None else text.index(end)
            require(first < last, label + ": end must follow start")
            ranges[kind].append((first, last))
    for first, last in ranges["editable_spans"]:
        require(all(last <= a or first >= b for a, b in ranges["protected_spans"]),
                "Editable and protected spans overlap")
    return {"task_id": task["task_id"], "task_markers_valid": True,
            "spans_checked": sum(len(values) for values in ranges.values()),
            "checks": "input snapshot identity and saved span markers only; not scientific meaning or writing quality"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check-task",))
    parser.add_argument("task", type=Path)
    parser.add_argument("--input-candidate", type=Path, required=True)
    parser.add_argument("--workspace", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(check_task(args.task, args.input_candidate, args.workspace), indent=2))
    except (AssignmentError, OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"error": str(error), "task_markers_valid": False}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
