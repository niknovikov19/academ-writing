"""Mechanical assignment checks; no live writing or scientific evaluation."""
import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import assignment


class AssignmentChecks(unittest.TestCase):
    def setUp(self):
        scratch = ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="assignment-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shutil.copytree(ROOT / "instructions", self.root / "instructions")
        (self.root / "text.md").write_text("# Section 2\n\nTarget text.\n", encoding="utf-8")
        self.record = {"record_version": "0.3", "folders": {"materials": ".", "work": "task"}, "work": {"request": "Clarify Section 2.", "development_level": "statements"},
                       "target": {"path": "text.md", "location": "# Section 2"},
                       "boundaries": {"may_change": ["Wording in Section 2."], "must_stay": ["Scientific content."]},
                       "materials": [{"origin": "common instructions", "links": [
                           {"path": p, "location": None, "note": "Read the shared instruction."}
                           for p in assignment.load(assignment.REQUIREMENTS)["mandatory_instructions"]], "notes": []},
                           {"origin": "manuscript context", "links": [], "notes": []}],
                       "output": {"deliverable": "Revised statements and consulted sources.", "destination": "candidate.md", "mode": "separate_candidate"},
                       "issues": []}
        self.path = self.root / "task/context/writer-assignment.json"
        self.path.parent.mkdir(parents=True)

    def save(self):
        self.path.write_text(json.dumps(self.record), encoding="utf-8")

    def test_round_trip_links_and_no_management_metadata(self):
        self.save()
        assignment.process("build", self.path, self.root)
        result = assignment.process("check", self.path, self.root)
        self.assertFalse(result["handoff_blocked"])
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertIn("`Materials: text.md`", value)
        self.assertIn("`Work: candidate.md`", value)
        self.assertNotIn("../", value)
        self.assertIn("Materials folder:", value)
        self.assertIn("Working folder:", value)
        self.assertIn("## Unresolved gaps or conflicts\n\nNone.", value)
        self.assertNotIn("record_version", value)
        self.assertEqual(sum(line.startswith("## ") for line in value.splitlines()), 6)

    def test_every_required_part_is_independent_of_assignment(self):
        for part in ("work", "target", "boundaries", "materials", "output", "issues"):
            broken = copy.deepcopy(self.record)
            del broken[part]
            with self.subTest(part=part), self.assertRaises(assignment.AssignmentError):
                assignment.validate(broken, self.root)

    def test_missing_core_cannot_be_self_approved(self):
        self.record["materials"][0]["links"].pop()
        with self.assertRaisesRegex(assignment.AssignmentError, "mandatory instruction"):
            assignment.validate(self.record, self.root)

    def test_missing_file_or_location_blocks(self):
        (self.root / "instructions/writing/meaning.md").unlink()
        with self.assertRaisesRegex(assignment.AssignmentError, "Missing reference"):
            assignment.validate(self.record, self.root)
        self.record["target"]["location"] = "Absent heading"
        with self.assertRaisesRegex(assignment.AssignmentError, "Location absent"):
            assignment.validate(self.record, self.root)

    def test_stale_brief_and_changed_assignment_block(self):
        self.save()
        assignment.process("build", self.path, self.root)
        self.path.with_name("assignment.md").write_text("Hand-edited.", encoding="utf-8")
        with self.assertRaisesRegex(assignment.AssignmentError, "stale"):
            assignment.process("check", self.path, self.root)
        assignment.process("build", self.path, self.root)
        self.record["work"]["request"] = "A changed request."
        self.save()
        with self.assertRaisesRegex(assignment.AssignmentError, "stale"):
            assignment.process("check", self.path, self.root)

    def test_blocked_draft_renders_but_cannot_pass_handoff(self):
        self.record["issues"] = [{"description": "Unresolved scientific conflict.", "blocks_work": True}]
        self.save()
        self.assertTrue(assignment.process("build", self.path, self.root)["handoff_blocked"])
        with self.assertRaisesRegex(assignment.AssignmentError, "Handoff blocked"):
            assignment.process("check", self.path, self.root)

    def test_paths_and_outputs_do_not_overwrite_sources(self):
        for destination in ("../outside.md", "text.md", "instructions/writing/meaning.md"):
            broken = copy.deepcopy(self.record)
            broken["folders"]["work"] = "."
            broken["output"]["destination"] = destination
            with self.subTest(destination=destination), self.assertRaises(assignment.AssignmentError):
                assignment.validate(broken, self.root)
        self.record["output"]["destination"] = "context/assignment.md"
        self.save()
        with self.assertRaisesRegex(assignment.AssignmentError, "collides"):
            assignment.process("build", self.path, self.root)

    def test_origin_groups_keep_local_notes_separate(self):
        note = {"text": "Preserve my chosen wording.", "provenance": "Current author request."}
        self.record["materials"][1]["notes"] = [note]
        with self.assertRaisesRegex(assignment.AssignmentError, "linked, not pasted"):
            assignment.validate(self.record, self.root)
        self.record["materials"][1]["notes"] = []
        self.record["materials"].append({"origin": "local conversation", "links": [], "notes": [note]})
        assignment.validate(self.record, self.root)

    def test_malformed_shapes_and_duplicate_json_keys_rejected(self):
        for value in (None, [], {"work": "done"}):
            with self.subTest(value=value), self.assertRaises(assignment.AssignmentError):
                assignment.validate(value, self.root)
        self.path.write_text('{"issues": [], "issues": []}', encoding="utf-8")
        with self.assertRaisesRegex(assignment.AssignmentError, "Duplicate"):
            assignment.load(self.path)


    def test_declared_materials_and_work_folders_resolve_separately(self):
        materials = self.root / "materials"
        materials.mkdir()
        shutil.move(str(self.root / "instructions"), str(materials / "instructions"))
        shutil.move(str(self.root / "text.md"), str(materials / "text.md"))
        self.record["folders"]["materials"] = "materials"
        self.save()
        assignment.process("build", self.path, self.root)
        assignment.process("check", self.path, self.root)
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertIn(materials.as_posix(), value)
        self.assertIn((self.root / "task").as_posix(), value)
        self.assertIn("`Materials: text.md`", value)
        self.assertNotIn("../", value)
        for bad in ("../outside", "missing"):
            self.record["folders"]["materials"] = bad
            with self.subTest(folder=bad), self.assertRaises(assignment.AssignmentError):
                assignment.validate(self.record, self.root)



if __name__ == "__main__":
    unittest.main()
