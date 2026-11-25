"""UTF-8 records, saved task checks, and checked evaluation views."""
import argparse
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile

from assignment import AssignmentError, fields, load as read_json, local, nonempty, require, text_digest


def write_json(path, value, *, atomic=False):
    """Save JSON as explicit UTF-8 bytes, independent of the host code page."""
    path, data = Path(path), json_bytes(value)
    if not atomic:
        path.write_bytes(data)
        return
    saved = None
    try:
        with NamedTemporaryFile(dir=path.parent, delete=False) as output:
            saved = Path(output.name)
            output.write(data)
        saved.replace(path)
    finally:
        if saved is not None:
            saved.unlink(missing_ok=True)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def save_once(path, data):
    """Write bytes without replacing a file. Allow a retry with identical bytes."""
    try:
        output = path.open("xb")
    except FileExistsError:
        require(not path.is_symlink() and path.is_file() and path.read_bytes() == data,
                "Destination already exists with different content: " + str(path))
        return
    try:
        with output:
            output.write(data)
    except OSError:
        path.unlink(missing_ok=True)
        raise


def _checked_task(task_path, input_candidate_path, root):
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
    snapshot_bytes = snapshot.read_bytes()
    text = _normalized_text(snapshot_bytes)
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
    return task, snapshot_bytes, ranges


def check_task(task_path, input_candidate_path, workspace):
    """Resolve saved spans against the identity-bound, immutable input snapshot."""
    task, _, ranges = _checked_task(task_path, input_candidate_path, Path(workspace).resolve())
    return {"task_id": task["task_id"], "task_markers_valid": True,
            "spans_checked": sum(len(values) for values in ranges.values()),
            "checks": "input snapshot identity and saved span markers only; not scientific meaning or writing quality"}


def _normalized_text(data):
    return data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


def _line_index(lines, marker, label):
    require(nonempty(marker) and "\r" not in marker and "\n" not in marker,
            label + " must be one exact, nonempty line")
    wanted = marker.encode("utf-8")
    matches = [index for index, line in enumerate(lines) if line.rstrip(b"\r\n") == wanted]
    require(len(matches) == 1, label + " must occur exactly once")
    return matches[0]


def _markdown_heading(line):
    return re.match(rb"^ {0,3}(#{1,6})[ \t]+(.+)", line.rstrip(b"\r\n"))


def _paragraph_heading(line):
    return _markdown_heading(line) or re.fullmatch(rb" {0,3}\*\*[^\r\n]+\*\*[ \t]*", line.rstrip(b"\r\n"))


def _paragraph_body(data):
    """Separate paragraph content from the original blank lines after it."""
    lines = data.splitlines(keepends=True)
    while lines and not lines[-1].strip(b" \t\r\n"):
        lines.pop()
    return b"".join(lines).rstrip(b"\r\n")


def assemble_view(task_path, input_candidate_path, candidate_path, workspace,
                  *, view_start, view_end=None, paragraph_start, paragraph_end=None, output):
    """Insert the checked paragraph at its original position in the Continuous view."""
    root = Path(workspace).resolve()
    task, snapshot, ranges = _checked_task(task_path, input_candidate_path, root)
    candidate_path = Path(candidate_path).resolve()
    require(root in candidate_path.parents, "Candidate record must be inside the working workspace")
    candidate = read_json(candidate_path)
    require(candidate["record_type"] == "candidate" and candidate["origin"] == "writer_output",
            "Use the checked writer candidate")
    require(nonempty(candidate["candidate_id"]) and candidate["task_id"] == task["task_id"]
            and candidate["candidate_id"] == task["progress"]["candidate_id"]
            and candidate["source_id"] == task["target"]["source_id"]
            and candidate["level"] == task["output_level"] and candidate["view"] == task["target"]["view"],
            "Writer candidate does not match the current task binding")
    revised = local(root, candidate["path"]).read_bytes()
    require(text_digest(revised.decode("utf-8")) == candidate["content_sha256_lf"],
            "Writer candidate identity has changed")

    lines = snapshot.splitlines(keepends=True)
    first = _line_index(lines, view_start, "View start")
    last = _line_index(lines, view_end, "View end") if view_end is not None else len(lines)
    heading = _markdown_heading(lines[first])
    require(heading and heading[2].strip().rstrip(b"#").strip().lower() != b"annotated view",
            "View start must name the Continuous view or the section heading of a single-view file")
    require(first < last, "View end must follow view start")
    boundary = len(lines)
    for index, line in enumerate(lines[first + 1:], first + 1):
        next_heading = _markdown_heading(line)
        if next_heading:
            title = next_heading[2].strip().rstrip(b"#").strip().lower()
            if title == b"annotated view" or len(next_heading[1]) <= len(heading[1]):
                boundary = index
                break
    require(last == boundary, "View end must match the next section or Annotated view boundary")
    view = lines[first:last]

    start = _line_index(view, paragraph_start, "Paragraph start within the view")
    end = _line_index(view, paragraph_end, "Paragraph end within the view") if paragraph_end is not None else len(view)
    require(0 < start < end and _paragraph_heading(view[start]), "Paragraph start must name the selected paragraph")
    require(end == len(view) or _paragraph_heading(view[end]), "Paragraph end must name the next heading")
    require(not any(_paragraph_heading(line) for line in view[start + 1:end]),
            "The selected paragraph includes another heading")
    prefix = b"".join(view[:start])
    original_paragraph = b"".join(view[start:end])
    scope_start = len(_normalized_text(b"".join(lines[:first]) + prefix))
    scope_end = scope_start + len(_normalized_text(original_paragraph))
    require(ranges["editable_spans"] and all(scope_start <= a < b <= scope_end for a, b in ranges["editable_spans"]),
            "The selected paragraph must contain the task's editable spans")

    replacement = _paragraph_body(revised)
    replacement_lines = replacement.splitlines()
    require(len(replacement_lines) > 1 and replacement_lines[0] == paragraph_start.encode("utf-8")
            and not any(_paragraph_heading(line) for line in replacement_lines[1:]),
            "Writer candidate must contain the selected paragraph and its label")
    separator = original_paragraph[len(_paragraph_body(original_paragraph)):]
    assembled = prefix + replacement + separator + b"".join(view[end:])

    destination = local(root, output)
    contexts = Path(task_path).resolve().parent / "contexts"
    require(contexts in destination.parents, "Evaluation view must be inside the task's contexts folder")
    with destination.open("xb") as result:
        result.write(assembled)
    return {"task_id": task["task_id"], "candidate_id": candidate["candidate_id"],
            "path": destination.relative_to(root).as_posix(), "content_sha256_lf": text_digest(assembled.decode("utf-8"))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check-task")
    assemble = commands.add_parser("assemble-view")
    for command in (check, assemble):
        command.add_argument("task", type=Path)
        command.add_argument("--input-candidate", type=Path, required=True)
        command.add_argument("--workspace", type=Path, required=True)
    assemble.add_argument("--candidate", type=Path, required=True)
    assemble.add_argument("--view-start", required=True)
    assemble.add_argument("--view-end")
    assemble.add_argument("--paragraph-start", required=True)
    assemble.add_argument("--paragraph-end")
    assemble.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        if args.command == "check-task":
            result = check_task(args.task, args.input_candidate, args.workspace)
        else:
            result = assemble_view(args.task, args.input_candidate, args.candidate, args.workspace,
                                   view_start=args.view_start, view_end=args.view_end, paragraph_start=args.paragraph_start,
                                   paragraph_end=args.paragraph_end, output=args.output)
        print(json.dumps(result, indent=2))
    except (AssignmentError, OSError, ValueError, TypeError, KeyError) as error:
        field = "task_markers_valid" if args.command == "check-task" else "assembled"
        print(json.dumps({"error": str(error), field: False}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
