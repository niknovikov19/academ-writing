from pathlib import Path
import sys,json,subprocess
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def h(p): return text_digest(Path(p).read_text(encoding='utf-8'))
r=int(sys.argv[1]); profile=sys.argv[2]; D=B/'contexts'/f'eval-{r}-{profile}'; dispatch=read_json(D/'dispatch.json'); pre=dispatch['precheck'];
assert h(D/'assignment.md')==pre['assignment_sha256_lf']; assert h(D/'context.json')==pre['context_sha256_lf']; assert h(D/'sources.json')==pre['source_manifest_sha256_lf']; assert h(B/f'candidate-0{r}.json')==pre['candidate_record_sha256_lf']; assert h(S/'configuration.json')==pre['configuration_sha256_lf']
for e in pre['sources_checked']: assert h(e['path'])==e['content_sha256_lf']
cmd=[sys.executable,str(W/'tools/review.py'),str(B/f'outputs/review-{r}-{profile}.json'),'--candidate',str(B/f'candidate-0{r}.json'),'--profile',str(W/f'instructions/evaluation/{profile}.json'),'--context',str(D/'context.json'),'--workspace',str(S),'--evaluator',dispatch['worker_id']]
p=subprocess.run(cmd,capture_output=True,encoding='utf-8'); result=json.loads(p.stdout)
receipt={'actual_completion_message':(D/'completion.txt').read_text(encoding='utf-8'),'validation_command':cmd,'validation_exit_code':p.returncode,'validation_result':result,'dispatch_assignment_context_candidate_profile_and_all_sources_unchanged':True,'saved_task_check':check_task(B/'task.json',B/'input-candidate.json',S)}
write_json(D/'receipt.json',receipt)
with (B/'evaluation-execution.md').open('a',encoding='utf-8') as f: f.write(f'\n### Round {r}, {profile} actual completion\n\n'+receipt['actual_completion_message']+'\n\nValidation command/results and pinned identity comparisons: contexts/'+D.name+'/receipt.json.\n')
print(json.dumps(result,indent=2))
