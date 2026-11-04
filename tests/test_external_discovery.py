"""External input integrity and isolation checks, without live dispatch."""
import shutil
import tempfile
import unittest
from pathlib import Path
import external_discovery as ext


class ExternalSetup(unittest.TestCase):
    def test_external_inputs_are_not_copied_and_tampering_is_detected(self):
        with tempfile.TemporaryDirectory(dir=str(ext.ROOT/'tests/.workspaces')) as tmp:
            root=Path(tmp)
            for name in (str(ext.FIXTURE),'instructions','templates','tools','tests/cases/T27'):
                shutil.copytree(ext.ROOT/name,root/name,ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copyfile(ext.ROOT/'tests/external_discovery.py',root/'tests/external_discovery.py')
            ext.prepare('T27-990',root)
            run,ws,r=ext.paths('T27-990',root)
            self.assertFalse((ws/'materials').exists())
            self.assertEqual(ext.read(r/'run.json')['live_runs_executed'],0)
            with self.assertRaisesRegex(ValueError,'overwrite'):
                ext.prepare('T27-990',root)
            target=root/ext.FIXTURE/'project/manuscript/documents/statements/section-2.md'
            target.write_bytes(target.read_bytes()+b'Changed input\n')
            with self.assertRaisesRegex(ValueError,'Materials changed'):
                ext.verify('T27-990',root)
