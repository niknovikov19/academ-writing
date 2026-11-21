"""Reuse P01's visible-output exporter for this run; no worker inputs."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

source = ROOT / 'tests/runs/P01-001/test-records/capture_runtime.py'
text = source.read_text(encoding='utf-8')
assert "PREFIX = '/root/p01_001_main'" in text
text = text.replace("PREFIX = '/root/p01_001_main'", "PREFIX = '/root/p02_002_main'")
text = text.replace("arguments.get('task_name') == 'p01_001_main'",
                    "arguments.get('task_name') == 'p02_002_main'")
write_json(Path(__file__).parent / 'exporter-provenance.json', {
    'source': source.as_posix(),
    'source_sha256_raw': hashlib.sha256(source.read_bytes()).hexdigest(),
    'adaptation': 'Run prefix/task-name only; output paths resolve to this wrapper folder.',
    'limits': 'Visible assistant messages and tool calls/results only. No reasoning, privileged messages or encrypted content.'
})
exec(compile(text, str(source), 'exec'), {'__file__': __file__, '__name__': '__main__'})
