"""Reuse the existing visible-runtime exporter for this continuation."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[5]
source = ROOT / 'tests/runs/P01-001/test-records/capture_runtime.py'
text = source.read_text(encoding='utf-8')
text = text.replace('parents[4]', 'parents[5]')
text = text.replace('/root/p01_001_main', '/root/p02_002_evaluation_main')
text = text.replace("== 'p01_001_main'", "== 'p02_002_evaluation_main'")
text = text.replace('sessions/2026/11/05', 'sessions/2026/11/16')
exec(compile(text, str(source), 'exec'), {'__file__': __file__, '__name__': '__main__'})
