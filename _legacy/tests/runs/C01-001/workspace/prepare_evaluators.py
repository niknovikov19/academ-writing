from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; M=W/'materials/paper-project-v1/project'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
import json
def h(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def save(p,v): write_json(p,v)
roundno=int(sys.argv[1]) if len(sys.argv)>1 else 1
candidate=read_json(B/f'candidate-0{roundno}.json'); task=read_json(B/'task.json')
for profile_id in ['general-writing','discussion-structure']:
 cid=f'C01-001-eval-{roundno}-{profile_id}'; D=B/'contexts'/f'eval-{roundno}-{profile_id}'; D.mkdir(exist_ok=True)
 profilepath=W/f'instructions/evaluation/{profile_id}.json'; profile=read_json(profilepath)
 guidance=[('evaluator','Evaluator procedure','instructions/evaluator.md','whole file'),('development-levels','Development levels','instructions/development-levels.md','whole file'),('assignment-boundary','Assignment boundaries','instructions/assignment-boundary.md','whole file'),('evaluator-sources','Evaluator source boundaries','instructions/evaluator-sources.md','whole file'),('review-skeleton','Review JSON skeleton','templates/review.json','whole file'),('review-contract','Review field contract','templates/README.md','Review section only'),('evaluation-profiles','Evaluation profile policy','instructions/evaluation/README.md','whole file'),(profile_id,profile['title'],f'instructions/evaluation/{profile_id}.json','whole file'),('prototype-scoring','Shared scoring scale','instructions/evaluation/scoring.json','whole file')]+[(i['id'],i['id'].replace('-',' ').title(),i['path'],'whole file') for i in profile['instruction_refs']]
 manuscript=[(candidate['candidate_id'],'Section 2 candidate',S/candidate['path'],'whole file'),('section-2-original','Original Section 2 statements',M/'manuscript/documents/statements/section-2.md','whole file'),('section-1','Preceding Section 1 statements',M/'manuscript/documents/statements/section-1.md','whole file'),('section-2-planning','Section 2 planning notes',M/'manuscript/documents/planning-notes/section-2.md','whole file'),('section-2-annotations','Section 2 role annotations',M/'manuscript/documents/annotations/section-2.md','whole file'),('model-terminology','Model and rate-shift terminology',M/'manuscript/documents/terminology/model-and-rate-shifts.md','whole file'),('wm-measures','WM measures',M/'manuscript/documents/terminology/wm-measures.md','whole file')]
 ctx=read_json(W/'templates/context.json'); ctx.update(context_id=cid,task_id='C01-001',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref='work/C01-001/task.json',assignment_ref=str((D/'assignment.md').relative_to(S)).replace('\\','/'))
 ctx['reading']={'mode':'listed','allowed_sources':[]}
 for sid,title,p,span in guidance:
  ctx['guidance_refs'].append({'module_id':sid,'version':profile['version'] if sid==profile_id else 'current','path':str(W/p),'content_sha256_lf':h(W/p),'reason':title}); ctx['reading']['allowed_sources'].append({'source_id':sid,'span':span})
 for sid,title,p,span in manuscript:
  ctx['entries'].append({'source_id':sid,'path':str(p),'location':None,'content_sha256_lf':h(p),'reason':title}); ctx['reading']['allowed_sources'].append({'source_id':sid,'span':span})
 save(D/'context.json',ctx); save(D/'sources.json',{'sources':[{'id':e.get('source_id',e.get('module_id')),'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'permitted assessment source','authority_limit':next(x['span'] for x in ctx['reading']['allowed_sources'] if x['source_id']==e.get('source_id',e.get('module_id')))} for e in ctx['guidance_refs']+ctx['entries']]})
 reviewpath=f'outputs/review-{roundno}-{profile_id}.json'
 text=f'''# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task. Return a review without revising manuscript text.

Materials: `{M}`. Workflow: `{W}`. Work: `{B}`.

## Text to assess

Title: Section 2 statements, continuous view.
File: `Work: {Path(candidate['path']).relative_to('work/C01-001').as_posix()}`.
Location: whole file. Development level: statements.

## Original writing task — reference for assessment

'''+''.join('> '+line+'\n' for line in task['request'].splitlines())+f'''
Origin: `{S/'request.md'}` (provenance only).

## Evaluation

Selected profile: `{profile_id}`, version `{profile['version']}`, `Workflow: instructions/evaluation/{profile_id}.json`.
Compare with the original Section 2 statements listed below. Check whether the candidate improves clarity and logical flow while preserving scientific claims, qualifications and three-paragraph grouping at statement level. Reordering within paragraphs was permitted. Assess this passage's role using the preceding section, Section 2 planning and annotations. Annotations support interpretation without imposing fixed wording.

Scientific evidence scope: preservation against original and supplied manuscript context; no independent citation verification. This can establish preservation within that scope, not independent correctness of original claims or citations. Source links within manuscript notes are not permission to retrieve additional evidence.

## Return

Write only `Work: {reviewpath}`. Use review format 0.3 in the linked skeleton and Review field contract. Each sources_used entry contains only source_id. Assess every selected criterion under the shared scale; return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records.

## Instructions and permitted sources

### Shared instructions

The following files are permitted whole except the Review field contract, limited to its Review section:

'''
 for sid,title,p,span in guidance: text+=f'- `{sid}` — {title}: `Workflow: {p}`'+(' — Review section only.' if span!='whole file' else '.')+'\n'
 text+='\n### Manuscript context\n\nAll following entries have whole-file permission.\n\n'
 for sid,title,p,span in manuscript:
  root='Work' if sid==candidate['candidate_id'] else 'Materials'; rel=p.relative_to(B if root=='Work' else M).as_posix(); text+=f'- `{sid}` — {title}: `{root}: {rel}`.\n'
 text+='\nOnly the listed files and boundaries are permitted. Linked files do not expand access. Request additional context through the main agent. Do not read prior verdicts, writer rationale or historical process logs. Annotations include source references and historical explanatory notes; these are supplied context rather than newly verified primary evidence.\n\n### Review identifiers\n\n'
 ids={'review_id':f'C01-001-review-{roundno}-{profile_id}','task_id':'C01-001','candidate_id':candidate['candidate_id'],'candidate_sha256_lf':candidate['content_sha256_lf'],'context_id':cid,'profile':{'id':profile_id,'version':profile['version']},'evaluator_id':f'/root/c01_001_main/eval_{roundno}_'+('general' if profile_id=='general-writing' else 'discussion')}
 text+='```json\n'+json.dumps(ids,ensure_ascii=False,indent=2)+'\n```\n'; (D/'assignment.md').write_text(text,encoding='utf-8')
 # Bind exact allowed set, all source identities, assignment/context/candidate/config identities before launch.
 save(D/'precheck.json',{'prepared':True,'unused_review_destination':not (B/reviewpath).exists(),'candidate_record_sha256_lf':h(B/f'candidate-0{roundno}.json'),'assignment_sha256_lf':h(D/'assignment.md'),'context_sha256_lf':h(D/'context.json'),'source_manifest_sha256_lf':h(D/'sources.json'),'configuration_sha256_lf':h(S/'configuration.json'),'saved_task_check':check_task(B/'task.json',B/'input-candidate.json',S),'sources_checked':[{'id':e.get('source_id',e.get('module_id')),'path':e['path'],'content_sha256_lf':e['content_sha256_lf']} for e in ctx['guidance_refs']+ctx['entries']],'allowed_sources':ctx['reading']['allowed_sources']})
 task['context_ids'].append(cid)
# Save task only after both packets prepared; pair is ready but not yet dispatched.
task['progress']['next_action']='Launch both prepared independent evaluators'; save(B/'task.json',task); save(B/f'task-check-eval-{roundno}-prepared.json',check_task(B/'task.json',B/'input-candidate.json',S)); print('Both evaluator packets prepared and identity-pinned.')
