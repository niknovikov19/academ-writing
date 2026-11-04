"""Fixture integrity and portability checks; not main-agent behavior tests."""
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import stage1


class Stage1Fixtures(unittest.TestCase):
    def setUp(self):
        scratch = stage1.ROOT / "tests" / ".workspaces"
        scratch.mkdir(exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(prefix="fixture-check-", dir=str(scratch))
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.fixtures = self.root / "tests" / "fixtures"
        self.cases = self.root / "tests" / "cases"
        shutil.copytree(stage1.FIXTURES, self.fixtures)
        shutil.copytree(stage1.CASES, self.cases)
        shutil.copytree(stage1.ROOT / "templates", self.root / "templates")

    def check_copy(self):
        with patch.object(stage1, "ROOT", self.root):
            return stage1.check(self.fixtures, self.cases)

    def test_portable_without_full_archive(self):
        self.assertFalse((self.root / "_old").exists())
        result = self.check_copy()
        self.assertEqual(result["source_excerpts"], 14)
        self.assertEqual(result["cases"], 2)
        self.assertEqual(result["management_cases_executed"], 0)
        self.assertFalse(result["archive_verified"])
        self.assertEqual(len(result["optional_resources"]), 3)

    def test_changed_snapshot_is_rejected(self):
        source = self.fixtures / "sources" / "s3-v3.md"
        source.write_bytes(source.read_bytes() + b"Changed scientific qualification.\n")
        with self.assertRaisesRegex(ValueError, "Fixture digest mismatch"):
            self.check_copy()

    def test_line_ending_conversion_keeps_content_identity(self):
        source = self.fixtures / "sources" / "s3-v3.md"
        source.write_bytes(stage1.text(source).replace("\n", "\r\n").encode("utf-8"))
        self.check_copy()

    def test_wrong_candidate_binding_is_rejected(self):
        path = self.cases / "T01" / "input-candidate.json"
        record = stage1.read_json(path)
        record["source_id"] = "s3-v4"
        stage1.write_json(path, record)
        with self.assertRaisesRegex(ValueError, "candidate binding mismatch"):
            self.check_copy()

    def test_corrupt_protected_span_is_rejected(self):
        path = self.cases / "T01" / "protected-spans.json"
        record = stage1.read_json(path)
        record[0]["sha256_lf"] = "0" * 64
        stage1.write_json(path, record)
        with self.assertRaisesRegex(ValueError, "Protected span identity mismatch"):
            self.check_copy()

    def test_overlapping_scope_is_rejected(self):
        for name in ("case.json", "reference-task.json"):
            path = self.cases / "T01" / name
            record = stage1.read_json(path)
            record["target"]["editable_spans"] = [record["target"]["protected_spans"][0]]
            stage1.write_json(path, record)
        with self.assertRaisesRegex(ValueError, "spans overlap"):
            self.check_copy()

    def test_unsupported_decision_quote_is_rejected(self):
        path = self.fixtures / "decisions.json"
        record = stage1.read_json(path)
        record[0]["provenance"]["quote"] = "A claim absent from its source."
        stage1.write_json(path, record)
        with self.assertRaisesRegex(ValueError, "Decision quote"):
            self.check_copy()

    def test_decision_provenance_must_be_available_to_case(self):
        case_path = self.cases / "T06" / "case.json"
        case = stage1.read_json(case_path)
        case["source_ids"].remove("s2-edit-record")
        stage1.write_json(case_path, case)
        task_path = self.cases / "T06" / "reference-task.json"
        task = stage1.read_json(task_path)
        task["authority"]["source_ids"] = case["source_ids"]
        stage1.write_json(task_path, task)
        with self.assertRaisesRegex(ValueError, "Decision provenance not available"):
            self.check_copy()

    def test_map_has_no_unregistered_fallback(self):
        path_map = stage1.read_json(self.fixtures / "path-map.json")
        mapped = stage1.resolve_link(path_map, path_map["original_root"] + "work_notes/plan_4_4_section_3_statements_3.md#continuous-view")
        self.assertIn("s3-v3", mapped["source_ids"])
        self.assertEqual(mapped["fragment"], "continuous-view")
        self.assertIn("Selected excerpts only", mapped["coverage"])
        for link in ("work_notes/unknown.md", "../outside.md", "https://example.com/paper"):
            with self.assertRaisesRegex(ValueError, "Unregistered archive link"):
                stage1.resolve_link(path_map, link)

    def test_ambiguous_excerpt_boundary_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exactly once"):
            stage1.extract("Heading\nFirst\nHeading\nSecond\n", {"start": "Heading\n", "end": None})

    def test_workspace_separates_manager_input_and_control(self):
        with patch.object(stage1, "ROOT", self.root):
            output = stage1.materialize("review", self.fixtures, self.cases)
            for case_id in ("T01", "T06"):
                case_root = output / case_id
                self.assertTrue((case_root / "manager" / "request.md").is_file())
                self.assertTrue((case_root / "control" / "reference-task.json").is_file())
                self.assertEqual(list((case_root / "workers").iterdir()), [])
                manager_names = {p.name for p in (case_root / "manager").rglob("*")}
                self.assertTrue({"case.json", "reference-task.json", "input-candidate.json", "protected-spans.json"}.isdisjoint(manager_names))
                registry = stage1.read_json(case_root / "manager" / "manuscript" / "registry.json")
                for entry in registry["sources"]:
                    self.assertEqual(stage1.digest(stage1.text(case_root / "manager" / "manuscript" / entry["path"])), entry["sha256_lf"])
            with self.assertRaisesRegex(ValueError, "overwrite"):
                stage1.materialize("review", self.fixtures, self.cases)
            with self.assertRaisesRegex(ValueError, "escapes"):
                stage1.materialize("../outside", self.fixtures, self.cases)


if __name__ == "__main__":
    unittest.main()
