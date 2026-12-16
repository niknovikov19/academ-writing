"""Mechanical assignment checks; no live writing or scientific evaluation."""
import copy
import hashlib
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
        archived = ROOT / "_legacy/shared-writing-instructions-refactor/writing"
        for name in ("priorities.md", "flow.md", "meaning.md"):
            shutil.copyfile(archived / name, self.root / "instructions/writing" / name)
        (self.root / "text.md").write_text("# Section 2\n\nTarget text.\n", encoding="utf-8")
        self.record = {"record_version": "0.4", "folders": {"materials": ".", "work": "task"}, "work": {"request": "Clarify Section 2.", "development_level": "statements"},
                       "target": {"title": "Section 2 statements", "path": "text.md", "location": "# Section 2"},
                       "boundaries": {"may_change": ["Wording in Section 2."], "must_stay": ["Scientific content."]},
                       "materials": {
                           "common_instructions": [
                               {"title": "Shared instruction " + str(i), "path": p.replace("flow-and-expression.md", "priorities.md"), "location": None}
                               for i, p in enumerate(assignment.load(assignment.REQUIREMENTS)["mandatory_instructions"])],
                           "manuscript_context": {"start_here": [
                               {"title": "Section 2 context", "path": "text.md", "location": "# Section 2", "pointer": "Opening passage."}],
                               "consult_as_needed": []},
                           "local_conversation": {"links": [], "notes": []}},
                       "output": {"deliverable": "Revised Section 2 statements.", "destination": "candidate.md", "mode": "separate_candidate",
                                  "report": copy.deepcopy(assignment.load(assignment.REQUIREMENTS)["report"])},
                       "management": {"issues": []}}
        self.path = self.root / "task/context/writer-assignment.json"
        self.path.parent.mkdir(parents=True)
        self.record["materials"]["common_instructions"].append({
            "title": "Scientific meaning", "path": "instructions/writing/meaning.md", "location": None,
        })

    def save(self):
        self.path.write_text(json.dumps(self.record), encoding="utf-8")

    def test_revision_targets_existing_work_candidate_without_overwriting_it(self):
        self.record['record_version'] = '0.7'
        self.record['folders']['workflow'] = '.'
        del self.record['output']['mode']
        self.record['target'] = {'folder': 'Work', 'title': 'Current candidate',
                                 'path': 'candidate-v1.md', 'location': '# Section 2'}
        candidate = self.root / 'task/candidate-v1.md'
        original = b'# Section 2\n\nFirst candidate.\n'
        candidate.write_bytes(original)
        self.save()
        assignment.process('build', self.path, self.root)
        assignment.process('check', self.path, self.root)
        self.assertIn('File (inside Work): `candidate-v1.md`',
                      self.path.with_name('assignment.md').read_text(encoding='utf-8'))
        (self.root / 'task/candidate.md').write_text('Revised candidate.\n', encoding='utf-8')
        assignment.process('check-return', self.path, self.root)
        self.assertEqual(candidate.read_bytes(), original)
        self.record['output']['destination'] = 'candidate-v1.md'
        with self.assertRaisesRegex(assignment.AssignmentError, 'overwrite'):
            assignment.validate(self.record, self.root)
        with self.assertRaisesRegex(assignment.AssignmentError, 'overwrite'):
            assignment.validate(self.record, self.root, returned=True)
        self.record['output']['destination'] = 'new.md'
        self.record['target']['path'] = '../text.md'
        with self.assertRaisesRegex(assignment.AssignmentError, 'traversal'):
            assignment.validate(self.record, self.root)
        self.record['target']['path'] = 'candidate-v1.md'
        self.record['target']['folder'] = 'Workflow'
        with self.assertRaisesRegex(assignment.AssignmentError, 'Materials or Work'):
            assignment.validate(self.record, self.root)

    def test_external_materials_and_separate_workflow(self):
        project = self.root / 'paper-project'
        project.mkdir()
        shutil.copyfile(self.root / 'text.md', project / 'text.md')
        workspace = self.root / 'runtime'
        (workspace / 'workflow').mkdir(parents=True)
        shutil.copytree(self.root / 'instructions', workspace / 'workflow/instructions')
        (workspace / 'work/task/context').mkdir(parents=True)
        self.record['record_version'] = '0.5'
        self.record['folders'] = {'materials': project.as_posix(), 'workflow': 'workflow', 'work': 'work/task'}
        self.path = workspace / 'work/task/context/writer-assignment.json'
        self.save()
        assignment.process('build', self.path, workspace)
        assignment.process('check', self.path, workspace)
        brief = self.path.with_name('assignment.md').read_text(encoding='utf-8')
        self.assertIn('Workflow: instructions/', brief)
        self.assertIn('Materials: text.md', brief)
        self.record['target']['path'] = '../text.md'
        with self.assertRaisesRegex(assignment.AssignmentError, 'traversal'):
            assignment.validate(self.record, workspace)
        self.record['target']['path'] = 'text.md'
        self.record['folders']['work'] = project.as_posix()
        with self.assertRaises(assignment.AssignmentError):
            assignment.validate(self.record, workspace)

    def test_shared_external_workflow_is_used_in_place(self):
        project = self.root / 'paper-project'
        project.mkdir()
        shutil.copyfile(self.root / 'text.md', project / 'text.md')
        workflow = self.root / 'shared-workflow'
        shutil.copytree(self.root / 'instructions', workflow / 'instructions')
        workspace = self.root / 'runtime'
        (workspace / 'work/task/context').mkdir(parents=True)
        self.record['record_version'] = '0.5'
        self.record['folders'] = {'materials': project.as_posix(),
                                  'workflow': workflow.as_posix(), 'work': 'work/task'}
        self.path = workspace / 'work/task/context/writer-assignment.json'
        self.save()
        assignment.process('build', self.path, workspace)
        assignment.process('check', self.path, workspace)
        self.assertFalse((workspace / 'workflow').exists())
        self.assertIn(workflow.as_posix(), self.path.with_name('assignment.md').read_text(encoding='utf-8'))
        (workflow / 'instructions/writing/meaning.md').unlink()
        with self.assertRaisesRegex(assignment.AssignmentError, 'Missing reference'):
            assignment.validate(self.record, workspace)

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
        self.assertNotIn("Unresolved gaps or conflicts", value)
        self.assertNotIn("management", value)
        self.assertNotIn("record_version", value)
        self.assertEqual([line for line in value.splitlines() if line.startswith("## ")], [
            "## Text to revise", "## Requested work", "## What may change / what must stay",
            "## Expected output", "## Instructions and context"])
        self.assertIn("#### Start here", value)
        self.assertIn("#### Consult as needed", value)

    def test_every_required_part_is_independent_of_assignment(self):
        for part in ("work", "target", "boundaries", "materials", "output", "management"):
            broken = copy.deepcopy(self.record)
            del broken[part]
            with self.subTest(part=part), self.assertRaises(assignment.AssignmentError):
                assignment.validate(broken, self.root)

    def test_missing_core_cannot_be_self_approved(self):
        self.record["materials"]["common_instructions"].pop(0)
        with self.assertRaisesRegex(assignment.AssignmentError, "mandatory instruction"):
            assignment.validate(self.record, self.root)

    def test_topic_guides_can_vary_with_the_assignment(self):
        self.record["materials"]["common_instructions"][-1] = {
            "title": "Argument flow", "path": "instructions/writing/flow.md",
            "location": None,
        }
        self.save()
        assignment.process("build", self.path, self.root)
        brief = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertIn("instructions/writing/flow.md", brief)
        self.assertNotIn("instructions/writing/meaning.md", brief)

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
        self.record["management"]["issues"] = [{"description": "Unresolved scientific conflict.", "blocks_work": True}]
        self.save()
        self.assertTrue(assignment.process("build", self.path, self.root)["handoff_blocked"])
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertNotIn("Unresolved scientific conflict", value)
        self.assertNotIn("Unresolved gaps or conflicts", value)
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
        note = {"text": "Use the author's preferred spelling.", "provenance": "Current author dialogue.", "at": "work"}
        self.record["materials"]["manuscript_context"]["notes"] = [note]
        with self.assertRaisesRegex(assignment.AssignmentError, "Manuscript reading groups requires exactly"):
            assignment.validate(self.record, self.root)
        del self.record["materials"]["manuscript_context"]["notes"]
        self.record["materials"]["local_conversation"]["notes"] = [note]
        self.save()
        assignment.process("build", self.path, self.root)
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertLess(value.index(note["text"]), value.index("## What may change"))
        self.assertGreater(value.index(note["text"]), value.index("## Requested work"))
        self.assertIn(note["provenance"], value)
        note["at"] = "unknown"
        with self.assertRaisesRegex(assignment.AssignmentError, "placement"):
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

    def test_common_links_cannot_carry_descriptions(self):
        for field in ("note", "pointer", "description"):
            broken = copy.deepcopy(self.record)
            broken["materials"]["common_instructions"][0][field] = "Main-agent summary."
            with self.subTest(field=field), self.assertRaisesRegex(assignment.AssignmentError, "requires exactly"):
                assignment.validate(broken, self.root)
        self.record["materials"]["common_instructions"][0]["title"] = ""
        with self.assertRaisesRegex(assignment.AssignmentError, "title"):
            assignment.validate(self.record, self.root)

    def test_manuscript_groups_and_short_pointers_remain_distinct(self):
        reference = {"title": "Supporting result", "path": "text.md", "location": None,
                     "pointer": "Check the stated comparison."}
        self.record["materials"]["manuscript_context"]["consult_as_needed"] = [reference]
        self.save()
        assignment.process("build", self.path, self.root)
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertLess(value.index("Opening passage."), value.index("#### Consult as needed"))
        self.assertGreater(value.index(reference["pointer"]), value.index("#### Consult as needed"))
        self.assertIn("do not restrict access", value)
        del self.record["materials"]["manuscript_context"]["start_here"]
        with self.assertRaisesRegex(assignment.AssignmentError, "reading groups"):
            assignment.validate(self.record, self.root)

    def test_manuscript_limitation_stays_beside_its_source(self):
        item = self.record["materials"]["manuscript_context"]["start_here"][0]
        item["pointer"] = "Derived extract; original figure is unavailable."
        self.record["management"]["issues"] = [{"description": "Internal extraction readiness record.", "blocks_work": False}]
        self.save()
        assignment.process("build", self.path, self.root)
        assignment.process("check", self.path, self.root)
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        reference_line = next(line for line in value.splitlines() if item["pointer"] in line)
        self.assertIn(item["title"], reference_line)
        self.assertNotIn("Internal extraction readiness record", value)

    def test_report_separation_is_required(self):
        for report in (None, {"delivery": "inside_candidate", "contents": ["consulted_sources", "consequential_notes"]},
                       {"delivery": "return_to_main_agent", "contents": []}):
            self.record["output"]["report"] = report
            with self.subTest(report=report), self.assertRaisesRegex(assignment.AssignmentError, "separate"):
                assignment.validate(self.record, self.root)
        self.record["output"]["report"] = copy.deepcopy(assignment.load(assignment.REQUIREMENTS)["report"])
        self.save()
        assignment.process("build", self.path, self.root)
        value = self.path.with_name("assignment.md").read_text(encoding="utf-8")
        self.assertIn("Candidate file: revised manuscript text only.", value)
        self.assertIn("separately to the main agent", value)

    def test_management_gate_cannot_be_omitted_or_replaced_by_writer_note(self):
        self.record["materials"]["local_conversation"]["notes"] = [
            {"text": "Work can proceed.", "provenance": "Current author dialogue.", "at": "work"}]
        del self.record["management"]
        with self.assertRaisesRegex(assignment.AssignmentError, "requires exactly"):
            assignment.validate(self.record, self.root)
        self.record["management"] = {"issues": [{"description": "Unresolved authority.", "blocks_work": True}]}
        self.save()
        assignment.process("build", self.path, self.root)
        with self.assertRaisesRegex(assignment.AssignmentError, "Handoff blocked"):
            assignment.process("check", self.path, self.root)

    def test_old_assignment_contract_is_not_silently_reinterpreted(self):
        self.record["record_version"] = "0.3"
        with self.assertRaisesRegex(assignment.AssignmentError, "Unsupported assignment version"):
            assignment.validate(self.record, self.root)

    def test_current_writer_return_is_independent_of_final_manuscript_placement(self):
        project = self.root / 'external-paper'
        project.mkdir()
        source = project / 'text.md'
        shutil.copyfile(self.root / 'text.md', source)
        original = source.read_bytes()
        self.record['record_version'] = '0.6'
        self.record['folders'] = {'materials': project.as_posix(), 'workflow': '.', 'work': 'task'}
        del self.record['output']['mode']
        self.record['output']['destination'] = 'returned-text.md'
        self.save()
        assignment.process('build', self.path, self.root)
        assignment.process('check', self.path, self.root)
        brief = self.path.with_name('assignment.md').read_text(encoding='utf-8')
        self.assertIn('Return file: revised manuscript text only.', brief)
        self.assertIn('Work: returned-text.md', brief)
        self.assertNotIn('in_place', brief)
        self.assertEqual(source.read_bytes(), original)
        # Neither a final-placement field nor an external destination belongs in a writer return.
        for mode in ('in_place', 'separate_candidate'):
            self.record['output']['mode'] = mode
            with self.subTest(mode=mode), self.assertRaisesRegex(assignment.AssignmentError, 'requires exactly'):
                assignment.validate(self.record, self.root)
        del self.record['output']['mode']
        for destination in (source.as_posix(), '../external-paper/text.md'):
            self.record['output']['destination'] = destination
            with self.subTest(destination=destination), self.assertRaises(assignment.AssignmentError):
                assignment.validate(self.record, self.root)

    def test_current_writer_return_cannot_overwrite_existing_text(self):
        self.record['record_version'] = '0.6'
        self.record['folders'] = {'materials': '.', 'workflow': '.', 'work': '.'}
        del self.record['output']['mode']
        self.record['output']['destination'] = 'text.md'
        with self.assertRaisesRegex(assignment.AssignmentError, 'overwrite'):
            assignment.validate(self.record, self.root)


    def prepare_return_assignment(self):
        self.record['record_version'] = '0.6'
        self.record['folders'] = {'materials': '.', 'workflow': '.', 'work': 'task'}
        del self.record['output']['mode']
        self.save()
        assignment.process('build', self.path, self.root)
        return self.root / 'task' / self.record['output']['destination']

    def test_return_check_binds_text_without_changing_preflight_or_files(self):
        destination = self.prepare_return_assignment()
        preflight = assignment.process('check', self.path, self.root)
        original = (self.root / 'text.md').read_bytes()
        record_before = self.path.read_bytes()
        brief_before = self.path.with_name('assignment.md').read_bytes()
        destination.write_bytes(b'Revised statement.\r\nSecond statement.\r')
        result = assignment.process('check-return', self.path, self.root)
        expected = hashlib.sha256(b'Revised statement.\nSecond statement.\n').hexdigest()
        self.assertEqual(result['assignment_sha256_lf'], preflight['assignment_sha256_lf'])
        self.assertEqual(result['brief_sha256_lf'], preflight['brief_sha256_lf'])
        self.assertEqual(result['content_sha256_lf'], expected)
        self.assertEqual(result['return_file'], 'task/candidate.md')
        self.assertEqual(result['scientific_sufficiency'], 'not assessed')
        self.assertIn('not source identity, scope or writing quality', result['return_checks'])
        self.assertEqual((self.root / 'text.md').read_bytes(), original)
        self.assertEqual(self.path.read_bytes(), record_before)
        self.assertEqual(self.path.with_name('assignment.md').read_bytes(), brief_before)
        self.assertEqual(destination.read_bytes(), b'Revised statement.\r\nSecond statement.\r')
        with self.assertRaisesRegex(assignment.AssignmentError, 'overwrite'):
            assignment.process('check', self.path, self.root)

    def test_return_check_rejects_missing_empty_nontext_and_directory(self):
        destination = self.prepare_return_assignment()
        with self.assertRaisesRegex(assignment.AssignmentError, 'missing'):
            assignment.process('check-return', self.path, self.root)
        for data, message in [(b' \r\n', 'empty'), (b'\xff\xfe', 'UTF-8')]:
            destination.write_bytes(data)
            with self.subTest(data=data), self.assertRaisesRegex(assignment.AssignmentError, message):
                assignment.process('check-return', self.path, self.root)
        destination.unlink()
        destination.mkdir()
        with self.assertRaisesRegex(assignment.AssignmentError, 'not a file'):
            assignment.process('check-return', self.path, self.root)

    def test_return_check_rejects_stale_brief_and_declared_blocker(self):
        destination = self.prepare_return_assignment()
        self.record['management']['issues'] = [{'description': 'Scientific conflict.', 'blocks_work': True}]
        self.save()
        assignment.process('build', self.path, self.root)
        destination.write_bytes(b'Revised statement.\n')
        with self.assertRaisesRegex(assignment.AssignmentError, 'Handoff blocked'):
            assignment.process('check-return', self.path, self.root)
        self.path.with_name('assignment.md').write_bytes(b'An altered brief.\n')
        with self.assertRaisesRegex(assignment.AssignmentError, 'stale'):
            assignment.process('check-return', self.path, self.root)

    def test_return_check_does_not_reinterpret_historical_formats(self):
        self.save()
        assignment.process('build', self.path, self.root)
        with self.assertRaisesRegex(assignment.AssignmentError, 'format 0.6'):
            assignment.process('check-return', self.path, self.root)


if __name__ == "__main__":
    unittest.main()
