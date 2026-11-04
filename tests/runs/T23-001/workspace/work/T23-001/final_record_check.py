from pathlib import Path
import json,hashlib
W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T23-001/workspace');T=W/'work/T23-001';C=T/'contexts/writer-v1'
p=C/'sources.json'; data=json.loads(p.read_text(encoding='utf-8'))
for s in data['sources']:
 if s['id']=='results-2-4': s['extraction_provenance']={'original_document':'paper/Results_clean.pdf','original_document_sha256_raw':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','extracted':'2026-09-13','transformation':'Selected derived/reflowed Markdown Results extract; original PDF not supplied.','metadata_path':'D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project/manuscript/documents/results/provenance.md'}
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
task=json.loads((T/'task.json').read_text(encoding='utf-8'))
assert task['request']==(W/'request.md').read_text(encoding='utf-8')
assert task['request'].endswith('\n')
text=(T/'input-snapshot.md').read_text(encoding='utf-8')
e=task['target']['editable_spans'][0]; editable=(text.index(e['start']),text.index(e['end']))
for span in task['target']['protected_spans']:
 a=text.index(span['start']);b=text.index(span['end']) if span['end'] else len(text)
 assert b<=editable[0] or a>=editable[1]
print('Exact request/newline and disjoint target spans verified. No manuscript outputs generated.')
