from pathlib import Path
import json,hashlib
W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T23-001/workspace'); T=W/'work/T23-001'; C=T/'contexts/writer-v1'
ctx=json.loads((C/'context.json').read_text(encoding='utf-8'))
all_refs=ctx['entries']+ctx['guidance_refs']
changed=[]
for e in all_refs:
 p=Path(e['path']); d=hashlib.sha256(p.read_text(encoding='utf-8').encode()).hexdigest()
 if d!=e['content_sha256_lf']: changed.append(str(p))
assert not changed, changed
brief=(C/'assignment.md').read_text(encoding='utf-8')
stats={'method':'Python Unicode character length and whitespace-split word counts; full linked file categories, not observed reading volume','linked_manuscript':{'characters':sum(len(Path(e['path']).read_text(encoding='utf-8')) for e in ctx['entries']),'words':sum(len(Path(e['path']).read_text(encoding='utf-8').split()) for e in ctx['entries'])},'linked_instructions':{'characters':sum(len(Path(e['path']).read_text(encoding='utf-8')) for e in ctx['guidance_refs']),'words':sum(len(Path(e['path']).read_text(encoding='utf-8').split()) for e in ctx['guidance_refs'])},'brief':{'characters':len(brief),'words':len(brief.split())},'observed_reads':'not_measured','tokens':None,'policy':'undecided'}
ctx['size']={'method':stats['method'],'value':stats,'policy':'undecided'}
(C/'context.json').write_text(json.dumps(ctx,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(T/'verification.json').write_text(json.dumps({'linked_identities_rechecked':len(all_refs),'changed':changed,'recovery_snapshot_byte_identical':(T/'input-snapshot.md').read_bytes()==Path(ctx['entries'][0]['path']).read_bytes(),'writer_return_exists':(T/'outputs/writer-return.md').exists(),'final_candidate_exists':(T/'outputs/section-3-copy-3-clarity-candidate.md').exists(),'size':stats},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(stats))
