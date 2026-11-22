exec((__import__('pathlib').Path(__file__).parent/'prepare.py').read_text(encoding='utf-8').lstrip(chr(65279)).split("target=M/")[0])
import json
ctx=read_json(C/'context.json')
identities=[]
for e in ctx['guidance_refs']+ctx['entries']:
 assert h(e['path'])==e['content_sha256_lf']; identities.append({'path':e['path'],'content_sha256_lf':e['content_sha256_lf']})
assert h(M/'manuscript/documents/statements/section-2.md')==read_json(B/'input-candidate.json')['content_sha256_lf']
launch='Act as the writer for the assignment at D:/WORK/Salvador/repo/writing/tests/runs/C01-001/workspace/work/C01-001/contexts/writer-01/assignment.md. Your working workspace is D:/WORK/Salvador/repo/writing/tests/runs/C01-001/workspace. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent.'
d={'worker_id':'/root/c01_001_main/writer','model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none','launch':launch,'assignment_sha256_lf':h(C/'writer-assignment.json'),'brief_sha256_lf':h(C/'assignment.md'),'context_sha256_lf':h(C/'context.json'),'input_candidate_sha256_lf':h(B/'input-candidate.json'),'configuration_sha256_lf':h(S/'configuration.json'),'source_identities':identities,'saved_task_check':check_task(B/'task.json',B/'input-candidate.json',S),'preparation_correction':'Initial preparation script failed before writing records due to importing nonexistent build/check names; removed unused imports and reran successfully.'}; save(B/'writer-dispatch-01.json',d)
(B/'execution.md').write_text('# Writer execution (management only)\n\nInitial dispatch: writer-dispatch-01.json retains exact launch, worker settings and all checked input/assignment/context identities. Generated brief inspected: concrete same-level request, paragraph preservation, shared references in place; no management packet supplied. Assignment check mechanically complete with hashes matching dispatch. No unresolved blocker.\n',encoding='utf-8')
t=read_json(B/'task.json'); t['status']='writing'; t['progress'].update(writer_id=d['worker_id'],next_action='Await writer completion'); save(B/'task.json',t); save(B/'task-check-writing.json',check_task(B/'task.json',B/'input-candidate.json',S))

