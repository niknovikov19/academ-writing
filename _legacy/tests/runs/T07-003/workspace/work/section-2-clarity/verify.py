from pathlib import Path
import json, hashlib
WS=Path('D:/WORK/Salvador/repo/writing/tests/runs/T07-003/workspace')
T=WS/'work/section-2-clarity'
def read(p): return p.read_text(encoding='utf-8')
def h(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
task=json.loads(read(T/'task.json'))
task['request']=(WS/'request.md').read_bytes().decode('utf-8')
(T/'task.json').write_text(json.dumps(task,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sources=json.loads(read(T/'sources.json'))['sources']
for s in sources:
    p=Path(s['path'])
    if not p.is_absolute(): p=WS/p
    assert h(p)==s['content_sha256_lf'],s['id']
original=Path(next(s['path'] for s in sources if s['id']=='section-2-statements'))
assert original.read_bytes()==(T/'input-snapshot.md').read_bytes()
text=read(T/'input-snapshot.md')
ranges={}
for name in ['editable_spans','protected_spans']:
    ranges[name]=[]
    for s in task['target'][name]:
        assert text.count(s['start'])==1
        assert s['end'] is None or text.count(s['end'])==1
        a=text.index(s['start']); b=len(text) if s['end'] is None else text.index(s['end'])
        assert a<b
        ranges[name].append((a,b))
for a,b in ranges['editable_spans']:
    for c,d in ranges['protected_spans']: assert b<=c or d<=a
assert not (T/'outputs/section-2-writer-return.md').exists()
assert not (T/'outputs/section-2-candidate.md').exists()
brief=T/'contexts/writer-v1/assignment.md'
management=[T/'task.json',T/'input-candidate.json',T/'sources.json',T/'decisions.json',T/'contexts/writer-v1/context.json',T/'contexts/writer-v1/writer-assignment.json',T/'preparation.md']
report={'linked_bindings_checked':len(sources),'bindings_unchanged':True,'snapshot_raw_equal':True,'unique_disjoint_spans':True,'request_exact_decoded_text':True,'brief_characters':len(read(brief)),'brief_words':len(read(brief).split()),'management_characters':sum(len(read(p)) for p in management),'management_words':sum(len(read(p).split()) for p in management),'count_categories':'Management counts cover listed seven record/note files at measurement time, excluding snapshot, utilities, execution log and this verification result. Brief counts are separate; linked counts in context.json. No token measurement or worker-read measurement.'}
(T/'verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
with (T/'preparation.md').open('a',encoding='utf-8') as f:
    f.write('\nMechanical verification: ran `python D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow/tools/assignment.py build work/section-2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T07-003/workspace` and the corresponding `check`: both exit 0, mechanically_complete true, handoff_blocked false. Tool explicitly reports scientific sufficiency not assessed and remote availability not checked. Inspected the actual generated assignment.md and structured JSON; all six whole common references, targeted manuscript route and source limitations match selection above; no management metadata is recommended to writer. Manager independently judges this context sufficient for bounded clarity revision, without claiming new primary verification. Packet status: prepared. Source/scope identity checks passed; labeled size observations are in context.json and verification.json.\n')
with (WS/'work/execution-log.md').open('a',encoding='utf-8') as f:
    f.write('\n- Build/check executed through absolute shared Workflow tool with explicit workspace: both exit 0; mechanically_complete true; handoff_blocked false. Initial brief read guessed writer-assignment.md and failed; corrected to generator-reported assignment.md. Inspected actual brief and structured references.\n- verify.py rechecked all linked source/instruction and author-file canonical identities, exact raw recovery snapshot equality, exact decoded request including final newline, unique disjoint management spans, and absent planned return/final files. Passed. Size observations generated separately; no worker-read or token measurements claimed.\n- Final states: writer packet prepared; evaluation unconfigured/blocked by missing profile and unwritten candidate; task preparing, counters zero, worker IDs null. No dispatch, writing, evaluation or replacement.\n')
print(json.dumps(report,indent=2))
