"""Validate a review receipt and optionally render the evaluator's assessment."""
import argparse
import json
from pathlib import Path

from assignment import AssignmentError, fields, load_ruleset, local, nonempty, parse_json, require, text_digest
from records import read_json, save_once


REVIEW_VERSION = "0.4"


def load_profile(path):
    path = Path(path)
    return load_ruleset(path) if path.suffix == ".md" else read_json(path)


def _render_review(review, profile, manuscript_path, spans):
    titles = {criterion["id"]: criterion.get("title", criterion["id"]) for criterion in profile["criteria"]}
    lines = [
        "# " + profile.get("title", profile["id"]), "",
        f"**Review** `{review['review_id']}`", "",
        f"**Reviewed file** `{manuscript_path}`", "",
        "**Reviewed passage**", "", "\n\n".join(spans), "",
        f"**Outcome** {review['disposition'].replace('_', ' ').capitalize()}", "",
        "## Criterion assessments", "",
    ]
    for score in review["scores"]:
        cid = score["criterion_id"]
        lines.extend([f"### {titles[cid]} ({cid})", "", f"**Score** {score['value']} / 2", ""])
        if score["rationale"] is not None:
            lines.extend([score["rationale"], ""])
        if score["finding_ids"]:
            lines.extend(["**Findings** " + ", ".join(score["finding_ids"]), ""])
    for kind in ("inapplicable", "not_assessed"):
        for assessment in review["coverage"][kind]:
            cid = assessment["criterion_id"]
            status = kind.replace("_", " ").capitalize()
            lines.extend([f"### {titles[cid]} ({cid})", "", f"**{status}**", "", assessment["reason"], ""])
    if review["findings"]:
        lines.extend(["## Findings", ""])
    for finding in review["findings"]:
        lines.extend([
            "### " + finding["id"], "", "**Location** " + finding["location"], "",
            f"**Repair size** {finding['repair_size']} · **Origin** {finding['origin']}", "",
            finding["issue"], "", finding["explanation"], "", "**Evidence**", "",
        ])
        for evidence in finding["evidence"]:
            lines.extend([f"**{evidence['source_id']}** · {evidence['location']}", "", evidence["support"], ""])
        if finding.get("author_question"):
            lines.extend(["**Question for the author**", "", finding["author_question"], ""])
    if review["unavailable_evidence"]:
        lines.extend(["## Unavailable evidence", ""])
    for gap in review["unavailable_evidence"]:
        criteria = ", ".join(titles[cid] for cid in gap["criterion_ids"])
        lines.extend(["### " + criteria, "", gap["needed"], "", gap["reason"], ""])
    if review["completion_note"]:
        lines.extend(["## Completion note", "", review["completion_note"], ""])
    lines.extend(["## Sources consulted", ""])
    lines.extend(f"- `{source['source_id']}`" for source in review["sources_used"])
    return "\n".join(lines) + "\n"


def render_chat(review, profile):
    titles = {criterion["id"]: criterion.get("title", criterion["id"]) for criterion in profile["criteria"]}
    return "\n\n".join(f"**{titles[score['criterion_id']]} ({score['value']}/2)**\n\n{score['rationale']}"
                       for score in review["scores"] if score["value"] in (0, 1))


def check_review(review_path, candidate_path, profile_path, context_path, workspace, evaluator_id, *,
                 markdown=False, chat=False, expected_version=None):
    root = Path(workspace).resolve()
    review_path = Path(review_path).resolve()
    require(root in review_path.parents, "Review must be inside the working workspace")
    review_text = review_path.read_text(encoding="utf-8")
    review = parse_json(review_text)
    profile_path = Path(profile_path).resolve()
    direct_ruleset = profile_path.suffix == ".md"
    profile = load_profile(profile_path)
    candidate, context = map(read_json, (candidate_path, context_path))
    version = review["record_version"]
    require(review["record_type"] == "review" and version in ("0.2", "0.3", REVIEW_VERSION),
            f"Expected review version 0.2, 0.3 or {REVIEW_VERSION}")
    require(expected_version is None or version == expected_version,
            f"This assignment requires review version {expected_version}")
    require(candidate["record_type"] == "candidate", "Expected candidate binding")
    require(context["record_type"] == "context" and context["role"] == "evaluator"
            and context["reading"]["mode"] == "listed", "Expected listed evaluator context")
    for key in ("task_id", "candidate_id"):
        require(review[key] == candidate[key] == context[key], "Review binding mismatch: " + key)
    require(nonempty(review["review_id"]) and nonempty(evaluator_id)
            and review["evaluator_id"] == evaluator_id, "Missing or wrong review/evaluator identity")
    require(review["context_id"] == context["context_id"], "Review context mismatch")
    if direct_ruleset:
        require(version == REVIEW_VERSION and review["review_id"] == context["context_id"], "Review ID or format mismatch")
    require(review["profile"] == {"id": profile["id"], "version": profile["version"]}, "Review profile mismatch")
    require(nonempty(candidate["path"]), "Expected a candidate path")
    manuscript = Path(candidate["path"])
    manuscript = manuscript.resolve() if manuscript.is_absolute() else local(root, candidate["path"])
    digest = text_digest(manuscript.read_text(encoding="utf-8"))
    require(digest == candidate["content_sha256_lf"] == review["candidate_sha256_lf"], "Candidate identity mismatch")

    # Guidance and manuscript entries are pinned separately but share source IDs in reviews.
    sources = {}
    for group, key in (("guidance_refs", "module_id"), ("entries", "source_id")):
        for entry in context[group]:
            sid = entry[key]
            require(nonempty(sid) and sid not in sources, "Duplicate or missing context source ID")
            path = Path(entry["path"])
            path = path.resolve() if path.is_absolute() else local(root, entry["path"])
            require(text_digest(path.read_text(encoding="utf-8")) == entry["content_sha256_lf"],
                    "Context source changed: " + sid)
            sources[sid] = path
    scoring_path = (profile_path.parent.parent / "evaluation/scoring.json" if direct_ruleset
                    else local(profile_path.parent, profile["scoring_ref"]))
    scoring = read_json(scoring_path)
    require(set(scoring["scores"]) == {"0", "1", "2"} and scoring["satisfactory_score"] == 2
            and scoring["aggregation"] == "all_applicable_criteria_must_be_satisfactory",
            "Receipt checker requires the shared 0–2 scale")
    for sid, expected_path in ((profile["id"], profile_path), (scoring["id"], scoring_path)):
        require(sources.get(sid) == expected_path, "Profile/scoring must be pinned in evaluator context: " + sid)
    direct = context["reading"].get("direct_sources", [])
    guidance = {entry["module_id"]: entry for entry in context["guidance_refs"]}
    require(len(direct) == len(set(direct)) and set(direct) <= guidance.keys(),
            "Direct source IDs must identify distinct guidance files")
    if direct_ruleset:
        ref = guidance.get(profile["id"], {})
        require(profile["id"] in direct and ref.get("version") == profile["version"]
                and ref.get("content_sha256_lf") == profile["content_sha256_lf"],
                "Writing ruleset must be pinned for direct reading")
    permitted = set()
    permitted_ids = set(direct)
    for entry in context["reading"]["allowed_sources"]:
        require(entry["source_id"] in sources and nonempty(entry["span"]), "Unknown or missing allowed source/span")
        if version != "0.2":
            require(entry["source_id"] not in permitted_ids,
                    "Each permitted source ID must identify one reading boundary")
        permitted_ids.add(entry["source_id"])
        permitted.add((entry["source_id"], entry["span"]))
    used = set()
    for entry in review["sources_used"]:
        if version == "0.2":
            # Preserve the historical contract, including its exact-label check.
            identity = (entry["source_id"], entry["span"])
            require(identity in permitted and identity not in used,
                    "Unlisted, duplicate or out-of-span consulted source")
        else:
            fields(entry, ["source_id"], "Consulted source")
            identity = entry["source_id"]
            require(identity in permitted_ids and identity not in used,
                    "Unlisted or duplicate consulted source ID")
        used.add(identity)
    require(bool(used), "Review must report consulted sources")
    used_ids = {sid for sid, span in used} if version == "0.2" else used
    if direct_ruleset:
        require(profile["id"] in used_ids, "Writing ruleset must be reported as consulted")
    require(sources.get(candidate["candidate_id"]) == manuscript
            and candidate["candidate_id"] in used_ids,
            "Fixed candidate must be listed and reported as consulted under its candidate ID")

    criteria = {item["id"] for item in profile["criteria"]}
    require(criteria and len(criteria) == len(profile["criteria"]), "Invalid profile criteria")
    coverage = review["coverage"]
    covered = list(coverage["assessed"])
    for kind in ("inapplicable", "not_assessed"):
        for item in coverage[kind]:
            require(nonempty(item["reason"]), "Unassessed/inapplicable criterion needs a reason")
            covered.append(item["criterion_id"])
    require(len(covered) == len(set(covered)) and set(covered) == criteria,
            "Each profile criterion must appear exactly once in coverage")
    assessed = set(coverage["assessed"])
    scores = {}
    for item in review["scores"]:
        cid, value = item["criterion_id"], item["value"]
        require(cid in assessed and cid not in scores, "Score duplicates or lacks assessed coverage")
        require(type(value) is int and str(value) in scoring["scores"], "Score outside assigned scale")
        if version == REVIEW_VERSION and value == 2:
            require(item["rationale"] is None, "Score 2 requires a null rationale")
        else:
            require(nonempty(item["rationale"]), "Score needs a rationale")
        scores[cid] = item
    require(set(scores) == assessed, "Every assessed criterion needs exactly one score")
    findings = {}
    for item in review["findings"]:
        fid = item["id"]
        require(nonempty(fid) and fid not in findings, "Duplicate or missing finding ID")
        linked = item["criterion_ids"]
        require(linked and len(linked) == len(set(linked)) and set(linked) <= criteria, "Unknown finding criterion")
        require(all(nonempty(item[key]) for key in ("location", "issue", "explanation")), "Finding needs location and explanation")
        require(item["repair_size"] in ("local", "substantial"), "Finding needs repair size")
        require(item["origin"] in ("introduced", "preexisting", "uncertain"), "Finding needs origin classification")
        if version == "0.2":
            require(nonempty(item["repair"]) or nonempty(item["author_question"]),
                    "Finding needs repair purpose or author question")
        else:
            require(all(item[key] is None or nonempty(item[key]) for key in ("repair", "author_question")),
                    "Optional finding repair and author question must be text or null")
        require(item["evidence"], "Finding needs support")
        for support in item["evidence"]:
            require(support["source_id"] in used_ids and nonempty(support["location"])
                    and nonempty(support["support"]), "Finding support must refer to consulted evidence")
        findings[fid] = item
    for cid, score in scores.items():
        linked = {fid for fid, item in findings.items() if cid in item["criterion_ids"]}
        require(len(score["finding_ids"]) == len(set(score["finding_ids"]))
                and set(score["finding_ids"]) == linked, "Score/finding links disagree")
        expected = 0 if any(findings[fid]["repair_size"] == "substantial" for fid in linked) else (1 if linked else 2)
        require(score["value"] == expected, "Score inconsistent with required repairs")
    gaps = set()
    for item in review["unavailable_evidence"]:
        require(item["criterion_ids"] and set(item["criterion_ids"]) <= criteria
                and nonempty(item["needed"]) and nonempty(item["reason"]), "Invalid evidence gap")
        gaps.update(item["criterion_ids"])
    not_assessed = {item["criterion_id"] for item in coverage["not_assessed"]}
    require(gaps <= not_assessed, "Missing required evidence cannot have an assessed score")
    if review["disposition"] != "unable_to_complete":
        require(gaps == not_assessed, "Evidence gaps must match not-assessed coverage")
    inapplicable = {item["criterion_id"] for item in coverage["inapplicable"]}
    require(all(not (set(item["criterion_ids"]) & inapplicable) for item in findings.values()),
            "A criterion with a required repair cannot be inapplicable")
    disposition = review["disposition"]
    if disposition == "unable_to_complete":
        require(nonempty(review["completion_note"]), "Execution failure needs an explanation")
    else:
        if version == REVIEW_VERSION and review["completion_note"] is not None:
            require("original-for-comparison" in used_ids and nonempty(review["completion_note"]),
                    "Use a completion note only for an assigned comparison or an execution failure")
        require(assessed or not_assessed, "All-inapplicable review cannot establish a result")
        expected = "insufficient_context" if not_assessed else ("repair_needed" if findings else "satisfactory")
        require(disposition == expected, "Disposition contradicts coverage or findings")
    receipt = {"receipt_valid": True, "review_id": review["review_id"], "disposition": disposition,
               "review_sha256_lf": text_digest(review_text),
               "checks": "identity, coverage and score consistency only; not scientific/writing quality or an access audit"}
    if chat:
        receipt["chat_markdown"] = render_chat(review, profile)
    if markdown:
        path = review_path.with_suffix(".md")
        spans = [entry["span"] for entry in context["reading"]["allowed_sources"]
                 if entry["source_id"] == candidate["candidate_id"]]
        try:
            save_once(path, _render_review(review, profile, candidate["path"], spans).encode("utf-8"))
            receipt["markdown_path"] = path.relative_to(root).as_posix()
        except (AssignmentError, OSError, UnicodeError) as error:
            receipt["markdown_error"] = str(error)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    for name in ("candidate", "profile", "context", "workspace"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--evaluator", required=True)
    parser.add_argument("--markdown", action="store_true", help="Render the validated review beside its JSON file")
    parser.add_argument("--chat", action="store_true", help="Include titles, scores, and verbatim 0–1 rationales in chat_markdown")
    args = parser.parse_args()
    try:
        result = check_review(args.review, args.candidate, args.profile, args.context, args.workspace,
                              args.evaluator, markdown=args.markdown, chat=args.chat)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        if "markdown_error" in result:
            raise SystemExit(1)
    except (AssignmentError, OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"receipt_valid": False, "error": str(error)}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
