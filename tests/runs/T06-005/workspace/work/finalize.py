from pathlib import Path
import hashlib, json

root=Path(__file__).resolve().parent.parent
base=root/'work/section2-clarity'
ctx=base/'contexts/writer-v1'
def txt(p): return p.read_text(encoding='utf-8')
def sha(p): return hashlib.sha256(txt(p).encode('utf-8')).hexdigest()
context=json.loads(txt(ctx/'context.json'))
for e in context['entries']+context['guidance_refs']:
    assert sha(root/e['path'])==e['content_sha256_lf'], e['path']
candidate=json.loads(txt(base/'input-candidate.json'))
assert sha(root/candidate['path'])==sha(root/candidate['original_source_path'])==candidate['content_sha256_lf']
task=json.loads(txt(base/'task.json'))
source=txt(root/candidate['path'])
for span in task['target']['editable_spans']+task['target']['protected_spans']:
    assert source.count(span['start'])==1
    if span['end'] is not None:
        assert source.count(span['end'])==1
        assert source.index(span['start'])<source.index(span['end'])
assert not list((base/'outputs').iterdir())
files=[p for p in base.rglob('*') if p.is_file() and p.name!='size-observations.json']
counts={p.relative_to(root).as_posix():{'characters':len(txt(p)),'whitespace_words':len(txt(p).split())} for p in files}
brief_key=(ctx/'assignment.md').relative_to(root).as_posix()
management=[v for k,v in counts.items() if k!=brief_key and '/snapshots/' not in k]
record={'method':'len and whitespace split of canonical LF UTF-8 text; file categories measured separately; exact tokens unavailable.',
        'brief':counts[brief_key],
        'management_metadata_excluding_this_size_record_and_snapshot':{'characters':sum(v['characters'] for v in management),'whitespace_words':sum(v['whitespace_words'] for v in management)},
        'files':counts,'observed_manager_reads':{'method':'tool-output passage log; cumulative character/word counts unavailable due repeated and truncated reads','characters':None,'words':None},
        'worker_reads':'No writer dispatched; no worker access monitoring run.','exact_tokens':None,'numeric_policy':'undecided'}
(base/'size-observations.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print('Linked source identities rechecked; snapshot and original match; exact anchors unique and ordered; output folder empty.')
print('Brief:',record['brief'])
print('Management metadata:',record['management_metadata_excluding_this_size_record_and_snapshot'])
