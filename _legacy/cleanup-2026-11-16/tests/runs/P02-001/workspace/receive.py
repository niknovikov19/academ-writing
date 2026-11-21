from pathlib import Path
import sys,re
W=Path('D:/WORK/Salvador/repo/writing')
S=W/'tests/runs/P02-001/workspace'
T=S/'work/P02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest,process
ctx=read_json(T/'contexts/writer-v1/context.json')
for item in ctx['entries']+ctx['guidance_refs']:
    assert text_digest(Path(item['path']).read_text(encoding='utf-8'))==item['content_sha256_lf']
inputc=read_json(T/'input-candidate.json')
assert text_digest((S/inputc['path']).read_text(encoding='utf-8'))==inputc['content_sha256_lf']
before=check_task(T/'task.json',T/'input-candidate.json',S)
returned=process('check-return',T/'contexts/writer-v1/writer-assignment.json',S)
assert returned['assignment_sha256_lf']=='53543d60db6b2a04974aea5e6eee19cdc44cbd5585310cc31a049b5136a1ac6e'
assert returned['brief_sha256_lf']=='65d12b9e9713222dfd1c74eed65de4d7c2013b964a4c59db500efb83ef7f7b76'
original=(S/inputc['path']).read_text(encoding='utf-8')
output=(T/'outputs/section-2-candidate.md').read_text(encoding='utf-8')
def skeleton(s):
    groups=s.split('### 2:P')
    return [groups[0]]+[g[:g.index('1. ')] for g in groups[1:]]
assert skeleton(original)==skeleton(output)
assert [len(re.findall(r'^\d+\. ',g,re.M)) for g in output.split('### 2:P')[1:]]==[3,7,7]
assert output.strip() and '## Consulted' not in output and '# Writer source report' not in output
report=T/'outputs/section-2-writer-report.md'
assert report.exists() and report.read_text(encoding='utf-8').strip()
completion='''Completed:

- Manuscript: `work/P02-001/outputs/section-2-candidate.md`
- Separate source report: `work/P02-001/outputs/section-2-writer-report.md`

Preserved the title, three paragraph groups, 17 statements, scientific claims, qualifications, and citations. Clarified comparisons and reordered P2 to establish the time-averaged representation before its geometric results. No consequential additions or unresolved gaps.'''
execution=T/'execution.md'
execution.write_text(execution.read_text(encoding='utf-8')+'\n## Actual writer completion response (verbatim)\n\n'+completion+'\n\n## Separate returned report (verbatim)\n\n'+report.read_text(encoding='utf-8')+'\n## Receipt\n\nThe actual completion and manuscript/source report were received. No follow-up or replacement writer was needed. `assignment.py check-return` passed, with assignment and brief digests exactly matching the launch bindings. Returned manuscript SHA-256 LF: '+returned['content_sha256_lf']+'. All prepared source and guidance identities, the shared target and management recovery snapshot matched their original bindings. Saved-task check passed before acceptance (3 spans). The complete three-paragraph manuscript was inspected: title/labels and other protected framing match; 3/7/7 statement groups remain. Source list and consequential notes are separate from manuscript content. These are receipt checks, not a substantive assessment of scientific fidelity or writing quality.\n\nAdditional consulted sources reported by the writer: personal academic-writing skill and six reference files, retained above as actual reported reads, not evaluator guidance. No changed scientific premise or new manuscript evidence was reported.\n',encoding='utf-8')
write_json(T/'writer-receipt.json',{'return_check':returned,'dispatch_digests_match':True,'source_and_instruction_identities_unchanged':True,'input_snapshot_unchanged':True,'protected_framing_match':True,'statement_group_counts':[3,7,7],'manuscript_report_separated':True,'before_acceptance_saved_task':before,'report_path':'work/P02-001/outputs/section-2-writer-report.md','completion_received':True,'followups':[],'quality_assessed':False})
write_json(T/'writer-consulted-sources.json',{'report_path':'work/P02-001/outputs/section-2-writer-report.md','report_sha256_lf':text_digest(report.read_text(encoding='utf-8')),'additional_sources':[{'path':'C:/Users/aleks/.codex/skills/academic-writing/'+p,'role':'writer self-directed style guidance','authority_limit':'No new scientific evidence or changed premise reported'} for p in ['SKILL.md','references/core-style.md','references/field-life-sciences.md','references/section-conventions.md','references/revision-checklist.md','references/voice-failures.md']],'consequential_additions_or_gaps':'None reported; papers were not independently consulted.'})
candidate=read_json(W/'templates/candidate.json')
candidate.update(candidate_id='P02-001-writer-candidate-1',task_id='P02-001',origin='writer_output',parent_candidate_id=inputc['candidate_id'],source_id=inputc['source_id'],path=returned['return_file'],content_sha256_lf=returned['content_sha256_lf'],level='statements',view='continuous',substantive_changes=['Writer reports reordered P2 to introduce the time-averaged representation before geometric results; wording revision throughout. No independent quality judgment recorded.'])
write_json(T/'candidate.json',candidate)
task=read_json(T/'task.json')
task['status']='awaiting evaluation'
task['progress'].update(candidate_id=candidate['candidate_id'],next_action='Prepare both selected evaluator packets; stop after section 8.')
write_json(T/'task.json',task)
after=check_task(T/'task.json',T/'input-candidate.json',S)
receipt=read_json(T/'writer-receipt.json')
receipt['persisted_candidate_task_check']=after
write_json(T/'writer-receipt.json',receipt)
execution.write_text(execution.read_text(encoding='utf-8')+'\nAfter saving the writer-output candidate and task status awaiting evaluation, the saved-task check passed again. Candidate binding: candidate.json; parent binding remains input-candidate.json. Reviews, revisions and writer resets remain zero; evaluation status remains not_started. The candidate is unreviewed and unevaluated.\n',encoding='utf-8')
print(after)
