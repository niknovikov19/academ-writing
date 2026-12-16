"""Exercise round inputs through assignment preparation and review receipts."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from assignment import AssignmentError, text_digest
from prepare_evaluation import prepare_evaluation
from read_evaluation_source import read_chunk
from records import read_json, write_json
from review import check_review


class EvaluationPreparationTests(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        directory = tempfile.TemporaryDirectory(prefix="evaluation-", dir=scratch)
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        self.work = self.workspace / "work/session-01/task-1"
        self.work.mkdir(parents=True)
        self.materials = self.workspace / "materials/paper"
        self.materials.mkdir(parents=True)
        write_json(self.work.parent / "session.json", {"materials_root": "materials/paper", "active_task": None})
        self.input_path = self.work / "evaluation-01-input.json"
        self.target_path = self.materials / "section-5.md"
        self.source = self.materials / "results.md"
        self.source.write_bytes("First result.\nAdditional note.\nLast result.\n".encode("utf-8"))
        self.input = {
            "task": "work/session-01/task-1/task.json",
            "candidate": "work/session-01/task-1/candidate.json",
            "round": 1,
            "profiles": ["instructions/evaluation/general-writing.json", "instructions/evaluation/discussion-structure.json"],
            "target": {"title": "Author’s §5.1", "boundary": {"start": "## 5.1", "before": "## 5.2"}},
            "sources": [
                {"id": "results", "title": "Results", "file": "materials/paper/results.md",
                 "boundary": {"lines": [[1, 1], [3, 3]]}},
                {"id": "annotations", "title": "Purpose notes", "file": "materials/paper/section-5.md",
                 "boundary": {"start": "## Annotated view", "before": None}, "profiles": ["discussion-structure"]},
            ],
        }
        self.bind("## Continuous view\n## 5.1\nSelected statement.\n## 5.2\nOther text.\n## Annotated view\nPurpose.\n",
                  "statements", "Continuous")

    def bind(self, text, level, view):
        self.target_path.write_bytes(text.encode("utf-8"))
        snapshot = self.work / "input-snapshot.md"
        snapshot.write_bytes(text.encode("utf-8"))
        task = read_json(ROOT / "templates/task.json")
        task.update(task_id="task-1", operation="evaluate", input_level=level, output_level=level)
        task["target"].update(source_id="section-5", view=view)
        task["progress"]["candidate_id"] = "section-5-original"
        write_json(self.workspace / self.input["task"], task)
        candidate = read_json(ROOT / "templates/candidate.json")
        candidate.update(candidate_id="section-5-original", task_id="task-1", origin="input_snapshot", source_id="section-5",
                         path=str(self.target_path), content_sha256_lf=text_digest(text), level=level, view=view)
        write_json(self.workspace / self.input["candidate"], candidate)
        candidate.update(candidate_id="input-snapshot", path=snapshot.relative_to(self.workspace).as_posix())
        write_json(self.work / "input-candidate.json", candidate)

    def prepare(self):
        write_json(self.input_path, self.input)
        return prepare_evaluation(self.input_path, self.workspace, ROOT)

    def evaluator_return(self, binding, ref, evaluator_id):
        context = read_json(self.workspace / binding["context"])
        profile = read_json(ref["path"])
        candidate = read_json(self.workspace / self.input["candidate"])
        review = read_json(ROOT / "templates/review.json")
        review.update(review_id=context["context_id"], task_id=context["task_id"], candidate_id=candidate["candidate_id"],
                      candidate_sha256_lf=candidate["content_sha256_lf"], context_id=context["context_id"],
                      evaluator_id=evaluator_id, profile={"id": profile["id"], "version": profile["version"]},
                      disposition="satisfactory", sources_used=[{"source_id": candidate["candidate_id"]}])
        for criterion in profile["criteria"]:
            review["coverage"]["assessed"].append(criterion["id"])
            review["scores"].append({"criterion_id": criterion["id"], "value": 2,
                                     "rationale": None, "finding_ids": []})
        return review

    def test_cli_prepares_two_profiles_and_review_validator_accepts_generated_context(self):
        for name in ("task.json", "candidate.json", "input-candidate.json"):
            path = self.work / name
            record = read_json(path)
            (record["target"] if name == "task.json" else record)["view"] = "Continuous view"
            write_json(path, record)
        self.input["directions"] = [{"text": "Keep the comparison’s scope.", "origin": "Author message"}]
        write_json(self.input_path, self.input)
        command = [sys.executable, "-B", str(ROOT / "tools/prepare_evaluation.py"), str(self.input_path)]
        result = subprocess.run(command, cwd=self.workspace, capture_output=True, check=True)
        cli_output = json.loads(result.stdout)
        prepared = read_json(self.workspace / cli_output["record"])
        self.assertEqual(len(prepared["assignments"]), 2)
        self.assertEqual(list(cli_output["launches"]), ["general-writing", "discussion-structure"])
        self.assertEqual(self.prepare(), prepared)
        self.assertEqual(prepare_evaluation(self.input_path, self.workspace, ROOT, check=True), prepared)
        check = subprocess.run(command + ["--check"], cwd=self.workspace, capture_output=True, check=True)
        self.assertEqual(json.loads(check.stdout), {"ready": True, "round": 1})
        for summary, profile_ref in zip(prepared["assignments"], prepared["profile_refs"]):
            brief = (self.workspace / summary["assignment"]).read_text(encoding="utf-8")
            context = read_json(self.workspace / summary["context"])
            self.assertIn("Development level: Statements, Continuous view\n", brief)
            self.assertIn("Include “## 5.1” and stop before “## 5.2”.", brief)
            self.assertIn("Author’s §5.1", brief)
            self.assertIn("> Keep the comparison’s scope.", brief)
            self.assertIn("Origin: Author message", brief)
            self.assertIn("Preservation: No preservation comparison is required.", brief)
            self.assertNotIn("Evidence support", brief)
            self.assertEqual(brief.count("Materials: results.md"), 1)
            self.assertIn("Read only these lines (inclusive): 1, 3.", brief)
            self.assertIn("read_evaluation_source.py", brief)
            self.assertEqual("Purpose notes" in brief, summary["profile"] == "discussion-structure")
            self.assertIn("Include “## Review” and continue to the end of the file.", brief)
            self.assertEqual(summary["assignment_sha256_lf"], text_digest(brief))
            self.assertFalse((self.workspace / summary["review"]).exists())

            path = self.workspace / summary["review"]
            write_json(path, self.evaluator_return(summary, profile_ref, "test-evaluator"))
            receipt = check_review(path, self.workspace / self.input["candidate"], profile_ref["path"],
                                   self.workspace / summary["context"], self.workspace, "test-evaluator")
            self.assertTrue(receipt["receipt_valid"])

    def test_removed_evidence_field_is_rejected(self):
        self.input["evidence"] = "Check the reported comparison against the Results."
        with self.assertRaisesRegex(AssignmentError, "no longer accepts evidence.*sources.*directions"):
            self.prepare()
        self.assertFalse((self.work / "evaluation-01-prepared.json").exists())

    def test_source_reader_checks_permissions_and_continues_a_long_line(self):
        long_line = "α" * 9000
        self.source.write_text(f"First line — α\nExcluded.\n{long_line}\n", encoding="utf-8")
        prepared = self.prepare()
        assignment = self.workspace / prepared["assignments"][0]["assignment"]
        command = [sys.executable, "-B", str(ROOT / "tools/read_evaluation_source.py"), str(assignment), "results"]
        result = subprocess.run(command, cwd=self.workspace, capture_output=True, check=True)
        self.assertIn("1: First line — α\n", result.stdout.decode("utf-8"))
        self.assertIn("Continue: python", result.stdout.decode("utf-8"))
        first, offset = read_chunk(assignment, self.workspace, "results")
        self.assertEqual(first, "1: First line — α\n")
        second, offset = read_chunk(assignment, self.workspace, "results", offset)
        self.assertEqual(len(second), 8000)
        third, offset = read_chunk(assignment, self.workspace, "results", offset)
        self.assertTrue(third.startswith("3: "))
        self.assertIsNone(offset)
        self.assertEqual(second[3:] + third[3:], long_line + "\n")
        with self.assertRaisesRegex(AssignmentError, "not uniquely permitted"):
            read_chunk(assignment, self.workspace, "annotations")
        self.source.write_bytes(b"Changed since preparation.\n")
        with self.assertRaisesRegex(AssignmentError, "Assigned source changed"):
            read_chunk(assignment, self.workspace, "results")

    def test_round_records_returns_and_builds_verbatim_author_report(self):
        prepared = self.prepare()
        task_path = self.workspace / self.input["task"]
        self.assertEqual(read_json(task_path)["status"], "preparing")
        command = [sys.executable, "-B", str(ROOT / "tools/evaluation_round.py"), prepared["record"]]

        def run(*args, ok=True):
            result = subprocess.run(command + list(args), cwd=self.workspace, capture_output=True)
            response = json.loads(result.stdout)
            self.assertEqual(result.returncode, 0 if ok else 1, response)
            self.assertIs(response["ok"], ok, response)
            return response

        evaluator_ids = ("worker-1", "worker-2")
        general, discussion = prepared["assignments"]
        run("dispatch", "--evaluator", f"general-writing={evaluator_ids[0]}",
            "--evaluator", f"discussion-structure={evaluator_ids[1]}")
        self.assertEqual(read_json(task_path)["evaluation"]["status"], "in_progress")
        self.assertIn("discussion-structure", read_json(self.work / "evaluation-01/dispatch.json")["evaluators"])

        review = self.evaluator_return(general, prepared["profile_refs"][0], evaluator_ids[0])
        rationale = "The claim’s scope is reversed.\n\nThe qualifier governs both bands — see the opening."
        criterion = review["scores"][0]["criterion_id"]
        review["scores"][0].update(value=0, rationale=rationale, finding_ids=["F1"])
        review["findings"] = [{"id": "F1", "criterion_ids": [criterion], "location": "Opening line",
                               "issue": "Scope reversal", "explanation": "Detailed finding for the full review only.",
                               "repair_size": "substantial", "origin": "uncertain", "repair": None,
                               "author_question": None,
                               "evidence": [{"source_id": review["candidate_id"], "location": "Opening line",
                                             "support": "Both bands are named there."}]}]
        review["disposition"] = "repair_needed"
        review_path = self.workspace / general["review"]
        reply = self.work / "general-writing-completion.md"
        completion = "Review saved — full findings are in the JSON.\n"
        reply.write_bytes(completion.encode("utf-8"))
        receive_args = ("receive", "--profile", "general-writing", "--completion-file",
                        reply.relative_to(self.workspace).as_posix())
        review_path.write_bytes(b"invalid JSON")
        run(*receive_args, ok=False)
        self.assertTrue(list((self.work / "evaluation-01").glob("failed-general-writing-*.json")))
        self.assertEqual(read_json(task_path)["evaluation"]["reviews"], [])
        corrected = review_path.with_name("corrected.json")
        review["record_version"] = "0.3"
        write_json(corrected, review)
        run(*receive_args, "--review", corrected.relative_to(self.workspace).as_posix(), ok=False)
        review["record_version"] = "0.4"
        write_json(corrected, review)
        receive_args += ("--review", corrected.relative_to(self.workspace).as_posix())
        receipt = run(*receive_args)
        self.assertEqual(read_json(self.workspace / receipt["receipt"])["completion"], completion)
        self.assertEqual(run(*receive_args)["receipt"], receipt["receipt"])
        self.assertEqual(len(read_json(task_path)["evaluation"]["reviews"]), 1)
        self.assertEqual(review_path.read_bytes(), b"invalid JSON")
        run("finish", ok=False)

        blocker = self.work / "blocker.md"
        blocker.write_bytes(b"Discussion evaluator has not returned yet.\n")
        partial = run("finish", "--blocker-file", blocker.relative_to(self.workspace).as_posix())
        self.assertEqual(partial["pending_profiles"], ["discussion-structure"])
        self.assertEqual(read_json(task_path)["progress"]["review_round"], 0)

        review = self.evaluator_return(discussion, prepared["profile_refs"][1], evaluator_ids[1])
        criterion = review["scores"].pop()["criterion_id"]
        review["coverage"]["assessed"].remove(criterion)
        needed, reason = "The author’s comparison.", "The source excerpt omits both conditions."
        review["coverage"]["not_assessed"] = [{"criterion_id": criterion, "reason": reason}]
        review["unavailable_evidence"] = [{"criterion_ids": [criterion], "needed": needed, "reason": reason}]
        review["disposition"] = "insufficient_context"
        write_json(self.workspace / discussion["review"], review)
        reply = self.work / "discussion-completion.md"
        reply.write_bytes(b"Review saved with an evidence gap.\n")
        run("receive", "--profile", "discussion-structure", "--completion-file",
            reply.relative_to(self.workspace).as_posix())
        final = run("finish")
        self.assertEqual(final["outcome"], "incomplete")
        self.assertEqual(final["pending_profiles"], [])
        self.assertEqual(run("finish"), final)
        task = read_json(task_path)
        self.assertEqual(task["progress"]["review_round"], 1)
        self.assertEqual(task["status"], "waiting for context")
        report = (self.workspace / final["report"]).read_text(encoding="utf-8")
        self.assertIn("[Reviewed text]", report)
        self.assertIn("(0/2)**\n\n" + rationale, report)
        self.assertNotIn(needed, report)
        self.assertNotIn(reason, report)
        self.assertNotIn("Detailed finding", report)
        self.assertNotIn("2/2", report)

    def test_single_view_uses_prose_lines_or_whole_bullets(self):
        self.input["profiles"] = self.input["profiles"][:1]
        self.input["sources"] = []
        cases = [
            ("prose", "Opening.\n\nAssess this paragraph.\n\nClosing.\n", {"lines": [[3, 3]]}, "Read only these lines (inclusive): 3."),
            ("bullets", "- Main result\n- Qualification\n", {"whole_file": True}, "Whole file."),
        ]
        for number, (level, text, boundary, expected) in enumerate(cases, 1):
            with self.subTest(level=level):
                self.bind(text, level, None)
                task_path = self.workspace / self.input["task"]
                task = read_json(task_path)
                task["progress"]["review_round"] = number - 1
                write_json(task_path, task)
                self.input["round"] = number
                self.input["target"]["boundary"] = boundary
                prepared = self.prepare()
                brief = (self.workspace / prepared["assignments"][0]["assignment"]).read_text(encoding="utf-8")
                self.assertIn(f"Development level: {level.capitalize()}\n", brief)
                self.assertIn(f"Passage: {expected}\n", brief)

    def test_bad_boundary_blocks_preparation_and_changed_evidence_blocks_dispatch(self):
        self.input["sources"][0]["boundary"] = {"lines": [[1, 10]]}
        with self.assertRaisesRegex(AssignmentError, "invalid or overlapping line ranges"):
            self.prepare()
        self.assertFalse((self.work / "contexts").exists())
        self.input["sources"][0]["boundary"] = {"lines": [[1, 1]]}
        prepared = self.prepare()
        path = self.workspace / prepared["assignments"][0]["context"]
        original = path.read_bytes()
        self.source.write_bytes(b"Changed result.\n")
        with self.assertRaisesRegex(AssignmentError, "changed round artifact"):
            prepare_evaluation(self.input_path, self.workspace, ROOT, check=True)
        self.assertEqual(path.read_bytes(), original)

    def test_second_round_binds_writer_output_comparison_and_current_section(self):
        writer_result = self.work / "paragraph-v02.md"
        writer_result.write_bytes(b"Revised paragraph.\n")
        current = self.work / "current-section-v02.md"
        current.write_bytes(b"Earlier paragraph.\n\nRevised paragraph.\n\nLater paragraph.\n")
        task_path = self.workspace / self.input["task"]
        task = read_json(task_path)
        task["progress"].update(review_round=1, candidate_id="section-5-v02")
        write_json(task_path, task)
        candidate_path = self.workspace / self.input["candidate"]
        candidate = read_json(candidate_path)
        candidate.update(candidate_id="section-5-v02", origin="writer_output",
                         path=writer_result.relative_to(self.workspace).as_posix(),
                         content_sha256_lf=text_digest("Revised paragraph.\n"))
        write_json(candidate_path, candidate)
        whole_file = {"whole_file": True}
        self.input.update(
            round=2, target={"title": "Paragraph 1", "boundary": whole_file},
            current_section={"file": current.relative_to(self.workspace).as_posix(), "boundary": whole_file},
            comparison={"file": self.target_path.relative_to(self.workspace).as_posix(),
                        "boundary": {"start": "## 5.1", "before": "## 5.2"},
                        "preservation": True, "purpose": "Compare the original scientific claim."})

        for item in self.prepare()["assignments"]:
            context = read_json(self.workspace / item["context"])
            self.assertEqual(context["candidate_id"], "section-5-v02")
            brief = (self.workspace / item["assignment"]).read_text(encoding="utf-8")
            self.assertIn("File: Work: paragraph-v02.md", brief)
            self.assertIn("Development level: Statements, Continuous view\n", brief)
            self.assertIn("current-section | Current section. Assess the target passage in place.", brief)
            self.assertIn("Preservation: Assess against the original for comparison.", brief)
