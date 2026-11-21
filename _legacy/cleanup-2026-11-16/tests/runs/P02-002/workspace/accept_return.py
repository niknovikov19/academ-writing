exec(compile((__import__('pathlib').Path(__file__).with_name('prepare.py')).read_text(encoding='utf-8').split('request=txt')[0], 'preparation_helpers', 'exec'))
report=read_json(T/'writer-return-report.json')
addendum='''Consulted these exact files:

- `C:/Users/aleks/.codex/skills/academic-writing/SKILL.md`
- `C:/Users/aleks/.codex/skills/academic-writing/references/core-style.md`
- `C:/Users/aleks/.codex/skills/academic-writing/references/field-life-sciences.md`
- `C:/Users/aleks/.codex/skills/academic-writing/references/section-conventions.md`
- `C:/Users/aleks/.codex/skills/academic-writing/references/revision-checklist.md`
- `C:/Users/aleks/.codex/skills/academic-writing/references/voice-failures.md`

The selected field reference was `field-life-sciences.md`. No manuscript changes were made for this clarification.'''
report.update(report_addendum_pending=False,clarification_response=addendum)
save(T/'writer-return-report.json',report)
context=read_json(C/'context.json')
context['context_id']='P02-002-writer-receipt-v2'
context['receipt_note']='Retains dispatched v1 references and records worker-reported additional style reads; no changed scientific premise. This is management context, not evaluator evidence.'
V=T/'contexts/writer-receipt-v2'
V.mkdir(exist_ok=True)
observed=[]
for name in ['SKILL.md','references/core-style.md','references/field-life-sciences.md','references/section-conventions.md','references/revision-checklist.md','references/voice-failures.md']:
    p=Path('C:/Users/aleks/.codex/skills/academic-writing')/name
    sid='academic-writing-'+p.stem
    context['guidance_refs'].append(dict(module_id=sid,version='not specified',path=p.as_posix(),content_sha256_lf=digest(p),reason='Writer-reported consulted style source; pinned on receipt, not independently access-audited'))
    observed.append(dict(id=sid,path=p.as_posix(),origin_path=p.as_posix(),content_sha256_lf=digest(p),role='reported_style_guidance',authority_limit='Writer-reported read; not evaluator guidance or scientific evidence'))
save(V/'context.json',context)
save(V/'additional-sources.json',dict(sources=observed))
candidate=read_json(W/'templates/candidate.json')
candidate.update(candidate_id='P02-002-candidate-1',task_id='P02-002',origin='writer_output',parent_candidate_id='P02-002-input',source_id='section-2-statements',path='work/P02-002/outputs/section-2-candidate.md',content_sha256_lf=digest(T/'outputs/section-2-candidate.md'),level='statements',view='continuous',substantive_changes=['Wording revised within the same three numbered statement paragraphs; explicit background comparison and time-averaged coordinate wording added. Scientific quality and fidelity have not been evaluated.'])
assert candidate['content_sha256_lf']=='0d3dcd309b2713310bf349004b47e4951a6ea52fc4ec17237fa5f58f6f7bf641'
save(T/'candidate-1.json',candidate)
task=read_json(T/'task.json')
task.update(status='awaiting evaluation')
task['context_ids'].append(context['context_id'])
task['progress'].update(candidate_id=candidate['candidate_id'],next_action='Prepare both configured evaluator assignments against the fixed candidate, then stop before dispatch.')
save(T/'task.json',task)
receipt=read_json(T/'receipt-checks-pending.json')
receipt.update(source_report_complete=True,receipt_passed_subject_to_saved_task_check=True,check_return=dict(command='python D:/WORK/Salvador/repo/writing/tools/assignment.py check-return work/P02-002/contexts/writer-v1/writer-assignment.json --workspace .',exit_code=0,mechanically_complete=True,assignment_sha256_lf=digest(C/'writer-assignment.json'),brief_sha256_lf=digest(C/'assignment.md'),content_sha256_lf=candidate['content_sha256_lf']))
save(T/'receipt-checks.json',receipt)
recovery=dict(failed_command='python receipt.py',exit_code=1,first_output='Traceback (most recent call last):\n  File "receipt.py", line 3, in <module>\n    from assignment import check_return\nImportError: cannot import name \'check_return\' from \'assignment\' (D:\\WORK\\Salvador\\repo\\writing\\tools\\assignment.py)\n',effect='Failed before receipt record updates or candidate binding.',recovery='Removed the unused nonexistent function import. The required command-line check-return had already passed independently. Reran receipt.py successfully without changing candidate or assignment.')
save(T/'command-recovery.json',recovery)
with (T/'execution.md').open('a',encoding='utf-8') as f:
    f.write('\n## Actual clarification completion\n\n'+addendum+'\n\nThe same writer supplied the missing exact source paths without manuscript changes. Additional style sources are pinned in `contexts/writer-receipt-v2/`; the dispatched v1 records remain intact. No scientific premise changed and no evaluator receives these personal style references.\n\n## Command recovery\n\nThe first `python receipt.py` failed before any record writes with an ImportError for the unused nonexistent `assignment.check_return` import. The visible first failure is preserved verbatim in `command-recovery.json`. Removed that unused import and reran successfully. The independent required CLI `check-return` already passed; the candidate and assignment were never edited for recovery.\n\n## Candidate bound\n\nCandidate `P02-002-candidate-1`, `candidate-1.json`, parent `P02-002-input`, is the immutable writer output at `outputs/section-2-candidate.md`, digest `'+candidate['content_sha256_lf']+'`. Author status remains unreviewed. Task status is awaiting evaluation. All counters remain zero. Final saved-task check follows this update. No substantive evaluation or author acceptance is claimed.\n')
print('Source report complete; candidate bound, awaiting saved-task check.')
