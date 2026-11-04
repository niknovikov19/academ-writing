"""External input integrity and isolation checks, without live dispatch."""
import shutil
import tempfile
import unittest
from pathlib import Path
import external_discovery as ext


class ExternalSetup(unittest.TestCase):
    def test_focused_case_keeps_curated_pool_and_shared_workflow(self):
        with tempfile.TemporaryDirectory(dir=str(ext.ROOT/'tests/.workspaces')) as tmp:
            root = Path(tmp)
            for name in (str(ext.FIXTURE), str(ext.WORKFLOW_FIXTURE), 'tests/cases/T06'):
                shutil.copytree(ext.ROOT/name, root/name)
            shutil.copyfile(ext.ROOT/'tests/fixtures/decisions.json', root/'tests/fixtures/decisions.json')
            shutil.copyfile(ext.ROOT/'tests/external_discovery.py', root/'tests/external_discovery.py')
            ext.curate_focused(root)
            with self.assertRaisesRegex(ValueError, 'overwrite'):
                ext.curate_focused(root)
            result = ext.prepare('T06-990', root)
            self.assertEqual(result['shared_workflow_files'], 21)
            self.assertEqual(result['external_material_files'], 26)
            run, ws, records = ext.paths('T06-990', root)
            self.assertEqual(ext.read(records/'run.json')['case_id'], 'T06')
            manuscript = root/ext.FOCUSED_FIXTURE/'project/manuscript'
            ids = {s['id'] for s in ext.read(manuscript/'registry.json')['sources']}
            self.assertEqual(ids, set(ext.read(root/'tests/cases/T06/revised-setup.json')['source_ids']))
            self.assertEqual(len(ext.read(manuscript/'decisions.json')), 1)
            self.assertEqual({p.name for p in ws.iterdir()}, {'request.md', 'work'})
            self.assertIn('task-curated', (records/'launch-message.md').read_text(encoding='utf-8'))

    def test_external_inputs_are_not_copied_and_tampering_is_detected(self):
        with tempfile.TemporaryDirectory(dir=str(ext.ROOT/'tests/.workspaces')) as tmp:
            root=Path(tmp)
            for name in (str(ext.FIXTURE),str(ext.WORKFLOW_FIXTURE),'tests/cases/T27'):
                shutil.copytree(ext.ROOT/name,root/name,ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copyfile(ext.ROOT/'tests/external_discovery.py',root/'tests/external_discovery.py')
            ext.prepare('T27-990',root)
            run,ws,r=ext.paths('T27-990',root)
            self.assertFalse((ws/'materials').exists())
            self.assertFalse((ws/'workflow').exists())
            self.assertFalse((ws/'tools').exists())
            self.assertEqual({p.name for p in ws.iterdir()}, {'request.md','work'})
            self.assertEqual(len(ext.read(r/'input-manifest.json')['workspace_files']),1)
            self.assertEqual(ext.read(r/'run.json')['live_runs_executed'],0)
            with self.assertRaisesRegex(ValueError,'overwrite'):
                ext.prepare('T27-990',root)
            target=root/ext.FIXTURE/'project/manuscript/documents/statements/section-2.md'
            target.write_bytes(target.read_bytes()+b'Changed input\n')
            with self.assertRaisesRegex(ValueError,'Materials changed'):
                ext.verify('T27-990',root)

    def test_multiple_runs_share_frozen_workflow_and_detect_changes(self):
        with tempfile.TemporaryDirectory(dir=str(ext.ROOT/'tests/.workspaces')) as tmp:
            root=Path(tmp)
            for name in (str(ext.FIXTURE),str(ext.WORKFLOW_FIXTURE),'tests/cases/T27'):
                shutil.copytree(ext.ROOT/name,root/name)
            shutil.copyfile(ext.ROOT/'tests/external_discovery.py',root/'tests/external_discovery.py')
            ext.prepare('T27-991',root)
            ext.prepare('T27-992',root)
            manifests=[ext.read(ext.paths(i,root)[2]/'input-manifest.json') for i in ('T27-991','T27-992')]
            self.assertEqual(manifests[0]['workflow_root'],manifests[1]['workflow_root'])
            self.assertEqual(manifests[0]['workflow_files'],manifests[1]['workflow_files'])
            with self.assertRaisesRegex(ValueError,'overwrite'):
                ext.curate_workflow(root)
            for invalid in (Path('../outside'),root/'absolute'):
                with self.assertRaisesRegex(ValueError,'versioned directory'):
                    ext.fixture_directory(root,invalid)
            target=root/ext.WORKFLOW_FIXTURE/'workflow/instructions/main-agent.md'
            original=target.read_bytes()
            target.write_bytes(original+b'Unexpected change\n')
            for run_id in ('T27-991','T27-992'):
                with self.assertRaisesRegex(ValueError,'Workflow changed'):
                    ext.verify(run_id,root)
            target.write_bytes(original)
            ext.verify('T27-991',root)
            copied=ext.paths('T27-991',root)[1]/'workflow'
            copied.mkdir()
            with self.assertRaisesRegex(ValueError,'only declared inputs'):
                ext.verify('T27-991',root)
