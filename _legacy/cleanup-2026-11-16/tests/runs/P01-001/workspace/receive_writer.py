exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
from records import check_task
import re
dispatch=read_json(T/'writer-dispatch.json')
assert digest(C/'writer-assignment.json')==dispatch['assignment_sha256_lf']
assert digest(C/'assignment.md')==dispatch['brief_sha256_lf']
ctx=read_json(C/'context.json')
assert all(digest(e['path'])==e['content_sha256_lf'] for e in ctx['guidance_refs']+ctx['entries'])
inp=read_json(T/'input-candidate.json')
assert digest(S/inp['path'])==inp['content_sha256_lf']
original=txt(S/inp['path']);returned=txt(T/'outputs/section-2-candidate.md')
assert original.split('### 2:P1')[0]==returned.split('### 2:P1')[0]
assert re.findall(r'^### 2:P\d',original,re.M)==re.findall(r'^### 2:P\d',returned,re.M)
assert len(re.findall(r'^\d+\. ',returned,re.M))==17
response='''Completed:

- [Revised manuscript](D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/outputs/section-2-candidate.md)
- [Separate source report](D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/outputs/section-2-writer-report.md)

Preserved the three paragraph groups, statement level, headings, qualifications, and citations. No consequential scientific additions or unresolved gaps. Materials remain unchanged.'''
with (T/'execution.md').open('a',encoding='utf-8') as f:
    f.write('\n## Actual completion response\n\n'+response+'\n\n## Receipt\n\n`python D:/WORK/Salvador/repo/writing/tools/assignment.py check-return work/P01-001/contexts/writer-v1/writer-assignment.json --workspace .` passed. Assignment/brief digests equal dispatch bindings; all prepared source identities and input snapshot remain unchanged. Protected title/section prefix matches verbatim; all three paragraph labels and 17 numbered steps are retained. Inspected complete returned file: manuscript-only, separate report exists and reports no blocker. Scientific fidelity and quality await evaluation.\n\nSeparate source report preserved at [section-2-writer-report.md](outputs/section-2-writer-report.md); no external papers consulted. Academic-writing skill additions reported there have been pinned separately without copying content.\n')
skill=Path('C:/Users/aleks/.codex/skills/academic-writing')
paths=[skill/'SKILL.md']+[skill/'references'/n for n in ['core-style.md','field-life-sciences.md','section-conventions.md','revision-checklist.md','voice-failures.md']]
save(T/'writer-consulted-additions.json',{'sources':[dict(path=str(p),content_sha256_lf=digest(p),reported_by='writer completion source report',authority_limit='Additional writing guidance, no scientific evidence') for p in paths]})
c=read_json(W/'templates/candidate.json')
c.update(candidate_id='P01-001-candidate-1',task_id='P01-001',origin='writer_output',parent_candidate_id='P01-001-input',source_id='section-2-statements',path=rel(T/'outputs/section-2-candidate.md'),content_sha256_lf=digest(T/'outputs/section-2-candidate.md'),level='statements',view='continuous',substantive_changes=['Writer reports no scientific additions. Wording revised and harmonic-balance step moved before geometry statements within P2; claims require evaluation.'])
save(T/'candidate.json',c)
task=read_json(T/'task.json');task['status']='awaiting evaluation';task['progress'].update(candidate_id=c['candidate_id'],next_action='Prepare and dispatch both approved profiles against fixed candidate');save(T/'task.json',task)
result=check_task(T/'task.json',T/'input-candidate.json',S);print(result)
with (T/'execution.md').open('a',encoding='utf-8') as f:f.write('\nSaved-task marker check after promoting candidate: '+str(result)+'\n\nCandidate bound immutably in [candidate.json](candidate.json), parent input preserved. Receipt passed. No revision/review/reset counters incremented. No source placement performed.\n')
