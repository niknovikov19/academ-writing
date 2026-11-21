from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/E02-001/workspace'; K=S/'work/E02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
from review import check_review
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
pid=sys.argv[1]
dis=read_json(K/'dispatch.json');d=next(x for x in dis['dispatch'] if x['profile_id']==pid)
checks=[]
for key,h in [('assignment_path','assignment_sha256_lf'),('context_path','context_sha256_lf'),('sources_path','sources_sha256_lf')]:
 assert digest(d[key])==d[h],key+' changed';checks.append(key+' unchanged')
assert digest(K/'candidate.json')==dis['candidate_binding_sha256_lf']
assert digest(S/'configuration.json')==dis['configuration_sha256_lf']
context=read_json(d['context_path'])
for e in context['guidance_refs']+context['entries']: assert digest(e['path'])==e['content_sha256_lf'],e['path']
taskcheck=check_task(K/'task.json',K/'input-candidate.json',S)
profile=W/f'instructions/evaluation/{pid}.json'
result=check_review(d['review_path'],K/'candidate.json',profile,Path(d['context_path']),S,d['worker_id'])
review=read_json(d['review_path'])
receipt=dict(profile_id=pid,completion_message=(K/f'completion-{pid}.md').read_bytes().decode('utf-8'),review_path=d['review_path'],review_sha256_lf=digest(d['review_path']),review_check_command=f'python {W.as_posix()}/tools/review.py {d["review_path"]} --candidate {(K/"candidate.json").as_posix()} --profile {profile.as_posix()} --context {d["context_path"]} --workspace {S.as_posix()} --evaluator {d["worker_id"]}',review_check_result=result,dispatch_identity_checks=checks+['All guidance, manuscript, profile, candidate, original, configuration and candidate-binding identities unchanged'],saved_task_check_before_receipt=taskcheck,substantive_receipt='Pending independent manager inspection; mechanical receipt does not establish scientific correctness or actual source access.')
write_json(K/f'receipt-{pid}.json',receipt)
task=read_json(K/'task.json');task['progress']['next_action']='Receive remaining review and inspect both returns before pair decision.'
write_json(K/'task.json',task)
receipt['saved_task_check_after_update']=check_task(K/'task.json',K/'input-candidate.json',S)
write_json(K/f'receipt-{pid}.json',receipt)
print(result)
print(review)
