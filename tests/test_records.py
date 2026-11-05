"""Regression checks for UTF-8 record updates and saved editing markers."""
import copy
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import records
from assignment import AssignmentError, text_digest


class RecordChecks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="records-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.heading = "# Section 2 \u2014 \u03b1 and \u03b2"
        self.text = self.heading + "\n\nEditable statement.\n\n# Following section\nProtected text.\n"
        self.snapshot = self.root / "input.md"
        self.snapshot.write_bytes(self.text.encode("utf-8"))
        self.task = self.root / "task.json"
        self.input = self.root / "input-candidate.json"
        self.value = {"record_type": "task", "task_id": "t1", "status": "preparing",
                      "target": {"source_id": "section-2", "editable_spans": [{"start": self.heading, "end": "# Following section"}],
                                 "protected_spans": [{"start": "# Following section", "end": None}]}}
        self.binding = {"record_type": "candidate", "task_id": "t1", "origin": "input_snapshot",
                        "source_id": "section-2", "path": "input.md", "content_sha256_lf": text_digest(self.text)}
        records.write_json(self.task, self.value)
        records.write_json(self.input, self.binding)

    def test_unicode_markers_survive_status_updates(self):
        for status in ("writing", "awaiting evaluation"):
            value = records.read_json(self.task)
            value["status"] = status
            records.write_json(self.task, value)
            result = records.check_task(self.task, self.input, self.root)
            self.assertTrue(result["task_markers_valid"])
            self.assertEqual(records.read_json(self.task)["target"]["editable_spans"][0]["start"], self.heading)
            self.assertIn(self.heading.encode("utf-8"), self.task.read_bytes())
        self.assertEqual(self.snapshot.read_bytes(), self.text.encode("utf-8"))

    def test_corrupted_marker_is_rejected_without_repair(self):
        value = records.read_json(self.task)
        marker = self.heading
        for _ in range(2):
            marker = marker.encode("utf-8").decode("cp1251")
        value["target"]["editable_spans"][0]["start"] = marker
        records.write_json(self.task, value)
        before = self.task.read_bytes()
        with self.assertRaisesRegex(AssignmentError, "start marker must occur exactly once"):
            records.check_task(self.task, self.input, self.root)
        self.assertEqual(self.task.read_bytes(), before)
        self.assertEqual(self.snapshot.read_bytes(), self.text.encode("utf-8"))

    def test_binding_and_span_errors_are_rejected(self):
        cases = []
        bad = copy.deepcopy(self.value)
        bad["target"]["source_id"] = "different-source"
        cases.append((bad, "differs from the bound input"))
        bad = copy.deepcopy(self.value)
        bad["target"]["editable_spans"][0]["end"] = "missing end"
        cases.append((bad, "end marker must occur exactly once"))
        bad = copy.deepcopy(self.value)
        bad["target"]["editable_spans"][0]["end"] = None
        cases.append((bad, "overlap"))
        for value, message in cases:
            records.write_json(self.task, value)
            with self.subTest(message=message), self.assertRaisesRegex(AssignmentError, message):
                records.check_task(self.task, self.input, self.root)
        records.write_json(self.task, self.value)
        self.snapshot.write_bytes((self.text + "Changed.\n").encode("utf-8"))
        with self.assertRaisesRegex(AssignmentError, "identity has changed"):
            records.check_task(self.task, self.input, self.root)


if __name__ == "__main__":
    unittest.main()
