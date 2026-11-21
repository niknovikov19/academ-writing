from pathlib import Path
import sys,json,subprocess
WF=Path('D:/WORK/Salvador/repo/writing'); WS=WF/'tests/runs/E01-002/workspace'; W=WS/'work/E01-002'
sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json
from assignment import text_digest
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def check_task():
    cmd=['python',str(WF/'tools/records.py'),'check-task',str(W/'task.json'),'--input-candidate',str(W/'input-candidate.json'),'--workspace','.']
    p=subprocess.run(cmd,cwd=WS,capture_output=True,encoding='utf-8'); return {'command':cmd,'working_directory':str(WS),'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
def identities(d):
    for e in d['profiles'].values():
        assert digest(WS/e['assignment'])==e['assignment_sha256_lf']
        assert digest(WS/e['context'])==e['context_sha256_lf']
        assert digest(WS/e['candidate_binding'])==e['candidate_binding_sha256_lf']
        for source in e['allowed_sources']: assert digest(source['path'])==source['content_sha256_lf'],source['id']
    c=read_json(W/'candidate.json'); assert digest(c['path'])==c['content_sha256_lf']
    return 'All dispatched assignment/context/candidate/source identities unchanged'
d=read_json(W/'evaluation-execution.json')
if sys.argv[1]=='precheck':
    titles={'evaluator':'Evaluator role','development-levels':'Development levels','assignment-boundary':'Assignment boundaries','evaluator-sources':'Evaluator source boundaries','evaluation-policy':'Profile policy','prototype-scoring':'Shared scoring scale','review-skeleton':'Review JSON skeleton','review-contract':'Review field contract','general-writing':'General academic writing profile','discussion-structure':'Discussion structure profile','writing-rules':'Academic writing rules','paper-architecture':'Paper architecture core','paper-architecture-discussion':'Discussion architecture','E01-002-shared-v1':'Section 2 candidate','section-1':'Preceding Section 1 statements','section-2-contract':'Section 2 contract and planning note','model-terminology':'Model and rate shift terminology','wm-measures':'WM measure definitions'}
    for name,e in d['profiles'].items():
        ap=WS/e['assignment']; s=ap.read_text(encoding='utf-8')
        for source in e['allowed_sources']:
            sid=source['id']; title=titles.get(sid,'Results '+sid.replace('results-','').replace('-', '.'))
            s=s.replace(f'[{sid}](',f'[{title}](')
        ap.write_text(s,encoding='utf-8'); e['assignment_sha256_lf']=digest(ap)
        assert not (WS/e['review_path']).exists()
    result=check_task(); assert result['exit_code']==0
    d['prechecks'].append(result); d['prechecks'].append({'identity_check':identities(d),'assignment_content_inspection':'Assessment-only opening; exact current request quoted with true origin; complete selected dependencies; no earlier draft or revision-preservation claim; sources read in place; no management files permitted','both_prepared_before_either_launch':True})
    write_json(W/'evaluation-execution.json',d)
    print(json.dumps(d['prechecks']))
elif sys.argv[1]=='launched':
    ids={'general_writing':'/root/e01_002_main/general_writing','discussion_structure':'/root/e01_002_main/discussion_structure'}
    d['events'].append({'event':'management-script recovery','error':'First launched-record invocation failed JSON command-line parsing before writes (JSONDecodeError). IDs supplied in explicit UTF-8 script constants on rerun; no evaluator restart or source change.'})
    for name,aid in ids.items():
        d['profiles'][name]['actual_evaluator_id']=aid
        d['profiles'][name]['identity_followup']=f'Your actual evaluator_id for the review is {aid}. Use this value in evaluator_id; all other assignment bindings and reading boundaries remain as assigned.'
    task=read_json(W/'task.json');task['status']='evaluating';task['evaluation']['status']='in_progress';task['progress']['next_action']='Await this parallel review pair; no writer or revision'
    write_json(W/'task.json',task)
    result=check_task();d['events'].append({'event':'both_evaluators_launched','task_check':result});assert result['exit_code']==0
    write_json(W/'evaluation-execution.json',d);print(json.dumps(result))
elif sys.argv[1]=='receipt':
    result=check_task(); assert result['exit_code']==0
    receipt={'task_id':'E01-002','pre_acceptance_task_check':result,'identity_check':identities(d),'reviews':{}}
    for name,e in d['profiles'].items():
        cmd=['python',str(WF/'tools/review.py'),str(WS/e['review_path']),'--candidate',str(W/'candidate.json'),'--profile',e['profile'],'--context',str(WS/e['context']),'--workspace',str(WS),'--evaluator',e['actual_evaluator_id']]
        p=subprocess.run(cmd,cwd=WS,capture_output=True,encoding='utf-8')
        receipt['reviews'][name]={'command':cmd,'working_directory':str(WS),'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    write_json(W/'receipt-v1.json',receipt)
    print(json.dumps(receipt))
