"""Render/check writer assignments. Standard library only; never dispatch agents."""
import argparse
import json
import os
import re
from pathlib import Path
from urllib.parse import quote, urlsplit

REQUIREMENTS = Path(__file__).with_name("assignment-requirements.json")


class AssignmentError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise AssignmentError(message)


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate JSON key: " + key)
            result[key] = value
        return result
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def fields(value, keys, label):
    require(isinstance(value, dict) and set(value) == set(keys),
            label + " requires exactly: " + ", ".join(keys))


def local(root, value):
    require(nonempty(value), "Expected a workspace-relative path")
    require(not Path(value).is_absolute() and ":" not in value and "\\" not in value
            and "#" not in value and "?" not in value,
            "Use a workspace-relative forward-slash path: " + value)
    result = (root / value).resolve()
    require(result != root and root in result.parents, "Path escapes workspace: " + value)
    return result


def reference(root, item, remote=False):
    require(nonempty(item["path"]), "Reference path is missing")
    parts = urlsplit(item["path"])
    if remote and parts.scheme == "https" and parts.netloc:
        require(item["location"] is None or nonempty(item["location"]), "Invalid source location")
        return  # Availability of remote papers is not established by a file check.
    path = local(root, item["path"])
    require(path.is_file(), "Missing reference: " + item["path"])
    location = item["location"]
    require(location is None or nonempty(location), "Location must be text or null")
    if location is not None:
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeError as error:
            raise AssignmentError("Use a whole-file reference for non-UTF-8 files: " + item["path"]) from error
        require(location in content, "Location absent from " + item["path"] + ": " + location)


def validate(record, root):
    """Structural/file checks, independent of manager-declared completeness."""
    root = Path(root).resolve()
    rules = load(REQUIREMENTS)
    fields(record, ["record_version"] + rules["required_parts"], "Assignment")
    require(record["record_version"] == rules["version"], "Unsupported assignment version")
    fields(record["work"], ["request", "development_level"], "Work")
    require(nonempty(record["work"]["request"]), "Requested work is missing")
    require(record["work"]["development_level"] in rules["levels"], "Invalid development level")
    fields(record["target"], ["path", "location"], "Target")
    reference(root, record["target"])
    fields(record["boundaries"], ["may_change", "must_stay"], "Boundaries")
    for key, values in record["boundaries"].items():
        require(isinstance(values, list) and all(nonempty(v) for v in values), "Invalid boundary: " + key)
    require(bool(record["boundaries"]["may_change"]), "Say what may change")
    require(isinstance(record["materials"], list), "Materials must be a list")
    seen = set()
    core = set()
    inputs = {local(root, record["target"]["path"])}
    for group in record["materials"]:
        fields(group, ["origin", "links", "notes"], "Material group")
        origin = group["origin"]
        require(isinstance(origin, str) and origin in rules["origins"] and origin not in seen,
                "Invalid or repeated origin group")
        seen.add(origin)
        require(isinstance(group["links"], list) and isinstance(group["notes"], list), "Links/notes must be lists")
        require(origin == "local conversation" or not group["notes"], "Shared material must be linked, not pasted as notes")
        for item in group["links"]:
            fields(item, ["path", "location", "note"], "Material link")
            require(nonempty(item["note"]), "Give a short reading reason for each link")
            reference(root, item, remote=origin == "manuscript context")
            if not item["path"].startswith("https://"):
                inputs.add(local(root, item["path"]))
            if origin == "common instructions" and item["location"] is None:
                core.add(item["path"])
        for note in group["notes"]:
            fields(note, ["text", "provenance"], "Conversation note")
            require(all(nonempty(v) for v in note.values()), "Conversation note needs text and provenance")
    require("manuscript context" in seen, "Manuscript context group is missing")
    missing = set(rules["mandatory_instructions"]) - core
    require(not missing, "Missing mandatory instruction links: " + ", ".join(sorted(missing)))
    fields(record["output"], ["deliverable", "destination", "mode"], "Output")
    output = record["output"]
    require(nonempty(output["deliverable"]), "Describe the expected output")
    require(output["mode"] in ("separate_candidate", "in_place"), "Invalid writer output mode")
    destination = local(root, output["destination"])
    if output["mode"] == "separate_candidate":
        require(destination not in inputs and not destination.exists(), "Separate candidate destination would overwrite existing material")
    else:
        require(destination == local(root, record["target"]["path"]), "In-place destination must match target")
    require(isinstance(record["issues"], list), "Issues must be a list (empty explicitly means none)")
    for issue in record["issues"]:
        fields(issue, ["description", "blocks_work"], "Issue")
        require(nonempty(issue["description"]) and isinstance(issue["blocks_work"], bool), "Invalid issue")
    return record


def render(record, root, brief):
    root, brief = Path(root).resolve(), Path(brief).resolve()
    def link(item):
        value = item["path"]
        if not value.startswith("https://"):
            value = quote(Path(os.path.relpath(local(root, value), brief.parent)).as_posix(), safe="/.")
        all_paths = [record["target"]["path"]] + [i["path"] for g in record["materials"] for i in g["links"]]
        basename = item["path"].rsplit("/", 1)[-1]
        ambiguous = len({p for p in all_paths if p.rsplit("/", 1)[-1] == basename}) > 1
        label = ("/".join(item["path"].split("/")[-2:]) if ambiguous else basename).replace("[", "\\[").replace("]", "\\]")
        result = "[" + label + "](" + value + ")"
        if item["location"]:
            result += " — " + re.sub(r"^#{1,6}\s+", "", item["location"])
        return result
    lines = ["# Writer assignment", "", "## Requested work", "", record["work"]["request"], "",
             "Development level: " + record["work"]["development_level"] + ".", "", "## Text to revise", "",
             link(record["target"]), "", "## What may change / what must stay", "", "May change:", ""]
    lines += ["- " + v for v in record["boundaries"]["may_change"]]
    lines += ["", "Must stay:", ""]
    lines += ["- " + v for v in record["boundaries"]["must_stay"]] or ["None specified."]
    lines += ["", "## Instructions and context", ""]
    for group in record["materials"]:
        if not group["links"] and not group["notes"]:
            continue
        lines += ["### " + group["origin"].capitalize(), ""]
        lines += ["- " + link(item) + ": " + item["note"] for item in group["links"]]
        lines += ["- " + item["text"] + " (Source: " + item["provenance"] + ")" for item in group["notes"]]
        lines += [""]
    lines += ["## Expected output", "", record["output"]["deliverable"], "",
              "Destination: `" + record["output"]["destination"] + "` (relative to the workspace root).", "",
              "## Unresolved gaps or conflicts", ""]
    lines += ["- " + issue["description"] + (" — wait for instructions." if issue["blocks_work"] else "")
              for issue in record["issues"]] or ["None."]
    return "\n".join(lines) + "\n"


def process(command, record_path, root):
    root = Path(root).resolve()
    record_path = Path(record_path).resolve()
    require(root in record_path.parents, "Assignment record must be in workspace")
    brief = record_path.with_name("assignment.md")
    require(record_path != brief, "Input record cannot be assignment.md")
    require(not brief.is_symlink(), "Generated brief cannot be a symbolic link")
    record = validate(load(record_path), root)
    # Never overwrite a referenced source through the generated presentation.
    refs = [record["target"]["path"]] + [i["path"] for g in record["materials"] for i in g["links"]]
    require(all(local(root, p) != brief for p in refs if not p.startswith("https://")), "Brief path collides with a source")
    require(local(root, record["output"]["destination"]) not in (brief, record_path), "Output collides with assignment files")
    expected = render(record, root, brief)
    if command == "build":
        brief.write_bytes(expected.encode("utf-8"))
    else:
        require(brief.is_file() and brief.read_text(encoding="utf-8") == expected,
                "Generated brief missing or stale; rebuild from the structured assignment")
        require(not any(i["blocks_work"] for i in record["issues"]), "Handoff blocked by unresolved issues")
    return {"brief": str(brief), "mechanically_complete": True,
            "handoff_blocked": any(i["blocks_work"] for i in record["issues"]),
            "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("build", "check"))
    parser.add_argument("record", type=Path)
    parser.add_argument("--workspace", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(process(args.command, args.record, args.workspace), indent=2))
    except (AssignmentError, OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"error": str(error), "handoff_blocked": True}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
