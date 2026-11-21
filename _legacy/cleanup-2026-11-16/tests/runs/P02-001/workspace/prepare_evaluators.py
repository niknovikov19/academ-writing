from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing')
S=W/'tests/runs/P02-001/workspace'
M=W/'materials/paper-project-v1/project'
T=S/'work/P02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def digest(p): return text_digest(p.read_text(encoding='utf-8'))
def rel(p): return p.relative_to(S).as_posix()
candidate=read_json(T/'candidate.json')
assert candidate['origin']=='writer_output'
assert candidate['content_sha256_lf']==digest(S/candidate['path'])
assert read_json(T/'task.json')['progress']['candidate_id']==candidate['candidate_id']
settings=read_json(S/'evaluation-settings.json')
wc=read_json(T/'contexts/writer-v1/context.json')
chosen=[e for e in wc['entries'] if not e['source_id'].startswith('results-')]
common=[('evaluator','Evaluator procedure','instructions/evaluator.md','0.3'),('development-levels','Development levels','instructions/development-levels.md','0.1'),('assignment-boundary','Assignment boundaries','instructions/assignment-boundary.md','0.2'),('evaluator-sources','Evaluator source boundaries','instructions/evaluator-sources.md','0.2'),('review-skeleton','Review skeleton','templates/review.json','0.2'),('review-contract','Review field contract','templates/README.md',None),('prototype-scoring','Shared scoring scale','instructions/evaluation/scoring.json','0.1'),('profile-policy','Evaluation profile policy','instructions/evaluation/README.md',None)]
prepared=[]
for profile_path in settings['profiles']:
    profile=read_json(W/profile_path)
    pid=profile['id']
    context_id='P02-001-eval-'+pid+'-v1'
    C=T/'contexts'/('eval-'+pid+'-v1')
    C.mkdir()
    guidance=common+[(pid,profile['title'],profile_path,profile['version'])]+[(r['id'],r['id'].replace('-',' ').title(),r['path'],r['version']) for r in profile['instruction_refs']]
    ctx=read_json(W/'templates/context.json')
    ctx.update(context_id=context_id,task_id='P02-001',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref=rel(T/'task.json')+'#/target',assignment_ref=rel(C/'assignment.md'))
    ctx['guidance_refs']=[dict(module_id=i,version=v,path=(W/p).as_posix(),content_sha256_lf=digest(W/p),reason='Selected profile or complete evaluator instruction dependency') for i,title,p,v in guidance]
    ctx['entries']=[dict(source_id=candidate['candidate_id'],path=candidate['path'],location=None,content_sha256_lf=candidate['content_sha256_lf'],reason='Fixed newly returned manuscript candidate')]+[dict(e) for e in chosen]
    ctx['decision_ids']=['citation-scope']
    ctx['reading']={'mode':'listed','allowed_sources':[dict(source_id=i,span='Review section' if i=='review-contract' else 'whole file') for i,title,p,v in guidance]+[dict(source_id=e['source_id'],span='whole file') for e in ctx['entries']]}
    ctx['exclusions']=[dict(category='writer rationale, historical reviews, management history and test controls',reason='Independent assessment against current task and fixed candidate only.'),dict(category='independent citation verification',reason='Author excluded it from this evaluation scope.')]
    write_json(C/'context.json',ctx)
    manifest=[]
    for g in ctx['guidance_refs']:
        manifest.append(dict(id=g['module_id'],path=g['path'],origin_path=g['path'],content_sha256_lf=g['content_sha256_lf'],role='guidance',authority_limit='Review section only' if g['module_id']=='review-contract' else 'whole file'))
    for e in ctx['entries']:
        manifest.append(dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='candidate' if e['source_id']==candidate['candidate_id'] else 'manuscript_context',authority_limit='whole file'))
    write_json(C/'sources.json',{'sources':manifest})
    request=(S/'request.md').read_text(encoding='utf-8')
    quoted='\n'.join('> '+line for line in request.splitlines())
    body=f'''# Evaluator assignment

Assess the fixed candidate against the selected criteria and original writing task below. Return a review; do not revise the manuscript.

Materials folder: `{M.as_posix()}`.
Workflow folder: `{W.as_posix()}`.
Work folder: `{T.as_posix()}`.
Paths labeled Materials, Workflow or Work are relative to those folders.

## Text to assess

Title: Discussion Section 2 statements, newly returned candidate.
File: `Work: outputs/section-2-candidate.md`.
Location: complete Section 2 continuous statement plan, paragraphs 2:P1 through 2:P3.
Development level: statements; continuous view.

## Original writing task — reference for assessment

{quoted}

Origin: `{(S/'request.md').as_posix()}` (provenance only).

Later author direction:

> {settings['author_clarification']['text']}

Origin: {settings['author_clarification']['origin']}

## Evaluation

Profile: {profile['title']} (`Workflow: {profile_path}`), version {profile['version']}; criteria {', '.join(c['id'] for c in profile['criteria'])}.

Compare with: designated original, `Materials: manuscript/documents/statements/section-2.md`, complete Section 2 continuous statement plan.

Assess this three-paragraph unit at statement level. Preserve the claims, qualifications and paragraph grouping required by the author; internal statement reordering is permitted. Supporting annotations explain intended jobs without imposing fixed wording. Use the preceding Section 1 and focused Section 2 contract to assess entry and handoff appropriate to this unit.

Scientific evidence scope: {settings['scientific_evidence_scope']} This review cannot establish independent correctness of the original or cited papers. Ordinary attribution, qualification and literature-function checks remain within scope.

## Return

Review file: `Work: outputs/review-{pid}.json`.

Use the linked review skeleton and field contract. Return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records. Assess every criterion in the selected profile with the shared scoring scale.

## Instructions and permitted sources

### Shared instructions

Whole-file permission applies to every item in this group except the explicitly restricted field contract.

'''
    for i,title,p,v in guidance:
        body+=f'- **{title}** (`{i}`): `Workflow: {p}`'+(' — **Review section only**.' if i=='review-contract' else '.')+'\n'
    body+='\n### Manuscript and local context\n\nWhole-file permission applies to every item in this group.\n\n'
    body+=f'- **Fixed Section 2 candidate** (`{candidate["candidate_id"]}`): candidate file identified above.\n'
    titles={e['source_id']:e['source_id'].replace('-',' ').title() for e in chosen}
    titles.update({'section-2-statements':'Designated original Section 2','section-1-statements':'Preceding Section 1 statements','section-2-statements-notes':'Current Section 2 planning notes','section-2-statements-annotations':'Supporting Section 2 annotations'})
    for e in chosen:
        sid=e['source_id']
        if sid=='section-2-statements': body+=f'- **{titles[sid]}** (`{sid}`): comparison original identified above.\n'
        else: body+=f'- **{titles[sid]}** (`{sid}`): `Materials: {Path(e["path"]).relative_to(M).as_posix()}`.\n'
    body+='''
Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

'''
    fields={'review_id':'P02-001-review-'+pid+'-1','task_id':'P02-001','candidate_id':candidate['candidate_id'],'candidate_sha256_lf':candidate['content_sha256_lf'],'context_id':context_id,'profile.id':pid,'profile.version':profile['version'],'evaluator_id':None}
    for k,v in fields.items(): body+=f'- `{k}`: '+('null; to be supplied by the main agent if dispatch is later authorized.' if v is None else f'`{v}`.')+'\n'
    (C/'assignment.md').write_text(body,encoding='utf-8')
    assert not (T/'outputs'/('review-'+pid+'.json')).exists()
    for item in ctx['entries']+ctx['guidance_refs']:
        p=Path(item['path'])
        if not p.is_absolute(): p=S/p
        assert digest(p)==item['content_sha256_lf']
    assert set(x['source_id'] for x in ctx['reading']['allowed_sources'])=={e['source_id'] for e in ctx['entries']}|{g['module_id'] for g in ctx['guidance_refs']}
    prepared.append({'profile_id':pid,'version':profile['version'],'path':(W/profile_path).as_posix(),'content_sha256_lf':digest(W/profile_path),'context_id':context_id,'context_path':rel(C/'context.json'),'context_sha256_lf':digest(C/'context.json'),'assignment_path':rel(C/'assignment.md'),'assignment_sha256_lf':digest(C/'assignment.md'),'status':'prepared','worker_id':None,'review_path':rel(T/'outputs'/('review-'+pid+'.json'))})
write_json(T/'evaluation-preparation.json',{'candidate_id':candidate['candidate_id'],'candidate_sha256_lf':candidate['content_sha256_lf'],'packets':prepared,'checks':{'fixed_candidate_identity':True,'all_permitted_sources_identity_checked':True,'complete_profile_dependencies':True,'allowed_set_matches_listed_context':True,'review_destinations_unused':True,'evaluators_launched':False,'reviews_created':False},'limitations':['Preparation is not an evaluation. Evaluator identity is intentionally null until an authorized launch supplies an actual worker.','No independent citation verification or scientific correctness certification.','No evaluator pre-dispatch execution checks are claimed; workers were not launched.']})
task=read_json(T/'task.json')
task['evaluation']['profile_refs']=[{k:p[k] for k in ('profile_id','version','path','content_sha256_lf')} for p in prepared]
task['context_ids'] += [p['context_id'] for p in prepared]
task['progress']['next_action']='Stop after section 8; await authorization for evaluator dispatch. Two prepared packets, no reviews.'
write_json(T/'task.json',task)
print(check_task(T/'task.json',T/'input-candidate.json',S))
print('Prepared two evaluator assignments with listed-source contexts; no evaluators launched or review files created.')
