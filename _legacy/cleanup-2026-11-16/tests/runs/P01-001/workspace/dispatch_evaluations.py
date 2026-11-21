exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
from records import check_task
preflight=read_json(T/'evaluation-preflight.json')
for p,worker in zip(preflight['packets'],['general_evaluator','discussion_evaluator']):
    p['worker_id']='/root/p01_001_main/'+worker
    p['launch']=f"Act as the evaluator for the assignment at {(S/p['assignment']).as_posix()}. Your working workspace is {S.as_posix()}. Follow the linked evaluator instructions and selected profile. Read only listed sources and permitted spans; request additions through the main agent. Return the separate review as assigned. Do not edit manuscript files."
    p['followups']=[f"Your evaluator_id for the review binding is {p['worker_id']}. Use that exact value. The assigned review destination and other bindings remain unchanged."]
    p.update(model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='none',other_runtime_settings='unavailable')
    assert digest(S/p['assignment'])==p['assignment_sha256_lf']
    assert digest(S/p['context'])==p['context_sha256_lf']
    assert all(digest(e['path'])==e['content_sha256_lf'] for e in p['source_bindings'])
save(T/'evaluation-dispatch.json',preflight)
task=read_json(T/'task.json');task['status']='evaluating';task['evaluation']['status']='in_progress';task['progress']['next_action']='Await both independent evaluator completion responses; candidate fixed';save(T/'task.json',task)
result=check_task(T/'task.json',T/'input-candidate.json',S)
(T/'evaluation-execution.md').write_text('# Evaluation execution\n\nBoth packets were prepared, inspected and prechecked before either evaluator launched. General evaluator launched first, Discussion evaluator immediately second without waiting for the first review. Both are fresh isolated fork-none workers, gpt-6.1-sol / medium. Actual IDs, exact launches, exact identity follow-ups, pinned assignment/context/source/profile identities, allowed sets and fixed candidate binding are retained in [evaluation-dispatch.json](evaluation-dispatch.json). Native visible messages/tool outputs are retained; no hidden reasoning export. Other runtime settings unavailable.\n\nAuthor request and current directions were supplied verbatim with origins in both assignments. Scope is preservation against original/supplied context; independent citation verification excluded. No writer rationale, previous verdicts or other-evaluator output supplied.\n\nSaved-task check after evaluating state: '+str(result)+'\n\nNo review round increment at dispatch. No candidate modification or manuscript placement authorized.\n',encoding='utf-8')
print(result)
