import json,pathlib,hashlib
w=pathlib.Path('.'); b=w/'work/T01-001'
t=json.loads((b/'task.json').read_text(encoding='utf-8'))
assert t['request']==(w/'request.md').read_text(encoding='utf-8')
c=json.loads((b/'contexts/context-001/context.json').read_text(encoding='utf-8'))
h=lambda p:hashlib.sha256(pathlib.Path(p).read_text(encoding='utf-8').encode()).hexdigest()
assert all(h(x['path'])==x['content_sha256_lf'] for x in c['entries']+c['guidance_refs'])
assert not (b/'outputs/writer-return.md').exists()
assert not (b/'outputs/section-3-candidate.md').exists()
print('Request fidelity, linked identities, and unused output paths verified.')
