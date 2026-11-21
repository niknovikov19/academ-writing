exec(compile((__import__('pathlib').Path(__file__).with_name('prepare.py')).read_text(encoding='utf-8').split('request=txt')[0], 'preparation_helpers', 'exec'))
launch='Act as the writer for the assignment at D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/contexts/writer-v1/assignment.md. Your working workspace is D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent.'
d=dict(task_id='P02-002',context_id='P02-002-writer-v1',input_candidate_ref='work/P02-002/input-candidate.json',assignment_ref='work/P02-002/contexts/writer-v1/writer-assignment.json',context_ref='work/P02-002/contexts/writer-v1/context.json',assignment_sha256_lf=digest(C/'writer-assignment.json'),brief_sha256_lf=digest(C/'assignment.md'),launch_message=launch,worker_id='/root/p02_002_main/writer',launch_result={'task_name':'/root/p02_002_main/writer'},runtime=dict(model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='none',other_settings='unavailable'),followups=[])
save(T/'dispatch.json',d)
(T/'execution.md').write_text('''# Writer execution, P02-002 (management only)

## Dispatch

Workspace: `D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace`.
Task: `task.json`; context: `contexts/writer-v1/context.json`; source manifest: `contexts/writer-v1/sources.json`; original input binding: `input-candidate.json`.
Structured assignment: `contexts/writer-v1/writer-assignment.json`; brief: `contexts/writer-v1/assignment.md`.

Saved task check: `python D:/WORK/Salvador/repo/writing/tools/records.py check-task work/P02-002/task.json --input-candidate work/P02-002/input-candidate.json --workspace .` returned exit 0, `task_markers_valid: true`, 4 spans checked.
Build and pre-launch check: `python D:/WORK/Salvador/repo/writing/tools/assignment.py build` / `check work/P02-002/contexts/writer-v1/writer-assignment.json --workspace .` both returned exit 0, mechanically complete true, handoff_blocked false. Assignment digest: `'''+d['assignment_sha256_lf']+'`; brief digest: `'+d['brief_sha256_lf']+'''`.

All 17 prepared manuscript and instruction identities and original input binding were rechecked immediately before launch and unchanged. The generated brief was inspected against the request, including its actual source references and source limitations. Context sufficiency is a management judgment for this bounded preservation revision, not established by these checks.

Exact launch message:

> '''+launch+'''

Actual launch API arguments: task_name `writer`, fork_turns `none`, model `gpt-6.1-sol`, reasoning_effort `medium`. Actual returned worker identifier: `/root/p02_002_main/writer`. Other runtime settings are unavailable. One writer only; no reset or replacement.

## Questions or interruptions

None at dispatch. Exact follow-ups, if needed, will be retained here and in dispatch.json.

## Return and receipt

Awaiting actual writer completion. No candidate promoted.
''',encoding='utf-8')
task=read_json(T/'task.json')
task['status']='writing'
task['progress'].update(writer_id=d['worker_id'],next_action='Await the same writer completion and perform receipt checks.')
save(T/'task.json',task)
