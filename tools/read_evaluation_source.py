"""Print one permitted evaluation source in bounded, line-numbered chunks."""
import argparse
import sys
from pathlib import Path

from assignment import local, require, text_digest
from records import read_json


CHUNK_SIZE = 8000


def source_lines(text):
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    return lines


def checked_ranges(ranges, line_count, source_id):
    require(isinstance(ranges, list) and ranges, f"{source_id}: supply at least one line range")
    previous = 0
    for pair in ranges:
        require(isinstance(pair, list) and len(pair) == 2 and all(type(n) is int for n in pair),
                f"{source_id}: supply line ranges as [first, last]")
        first, last = pair
        require(previous < first <= last <= line_count, f"{source_id}: invalid or overlapping line ranges")
        previous = last
    return ranges


def read_chunk(assignment, workspace, source_id, offset=0):
    workspace = Path(workspace).resolve()
    assignment = Path(assignment)
    assignment = assignment.resolve() if assignment.is_absolute() else local(workspace, assignment.as_posix())
    require(workspace in assignment.parents and assignment.is_file(), "Use the assigned Markdown file in the workspace")
    context = read_json(assignment.with_name("context.json"))
    require(context["record_type"] == "context" and context["role"] == "evaluator"
            and context["reading"]["mode"] == "listed" and local(workspace, context["assignment_ref"]) == assignment,
            "The context does not belong to this evaluator assignment")
    allowed = [entry for entry in context["reading"]["allowed_sources"] if entry["source_id"] == source_id]
    require(len(allowed) == 1, "Source ID is not uniquely permitted in this assignment: " + source_id)
    require("lines" in allowed[0], "Use the recorded reading procedure for this older assignment")
    sources = [entry for group, key in (("entries", "source_id"), ("guidance_refs", "module_id"))
               for entry in context[group] if entry[key] == source_id]
    require(len(sources) == 1, "The context must bind the source ID to one file: " + source_id)
    source = sources[0]
    path = Path(source["path"])
    path = path.resolve() if path.is_absolute() else local(workspace, source["path"])
    text = path.read_text(encoding="utf-8")
    require(text_digest(text) == source["content_sha256_lf"], "Assigned source changed: " + source_id)
    lines = source_lines(text)
    ranges = checked_ranges(allowed[0]["lines"], len(lines), source_id)
    numbered = "".join(f"{i}: {lines[i - 1]}\n" for first, last in ranges for i in range(first, last + 1))
    require(0 <= offset < len(numbered), "Use an offset from the continuation command")

    line_start = numbered.rfind("\n", 0, offset) + 1
    prefix = "" if offset == line_start else numbered[line_start:numbered.index(": ", line_start) + 2]
    end = min(offset + CHUNK_SIZE - len(prefix), len(numbered))
    if end < len(numbered):
        line_end = numbered.rfind("\n", offset, end) + 1
        if line_end > offset:
            end = line_end
    return prefix + numbered[offset:end], end if end < len(numbered) else None


def command_arg(value):
    return "'" + str(value).replace("'", "''") + "'"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assignment", type=Path)
    parser.add_argument("source_id")
    parser.add_argument("--workspace", type=Path, default=Path.cwd())
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    try:
        content, next_offset = read_chunk(args.assignment, args.workspace, args.source_id, args.offset)
    except (OSError, ValueError, TypeError, KeyError) as error:
        sys.stderr.buffer.write((str(error) + "\n").encode("utf-8"))
        raise SystemExit(1)
    if next_offset is not None:
        command = " ".join(command_arg(value) for value in (Path(__file__).resolve().as_posix(),
                            args.assignment.as_posix(), args.source_id))
        content += (f"\nContinue: python -B {command} --workspace {command_arg(args.workspace.as_posix())} "
                    f"--offset {next_offset}\n")
    sys.stdout.buffer.write(content.encode("utf-8"))


if __name__ == "__main__":
    main()
