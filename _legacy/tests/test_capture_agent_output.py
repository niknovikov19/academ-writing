import json
from pathlib import Path
import tempfile
import unittest
import capture_agent_output as capture


class CaptureOutput(unittest.TestCase):
    def test_export_only_observable_events_and_check_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); source=base/'session.jsonl'
            rows=[{'type':'session_meta','payload':{'id':'example-session','source':{'subagent':{'thread_spawn':{'agent_path':'/root/example'}}}}},
                  {'type':'response_item','payload':{'type':'reasoning','text':'excluded internal content'}},
                  {'type':'response_item','payload':{'type':'message','role':'developer','content':'excluded instructions'}},
                  {'type':'response_item','payload':{'type':'message','role':'assistant','phase':'commentary','content':[{'type':'output_text','text':'Visible update'}]}},
                  {'type':'response_item','payload':{'type':'custom_tool_call','name':'exec','call_id':'one','input':'visible command'}},
                  {'type':'response_item','payload':{'type':'custom_tool_call_output','call_id':'one','output':'visible result'}}]
            source.write_text('\n'.join(json.dumps(r) for r in rows),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'identity'):
                capture.export(source,base/'wrong','/root/another')
            result=capture.export(source,base/'records','/root/example')
            self.assertEqual(result['exported_events'],3)
            value=(base/'records/direct-output.jsonl').read_text(encoding='utf-8')
            self.assertIn('Visible update',value)
            self.assertNotIn('excluded',value)
            with self.assertRaisesRegex(ValueError,'overwrite'):
                capture.export(source,base/'records','/root/example')
