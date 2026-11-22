from pathlib import Path
import sys,json
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def h(p): return text_digest(Path(p).read_text(encoding='utf-8'))
r=int(sys.argv[1]) if len(sys.argv)>1 else 1
for profile,slug in [('general-writing','general'),('discussion-structure','discussion')]:
 D=B/'contexts'/f'eval-{r}-{profile}'; pre=read_json(D/'precheck.json'); assert h(D/'assignment.md')==pre['assignment_sha256_lf']; assert h(D/'context.json')==pre['context_sha256_lf']
 for e in pre['sources_checked']: assert h(e['path'])==e['content_sha256_lf']
 launch=f"Act as the evaluator. Read the Markdown assignment at {D.as_posix()}/assignment.md. Use {S.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records."
 write_json(D/'dispatch.json',{'launch':launch,'worker_id':f'/root/c01_001_main/eval_{r}_{slug}','model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none','precheck':pre,'assignment_content_inspection':'Both actual assignments inspected before launches: assessment-only opening; exact request quoted; shared profile/dependencies, original and relevant context listed individually; Review contract restricted; no scores, writer rationale, or management narrative supplied.','both_prepared_before_launch':True,'both_launched_before_wait':True})
t=read_json(B/'task.json'); t['status']='evaluating'; t['evaluation']['status']='in_progress'; t['progress']['next_action']=f'Await both evaluation completions for candidate-0{r}'; write_json(B/'task.json',t); write_json(B/f'task-check-evaluating-{r}.json',check_task(B/'task.json',B/'input-candidate.json',S))
with (B/'evaluation-execution.md').open('a',encoding='utf-8') as f: f.write(f'\n## Round {r} dispatch\n\nBoth profile assignments and contexts prepared, inspected, source-pinned and marker-checked before launching either. Both actual isolated evaluators launched before waiting for either. Their context folders retain dispatch.json containing exact launches, worker IDs/settings and assignment/context/candidate/profile/allowed-source bindings. Task status evaluating; no round increment on launch.\n')
