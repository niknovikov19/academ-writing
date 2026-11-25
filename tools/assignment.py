"""Render/check assignments and returned files; never dispatch agents or grade text."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

REQUIREMENTS = Path(__file__).with_name("assignment-requirements.json")


class AssignmentError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise AssignmentError(message)


def load(path):
    return parse_json(Path(path).read_text(encoding="utf-8"))


def parse_json(text):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, "Duplicate JSON key: " + key)
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=unique)


def text_digest(text):
    canonical = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def fields(value, keys, label):
    require(isinstance(value, dict) and set(value) == set(keys),
            label + " requires exactly: " + ", ".join(keys))


def local(root, value):
    require(nonempty(value), "Expected a path relative to the declared folder")
    require(".." not in value.split("/"), "Use a path from its declared folder, without parent-directory traversal")
    require(not Path(value).is_absolute() and ":" not in value and "\\" not in value
            and "#" not in value and "?" not in value,
            "Use a workspace-relative forward-slash path: " + value)
    result = (root / value).resolve()
    require(result != root and root in result.parents, "Path escapes workspace: " + value)
    return result



def folder(root, value):
    require(nonempty(value), "Declare both Materials and Work folders")
    if value == ".":
        return root
    path = local(root, value)
    require(path.is_dir(), "Declared folder is missing: " + value)
    return path


def roots(record, workspace):
    keys = ["materials", "work", "workflow"] if record["record_version"] in ("0.5", "0.6", "0.7") else ["materials", "work"]
    fields(record["folders"], keys, "Folders")
    value = record["folders"]["materials"]
    if record["record_version"] in ("0.5", "0.6", "0.7") and Path(value).is_absolute():
        materials = Path(value).resolve()
        require(materials.is_dir(), "Materials folder is missing")
    else:
        materials = folder(workspace, value)
    return materials, folder(workspace, record["folders"]["work"])


def workflow_root(record, workspace):
    if record["record_version"] in ("0.5", "0.6", "0.7"):
        value = record["folders"]["workflow"]
        require(nonempty(value), "Declare the Workflow folder")
        if Path(value).is_absolute():
            result = Path(value).resolve()
            require(result.is_dir(), "Workflow folder is missing")
            return result
        return folder(Path(workspace).resolve(), value)
    return roots(record, Path(workspace).resolve())[0]


def reference(root, item, remote=False):
    require(nonempty(item["title"]), "Reference title is missing")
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


def material_links(record):
    """Yield shared references without mixing their origin-specific contracts."""
    materials = record["materials"]
    for item in materials["common_instructions"]:
        yield "common instructions", item
    for group in ("start_here", "consult_as_needed"):
        for item in materials["manuscript_context"][group]:
            yield "manuscript context", item
    for item in materials["local_conversation"]["links"]:
        yield "local conversation", item


def target_root(record, workspace):
    """Format 0.7 can revise an existing Work candidate without copying it."""
    materials, work = roots(record, Path(workspace).resolve())
    name = record["target"].get("folder", "Materials")
    require(name in ("Materials", "Work"), "Target folder must be Materials or Work")
    return work if name == "Work" else materials


def blocked(record):
    return any(issue["blocks_work"] for issue in record["management"]["issues"])


def validate(record, root, returned=False):
    """Structural/file checks, independent of manager-declared completeness."""
    root = Path(root).resolve()
    rules = load(REQUIREMENTS)
    fields(record, ["record_version", "folders"] + rules["required_parts"], "Assignment")
    require(record["record_version"] in ("0.4", "0.5", "0.6", "0.7"), "Unsupported assignment version")
    workspace = root
    workflow = workflow_root(record, root)
    root, work_root = roots(record, root)
    fields(record["work"], ["request", "development_level"], "Work")
    require(nonempty(record["work"]["request"]), "Requested work is missing")
    require(record["work"]["development_level"] in rules["levels"], "Invalid development level")
    fields(record["target"], ["title", "path", "location"] +
           (["folder"] if record["record_version"] == "0.7" else []), "Target")
    target_base = target_root(record, workspace)
    reference(target_base, record["target"])
    fields(record["boundaries"], ["may_change", "must_stay"], "Boundaries")
    for key, values in record["boundaries"].items():
        require(isinstance(values, list) and all(nonempty(v) for v in values), "Invalid boundary: " + key)
    require(bool(record["boundaries"]["may_change"]), "Say what may change")
    materials = record["materials"]
    fields(materials, ["common_instructions", "manuscript_context", "local_conversation"], "Materials")
    fields(materials["manuscript_context"], ["start_here", "consult_as_needed"], "Manuscript reading groups")
    fields(materials["local_conversation"], ["links", "notes"], "Local conversation")
    link_lists = [materials["common_instructions"], materials["local_conversation"]["links"]]
    link_lists += list(materials["manuscript_context"].values())
    require(all(isinstance(items, list) for items in link_lists), "Reference groups must be lists")
    core = set()
    inputs = {local(target_base, record["target"]["path"])}
    for origin, item in material_links(record):
        keys = ["title", "path", "location"]
        if origin != "common instructions":
            keys.append("pointer")
        fields(item, keys, origin + " reference")
        if origin != "common instructions":
            require(item["pointer"] is None or nonempty(item["pointer"]), "Reading pointer must be text or null")
        reference_root = workflow if origin == "common instructions" else root
        reference(reference_root, item, remote=origin == "manuscript context")
        if not item["path"].startswith("https://"):
            inputs.add(local(reference_root, item["path"]))
        if origin == "common instructions" and item["location"] is None:
            core.add(item["path"])
    notes = materials["local_conversation"]["notes"]
    require(isinstance(notes, list), "Conversation notes must be a list")
    for note in notes:
        fields(note, ["text", "provenance", "at"], "Targeted conversation note")
        require(nonempty(note["text"]) and nonempty(note["provenance"]), "Conversation note needs text and provenance")
        require(note["at"] in ("target", "work", "boundaries", "output"), "Unknown conversation-note placement")
    missing = set(rules["mandatory_instructions"]) - core
    require(not missing, "Missing mandatory instruction links: " + ", ".join(sorted(missing)))
    current = record["record_version"] in ("0.6", "0.7")
    require(not returned or current, "Return checking requires assignment format 0.6 or 0.7")
    fields(record["output"], ["deliverable", "destination", "report"] + ([] if current else ["mode"]), "Output")
    output = record["output"]
    require(nonempty(output["deliverable"]), "Describe the expected output")
    require(output["report"] == rules["report"], "Require the separate consulted-source and consequential-notes return to the main agent")
    if not current:
        require(output["mode"] in ("separate_candidate", "in_place"), "Invalid writer output mode")
    destination = local(work_root, output["destination"])
    if current or output["mode"] == "separate_candidate":
        require(destination not in inputs, "Separate candidate destination would overwrite existing material")
        if returned:
            require(destination.is_file(), "Assigned return file is missing or is not a file")
            require(not any(destination.samefile(path) for path in inputs),
                    "Returned file collides with source material")
        else:
            require(not destination.exists(), "Separate candidate destination would overwrite existing material")
    else:
        require(destination == local(root, record["target"]["path"]), "In-place destination must match target")
    fields(record["management"], ["issues"], "Management-only preparation state")
    require(isinstance(record["management"]["issues"], list), "Management issues must be a list")
    for issue in record["management"]["issues"]:
        fields(issue, ["description", "blocks_work"], "Issue")
        require(nonempty(issue["description"]) and isinstance(issue["blocks_work"], bool), "Invalid issue")
    return record


def render(record, root):
    root = Path(root).resolve()
    materials, work_root = roots(record, root)
    workflow = workflow_root(record, root)
    def link(item, base="Materials"):
        value = item["path"]
        result = ("[" + item["title"] + "](" + value + ")") if value.startswith("https://") else "**" + item["title"] + "** — `" + base + ": " + value + "`"
        if item["location"]:
            result += " — " + re.sub(r"^#{1,6}\s+", "", item["location"])
        return result
    def notes(at):
        selected = ["- Local conversation: " + n["text"] + " (Source: " + n["provenance"] + ")"
                    for n in record["materials"]["local_conversation"]["notes"] if n["at"] == at]
        return [""] + selected if selected else []
    def links(items, pointers=True, base="Materials"):
        return ["- " + link(item, base) + (": " + item["pointer"] if pointers and item["pointer"] else "")
                for item in items]
    lines = ["# Writer assignment", "", "Materials folder: `" + materials.as_posix() + "`.", "",
             "Working folder: `" + work_root.as_posix() + "`.", "",
             "A path labeled `Materials:` is inside the Materials folder. A path labeled `Work:` is inside the working folder.", "",
             "## Text to revise", "", "**" + record["target"]["title"] + "**", "",
             "File (inside " + record["target"].get("folder", "Materials") + "): `" + record["target"]["path"] + "`.", "",
             "Location in file: " + (re.sub(r"^#{1,6}\s+", "", record["target"]["location"])
                                     if record["target"]["location"] else "whole file") + "."]
    lines += notes("target")
    lines += ["", "## Requested work", "", record["work"]["request"], "",
              "Development level: " + record["work"]["development_level"] + "."]
    lines += notes("work")
    lines += ["", "## What may change / what must stay", "", "May change:", ""]
    lines += ["- " + v for v in record["boundaries"]["may_change"]]
    lines += ["", "Must stay:", ""]
    lines += ["- " + v for v in record["boundaries"]["must_stay"]] or ["None specified."]
    lines += notes("boundaries")
    lines += ["", "## Expected output", "", record["output"]["deliverable"], "",
              ("Return file: revised manuscript text only." if record["record_version"] in ("0.6", "0.7")
               else "Candidate file: revised manuscript text only."), "",
              "Destination: `Work: " + record["output"]["destination"] + "`.", "",
              "Return the consulted-source list and notes on consequential additions or unresolved gaps separately to the main agent."]
    lines += notes("output")
    shared = record["materials"]
    lines += ["", "## Instructions and context", "", "### Common instructions", ""]
    if record["record_version"] in ("0.5", "0.6", "0.7"):
        lines += ["Workflow folder: `" + workflow.as_posix() + "`. Common instruction paths are relative to this folder.", ""]
    lines += links(shared["common_instructions"], pointers=False,
                   base="Workflow" if record["record_version"] in ("0.5", "0.6", "0.7") else "Materials")
    lines += ["", "### Manuscript context", "",
              "The two groups guide reading; they do not restrict access to other material."]
    for key, title in (("start_here", "Start here"), ("consult_as_needed", "Consult as needed")):
        lines += ["", "#### " + title, ""]
        lines += links(shared["manuscript_context"][key]) or ["No additional references."]
    if shared["local_conversation"]["links"]:
        lines += ["", "### Local conversation", ""]
        lines += links(shared["local_conversation"]["links"])
    return "\n".join(lines) + "\n"


def process(command, record_path, root):
    require(command in ("build", "check", "check-return"), "Unknown assignment command")
    root = Path(root).resolve()
    record_path = Path(record_path).resolve()
    require(root in record_path.parents, "Assignment record must be in workspace")
    brief = record_path.with_name("assignment.md")
    require(record_path != brief, "Input record cannot be assignment.md")
    require(not brief.is_symlink(), "Generated brief cannot be a symbolic link")
    record = validate(load(record_path), root, returned=command == "check-return")
    materials, work_root = roots(record, root)
    # Never overwrite a referenced source through the generated presentation.
    refs = [(target_root(record, root), record["target"]["path"])] + [
        (workflow_root(record, root) if origin == "common instructions" else materials, i["path"])
        for origin, i in material_links(record)]
    require(all(local(base, p) != brief for base, p in refs if not p.startswith("https://")), "Brief path collides with a source")
    require(local(work_root, record["output"]["destination"]) not in (brief, record_path), "Output collides with assignment files")
    expected = render(record, root)
    if command == "build":
        brief.write_bytes(expected.encode("utf-8"))
    else:
        require(brief.is_file() and brief.read_text(encoding="utf-8") == expected,
                "Generated brief missing or stale; rebuild from the structured assignment")
        require(not blocked(record), "Handoff blocked by unresolved management issues")
    result = {"brief": str(brief), "mechanically_complete": True,
              "assignment_sha256_lf": text_digest(record_path.read_text(encoding="utf-8")),
              "brief_sha256_lf": text_digest(expected),
              "handoff_blocked": blocked(record),
              "scientific_sufficiency": "not assessed", "remote_source_availability": "not checked"}
    if command == "check-return":
        destination = local(work_root, record["output"]["destination"])
        try:
            text = destination.read_bytes().decode("utf-8")
        except UnicodeError as error:
            raise AssignmentError("Returned manuscript must be UTF-8 text") from error
        require(nonempty(text), "Returned manuscript is empty")
        result.update({"return_file": destination.relative_to(root).as_posix(),
                       "content_sha256_lf": text_digest(text),
                       "return_checks": "file and assignment structure only; not source identity, scope or writing quality"})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("build", "check", "check-return"))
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
