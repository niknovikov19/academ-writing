from pathlib import Path
import sys, subprocess, json
ROOT = Path('D:/WORK/Salvador/repo/writing')
WS = ROOT/'tests/runs/E01-001/workspace'
WORK = WS/'work/E01-001'
sys.path.insert(0,str(ROOT/'tools'))
from records import read_json, write_json
from assignment import text_digest
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def run(args):
 p = subprocess.run(args,cwd=WS,capture_output=True,encoding='utf-8')
 return dict(command=subprocess.list2cmdline(args),exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr)
def check_task():
 result=run(['python',str(ROOT/'tools/records.py'),'check-task',str(WORK/'task.json'),'--input-candidate',str(WORK/'input-candidate.json'),'--workspace','.'])
 assert result['exit_code']==0, result
 return result
mode=sys.argv[1]
record_path=WORK/'execution-receipts.json'
if mode=='precheck':
 result=dict(record_version='0.1',task_id='E01-001',main_runtime=dict(model='gpt-6.1-sol',reasoning_effort='medium'),review_format='0.3',operator_clarification='Use the sole required input snapshot as the fixed evaluator target for this trial. This is an explicit operator clarification of test file delivery: that one existing copy may also be read by evaluators, so its management-only reading restriction is lifted for this test. No additional manuscript copy, link or utility change. Bind candidate.path and its candidate-ID context entry to that same snapshot; identify the shared source path/provenance and verify identical content before dispatch/receipt. Record this exact clarification and the external-candidate validator limitation in management records. Continue one evaluator pair under format 0.3. Do not claim that the trial verifies direct external-candidate validation.',limitation='Documented review.py uses local() for candidate.path; direct external candidate paths fail. No utilities changed; no links created.',prechecks=[check_task()],dispatches=[],receipts=[],corrections=[])
 candidate=read_json(WORK/'input-candidate.json')
 assert digest(candidate['source_origin_path'])==candidate['content_sha256_lf']==digest(WS/candidate['path'])
 for role,slug in [('general_writing','general-writing'),('discussion_structure','discussion-structure')]:
  assignment=WORK/(role+'-assignment-v1.md'); context=WORK/'contexts'/(role+'-context-v1.json')
  c=read_json(context)
  for e in c['guidance_refs']+c['entries']:
   p=Path(e['path']); p=p if p.is_absolute() else WS/p
   assert digest(p)==e['content_sha256_lf'],e
  assert not (WORK/'outputs'/(role+'-review-v1.json')).exists()
  launch=f'Act as the evaluator. Read the Markdown assignment at {assignment.as_posix()}. Use {WS.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.'
  result['dispatches'].append(dict(role=role,launch=launch,evaluator_id=None,model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='none',assignment=str(assignment),assignment_sha256_lf=digest(assignment),context=str(context),context_sha256_lf=digest(context),candidate_binding=str(WORK/'input-candidate.json'),candidate_binding_sha256_lf=digest(WORK/'input-candidate.json'),allowed_sources=c['reading']['allowed_sources'],pinned_sources=c['guidance_refs']+c['entries'],precheck='All pinned identities match; shared original equals sole fixed snapshot; review destination unused; assignment inspected for assessment-only scope and correct request provenance.'))
 write_json(record_path,result)
 (WORK/'evaluation-execution.md').write_text('# Evaluation execution and receipt\n\nManagement only. Exact launches, allowed sets, dispatch identities, settings, command results, follow-ups and completion messages are retained in [execution-receipts.json](execution-receipts.json).\n\nOperator clarification:\n\n> '+result['operator_clarification']+'\n\nUtility limitation: '+result['limitation']+'\n\nNo earlier writing request or revision comparison supplied. No original-figure audit or independent citation verification.\n',encoding='utf-8')
 print(json.dumps(result['prechecks'],ensure_ascii=True))
elif mode=='dispatched':
 record=read_json(record_path)
 for d in record['dispatches']:
  identifier=sys.argv[2] if d['role']=='general_writing' else sys.argv[3]
  d['evaluator_id']=identifier
  d['followup']=f'Identity-only follow-up: use evaluator_id {identifier} in your assigned review. All other identifiers and reading boundaries remain those in your assignment.'
 task=read_json(WORK/'task.json'); task['status']='evaluating'; task['evaluation']['status']='in_progress'; task['progress']['next_action']='Await the two dispatched evaluators; candidate remains fixed.'
 write_json(WORK/'task.json',task)
 record['post_dispatch_task_check']=check_task()
 write_json(record_path,record)
 print(json.dumps(record['post_dispatch_task_check'],ensure_ascii=True))
elif mode=='receipt':
 role=sys.argv[2]
 completion_path=WORK/(role+'-completion.txt')
 record=read_json(record_path)
 dispatch=next(d for d in record['dispatches'] if d['role']==role)
 candidate=read_json(WORK/'input-candidate.json')
 assert digest(candidate['source_origin_path'])==candidate['content_sha256_lf']==digest(WS/candidate['path'])
 assert digest(dispatch['assignment'])==dispatch['assignment_sha256_lf']
 assert digest(dispatch['context'])==dispatch['context_sha256_lf']
 assert digest(dispatch['candidate_binding'])==dispatch['candidate_binding_sha256_lf']
 c=read_json(dispatch['context'])
 for e in c['guidance_refs']+c['entries']:
  p=Path(e['path']); p=p if p.is_absolute() else WS/p
  assert digest(p)==e['content_sha256_lf'],e
 slug='general-writing' if role=='general_writing' else 'discussion-structure'
 path=WORK/'outputs'/(role+'-review-v1.json')
 result=run(['python',str(ROOT/'tools/review.py'),str(path),'--candidate',str(WORK/'input-candidate.json'),'--profile',str(ROOT/'instructions/evaluation'/(slug+'.json')),'--context',dispatch['context'],'--workspace',str(WS),'--evaluator',dispatch['evaluator_id']])
 receipt=dict(role=role,completion_message=completion_path.read_text(encoding='utf-8'),review_path=str(path),validation=result,task_check=check_task(),identity_recheck='Assignment, context, binding, all pinned sources and shared original/snapshot identities match dispatch.')
 record['receipts'].append(receipt)
 write_json(record_path,record)
 print(json.dumps(receipt,ensure_ascii=True,indent=2))
elif mode=='finish':
 record=read_json(record_path)
 assert len(record['receipts'])==2 and all(x['validation']['exit_code']==0 for x in record['receipts'])
 reviews=[read_json(x['review_path']) for x in record['receipts']]
 task=read_json(WORK/'task.json')
 task['status']='review received'
 task['evaluation']['status']='incomplete' if any(x['disposition'] in ['insufficient_context','unable_to_complete'] for x in reviews) else 'repair_needed' if any(x['disposition']=='repair_needed' for x in reviews) else 'satisfactory'
 task['progress']['review_round']=1
 task['progress']['next_action']='Author considers the recorded reviews; stop before any revision or placement.'
 write_json(WORK/'task.json',task)
 record['final_task_check']=check_task()
 record['result']=dict(evaluation_status=task['evaluation']['status'],review_round=1,candidate_id=task['progress']['candidate_id'],author_status='unreviewed',writer_id=None,revisions=0,writer_resets=0,next_action=task['progress']['next_action'])
 write_json(record_path,record)
 print(json.dumps(record['result'],ensure_ascii=True,indent=2))
