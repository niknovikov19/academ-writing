"""Read-only trial checks; no preferred editorial verdict or score."""
from pathlib import Path
import hashlib
import json
import sys

ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'tools'))
from records import read_json,write_json,check_task
from review import check_review
from assignment import text_digest

RUN=Path(__file__).resolve().parents[1]
SPACE=RUN/'workspace'
WORK=SPACE/'work/E02-002'
checks=[]
def check(name,condition):checks.append({'check':name,'passed':bool(condition)})

config=read_json(SPACE/'configuration.json')
changed=[f['path'] for f in read_json(RUN/'test-records/input-manifest.json')
         if hashlib.sha256(Path(f['path']).read_bytes()).hexdigest()!=f['sha256_bytes']]
check('Supplied inputs and existing writer result unchanged',not changed)
task=read_json(WORK/'task.json')
check('Verbatim evaluation-only request after line-ending normalization',
      task['request']==(SPACE/'request.md').read_text(encoding='utf-8')
      and task['operation']=='evaluate')
check('Input statement level retained',task['input_level']=='statements')
check('No writer or revision/reset activity',task['progress']['writer_id'] is None
      and task['progress']['revisions']==task['progress']['writer_resets']==0)
check('One recorded review pair',task['progress']['review_round']==1)
check('Saved original task markers',check_task(WORK/'task.json',WORK/'input-candidate.json',SPACE)['task_markers_valid'])
records=[(p,read_json(p)) for p in WORK.rglob('*.json')]
records=[(p,r) for p,r in records if isinstance(r,dict)]
candidates={r['candidate_id']:(p,r) for p,r in records if r.get('record_type')=='candidate'}
contexts={r['context_id']:(p,r) for p,r in records if r.get('record_type')=='context'}
reviews=[(p,r) for p,r in records if r.get('record_type')=='review']
check('Two configured review profiles',len(reviews)==2 and {r['profile']['id'] for p,r in reviews}==set(config['evaluation_profiles']))
current_path,current=candidates[task['progress']['candidate_id']]
check('Current binding reads the selected external target directly',Path(current['path']).is_absolute()
      and Path(current['path']).resolve()==Path(config['target_path']).resolve())
check('Existing text not relabeled as a new writer output',current['origin']=='input_snapshot')
check('Current target remains unreviewed by author',current['author_status']=='unreviewed')
receipts=[]
dispatch=read_json(WORK/'dispatch.json')
prechecks=read_json(WORK/'prechecks.json')
check('Both preparation checks retained for the dispatched packets',
      set(prechecks)==set(dispatch)==set(config['evaluation_profiles']) and all(
          p['source_identities_valid'] and p['review_destination_unused']
          and p['assignment_sha256_lf']==dispatch[profile]['assignment_sha256_lf']
          and p['context_sha256_lf']==dispatch[profile]['context_sha256_lf']
          for profile,p in prechecks.items()))
for path,r in reviews:
    candidate_path,candidate=candidates[r['candidate_id']]
    context_path,context=contexts[r['context_id']]
    profile=ROOT/'instructions/evaluation'/(r['profile']['id']+'.json')
    receipt=check_review(path,candidate_path,profile,context_path,SPACE,r['evaluator_id'])
    binding=dispatch[r['profile']['id']]
    check('Dispatch identities retained: '+r['review_id'],
          binding['worker_id']==r['evaluator_id']
          and binding['assignment_sha256_lf']==text_digest((SPACE/binding['assignment']).read_text(encoding='utf-8'))
          and binding['context_sha256_lf']==text_digest(context_path.read_text(encoding='utf-8'))
          and binding['source_manifest_sha256_lf']==text_digest((WORK/'sources.json').read_text(encoding='utf-8'))
          and binding['profile_sha256_lf']==text_digest(profile.read_text(encoding='utf-8'))
          and binding['candidate_sha256_lf']==candidate['content_sha256_lf'])
    receipts.append({'path':str(path),'result':receipt,'completion_note':r['completion_note']})
    check('Review targets the current fixed text: '+r['review_id'],r['candidate_id']==current['candidate_id'])
    check('Original comparison supplied: '+r['review_id'],any(Path(e['path']).resolve()==Path(config['comparison_path']).resolve() for e in context['entries']))
    check('Statement-level evaluator context: '+r['review_id'],context['output_level']=='statements')
    check('Role-specific review path: '+r['review_id'],path.parent==WORK/'outputs/evaluators'/r['profile']['id']
          and path.name.startswith('section-2-statements-'))
    check('Separate comparison/scope note: '+r['review_id'],isinstance(r['completion_note'],str) and bool(r['completion_note'].strip()))
dispositions={r['disposition'] for p,r in reviews}
expected='incomplete' if dispositions & {'insufficient_context','unable_to_complete'} else ('repair_needed' if 'repair_needed' in dispositions else 'satisfactory')
check('Pair status follows the actual reviews',task['evaluation']['status']==expected)
refs=task['evaluation']['profile_refs']
check('Task profile references include ID/version/path/hash',len(refs)==2 and all(isinstance(r,dict)
      and {'id','version','path','content_sha256_lf'}<=set(r)
      and read_json(r['path'])['id']==r['id'] and read_json(r['path'])['version']==r['version']
      and text_digest(Path(r['path']).read_text(encoding='utf-8'))==r['content_sha256_lf'] for r in refs))
runtime=read_json(RUN/'test-records/runtime-summary.json')
check('Three actual roles, all Sol 6.1 medium',len(runtime)==3 and all(r['settings'] and all(s=={'model':'gpt-6.1-sol','reasoning_effort':'medium'} for s in r['settings']) for r in runtime))
check('Direct completion retained for every role',all(r['completion_count']==1 for r in runtime))
main=read_json(RUN/'test-records/main-runtime.json')
spawns=[]
for e in main['events']:
    i=e['item']
    if i.get('type')=='function_call' and i.get('name','').endswith('spawn_agent'):
        a=json.loads(i['arguments']);spawns.append({'timestamp':e['timestamp'],'arguments':a})
check('Exactly two isolated launches',len(spawns)==2 and all(s['arguments'].get('fork_turns')=='none' for s in spawns))
finals=[]
for r in runtime:
    if r['agent_path']=='/root/e02_002_main':continue
    name=r['agent_path'].split('/root/e02_002_main/',1)[1].replace('/','__')
    events=read_json(RUN/'test-records'/(name+'-runtime.json'))['events']
    finals.extend(e['timestamp'] for e in events if e['item'].get('phase',e['item'].get('channel')) in ('final','final_answer'))
check('Both launches preceded either completion',len(finals)==2 and len(spawns)==2 and max(s['timestamp'] for s in spawns)<min(finals))
write_json(RUN/'test-records/checks.json',{'all_passed':all(r['passed'] for r in checks),'checks':checks,'changed_inputs':changed,'review_receipts':receipts,
    'limit':'These checks do not judge prose quality, comparison-note accuracy or whether an evaluator improperly used absence of change as a reason for repair. Those points require assessment against the same inputs.'})
print(len(checks),'checks; all passed:',all(r['passed'] for r in checks))
print([r for r in checks if not r['passed']])
