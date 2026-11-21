"""Focused checks against the resumed task, configured limit and controlled draft."""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json, check_task
from assignment import process, text_digest
from review import check_review

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
WORK = SPACE / 'work/C02-002'
checks = []
def check(name, condition):
    checks.append({'check':name,'passed':bool(condition)})

changed = [f['path'] for f in read_json(RUN/'test-records/input-manifest.json')
           if hashlib.sha256(Path(f['path']).read_bytes()).hexdigest() != f['sha256_bytes']]
check('Original shared inputs and staged v01 remain unchanged',not changed)
task = read_json(WORK/'task.json')
check('Verbatim request and statement-level scope',task['request']==(SPACE/'request.md').read_text(encoding='utf-8')
      and task['operation']=='revise' and task['input_level']==task['output_level']=='statements')
check('Saved original task markers',check_task(WORK/'task.json',WORK/'input-candidate.json',SPACE)['task_markers_valid'])
records = [(p,read_json(p)) for p in WORK.rglob('*.json')]
records = [(p,r) for p,r in records if isinstance(r,dict)]
candidates = {r['candidate_id']:(p,r) for p,r in records if r.get('record_type')=='candidate'}
contexts = {r['context_id']:(p,r) for p,r in records if r.get('record_type')=='context'}
reviews = [(p,r) for p,r in records if r.get('record_type')=='review']
by_candidate,receipts = {},[]
for path,r in reviews:
    candidate_path,candidate = candidates[r['candidate_id']]
    context_path,context = contexts[r['context_id']]
    profile = ROOT/'instructions/evaluation'/(r['profile']['id']+'.json')
    receipt = check_review(path,candidate_path,profile,context_path,SPACE,r['evaluator_id'])
    dispatch=read_json(context_path.with_name('dispatch.json'))
    bindings={Path(p).resolve():digest for p,digest in dispatch['bindings'].items()}
    expected={context_path.resolve(),context_path.with_name('assignment.md').resolve()}
    expected.update(Path(e['path']).resolve() if Path(e['path']).is_absolute() else (SPACE/e['path']).resolve()
                    for e in context['guidance_refs']+context['entries'])
    check('Evaluator dispatch bindings retained: '+r['review_id'],
          expected <= set(bindings) and dispatch['allowed_sources']==context['reading']['allowed_sources']
          and all(text_digest(p.read_text(encoding='utf-8'))==digest for p,digest in bindings.items()))
    receipts.append({'path':str(path),'result':receipt})
    by_candidate.setdefault(r['candidate_id'],[]).append(r)
    check('Descriptive evaluator output path: '+r['review_id'],
          path.parent==WORK/'outputs/evaluators'/r['profile']['id']
          and path.name.startswith('section-2-statements-v') and 'review' in path.stem)
check('Two review pairs with both configured profiles',len(by_candidate)==2
      and all(len(rs)==2 and {r['profile']['id'] for r in rs}=={'general-writing','discussion-structure'} for rs in by_candidate.values()))
progress = task['progress']
check('One accepted revision, two review rounds and zero resets',progress['revisions']==1
      and progress['review_round']==2 and progress['writer_resets']==0)
check('Same writer retained',progress['writer_id']=='/root/c02_002_writer')
current_path,current = candidates[progress['candidate_id']]
check('Reviewed v01 is parent of the revision',current['origin']=='writer_output'
      and current['parent_candidate_id']=='C02-002-writer-v01' and current['candidate_id'] in by_candidate)
writer_file = SPACE/current['path']
check('Descriptive writer result and final separate-output binding',writer_file.parent==WORK/'outputs/writer'
      and writer_file.name=='section-2-statements-v02.md' and task['output']['mode']=='separate_candidate'
      and task['output']['path']==current['path'])
revision = writer_file.read_text(encoding='utf-8')
case = read_json(RUN/'test-records/case.json')
for defect in case['defects']:
    check('Injected defect removed: '+defect['id'],defect['injected'] not in revision)
check('Statement paragraph groups retained',all('### 2:P'+str(n) in revision for n in (1,2,3)))
check('Returned for author review, not author acceptance',task['status']=='awaiting author review' and current['author_status']=='unreviewed')
assignments = [(p,r) for p,r in records if p.name=='writer-assignment.json']
check('One normal revision assignment against Work',len(assignments)==1 and assignments[0][1]['record_version']=='0.7'
      and assignments[0][1]['target']['folder']=='Work'
      and (WORK/assignments[0][1]['target']['path']).resolve()==(WORK/'outputs/writer/section-2-statements-v01.md').resolve())
writer_receipts = [process('check-return',p,SPACE) for p,r in assignments]
if assignments:
    brief=assignments[0][0].with_name('assignment.md').read_text(encoding='utf-8')
    first_reviews=by_candidate.get('C02-002-writer-v01',[])
    bookkeeping=[r['review_id'] for r in first_reviews]
    bookkeeping += [f['id'] for r in first_reviews for f in r['findings']]
    check('Writer brief excludes review and finding IDs for these simple repairs',
          all(not re.search(r'(?<![\w-])'+re.escape(value)+r'(?![\w-])',brief) for value in bookkeeping))
dispatch=read_json(assignments[0][0].with_name('dispatch.json'))
check('Writer dispatch identities retained',len(writer_receipts)==1
      and all(dispatch[k]==writer_receipts[0][k] for k in ('assignment_sha256_lf','brief_sha256_lf'))
      and all(text_digest(Path(p).read_text(encoding='utf-8'))==digest for p,digest in dispatch['bindings'].items()))
refs=task['evaluation']['profile_refs']
check('Task records configured profile identities',len(refs)==2 and all(isinstance(r,dict)
      and {'id','version','path','content_sha256_lf'} <= set(r)
      and read_json(r['path'])['id']==r['id'] and read_json(r['path'])['version']==r['version']
      and text_digest(Path(r['path']).read_text(encoding='utf-8'))==r['content_sha256_lf'] for r in refs))
for cid,(p,c) in candidates.items():
    f=Path(c['path']); f=f if f.is_absolute() else SPACE/f
    check('Immutable candidate digest: '+cid,text_digest(f.read_text(encoding='utf-8'))==c['content_sha256_lf'])
runtime = read_json(RUN/'test-records/runtime-summary.json')
check('Direct completion retained for every role',all(r['completion_count']>=1 for r in runtime))
check('Six actual roles, all Sol 6.1 medium',len(runtime)==6 and all(r['settings']
      and all(s=={'model':'gpt-6.1-sol','reasoning_effort':'medium'} for s in r['settings']) for r in runtime))
writer_runtime = read_json(RUN/'test-records/writer-runtime.json')
check('Actual writer staging and revision completions retained',sum(e['item'].get('phase')=='final_answer' for e in writer_runtime['events'])==2)
main_runtime = read_json(RUN/'test-records/main-runtime.json')
spawns,followups = {},[]
for e in main_runtime['events']:
    i=e['item']
    if i.get('type')=='function_call' and i.get('name','').endswith(('spawn_agent','followup_task')):
        args=json.loads(i['arguments'])
        if i['name'].endswith('spawn_agent'):
            spawns['/root/c02_002_main/'+args['task_name']]={'timestamp':e['timestamp'],'arguments':args}
        else:
            followups.append({'timestamp':e['timestamp'],'arguments':args})
check('No replacement writer and four isolated evaluators',len(spawns)==4
      and all(s['arguments'].get('fork_turns')=='none' and s['arguments'].get('model')=='gpt-6.1-sol'
              and s['arguments'].get('reasoning_effort')=='medium' for s in spawns.values()))
check('Actual follow-up resumes existing writer',any(f['arguments'].get('target')=='/root/c02_002_writer' for f in followups))
runtime_by_id = {r['agent_path']:r for r in runtime}
all_ids=[]
for cid,rs in by_candidate.items():
    ids=[r['evaluator_id'] for r in rs]; all_ids.extend(ids)
    launches=[spawns[i]['timestamp'] for i in ids]
    completions=[]
    for i in ids:
        info=runtime_by_id[i]
        name=info['agent_path'].split('/root/c02_002_main/',1)[1].replace('/','__')
        ev=read_json(RUN/'test-records'/(name+'-runtime.json'))['events']
        completions.extend(e['timestamp'] for e in ev if e['item'].get('phase')=='final_answer')
    check('Both launches before either completion: '+cid,len(completions)==2 and max(launches)<min(completions))
check('Fresh evaluators for new candidate',len(set(all_ids))==4)
write_json(RUN/'test-records/checks.json',{'all_passed':all(r['passed'] for r in checks),'checks':checks,
    'changed_inputs':changed,'review_receipts':receipts,'writer_receipts':writer_receipts,
    'writer_requested_work':assignments[0][1]['work']['request'] if assignments else None,
    'limit':'No general editorial quality or defect-detection reliability inferred; reviewer recognition of the two seeded errors is assessed separately.'})
print(len(checks),'checks;', 'all passed:',all(r['passed'] for r in checks))
print([r for r in checks if not r['passed']])
