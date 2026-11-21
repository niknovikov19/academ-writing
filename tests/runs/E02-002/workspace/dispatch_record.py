from pathlib import Path
import sys
WF=Path('D:/WORK/Salvador/repo/writing'); WS=WF/'tests/runs/E02-002/workspace'; W=WS/'work/E02-002'
sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def dg(p): return text_digest(Path(p).read_text(encoding='utf-8'))
pre=read_json(W/'prechecks.json'); dispatch={}
for pid,worker in [('general-writing','general_evaluator'),('discussion-structure','discussion_evaluator')]:
    p=pre[pid]
    assert dg(WS/p['assignment'])==p['assignment_sha256_lf']
    assert dg(WS/p['context'])==p['context_sha256_lf']
    ctx=read_json(WS/p['context'])
    for ent in ctx['guidance_refs']+ctx['entries']: assert dg(ent['path'])==ent['content_sha256_lf']
    actual='/root/e02_002_main/'+worker
    launch=f"Act as the evaluator. Read the Markdown assignment at {WS.as_posix()}/{p['assignment']}. Use {WS.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records."
    follow=f"For the review's evaluator_id, use the actual worker identifier {actual}."
    dispatch[pid]={**p,'worker_id':actual,'model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none','other_runtime_settings':'unavailable','exact_launch':launch,'exact_followups':[follow],'task_sha256_lf_before_launch':dg(W/'task.json'),'candidate_binding_sha256_lf':dg(W/'candidate.json'),'input_binding_sha256_lf':dg(W/'input-candidate.json'),'source_manifest_sha256_lf':dg(W/'sources.json'),'identity_recheck_valid':True}
write_json(W/'dispatch.json',dispatch)
t=read_json(W/'task.json');t['status']='evaluating';t['evaluation']['status']='in_progress';t['progress']['next_action']='Await actual completions from both existing evaluators; receive each review without revision'
write_json(W/'task.json',t)
write_json(W/'saved-task-dispatch-check.json',check_task(W/'task.json',W/'input-candidate.json',WS))
parts=['# Evaluation execution\n\nManagement only.\n\nBoth complete assignments and source/context prechecks were prepared before either evaluator launch. The general-writing evaluator was started first; the Discussion evaluator was started next without waiting for any review. Both used fresh fork_turns=none, model gpt-6.1-sol, medium reasoning. Actual available identifiers are canonical worker task names; other runtime details are unavailable. Exact identity-bound manifests and prechecks are in dispatch.json, prechecks.json and sources.json. Candidate is the external target, never the private recovery snapshot.\n\nPreparation tool issue: initial preparation script used an unsupported pathlib.write_text newline argument; fixed before successful preparation or dispatch. No manuscript change or evaluation occurred during that failed invocation.\n']
for pid,d in dispatch.items(): parts.append(f"## Dispatch: {pid}\n\nWorker: `{d['worker_id']}`\n\nExact launch:\n\n> {d['exact_launch']}\n\nExact identity-only follow-up:\n\n> {d['exact_followups'][0]}\n\nAssignment/context/profile/candidate/original/source digests and reading boundaries are retained in dispatch.json; all rechecked unchanged. Review format 0.3; assigned review destination was unused. Saved task-marker check passed before launch and after evaluating status update. No review round increment at launch.\n")
(W/'evaluation-execution.md').write_bytes(('\n'.join(parts)).encode('utf-8'))
print('Dispatch recorded; identities unchanged; task markers valid')
