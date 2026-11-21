exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
from records import check_task
from review import check_review
dispatch=read_json(T/'evaluation-dispatch.json')
receipts=[]
completions={
'general-writing':'''Review saved: `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/outputs/general-writing-review.json`.

G1–G4 each scored 2; disposition: satisfactory. Assessment covers preservation and general writing at statement level. Independent scientific correctness and cited-paper verification remain outside scope.''',
'discussion-structure':'''Review saved to [discussion-structure-review.json](/D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/outputs/discussion-structure-review.json).

D1–D4 each score 2; disposition: satisfactory. Assessment covers preservation and supplied context; independent scientific and citation verification remain excluded.'''}
for p in dispatch['packets']:
    name=p['profile'];clar=read_json(T/('general-clarification.json' if name=='general-writing' else 'discussion-clarification.json'))
    # Independently compare dispatched original and expanded context bindings.
    for r in [p,clar]:
        assert digest(S/r['context'])==r['context_sha256_lf']
        assert digest(S/r['assignment'])==r['assignment_sha256_lf']
        assert all(digest(e['path'])==e['content_sha256_lf'] for e in r['source_bindings'])
    result=check_review(S/p['review_path'],T/'candidate.json',W/f'instructions/evaluation/{name}.json',S/clar['context'],S,p['worker_id'])
    command=f"python D:/WORK/Salvador/repo/writing/tools/review.py {p['review_path']} --candidate work/P01-001/candidate.json --profile D:/WORK/Salvador/repo/writing/instructions/evaluation/{name}.json --context {clar['context']} --workspace . --evaluator {p['worker_id']}"
    receipts.append(dict(profile=name,review_path=p['review_path'],worker_id=p['worker_id'],completion_response=completions[name],command=command,result=result,identity_recheck='Original dispatch and clarified context/assignment/source identities all unchanged',coverage_check='All four selected criteria assessed once; substantive scope-specific rationales supplied; scores 2 with no findings; no unavailable evidence; satisfactory disposition consistent',unresolved_issues=[],receipt_corrections=[]))
save(T/'evaluation-receipts.json',{'reviews':receipts})
task=read_json(T/'task.json');assert task['progress']['review_round']==0
task['status']='review received';task['evaluation']['status']='satisfactory';task['evaluation']['review_refs']=[dict(profile=r['profile'],path=r['review_path'],content_sha256_lf=r['result']['review_sha256_lf'],disposition=r['result']['disposition']) for r in receipts]
task['progress']['review_round']=1;task['progress']['next_action']='Stop after authorized review pair; author may decide next work. No revision or final placement performed.'
save(T/'task.json',task);marker=check_task(T/'task.json',T/'input-candidate.json',S)
save(T/'final-check.json',marker)
with (T/'evaluation-execution.md').open('a',encoding='utf-8') as f:
    f.write('\n## Actual completion responses and receipt\n\n')
    for r in receipts:
        f.write('### '+r['profile']+'\n\n'+r['completion_response']+'\n\nCommand: `'+r['command']+'`.\n\nResult: '+str(r['result'])+'\n\n'+r['identity_recheck']+'. '+r['coverage_check']+'. No receipt correction requested; first returned review retained unchanged.\n\n')
    f.write('Both reports are relevant to the requested statement-level preservation work and do not request unauthorized repairs. No findings require duplicate reconciliation or author arbitration. Discussion review contains incidental question-mark typography in a few rationale phrases; meaning and all receipt bindings remain clear, so the first report was retained unchanged. Mechanical checks do not independently establish the evaluators\' substantive correctness or access history.\n\n## Pair result and stop\n\nOne review round completed: satisfactory, four separate scores of 2 per profile; no averages. No missing evidence within the explicitly limited scope. Independent scientific/citation verification remains excluded. Candidate digest and input/source bindings unchanged. Candidate author status remains unreviewed; revisions 0, writer resets 0, writer identity retained. Task status review received. Saved-task check: '+str(marker)+'\n\nNo post-review writer pass, duplicate evaluator, reset/retry loop, workflow/materials change or final placement. Stop pending author decision. Exact immutable receipt records are in [evaluation-receipts.json](evaluation-receipts.json).\n\nA local clarification-script generation attempt failed at parse time because a quoted apostrophe was unescaped; the generated workspace-only helper was corrected and executed. No task/source/worker action occurred in the failed attempt. This was not a worker retry.\n')
print(marker)
print('Pair satisfactory; review_round 1; revisions 0; writer_resets 0; stopping')
