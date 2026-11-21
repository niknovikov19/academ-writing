"""Read-only review receipt: identities, coverage and score consistency; never grade text."""
import argparse
import json
from pathlib import Path

from assignment import AssignmentError, fields, local, nonempty, require, text_digest
from records import read_json


def check_review(review_path, candidate_path, profile_path, context_path, workspace, evaluator_id):
    root = Path(workspace).resolve()
    review_path = Path(review_path).resolve()
    require(root in review_path.parents, "Review must be inside the working workspace")
    review = read_json(review_path)
    candidate, profile, context = map(read_json, (candidate_path, profile_path, context_path))
    version = review["record_version"]
    require(review["record_type"] == "review" and version in ("0.2", "0.3"),
            "Expected review version 0.2 or 0.3")
    require(candidate["record_type"] == "candidate", "Expected candidate binding")
    require(context["record_type"] == "context" and context["role"] == "evaluator"
            and context["reading"]["mode"] == "listed", "Expected listed evaluator context")
    for key in ("task_id", "candidate_id"):
        require(review[key] == candidate[key] == context[key], "Review binding mismatch: " + key)
    require(nonempty(review["review_id"]) and nonempty(evaluator_id)
            and review["evaluator_id"] == evaluator_id, "Missing or wrong review/evaluator identity")
    require(review["context_id"] == context["context_id"], "Review context mismatch")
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
    scoring_path = local(Path(profile_path).resolve().parent, profile["scoring_ref"])
    scoring = read_json(scoring_path)
    require(set(scoring["scores"]) == {"0", "1", "2"} and scoring["satisfactory_score"] == 2
            and scoring["aggregation"] == "all_applicable_criteria_must_be_satisfactory",
            "Receipt checker supports the agreed prototype scale only")
    for sid, expected_path in ((profile["id"], Path(profile_path).resolve()), (scoring["id"], scoring_path)):
        require(sources.get(sid) == expected_path, "Profile/scoring must be pinned in evaluator context: " + sid)
    permitted = set()
    permitted_ids = set()
    for entry in context["reading"]["allowed_sources"]:
        require(entry["source_id"] in sources and nonempty(entry["span"]), "Unknown or missing allowed source/span")
        if version == "0.3":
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
        require(nonempty(item["repair"]) or nonempty(item["author_question"]), "Finding needs repair purpose or author question")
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
        require(assessed or not_assessed, "All-inapplicable review cannot establish a result")
        expected = "insufficient_context" if not_assessed else ("repair_needed" if findings else "satisfactory")
        require(disposition == expected, "Disposition contradicts coverage or findings")
    return {"receipt_valid": True, "review_id": review["review_id"], "disposition": disposition,
            "review_sha256_lf": text_digest(review_path.read_text(encoding="utf-8")),
            "checks": "identity, coverage and score consistency only; not scientific/writing quality or an access audit"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    for name in ("candidate", "profile", "context", "workspace"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--evaluator", required=True)
    args = parser.parse_args()
    try:
        result = check_review(args.review, args.candidate, args.profile, args.context, args.workspace, args.evaluator)
        print(json.dumps(result, ensure_ascii=True, indent=2))
    except (AssignmentError, OSError, ValueError, TypeError, KeyError) as error:
        print(json.dumps({"receipt_valid": False, "error": str(error)}))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
