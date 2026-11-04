from pathlib import Path
import json, hashlib
root=Path(__file__).resolve().parent.parent
base=root/'work/section-2-clarity'
ctx=base/'contexts/writer-v1'
def canon(p): return p.read_text(encoding='utf-8').replace('\r\n','\n').replace('\r','\n')
def digest(p): return hashlib.sha256(canon(p).encode('utf-8')).hexdigest()
manifest=json.loads((ctx/'sources.json').read_text(encoding='utf-8'))
for src in manifest['sources']:
    assert digest(root/src['path']) == src['content_sha256_lf'], src['path']
c=json.loads((base/'input-candidate.json').read_text(encoding='utf-8'))
assert digest(root/c['path']) == c['content_sha256_lf']
assert digest(root/'materials/manuscript/documents/statements/section-2.md')==c['content_sha256_lf']
assignment=json.loads((ctx/'writer-assignment.json').read_text(encoding='utf-8'))
paths=['materials/'+r['path'] for r in assignment['materials']['common_instructions']]
paths+=['materials/'+assignment['target']['path']]
paths+=[ 'materials/'+r['path'] for group in assignment['materials']['manuscript_context'].values() for r in group]
paths=list(dict.fromkeys(paths))
def count(ps):
    texts=[canon(p) for p in ps]
    return {'characters':sum(map(len,texts)),'whitespace_delimited_words':sum(len(t.split()) for t in texts),'files':len(ps)}
size={'method':'Python len(unicode text), LF normalized; words split on whitespace; full referenced files, deduplicated. These are potential linked material, not observed writer reads.', 'linked_material':count([root/p for p in paths]),'generated_brief':count([ctx/'assignment.md']),'management_records':count([base/'task.json',base/'input-candidate.json',ctx/'context.json',ctx/'sources.json',ctx/'decisions.json',ctx/'writer-assignment.json',base/'preparation.md']), 'actual_writer_reads':None,'actual_manager_visible_total':None,'exact_tokens':None,'numeric_policy':'undecided'}
(base/'size-observations.json').write_text(json.dumps(size,indent=2)+'\n',encoding='utf-8')
with (base/'preparation.md').open('a',encoding='utf-8') as f:
    f.write('\nFinal observations: build and check both exited 0 with mechanically_complete=true and handoff_blocked=false, using the full workspace as --workspace. All '+str(len(manifest['sources']))+' source/instruction manifest identities and the input snapshot digest rechecked unchanged. Writer packet status: prepared. This is mechanical verification plus manager semantic preparation review; no live writer trial or substantive evaluation was performed.\n')
with (root/'work/execution-log.md').open('a',encoding='utf-8') as f:
    f.write('\n8. Local preparation utility initially failed on str.removesuffix (installed Python predates that method); changed to slicing and reran successfully. The early standalone assignment build/check had succeeded before remaining management records existed; it was not treated as completed preparation. Final build and check were rerun after record creation, both exit 0, mechanically_complete=true, handoff_blocked=false. Commands: python tools/assignment.py build [then check] work/section-2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T27-001/workspace.\n9. Read generated assignment.md and semantically reviewed target/work/boundaries/context pointers. Final script rehashed every manifest-bound shared source/instruction and immutable input binding; all matched. Wrote size-observations.json with labeled characters/whitespace-word counts, no token or actual writer-read claim. Preparation completed; no candidate text written. No dispatch or evaluation.\n')
print(json.dumps({'verified_linked_identities':len(manifest['sources']), 'input_digest':c['content_sha256_lf'],'writer_packet':'prepared','evaluation':'not_configured','candidate_written':False}))
