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



class ViewAssemblyChecks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="assemble-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.work = self.root / "work/t1"
        (self.work / "contexts").mkdir(parents=True)
        self.task = self.work / "task.json"
        self.input = self.work / "input-candidate.json"
        self.candidate = self.work / "candidate.json"
        self.snapshot = self.work / "snapshot.md"
        self.revision = self.work / "paragraph.md"
        self.destination = self.work / "contexts/current.md"
        self.label = "**P2: Target**"
        self.next_label = "**P3: Following**"
        self.prefix = "## Continuous view\r\n\r\n**P1: Preceding**\r\n\r\n1. Preceding \u03b1.\r\n\r\n".encode("utf-8")
        self.old_paragraph = b"**P2: Target**\r\n\r\n1. Original statement."
        self.separator = b"\r\n \t\r\n"
        self.suffix = b"**P3: Following**\r\n\r\n1. Following statement.\r\n\r\n"
        self.annotations = b"## Annotated view\r\n\r\n**P2: Target**\r\n\r\nAnnotations for context.\r\n"
        self.save_snapshot(b"# Statement plan\r\n\r\n" + self.prefix + self.old_paragraph
                           + self.separator + self.suffix + self.annotations)
        self.new_paragraph = "**P2: Target**\n\n1. Revised \u03b2.".encode("utf-8")
        self.save_revision(self.new_paragraph + b"\n\n")
        records.write_json(self.task, {
            "record_type": "task", "task_id": "t1", "output_level": "statements",
            "target": {"source_id": "section", "view": "continuous",
                       "editable_spans": [{"start": "1. Original statement.", "end": self.next_label}],
                       "protected_spans": [{"start": self.next_label, "end": None}]},
            "progress": {"candidate_id": "c1"},
        })

    def save_snapshot(self, content):
        self.snapshot.write_bytes(content)
        records.write_json(self.input, {
            "record_type": "candidate", "task_id": "t1", "origin": "input_snapshot",
            "source_id": "section", "path": "work/t1/snapshot.md",
            "content_sha256_lf": text_digest(content.decode("utf-8")),
        })

    def save_revision(self, content):
        self.revision.write_bytes(content)
        records.write_json(self.candidate, {
            "record_type": "candidate", "task_id": "t1", "candidate_id": "c1", "origin": "writer_output",
            "source_id": "section", "view": "continuous", "level": "statements",
            "path": "work/t1/paragraph.md", "content_sha256_lf": text_digest(content.decode("utf-8")),
        })

    def assemble(self, **overrides):
        options = {
            "view_start": "## Continuous view", "view_end": "## Annotated view",
            "paragraph_start": self.label, "paragraph_end": self.next_label,
            "output": "work/t1/contexts/current.md",
        }
        options.update(overrides)
        return records.assemble_view(self.task, self.input, self.candidate, self.root, **options)

    def test_inserts_one_paragraph_and_keeps_surrounding_bytes(self):
        snapshot = self.snapshot.read_bytes()
        revision = self.revision.read_bytes()
        result = self.assemble()
        expected = self.prefix + self.new_paragraph + self.separator + self.suffix
        self.assertEqual(self.destination.read_bytes(), expected)
        self.assertEqual(result["content_sha256_lf"], text_digest(expected.decode("utf-8")))
        self.assertEqual(result["path"], "work/t1/contexts/current.md")
        self.assertEqual(result["candidate_id"], "c1")
        self.assertEqual(self.snapshot.read_bytes(), snapshot)
        self.assertEqual(self.revision.read_bytes(), revision)

    def test_accepts_last_paragraph_of_single_view(self):
        self.save_snapshot(self.prefix + self.old_paragraph)
        task = records.read_json(self.task)
        task["target"]["editable_spans"][0]["end"] = None
        task["target"]["protected_spans"] = []
        records.write_json(self.task, task)
        self.assemble(view_end=None, paragraph_end=None)
        self.assertEqual(self.destination.read_bytes(), self.prefix + self.new_paragraph)

    def test_rejects_missing_duplicate_or_crossed_boundaries(self):
        for overrides, message in [
            ({"paragraph_start": "**Absent**"}, "must occur exactly once"),
            ({"view_end": None}, "next section or Annotated view boundary"),
            ({"paragraph_end": None}, "another heading"),
        ]:
            with self.subTest(overrides=overrides), self.assertRaisesRegex(AssignmentError, message):
                self.assemble(**overrides)
        self.save_snapshot(self.snapshot.read_bytes().replace(self.suffix, self.suffix + b"**P2: Target**\r\n"))
        with self.assertRaisesRegex(AssignmentError, "Paragraph start.*must occur exactly once"):
            self.assemble()
        self.assertFalse(self.destination.exists())

    def test_rejects_changed_inputs_and_wrong_target(self):
        snapshot = self.snapshot.read_bytes()
        self.snapshot.write_bytes(snapshot + b"Changed.")
        with self.assertRaisesRegex(AssignmentError, "Input snapshot identity has changed"):
            self.assemble()
        self.snapshot.write_bytes(snapshot)
        self.revision.write_bytes(self.new_paragraph + b"Changed.")
        with self.assertRaisesRegex(AssignmentError, "Writer candidate identity has changed"):
            self.assemble()
        self.save_revision(b"**Wrong paragraph**\n\n1. Revised.")
        with self.assertRaisesRegex(AssignmentError, "selected paragraph and its label"):
            self.assemble()
        self.assertFalse(self.destination.exists())

    def test_rejects_occupied_or_outside_destination(self):
        self.destination.write_bytes(b"Existing.")
        with self.assertRaises(FileExistsError):
            self.assemble()
        self.assertEqual(self.destination.read_bytes(), b"Existing.")
        with self.assertRaisesRegex(AssignmentError, "inside the task's contexts folder"):
            self.assemble(output="work/t1/paragraph.md")
        self.assertEqual(self.revision.read_bytes(), self.new_paragraph + b"\n\n")

if __name__ == "__main__":
    unittest.main()
