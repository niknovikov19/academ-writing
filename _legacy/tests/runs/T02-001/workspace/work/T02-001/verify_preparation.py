import hashlib
import json
from pathlib import Path

ws = Path('D:/WORK/Salvador/repo/writing/tests/runs/T02-001/workspace')
base = ws / 'work/T02-001'
context_dir = base / 'contexts/eval-context-001'
def load(p):
    return json.loads(p.read_text(encoding='utf-8'))
def sha(p):
    return hashlib.sha256(p.read_text(encoding='utf-8').encode('utf-8')).hexdigest()
task = load(base/'task.json')
candidate = load(base/'input-candidate.json')
context = load(context_dir/'context.json')
sources = load(context_dir/'sources.json')['sources']
status = load(context_dir/'packet-status.json')
for p in base.rglob('*.json'):
    load(p)
assert task['request'] == (ws/'request.md').read_bytes().decode('utf-8')
assert task['operation'] == 'evaluate' and task['target']['editable_spans'] == []
assert task['output']['mode'] == 'assessment'
assert not (ws/task['output']['path']).exists()
assert candidate['origin'] == 'input_snapshot' and candidate['author_status'] == 'unreviewed'
original = Path(next(s['path'] for s in sources if s['id'] == candidate['source_id']))
snapshot = ws / candidate['path']
assert snapshot.read_bytes() == original.read_bytes()
assert sha(snapshot) == sha(original) == candidate['content_sha256_lf']
text = snapshot.read_text(encoding='utf-8')
span = task['target']['protected_spans'][0]
assert text.count(span['start']) == text.count(span['end']) == 1
assert text.index(span['start']) < text.index(span['end'])
assert status['status'] == 'blocked' and status['profile_ref'] is None
assert context['assignment_ref'] is None and context['reading']['mode'] == 'listed'
for s in sources:
    assert sha(Path(s['path'])) == s['content_sha256_lf']
for s in context['entries'] + context['guidance_refs']:
    assert sha(Path(s['path'])) == s['content_sha256_lf']
assert not list(base.rglob('writer-assignment*'))
report = {'status':'passed','scope':'Management structural/identity checks only; no evaluation or writer build/check',
          'checks':['JSON parse','exact decoded request','assessment-only/no editable spans','unique target anchors','byte-identical recovery snapshot','canonical digests rechecked','blocked profile status','explicit listed reading','unused assessment path','no writer assignment'],
          'assessment_executed':False,'workers_dispatched':False,'independent_access_monitor':'unavailable to agent'}
(base/'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
