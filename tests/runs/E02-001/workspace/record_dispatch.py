from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/E02-001/workspace'; K=S/'work/E02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
pre=read_json(K/'prelaunch.json')
ids=['/root/e02_001_main/general_writing','/root/e02_001_main/discussion_structure']
for d,i in zip(pre['dispatch'],ids):
 d['worker_id']=i
 d['followups']=[f'Use evaluator_id "{i}" in your JSON review. All other assignment bindings and reading boundaries remain unchanged.']
 for key,hashkey in [('assignment_path','assignment_sha256_lf'),('context_path','context_sha256_lf'),('sources_path','sources_sha256_lf')]: assert digest(d[key])==d[hashkey]
 d['postlaunch_identity_check']='unchanged'
pre['launch_order']=ids
pre['second_started_before_waiting_for_first']=True
write_json(K/'dispatch.json',pre)
task=read_json(K/'task.json');task['status']='evaluating';task['evaluation']['status']='in_progress';task['progress']['next_action']='Await the actual completion response and separate review file from both live evaluators; no revision authorized.'
write_json(K/'task.json',task)
check=check_task(K/'task.json',K/'input-candidate.json',S)
write_json(K/'dispatch-task-check.json',check)
text=['# Evaluation execution','', 'Management only. Both contexts, assignments, source manifests, profile and candidate identities were prepared and prechecked before either launch. The second evaluator was started before any wait for the first. No conversation history was inherited.','', 'Machine-readable exact launches, follow-ups, actual worker IDs, requested/actual exposed settings, dispatch digests and allowed-source manifests: dispatch.json. Other runtime settings are unavailable. Each context defines the explicit readable-source boundaries.','', '## Saved-task checks','',str(check),'', '## Dispatch','']
for d in pre['dispatch']:
 text += [f'### {d["profile_id"]}', '',f'Worker: {d["worker_id"]}', '',f'Settings: {d["settings"]}', '', 'Exact launch:', '',d['launch'],'','Exact identity follow-up:','',d['followups'][0],'',f'Assignment canonical digest: {d["assignment_sha256_lf"]}',f'Context canonical digest: {d["context_sha256_lf"]}',f'Source-manifest canonical digest: {d["sources_sha256_lf"]}','']
text += ['## Questions and receipt','', 'Pending actual completions. No writer dispatch, revision, restart or extra pair authorized.','']
(K/'evaluation-execution.md').write_bytes('\n'.join(text).encode('utf-8'))
print(check)
