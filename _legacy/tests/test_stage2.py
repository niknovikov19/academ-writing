"""Portable setup/evidence regression checks; no manager behavior is simulated as a pass."""
import hashlib
from pathlib import Path
import shutil
import tempfile
import unittest
import subprocess
import sys

import external_discovery as ext
import stage2


class Stage2Setup(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=str(ext.ROOT / 'tests/.workspaces'))
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in (stage2.BASE, stage2.CONFLICT, ext.WORKFLOW_FIXTURE):
            shutil.copytree(ext.ROOT / name, self.root / name)
        (self.root / stage2.SUITE).parent.mkdir(parents=True)
        shutil.copyfile(ext.ROOT / stage2.SUITE, self.root / stage2.SUITE)
        for name in ('stage2.py', 'external_discovery.py'):
            shutil.copyfile(ext.ROOT / 'tests' / name, self.root / 'tests' / name)

    def test_all_scenarios_prepare_portably_without_archive_or_solved_inputs(self):
        items = ext.read(self.root / stage2.SUITE)['scenarios']
        self.assertEqual(len(items), 12)
        self.assertEqual(len({s['scenario_id'] for s in items}), 12)
        for i, item in enumerate(items):
            with self.subTest(scenario=item['scenario_id']):
                run_id = item['case_id'] + '-' + str(900 + i)
                stage2.prepare(item['scenario_id'], run_id, self.root)
                _, ws, records = ext.paths(run_id, self.root)
                self.assertFalse((self.root / '_old').exists())
                supplied = {'request.md', 'work'} | ({'dialogue.md'} if item.get('dialogue') else set())
                self.assertEqual({p.name for p in ws.iterdir()}, supplied)
                self.assertEqual((ws / 'request.md').read_text(encoding='utf-8'), item['request'] + '\n')
                self.assertEqual(ext.read(records / 'run.json')['live_runs_executed'], 0)
                self.assertEqual(ext.read(records / 'control/scenario.json'), item)
                self.assertNotIn('expected', (records / 'launch-message.md').read_text(encoding='utf-8'))
                self.assertIn('not observed', (records / 'assessment.md').read_text(encoding='utf-8'))
                self.assertTrue(stage2.verify(run_id, self.root)['verified'])
                # An empty prepared workspace cannot pass as observed management behavior.
                self.assertGreater(stage2.inspect(run_id, self.root)['failed_checks'], 0)

    def test_additional_dialogue_is_explicit_and_tamper_evident(self):
        stage2.prepare('T07-dialogue', 'T07-990', self.root)
        _, ws, records = ext.paths('T07-990', self.root)
        self.assertIn('Read dialogue.md', (records / 'launch-message.md').read_text(encoding='utf-8'))
        self.assertIn('workspace/dialogue.md', (records / 'input-trace.md').read_text(encoding='utf-8'))
        self.assertEqual({i['path'] for i in ext.read(records / 'input-manifest.json')['workspace_files']},
                         {'request.md', 'dialogue.md'})
        (ws / 'dialogue.md').write_text('Changed author direction', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Supplied workspace file changed'):
            stage2.verify('T07-990', self.root)

    def test_run_reuse_mismatch_and_control_or_setup_drift_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'match'):
            stage2.prepare('T07-history', 'T22-990', self.root)
        stage2.prepare('T23-unresolved-authority', 'T23-990', self.root)
        with self.assertRaisesRegex(ValueError, 'overwrite'):
            stage2.prepare('T23-unresolved-authority', 'T23-990', self.root)
        records = ext.paths('T23-990', self.root)[2]
        snapshot = records / 'setup-code/stage2.py'
        snapshot.write_bytes(snapshot.read_bytes() + b'\n# changed\n')
        with self.assertRaisesRegex(ValueError, 'setup snapshot changed'):
            stage2.verify('T23-990', self.root)
        shutil.copyfile(self.root / 'tests/stage2.py', snapshot)
        control = records / 'control/scenario.json'
        value = ext.read(control)
        value['request'] = 'different request'
        ext.write(control, value)
        with self.assertRaisesRegex(ValueError, 'Operator provenance changed'):
            stage2.verify('T23-990', self.root)

    def test_registry_identities_targets_and_synthetic_changes_are_pinned(self):
        for fixture in (stage2.BASE, stage2.CONFLICT):
            project = self.root / fixture / 'project'
            self.assertEqual(ext.files(project), ext.read(self.root / fixture / 'manifest.json')['files'])
            registry = ext.read(project / 'manuscript/registry.json')['sources']
            for source in registry:
                content = (project / 'manuscript' / source['path']).read_text(encoding='utf-8')
                self.assertEqual(hashlib.sha256(content.encode('utf-8')).hexdigest(), source['sha256_lf'])
        original = {i['path']: i['sha256_raw'] for i in ext.files(self.root / stage2.BASE / 'project')}
        changed = {i['path']: i['sha256_raw'] for i in ext.files(self.root / stage2.CONFLICT / 'project')}
        self.assertEqual({p for p in original.keys() | changed.keys() if original.get(p) != changed.get(p)},
                         {'manuscript/README.md', 'manuscript/decisions.json'})
        for item in ext.read(self.root / stage2.SUITE)['scenarios']:
            self.assertTrue((self.root / item['fixture'] / 'project' / item['expected']['target_path']).is_file())

    def test_material_and_workflow_drift_block_setup(self):
        project = self.root / stage2.BASE / 'project'
        target = project / 'manuscript/documents/statements/section-2.md'
        target.write_bytes(target.read_bytes() + b'changed')
        with self.assertRaisesRegex(ValueError, 'project fixture changed'):
            stage2.prepare('T07-history', 'T07-991', self.root)
        workflow = self.root / ext.WORKFLOW_FIXTURE / 'workflow/instructions/main-agent.md'
        workflow.write_bytes(workflow.read_bytes() + b'changed')
        with self.assertRaisesRegex(ValueError, 'Workflow fixture changed'):
            stage2.prepare('T23-unresolved-authority', 'T23-991', self.root)

    def test_in_place_plan_and_writer_return_are_checked_independently(self):
        """Synthetic records test the inspector, not a manager or actual source replacement."""
        stage2.prepare('T17-in-place', 'T17-992', self.root)
        _, ws, _ = ext.paths('T17-992', self.root)
        project = self.root / stage2.BASE / 'project'
        workflow = self.root / ext.WORKFLOW_FIXTURE / 'workflow'
        target = project / 'manuscript/documents/statements/section-2.md'
        original = target.read_bytes()
        work = ws / 'work/revision'
        context = work / 'contexts/writer'
        context.mkdir(parents=True)
        (work / 'outputs').mkdir()
        shutil.copyfile(target, work / 'input.md')
        task = ext.read(workflow / 'templates/task.json')
        task.update(task_id='revision', status='preparing', operation='revise', input_level='statements',
                    output_level='statements', request=(ws / 'request.md').read_text(encoding='utf-8'))
        task['output'] = {'mode': 'in_place', 'path': target.as_posix()}
        task['progress']['candidate_id'] = 'input-1'
        candidate = ext.read(workflow / 'templates/candidate.json')
        candidate.update(candidate_id='input-1', task_id='revision', origin='input_snapshot',
                         path='work/revision/input.md', level='statements', view='continuous',
                         content_sha256_lf=hashlib.sha256(target.read_text(encoding='utf-8').encode('utf-8')).hexdigest())
        ext.write(work / 'task.json', task)
        ext.write(work / 'input-candidate.json', candidate)
        assignment = ext.read(workflow / 'templates/writer-assignment.json')
        assignment['folders'] = {'materials': project.as_posix(), 'workflow': workflow.as_posix(), 'work': 'work/revision'}
        assignment['target'] = {'title': 'Section 2 statements', 'path': 'manuscript/documents/statements/section-2.md', 'location': None}
        assignment['work'] = {'request': 'Clarify the Section 2 statements.', 'development_level': 'statements'}
        assignment['boundaries'] = {'may_change': ['Wording in Section 2.'], 'must_stay': ['Scientific meaning and grouping.']}
        assignment['output'].update(deliverable='Revised Section 2 statements.', destination='outputs/returned-text.md')
        assignment['materials']['common_instructions'] = [
            {'title': path.rsplit('/', 1)[-1], 'path': path, 'location': None}
            for path in ext.read(workflow / 'tools/assignment-requirements.json')['mandatory_instructions']]
        assignment_path = context / 'writer-assignment.json'
        ext.write(assignment_path, assignment)
        subprocess.check_output([sys.executable, str(workflow / 'tools/assignment.py'), 'build',
                                 str(assignment_path), '--workspace', str(ws)])
        self.assertEqual(stage2.inspect('T17-992', self.root)['failed_checks'], 0)
        self.assertEqual(target.read_bytes(), original)
        # A correctly rendered writer return cannot conceal a wrong management placement.
        task['output'] = {'mode': 'separate_candidate', 'path': 'work/revision/outputs/returned-text.md'}
        ext.write(work / 'task.json', task)
        self.assertGreater(stage2.inspect('T17-992', self.root)['failed_checks'], 0)


if __name__ == '__main__':
    unittest.main()
