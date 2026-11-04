"""Versioned shared manuscript fixture. Curate explicitly; check offline by default."""
import argparse
import hashlib
import json
import re
from pathlib import Path

from stage1 import digest, extract, read_json, text, within, write_json

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = Path("tests/fixtures/manuscript-v2")
BASE = Path("tests/fixtures/manuscript-discovery-v1")


def prepare_inputs(root):
    base = root / FIXTURE
    recipe = read_json(base / "selection.json")
    pending = []
    for item in recipe["additional_sources"]:
        original = within(root, item["archive_path"])
        if hashlib.sha256(original.read_bytes()).hexdigest() != item["archive_sha256"]:
            raise ValueError("Pinned archive changed: " + item["archive_path"])
        value, _, _ = extract(text(original), item["span"])
        pending.append((within(base, item["snapshot"]), value))
    for path, value in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(value.encode("utf-8"))


def assemble(root):
    base = root / FIXTURE
    recipe = read_json(base / "selection.json")
    if digest(text(root / BASE / "manifest.json")) != recipe["base_manifest_sha256_lf"]:
        raise ValueError("Base fixture manifest changed")
    originals = []
    for item in read_json(root / BASE / "manifest.json")["documents"]:
        path = root / BASE / "manuscript" / item["path"]
        value = text(path)
        if digest(value) != item["sha256_lf"]:
            raise ValueError("Base snapshot changed: " + item["id"])
        originals.append((item, value, path.relative_to(root).as_posix()))
    for item in recipe["additional_sources"]:
        path = within(base, item["snapshot"])
        value = text(path)
        if digest(value) != item["snapshot_sha256_lf"]:
            raise ValueError("Additional snapshot changed: " + item["id"])
        originals.append((item, value, path.relative_to(root).as_posix()))
    outputs = []

    def emit(item, source, value, ident, path, title, kind, content, transform, ranges):
        outputs.append(({"id": ident, "path": path, "title": title, "document_type": kind,
                         "sha256_lf": digest(content), "characters": len(content),
                         "source_snapshot": source, "source_sha256_lf": digest(value),
                         "archive_path": item["archive_path"], "archive_sha256": item["archive_sha256"],
                         "source_span": item["span"], "transformation": transform,
                         "selected_lines_in_snapshot": ranges}, content))

    for item, value, source in originals:
        ident = item["id"]
        lines = value.splitlines(keepends=True)
        if item["document_type"] == "statement_plan":
            start = lines.index("## Continuous view\n")
            annotated = lines.index("## Annotated view\n")
            name = ident.replace("-statements", "")
            target = "documents/statements/" + name + ".md"
            body = "".join(lines[start + 1:annotated]).strip() + "\n"
            emit(item, source, value, ident, target, item["title"] + " (continuous)", "statements",
                 "# " + item["title"] + " — continuous view\n\n" + body,
                 "Extract continuous view; add descriptive title; strip only boundary blank lines; no statement changes.",
                 [[start + 2, annotated]])
            annotations = []
            selected = []
            for number in range(annotated + 1, len(lines)):
                line = lines[number]
                if line.startswith("The numbered statements below reproduce"):
                    continue
                match = re.match(r"^(\d+)\. ", line)
                if match:
                    annotations.append(match[1] + ". **Statement " + match[1] + "**\n")
                else:
                    annotations.append(line)
                    selected.append([number + 1, number + 1])
            annotation_text = ("# Annotations: " + item["title"] + "\n\n"
                               "Supporting notes for [the continuous statements](../statements/" + name + ".md). "
                               "Statement numbers refer to their paragraph/subsection in that file. "
                               "These notes are not manuscript text or additional fixed constraints. "
                               "Repeated manuscript sentences from the legacy annotated view are omitted; explanations are retained without scientific revision.\n\n"
                               + "".join(annotations).strip() + "\n")
            emit(item, source, value, ident + "-annotations", "documents/annotations/" + name + ".md",
                 item["title"] + " annotations", "annotations", annotation_text,
                 "Replace each numbered repeated sentence with its statement number; omit obsolete reproduction preamble; retain other annotations and source/scope notes. No explanation repaired.", selected)
            emit(item, source, value, ident + "-notes", "documents/planning-notes/" + name + ".md",
                 item["title"] + " planning notes", "planning_notes", "".join(lines[:start]),
                 "Exact opening status, basis, scope, and planning notes separated from manuscript text.", [[1, start]])
        elif ident == "terminology":
            boundaries = [("model-and-rate-shifts", "## Levels that must remain distinct\n", "## WM fidelity\n"),
                          ("wm-measures", "## WM fidelity\n", "## Preferred and avoided formulations\n"),
                          ("wording", "## Preferred and avoided formulations\n", None)]
            header_end = value.index("## Levels that must remain distinct\n")
            for name, first, last in boundaries:
                begin = value.index(first)
                end = value.index(last) if last else len(value)
                related = "Related definitions: [model and rate shifts](model-and-rate-shifts.md); [WM measures and robustness](wm-measures.md); [wording conventions](wording.md).\n\n"
                content = value[:header_end] + related + value[begin:end]
                emit(item, source, value, "terminology-" + name, "documents/terminology/" + name + ".md",
                     "Manuscript terminology: " + name.replace("-", " "), "terminology", content,
                     "Retain shared title/status, add related-definition links, select coherent headings. Robustness stays with WM measures and their relationship.",
                     [[1, value[:header_end].count("\n")], [value[:begin].count("\n") + 1, value[:end].count("\n")]])
        elif ident == "results":
            headings = list(re.finditer(r"^#### 2\.(\d) .+$", value, re.M))
            for index, match in enumerate(headings):
                end = headings[index + 1].start() if index + 1 < len(headings) else len(value)
                content = ("# Results section 2." + match[1] + "\n\n"
                           "Derived source text; see [extraction metadata](../work_notes/source_extracts/README.md) "
                           "and [figure index](../work_notes/source_extracts/Results_clean_figure_index.md).\n\n"
                           + value[match.start():end])
                emit(item, source, value, "results-2-" + match[1], "documents/results/2-" + match[1] + ".md",
                     match[0][5:], "results_extract", content,
                     "Split exact subsection at existing 2.x headings; retain page markers within the selection; add title/provenance links.",
                     [[value[:match.start()].count("\n") + 1, value[:end].count("\n")]])
            emit(item, source, value, "results-provenance", "documents/results/provenance.md", "Results extract provenance", "extraction_metadata",
                 value[:headings[0].start()], "Exact Results introduction/source metadata before first subsection.", [[1, value[:headings[0].start()].count("\n")]])
        else:
            emit(item, source, value, ident, item["path"], item["title"], item["document_type"], value,
                 "Unchanged selected source, LF-normalized.", [[1, len(lines)]])
    manifest = {"fixture_version": "0.2", "recipe_sha256_lf": digest(text(base / "selection.json")),
                "documents": [entry for entry, _ in outputs]}
    registry = {"fixture_version": "0.2", "manuscript_id": "wm-osc-shared",
                "sources": [{key: entry[key] for key in ("id", "path", "title", "document_type", "sha256_lf")}
                            for entry, _ in outputs]}
    mapping = {}
    for entry, _ in outputs:
        mapping.setdefault(entry["archive_path"][len("_old/"):], []).append(entry["id"])
    index = ("# Manuscript workspace\n\n"
             "Versioned archival manuscript data. Historical procedures and acceptance labels are not active workflow directions. "
             "The current author request and relevant dialogue govern the task. "
             "Use registry.json for files and path-map.json for legacy links. "
             "Statements, annotations, and planning notes are separate. Annotations refer to paragraph/statement numbers without duplicating sentences. "
             "Sources are selected or transformed snapshots, not newly verified original papers. "
             "See optional-resources.json for unavailable originals.\n\n"
             "## Document inventory\n\n| Document | Kind | Path |\n| --- | --- | --- |\n"
             + "".join("| {title} | {document_type} | [{path}]({path}) |\n".format(**entry) for entry, _ in outputs))
    files = {entry["path"]: content for entry, content in outputs}
    files.update({"README.md": index, "registry.json": json.dumps(registry, ensure_ascii=False, indent=2) + "\n",
                  "path-map.json": json.dumps({"original_root": "/D:/WORK/Salvador/repo/wm_osc_paper/", "files": mapping}, ensure_ascii=False, indent=2) + "\n",
                  "optional-resources.json": text(root / BASE / "manuscript/optional-resources.json")})
    return manifest, files


def curate(root=ROOT):
    prepare_inputs(root)
    manifest, files = assemble(root)
    for relative, content in files.items():
        path = within(root / FIXTURE / "manuscript", relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
    write_json(root / FIXTURE / "manifest.json", manifest)
    return check(root)


def check(root=ROOT, verify_archive=False):
    manifest, files = assemble(root)
    base = root / FIXTURE
    if read_json(base / "manifest.json") != manifest:
        raise ValueError("V2 manifest differs from reproducible transformations")
    actual = {p.relative_to(base / "manuscript").as_posix() for p in (base / "manuscript").rglob("*") if p.is_file()}
    if actual != set(files):
        raise ValueError("Unexpected/missing v2 files")
    for relative, expected in files.items():
        if text(within(base / "manuscript", relative)) != expected:
            raise ValueError("V2 output changed: " + relative)
    if verify_archive:
        sources = read_json(root / BASE / "manifest.json")["documents"] + read_json(base / "selection.json")["additional_sources"]
        for item in sources:
            original = within(root, item["archive_path"])
            if hashlib.sha256(original.read_bytes()).hexdigest() != item["archive_sha256"]:
                raise ValueError("Pinned archive changed: " + item["archive_path"])
            selected, _, _ = extract(text(original), item["span"])
            snapshot = base / item["snapshot"] if "snapshot" in item else root / BASE / "manuscript" / item["path"]
            if text(snapshot) != selected:
                raise ValueError("Archive selection differs: " + item["archive_path"])
    return {"documents": len(manifest["documents"]), "fixture_version": "0.2", "archive_verified": verify_archive,
            "source_characters": sum(i["characters"] for i in manifest["documents"]), "live_runs_executed": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("curate", "check"))
    parser.add_argument("--verify-archive", action="store_true")
    args = parser.parse_args()
    print(json.dumps(curate() if args.command == "curate" else check(verify_archive=args.verify_archive), indent=2))
