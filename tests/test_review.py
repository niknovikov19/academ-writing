"""Focused receipt checks; synthetic reviews do not test scientific judgment."""
import copy
import json
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from assignment import AssignmentError, text_digest
from records import read_json, write_json
from review import check_review


class ReviewChecks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="review-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.manuscript = self.root / "candidate.md"
        self.manuscript.write_bytes("# Statements — α\n\n1. Qualified claim.\n".encode("utf-8"))
        self.candidate_path = self.root / "candidate.json"
        self.context_path = self.root / "context.json"
        self.review_path = self.root / "review.json"
        self.candidate = read_json(ROOT / "templates/candidate.json")
        self.candidate.update(task_id="t1", candidate_id="c1", origin="input_snapshot",
                              source_id="section-2", path="candidate.md", level="statements", view="continuous",
                              content_sha256_lf=text_digest(self.manuscript.read_text(encoding="utf-8")))
        write_json(self.candidate_path, self.candidate)
        self.historical = self.root / "historical-workflow"
        archived = ROOT / "_legacy/shared-writing-instructions-refactor"
        shutil.copytree(archived / "writing", self.historical / "instructions/writing")
        shutil.copytree(archived / "evaluation", self.historical / "instructions/evaluation")
        shutil.copyfile(ROOT / "instructions/evaluation/scoring.json", self.historical / "instructions/evaluation/scoring.json")
        self.prepare("general-writing")

    def prepare(self, profile_id):
        self.profile_path = self.historical / ("instructions/evaluation/" + profile_id + ".json")
        self.profile = read_json(self.profile_path)
        self.context = read_json(ROOT / "templates/context.json")
        self.context.update(task_id="t1", candidate_id="c1", role="evaluator", context_id="ctx-" + profile_id)
        scoring_path = self.profile_path.parent / self.profile["scoring_ref"]
        scoring = read_json(scoring_path)
        refs = [(profile_id, self.profile_path, self.profile["version"]),
                (scoring["id"], scoring_path, scoring["version"])]
        refs += [(entry["id"], self.historical / entry["path"], entry["version"]) for entry in self.profile["instruction_refs"]]
        self.context["guidance_refs"] = [
            {"module_id": sid, "version": version, "path": path.as_posix(),
             "content_sha256_lf": text_digest(path.read_text(encoding="utf-8")), "reason": "Selected profile"}
            for sid, path, version in refs]
        self.context["entries"] = [{"source_id": "c1", "path": "candidate.md", "location": None,
                                    "content_sha256_lf": self.candidate["content_sha256_lf"], "reason": "Fixed candidate"}]
        allowed = [{"source_id": sid, "span": "whole file"} for sid, _, _ in refs] + [{"source_id": "c1", "span": "whole file"}]
        self.context["reading"] = {"mode": "listed", "allowed_sources": allowed}
        write_json(self.context_path, self.context)
        self.value = read_json(ROOT / "templates/review.json")
        self.value.update(record_version="0.3", review_id="r1", task_id="t1", candidate_id="c1", context_id=self.context["context_id"],
                          candidate_sha256_lf=self.candidate["content_sha256_lf"], evaluator_id="worker-1",
                          profile={"id": profile_id, "version": self.profile["version"]},
                          sources_used=[{"source_id": entry["source_id"]} for entry in allowed],
                          disposition="satisfactory")
        ids = [entry["id"] for entry in self.profile["criteria"]]
        self.value["coverage"]["assessed"] = ids
        self.value["scores"] = [{"criterion_id": cid, "value": 2, "rationale": "Synthetic satisfactory observation.", "finding_ids": []} for cid in ids]

    def check(self, value=None, *, markdown=False):
        write_json(self.review_path, self.value if value is None else value)
        return check_review(self.review_path, self.candidate_path, self.profile_path, self.context_path,
                            self.root, "worker-1", markdown=markdown)

    def run_review_cli(self):
        result = subprocess.run([
            sys.executable, "-B", str(ROOT / "tools/review.py"), str(self.review_path),
            "--candidate", str(self.candidate_path), "--profile", str(self.profile_path),
            "--context", str(self.context_path), "--workspace", str(self.root), "--evaluator", "worker-1", "--markdown",
        ], capture_output=True, check=False)
        return result.returncode, json.loads(result.stdout)

    def add_local_finding(self, *, repair=None, author_question=None):
        finding = {
            "id": "f1", "criterion_ids": ["G2a"], "location": "Statement 1 — α",
            "issue": "The qualifier’s scope is ambiguous.",
            "explanation": "The qualifier can attach to two entities.\nBoth readings change the comparison.",
            "repair_size": "local", "origin": "uncertain",
            "evidence": [{"source_id": "c1", "location": "Statement 1", "support": "Ambiguous attachment in candidate."}],
            "repair": repair, "author_question": author_question,
        }
        self.value["findings"] = [finding]
        score = next(entry for entry in self.value["scores"] if entry["criterion_id"] == "G2a")
        score.update(value=1, finding_ids=["f1"], rationale="The reader can’t tell which entity qualifies.")
        self.value["disposition"] = "repair_needed"
        return finding, score

    def test_both_profiles_accept_bound_reviews_without_modifying_inputs(self):
        for profile in ("general-writing", "discussion-structure"):
            self.prepare(profile)
            write_json(self.review_path, self.value)
            paths = [self.review_path, self.candidate_path, self.context_path, self.manuscript, self.profile_path]
            before = {p: p.read_bytes() for p in paths}
            result = check_review(self.review_path, self.candidate_path, self.profile_path, self.context_path, self.root, "worker-1")
            self.assertTrue(result["receipt_valid"])
            self.assertFalse(self.review_path.with_suffix(".md").exists())
            self.assertEqual({p: p.read_bytes() for p in paths}, before)

    def test_external_target_is_read_only_bound_and_does_not_allow_external_reviews(self):
        shared_directory = tempfile.TemporaryDirectory(prefix="shared-", dir=self.root.parent)
        self.addCleanup(shared_directory.cleanup)
        shared = Path(shared_directory.name) / "section-2.md"
        original = self.manuscript.read_bytes()
        shared.write_bytes(original)
        for profile in ("general-writing", "discussion-structure"):
            with self.subTest(profile=profile):
                self.prepare(profile)
                self.candidate["path"] = shared.as_posix()
                self.context["entries"][0]["path"] = shared.as_posix()
                write_json(self.candidate_path, self.candidate)
                write_json(self.context_path, self.context)
                write_json(self.review_path, self.value)
                paths = [shared, self.review_path, self.candidate_path, self.context_path]
                before = {p: p.read_bytes() for p in paths}
                result = check_review(self.review_path, self.candidate_path, self.profile_path,
                                      self.context_path, self.root, "worker-1")
                self.assertTrue(result["receipt_valid"])
                self.assertEqual({p: p.read_bytes() for p in paths}, before)

                self.context["entries"][0]["path"] = self.manuscript.as_posix()
                write_json(self.context_path, self.context)
                with self.assertRaisesRegex(AssignmentError, "Fixed candidate must be listed"):
                    self.check()
                self.context["entries"][0]["path"] = shared.as_posix()
                write_json(self.context_path, self.context)

                outside_review = shared.parent / "review.json"
                write_json(outside_review, self.value)
                with self.assertRaisesRegex(AssignmentError, "Review must be inside"):
                    check_review(outside_review, self.candidate_path, self.profile_path,
                                 self.context_path, self.root, "worker-1")

                self.candidate["path"] = "../" + shared.parent.name + "/section-2.md"
                write_json(self.candidate_path, self.candidate)
                with self.assertRaisesRegex(AssignmentError, "parent-directory traversal"):
                    self.check()
                self.candidate["path"] = shared.as_posix()
                write_json(self.candidate_path, self.candidate)
                shared.write_bytes(b"Changed shared target.\n")
                with self.assertRaisesRegex(AssignmentError, "Candidate identity mismatch"):
                    self.check()
                shared.write_bytes(original)

    def test_repairs_require_matching_scores_and_cannot_pass(self):
        finding, score = self.add_local_finding(repair="Make the qualifier's referent explicit.")
        self.assertTrue(self.check()["receipt_valid"])
        bad = copy.deepcopy(self.value)
        bad["disposition"] = "satisfactory"
        with self.assertRaisesRegex(AssignmentError, "Disposition contradicts"):
            self.check(bad)
        finding["repair_size"] = "substantial"
        with self.assertRaisesRegex(AssignmentError, "Score inconsistent"):
            self.check()
        score["value"] = 0
        self.assertTrue(self.check()["receipt_valid"])

    def test_markdown_preserves_diagnosis_and_scored_and_unscored_reasoning(self):
        finding, score = self.add_local_finding()
        self.context["reading"]["allowed_sources"][-1]["span"] = "Statement 1 only."
        write_json(self.context_path, self.context)
        self.value["coverage"]["assessed"].remove("G1b")
        self.value["coverage"]["assessed"].remove("G1c")
        self.value["scores"] = [score for score in self.value["scores"] if score["criterion_id"] not in ("G1b", "G1c")]
        self.value["coverage"]["inapplicable"] = [{"criterion_id": "G1b", "reason": "No comparison was assigned."}]
        self.value["coverage"]["not_assessed"] = [{"criterion_id": "G1c", "reason": "The local notes omit the count."}]
        self.value["unavailable_evidence"] = [{
            "criterion_ids": ["G1c"], "needed": "A source for the experiment count.", "reason": "The count is unverified.",
        }]
        self.value.update(disposition="insufficient_context", completion_note="The available evidence supports the direction.")
        write_json(self.review_path, self.value)
        original = self.review_path.read_bytes()

        code, receipt = self.run_review_cli()
        self.assertEqual(code, 0, receipt)
        self.assertTrue(receipt["receipt_valid"])
        self.assertEqual(receipt["markdown_path"], "review.md")
        report = (self.root / receipt["markdown_path"]).read_text(encoding="utf-8")
        for text in (
            "Statement 1 only.", "Insufficient context", "**Score** 1 / 2", "**Score** 2 / 2",
            score["rationale"], "Synthetic satisfactory observation.", finding["location"], finding["issue"],
            finding["explanation"], finding["evidence"][0]["support"], "No comparison was assigned.",
            "The local notes omit the count.", "A source for the experiment count.", "The count is unverified.",
            self.value["completion_note"],
        ):
            with self.subTest(text=text):
                self.assertIn(text, report)
        self.assertEqual(self.review_path.read_bytes(), original)

    def test_invalid_review_produces_no_markdown(self):
        self.add_local_finding()
        self.value["disposition"] = "satisfactory"
        write_json(self.review_path, self.value)
        code, receipt = self.run_review_cli()
        self.assertEqual(code, 1)
        self.assertFalse(receipt["receipt_valid"])
        self.assertFalse(self.review_path.with_suffix(".md").exists())

    def test_chat_contains_only_verbatim_rationales_for_zero_and_one(self):
        finding, score = self.add_local_finding()
        score["rationale"] += "\n\nThe author’s qualification is still needed."
        title = next(c["title"] for c in self.profile["criteria"] if c["id"] == score["criterion_id"])
        for value, size in ((0, "substantial"), (1, "local")):
            with self.subTest(value=value):
                finding["repair_size"] = size
                score["value"] = value
                write_json(self.review_path, self.value)
                receipt = check_review(self.review_path, self.candidate_path, self.profile_path, self.context_path,
                                       self.root, "worker-1", chat=True)
                self.assertEqual(receipt["chat_markdown"], f"**{title} ({value}/2)**\n\n{score['rationale']}")
                self.assertFalse(self.review_path.with_suffix(".md").exists())

    def test_compact_review_requires_text_only_for_low_scores(self):
        self.value["record_version"] = "0.4"
        with self.assertRaisesRegex(AssignmentError, "Score 2 requires a null rationale"):
            self.check()
        for score in self.value["scores"]:
            score["rationale"] = None
        self.assertTrue(self.check()["receipt_valid"])
        self.value["completion_note"] = "Recap without a comparison."
        with self.assertRaisesRegex(AssignmentError, "completion note only"):
            self.check()
        self.value["completion_note"] = None
        _, score = self.add_local_finding()
        rationale = score["rationale"]
        score["rationale"] = None
        with self.assertRaisesRegex(AssignmentError, "Score needs a rationale"):
            self.check()
        score["rationale"] = rationale
        receipt = self.check(markdown=True)
        review = (self.root / receipt["markdown_path"]).read_text(encoding="utf-8")
        self.assertIn(rationale, review)
        self.assertIn("**Score** 2 / 2\n\n###", review)

    def test_markdown_is_reusable_and_preserves_conflicting_file(self):
        first = self.check(markdown=True)
        self.assertEqual(self.check(markdown=True), first)
        report_path = self.root / first["markdown_path"]
        existing = b"Existing author note.\n"
        report_path.write_bytes(existing)
        code, receipt = self.run_review_cli()
        self.assertEqual(code, 1)
        self.assertTrue(receipt["receipt_valid"])
        self.assertIn("already exists", receipt["markdown_error"])
        self.assertNotIn("markdown_path", receipt)
        self.assertEqual(report_path.read_bytes(), existing)

    def test_legacy_review_renders_without_editing_advice(self):
        self.value["record_version"] = "0.2"
        self.value["sources_used"] = copy.deepcopy(self.context["reading"]["allowed_sources"])
        finding, _ = self.add_local_finding()
        with self.assertRaisesRegex(AssignmentError, "Finding needs repair purpose or author question"):
            self.check(markdown=True)
        finding["author_question"] = "Which comparison is intended?"
        receipt = self.check(markdown=True)
        path = self.root / receipt["markdown_path"]
        self.assertIn(finding["author_question"], path.read_text(encoding="utf-8"))

        path.unlink()
        finding["author_question"] = None
        finding["repair"] = "Move the qualifier to the other clause."
        self.assertTrue(self.check(markdown=True)["receipt_valid"])
        self.assertNotIn(finding["repair"], path.read_text(encoding="utf-8"))

    def test_missing_evidence_is_unassessed_and_cannot_pass(self):
        criterion_id = "G1b"
        self.value["coverage"]["assessed"].remove(criterion_id)
        self.value["coverage"]["not_assessed"] = [{"criterion_id": criterion_id, "reason": "Assigned source unavailable."}]
        self.value["scores"] = [entry for entry in self.value["scores"] if entry["criterion_id"] != criterion_id]
        self.value["unavailable_evidence"] = [{"criterion_ids": [criterion_id], "needed": "Assigned comparison passage", "reason": "File unavailable."}]
        self.value["disposition"] = "insufficient_context"
        self.assertTrue(self.check()["receipt_valid"])
        self.value["disposition"] = "satisfactory"
        with self.assertRaisesRegex(AssignmentError, "Disposition contradicts"):
            self.check()

    def test_wrong_bindings_missing_coverage_and_unlisted_sources_fail(self):
        changes = [
            (lambda v: v.update(candidate_id="wrong"), "binding mismatch"),
            (lambda v: v.update(candidate_sha256_lf="0" * 64), "identity mismatch"),
            (lambda v: v.update(evaluator_id="other"), "evaluator identity"),
            (lambda v: v["coverage"]["assessed"].pop(), "exactly once"),
            (lambda v: v["sources_used"].append({"source_id": "old-review"}), "Unlisted"),
            (lambda v: v["sources_used"].append(copy.deepcopy(v["sources_used"][0])), "duplicate"),
            (lambda v: v["sources_used"][0].update(span="different span"), "requires exactly: source_id"),
            (lambda v: v.update(record_version="9.9"), "Expected review version"),
        ]
        for change, message in changes:
            value = copy.deepcopy(self.value)
            change(value)
            with self.subTest(message=message), self.assertRaisesRegex(AssignmentError, message):
                self.check(value)
        self.manuscript.write_bytes(b"Changed manuscript.\n")
        with self.assertRaisesRegex(AssignmentError, "identity mismatch"):
            self.check()

    def test_restricted_section_is_reported_by_id_without_repeating_its_label(self):
        contract = ROOT / "templates/README.md"
        self.context["guidance_refs"].append({
            "module_id": "review-contract", "path": contract.as_posix(), "version": None,
            "content_sha256_lf": text_digest(contract.read_text(encoding="utf-8")), "reason": "Review format"})
        permission = {"source_id": "review-contract", "span": "## Review section only; from ## Review through EOF"}
        self.context["reading"]["allowed_sources"].append(permission)
        self.value["sources_used"].append({"source_id": "review-contract"})
        write_json(self.context_path, self.context)
        self.assertTrue(self.check()["receipt_valid"])
        review_bytes = self.review_path.read_bytes()
        permission["span"] = "## Review through EOF"
        write_json(self.context_path, self.context)
        self.assertTrue(self.check()["receipt_valid"])
        self.assertEqual(self.review_path.read_bytes(), review_bytes)

    def test_source_ids_do_not_remove_main_agent_reading_boundaries(self):
        allowed = self.context["reading"]["allowed_sources"]
        allowed.append({"source_id": allowed[0]["source_id"], "span": "another section"})
        write_json(self.context_path, self.context)
        with self.assertRaisesRegex(AssignmentError, "one reading boundary"):
            self.check()
        allowed.pop()
        allowed[0]["span"] = ""
        write_json(self.context_path, self.context)
        with self.assertRaisesRegex(AssignmentError, "Unknown or missing allowed"):
            self.check()
        allowed[0]["span"] = "whole file"
        allowed.pop(0)  # A registered source is not necessarily a permitted source.
        write_json(self.context_path, self.context)
        with self.assertRaisesRegex(AssignmentError, "Unlisted"):
            self.check()

    def test_historical_reviews_keep_version_02_exact_span_semantics(self):
        self.value["record_version"] = "0.2"
        self.value["sources_used"] = copy.deepcopy(self.context["reading"]["allowed_sources"])
        self.assertTrue(self.check()["receipt_valid"])
        self.value["sources_used"][0]["span"] = "shortened description"
        with self.assertRaisesRegex(AssignmentError, "out-of-span"):
            self.check()


if __name__ == "__main__":
    unittest.main()
