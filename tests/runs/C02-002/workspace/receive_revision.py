import manage as m
from assignment import process
from records import check_task
d=m.B/'contexts/C02-002-writer-v02'; dispatch=m.read_json(d/'dispatch.json')
completion='''Manuscript: `D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/work/C02-002/outputs/writer/section-2-statements-v02.md`.

Corrected “circuit use” to “circuit uses” and removed the duplicate WM conclusion. Preserved claims, attribution, qualifications, statement representation and three-paragraph grouping. No consequential additions or unresolved gaps.

Consulted files:

- Assignment: `work/C02-002/contexts/C02-002-writer-v02/assignment.md`
- Current candidate: `work/C02-002/outputs/writer/section-2-statements-v01.md`
- Workflow instructions: `instructions/development-levels.md`, `instructions/assignment-boundary.md`, `instructions/writer-receipt.md`, `instructions/writing/meaning.md`, `instructions/writing/flow.md`, `instructions/writing/expression.md`
- Materials manuscript context: `manuscript/documents/statements/section-2.md`, `manuscript/documents/annotations/section-2.md`, `manuscript/documents/planning-notes/section-2.md`, `manuscript/documents/statements/section-1.md`
- Academic-writing skill: `C:/Users/aleks/.codex/skills/academic-writing/SKILL.md` and its `references/core-style.md`, `references/field-life-sciences.md`, `references/section-conventions.md`, `references/revision-checklist.md`, `references/voice-failures.md`

No primary papers independently consulted.'''
m.save(d/'completion.json',{'actual_completion':completion,'delivery':'Forwarded unchanged by original writer parent /root'})
check_task(m.B/'task.json',m.B/'input-candidate.json',m.S)
r=process('check-return',d/'writer-assignment.json',m.S)
for k in ['assignment_sha256_lf','brief_sha256_lf']: assert r[k]==dispatch[k]
for p,h in dispatch['bindings'].items(): assert m.digest(p)==h
assert m.digest(m.S/'configuration.json')==dispatch['configuration_sha256_lf']
old=m.read_json(m.B/'writer-candidate-v01.json'); assert r['content_sha256_lf']!=old['content_sha256_lf']
assert m.digest(m.B/'input-snapshot.md')==m.read_json(m.B/'input-candidate.json')['content_sha256_lf']
r.update(source_identity_checks=True,input_snapshot_identity=True,manuscript_only_inspected=True,protected_text_check='Compared scope to original snapshot: entire assigned file editable; no protected spans or outside text in return unit.',actual_completion_received=True)
m.save(d/'receipt.json',r)
c=dict(old); c.update(candidate_id='C02-002-writer-v02',parent_candidate_id=old['candidate_id'],path=r['return_file'],content_sha256_lf=r['content_sha256_lf'],substantive_changes=['Corrected subject–verb agreement in P1 statement 2.','Removed redundant duplicate conclusion in P2 statement 7.'],unresolved_issues=[])
m.save(m.B/'writer-candidate-v02.json',c)
t=m.read_json(m.B/'task.json'); t['progress']['candidate_id']=c['candidate_id']; t['progress']['revisions']+=1; t['status']='awaiting evaluation'; t['evaluation']['status']='pending'; t['output']['path']=c['path']; t['progress']['next_action']='Prepare fresh independent evaluation pair for v02.'; m.save(m.B/'task.json',t); check_task(m.B/'task.json',m.B/'input-candidate.json',m.S)
p=m.B/'execution.md'; p.write_text(p.read_text(encoding='utf-8')+'\n## Revision return and receipt\n\nActual completion (forwarded unchanged by original writer parent):\n\n'+completion+'\n\nRead-only assignment.py check-return passed; assignment/brief digests match dispatch. All linked-source identities and original input snapshot rechecked. Returned file inspected as manuscript only; separate source report above. Entire assigned file editable, no protected spans or surrounding text requested; original snapshot retained and checked. Saved-task check passed before acceptance and after update. Detailed receipt: contexts/C02-002-writer-v02/receipt.json. New immutable writer-candidate-v02.json has v01 as parent; revisions incremented exactly once to 1. Return differs from v01; canonical text happens to equal original, which does not alter its actual writer-output origin or parent. Author status unreviewed, evaluation pending.\n',encoding='utf-8')
print(r)
