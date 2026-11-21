exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
import json
from records import check_task
def check():
    result=check_task(T/'task.json',T/'input-candidate.json',S)
    print(json.dumps(result))
    return result
def update(**kw):
    task=read_json(T/'task.json')
    task.update(**kw)
    save(T/'task.json',task)
    return check()
if sys.argv[1]=='writer-dispatch':
    launch='Act as the writer for the assignment at D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/contexts/writer-v1/assignment.md. Your working workspace is D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent. Retain your visible messages and tool outputs for later observation; do not export hidden reasoning or system/developer instructions.'
    record={'launch':launch,'worker_id':'/root/p01_001_main/writer','model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none','other_runtime_settings':'unavailable','assignment':rel(C/'writer-assignment.json'),'brief':rel(C/'assignment.md'),'context':rel(C/'context.json'),'input_candidate':rel(T/'input-candidate.json'),'workspace':str(S),'assignment_sha256_lf':digest(C/'writer-assignment.json'),'brief_sha256_lf':digest(C/'assignment.md'),'prechecks':{'task':True,'assignment':True,'source_identities':True},'visible_record_retention':'Native agent messages/tool outputs retained; no hidden reasoning export'}
    save(T/'writer-dispatch.json',record)
    task=read_json(T/'task.json'); task['status']='writing'; task['progress'].update(writer_id=record['worker_id'],next_action='Await this writer completion'); save(T/'task.json',task);check()
    (T/'execution.md').write_text('# Writer execution\n\nDispatch: [exact launch and pinned identities](writer-dispatch.json). Worker `/root/p01_001_main/writer`, gpt-6.1-sol / medium, fork none. Task/assignment/source checks passed immediately before launch. Source and input-candidate bindings are in the linked writer context and input-candidate record. No counters incremented.\n\nPreparation command errors retained in native visible outputs: first preparation command mistakenly used a workspace-relative doubled path and therefore created no task; accompanying check failed because records were absent. Correct invocation prepared records and task check passed. A brief inspection initially requested writer-assignment.md; generated filename is assignment.md, which was then inspected. No worker retry or workflow change occurred.\n',encoding='utf-8')
