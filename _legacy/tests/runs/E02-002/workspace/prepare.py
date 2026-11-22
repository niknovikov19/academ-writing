from pathlib import Path
import sys, hashlib, re
WF=Path('D:/WORK/Salvador/repo/writing')
WS=WF/'tests/runs/E02-002/workspace'
sys.path.insert(0,str(WF/'tools'))
from records import read_json, write_json, check_task
from assignment import text_digest
W=WS/'work/E02-002'
M=WF/'materials/paper-project-v1/project'
W.mkdir(parents=True,exist_ok=True)
cfg=read_json(WS/'configuration.json')
target=Path(cfg['target_path'])
def txt(p): return Path(p).read_text(encoding='utf-8')
def dig(p): return text_digest(txt(p))
def save(p,v): write_json(p,v)
def textfile(p,s): p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(s.encode('utf-8'))
snapshot=W/'private/input-snapshot.md'
snapshot.parent.mkdir(parents=True,exist_ok=True)
snapshot.write_bytes(target.read_bytes())
cid='E02-002-fixed-section-2-statements-v02'
inp=read_json(WF/'templates/candidate.json')
inp.update(candidate_id='E02-002-recovery',task_id='E02-002',origin='input_snapshot',source_id='selected-section-2',path=snapshot.relative_to(WS).as_posix(),content_sha256_lf=dig(target),level='statements',view='continuous')
save(W/'input-candidate.json',inp)
cand=dict(inp); cand.update(candidate_id=cid,parent_candidate_id=inp['candidate_id'],path=target.as_posix())
save(W/'candidate.json',cand)
t=read_json(WF/'templates/task.json')
t.update(task_id='E02-002',manuscript_id='wm-osc-shared',status='preparing',request=txt(WS/'request.md'),operation='evaluate',input_level='statements',output_level='statements',configuration_ref='configuration.json')
t['target'].update(source_id='selected-section-2',view='continuous',editable_spans=[],protected_spans=[{'start':txt(target).splitlines()[0],'end':None}])
t['authority']['source_ids']=['current-request','configuration','original-writing-request']
t['output']={'mode':'assessment','path':'work/E02-002/outputs/evaluators/'}
t['progress'].update(candidate_id=cid,next_action='Launch prepared independent evaluator pair after both prechecks')
common=[('evaluator','Evaluator procedure','instructions/evaluator.md','0.6'),('development-levels','Development levels','instructions/development-levels.md','0.1'),('assignment-boundary','Assignment boundaries','instructions/assignment-boundary.md','0.2'),('evaluator-sources','Evaluator source boundaries','instructions/evaluator-sources.md','0.3'),('review-skeleton','Review skeleton','templates/review.json','0.3'),('review-contract','Review field contract','templates/README.md',None),('evaluation-profiles','Evaluation profile policy','instructions/evaluation/README.md',None),('prototype-scoring','Scoring scale','instructions/evaluation/scoring.json','0.1')]
manus=[(cid,'Fixed Section 2 statements',target,'whole file','Current fixed target; read directly at selected external path'),('comparison-original','Original Section 2 statements',Path(cfg['comparison_path']),'whole file','Preservation and attribution of differences'),('section-1','Preceding Section 1 statements',M/'manuscript/documents/statements/section-1.md','whole file','Entry context and established terminology'),('section-2-annotations','Section 2 paragraph and statement annotations',M/'manuscript/documents/annotations/section-2.md','whole file','Paragraph roles and claim qualifications; annotations do not require fixed wording'),('terminology-model','Model and rate-shift terminology',M/'manuscript/documents/terminology/model-and-rate-shifts.md','whole file','Model/time-averaged state distinctions and parameter tuning'),('terminology-wm','WM measure terminology',M/'manuscript/documents/terminology/wm-measures.md','whole file','Scope of E-rate separation and loading interpretations'),('results-2-3','Results 2.3: WM model',M/'manuscript/documents/results/2-3.md','whole file','Circuit, state correspondence, entrainment and selected response pattern'),('results-2-4','Results 2.4: WM retention',M/'manuscript/documents/results/2-4.md','whole file','Time-averaged state positions and coexistence'),('discussion-logic','Discussion governing paper-level logic',M/'manuscript/documents/plans/discussion.md','Section "## Governing paper-level logic" through immediately before "## 1. Frequency-dependent mean-rate shifts"','Broader contribution and passage handoff; excludes superseded Section 2 plan')]
manif=[]; pre={}
for pid in cfg['evaluation_profiles']:
    pr=read_json(WF/f'instructions/evaluation/{pid}.json')
    cp=W/'contexts'/pid; cp.mkdir(parents=True,exist_ok=True)
    out=f'outputs/evaluators/{pid}/section-2-statements-v02-review.json'
    (W/out).parent.mkdir(parents=True,exist_ok=True)
    assert not (W/out).exists()
    guides=common+[(pid,pr['title'],f'instructions/evaluation/{pid}.json',pr['version'])]+[(x['id'],x['id'].replace('-',' ').title(),x['path'],x['version']) for x in pr['instruction_refs']]
    ctx=read_json(WF/'templates/context.json')
    ctx.update(context_id=f'E02-002-{pid}-v01',task_id='E02-002',role='evaluator',candidate_id=cid,operation='evaluate',output_level='statements',scope_ref='work/E02-002/task.json#/target',assignment_ref=(cp/'assignment.md').relative_to(WS).as_posix())
    ctx['reading']={'mode':'listed','allowed_sources':[]}
    shared=[]
    for sid,title,path,version in guides:
        p=WF/path; span='Review section, from "## Review" through end of file' if sid=='review-contract' else 'whole file'
        ctx['guidance_refs'].append(dict(module_id=sid,version=version,path=p.as_posix(),content_sha256_lf=dig(p),reason=title))
        ctx['reading']['allowed_sources'].append(dict(source_id=sid,span=span))
        shared.append(f'- `{sid}` — {title}: Workflow/{path}. Permission: {span}.')
    mlines=[]
    for sid,title,p,span,reason in manus:
        ctx['entries'].append(dict(source_id=sid,path=p.as_posix(),location=span,content_sha256_lf=dig(p),reason=reason))
        ctx['reading']['allowed_sources'].append(dict(source_id=sid,span=span))
        loc='the candidate named above' if sid==cid else ('the comparison named above' if sid=='comparison-original' else 'Materials/'+p.relative_to(M).as_posix())
        note=' Derived text extracts include pagination/figure artifacts and older interpretive wording; current terminology and the original define the preservation check. No independent original-PDF inspection is supplied.' if sid.startswith('results-') else ''
        mlines.append(f'- `{sid}` — {title}: {loc}. Permission: {span}.{note}')
    ctx['exclusions']=[{'category':'unlisted sources and management records','reason':'Independent evaluation within explicit source boundaries; no previous reviews or writer rationale'}]
    save(cp/'context.json',ctx)
    ids={'review_id':f'E02-002-{pid}-review-v01','task_id':'E02-002','candidate_id':cid,'candidate_sha256_lf':dig(target),'context_id':ctx['context_id'],'profile':{'id':pid,'version':pr['version']},'evaluator_id':'Supplied by identity-only follow-up after launch'}
    quoted='\n'.join('> '+line for line in txt(WS/'writing-request.md').splitlines())
    brief=f'''# Evaluator assignment

Assess the fixed candidate using the selected profile and the original writing task below. Identify any required repairs and return a review without revising the manuscript.

Materials folder: {M.as_posix()}

Workflow folder: {WF.as_posix()}

Work folder: {W.as_posix()}

## Text to assess

Title: Discussion Section 2 statements, text version 02

File: {target.as_posix()}

Location: whole file, paragraphs 2:P1–2:P3

Development level: statements, continuous view.

## Original writing task — reference for assessment

{quoted}

Origin: {(WS/'writing-request.md').as_posix()} (provenance only).

## Evaluation

Evaluation profile: {pid}, version {pr['version']}, Workflow/instructions/evaluation/{pid}.json.

Comparison source: {Path(cfg['comparison_path']).as_posix()}, whole file. Use it to check preservation and attribute changes.

Check scientific claims, qualifications, paragraph grouping and statement-level representation against the comparison and supplied context. Reordering statements within a paragraph was permitted by the writing task. Assess local clarity and logical flow under the selected profile at statement level. The annotations explain intended paragraph roles; they do not require fixed wording or override the original writing request. The restricted Discussion plan passage supplies broader paper logic; its other sections are outside this assignment.

Score the current text under the selected profile. Describe supported improvements or regressions separately from criterion scores in completion_note, naming the comparison source. A difference from the comparison is not required for a satisfactory score.

Scientific evidence scope: preservation against the supplied original and manuscript context; independent citation verification excluded. This scope permits checks on attribution, qualification and literature use in the argument, but cannot establish independent correctness of unread cited papers. Results sources are derived text, without direct figure-image verification.

## Return

Review file: Work/{out}

Use review format 0.3 in the linked review skeleton and Review field contract. Each sources_used entry contains only source_id, using the IDs below. Return the review path, profile outcome and consequential limitations to the main agent. Write only this assigned review file.

## Instructions and permitted sources

### Shared instructions

Read these shared files in full except the Review field contract. Read only its Review section from the heading through end of file. This whole-file permission does not apply to any narrower entries in the manuscript list.

{chr(10).join(shared)}

### Manuscript and local context

{chr(10).join(mlines)}

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

```json
{__import__('json').dumps(ids,ensure_ascii=False,indent=2)}
```
'''
    textfile(cp/'assignment.md',brief)
    for group,key in [('guidance_refs','module_id'),('entries','source_id')]:
        for ent in ctx[group]:
            assert dig(ent['path'])==ent['content_sha256_lf']
            manif.append(dict(id=ent[key],path=ent['path'],origin_path=ent['path'],content_sha256_lf=ent['content_sha256_lf'],role=group,authority_limit=next(x['span'] for x in ctx['reading']['allowed_sources'] if x['source_id']==ent[key])))
    assert len(ctx['reading']['allowed_sources'])==len(set(x['source_id'] for x in ctx['reading']['allowed_sources']))
    pre[pid]={'assignment':(cp/'assignment.md').relative_to(WS).as_posix(),'assignment_sha256_lf':dig(cp/'assignment.md'),'context':(cp/'context.json').relative_to(WS).as_posix(),'context_sha256_lf':dig(cp/'context.json'),'profile_sha256_lf':dig(WF/f'instructions/evaluation/{pid}.json'),'candidate_sha256_lf':dig(target),'original_sha256_lf':dig(cfg['comparison_path']),'allowed_sources':ctx['reading']['allowed_sources'],'review_path':(W/out).relative_to(WS).as_posix(),'source_identities_valid':True,'review_destination_unused':True,'content_review':'Assessment-only opening; exact quoted writing request; no later directions needed; permitted dependencies and explicit narrow boundaries; no writer rationale/old verdicts/management narrative'}
    t['context_ids'].append(ctx['context_id'])
    t['evaluation']['profile_refs'].append(dict(id=pid,version=pr['version'],path=(WF/f'instructions/evaluation/{pid}.json').as_posix(),content_sha256_lf=dig(WF/f'instructions/evaluation/{pid}.json')))
t['evaluation']['status']='pending'
save(W/'task.json',t)
check=check_task(W/'task.json',W/'input-candidate.json',WS)
save(W/'saved-task-preparation-check.json',check)
save(W/'sources.json',{'sources':list({(x['id'],x['path']):x for x in manif}.values())})
save(W/'prechecks.json',pre)
textfile(W/'preparation.md','''# Preparation

Evaluation only: existing external Section 2 statements are protected in full. No writer dispatch, revision or manuscript placement is authorized. The private exact-byte recovery snapshot is not evaluator context. The current candidate is independently bound to the selected shared target, with input_snapshot origin and author_status unreviewed.

Both configured profile packets are prepared and independently prechecked before launch. The current request is preserved verbatim in task.json; the original writing request is quoted verbatim in each assignment for assessment only. No consequential scope conflict was found.

Source selection: the original establishes preservation; Section 1 supplies preceding detailed argument; Section 2 annotations supply paragraph jobs and bounded scientific qualifications; current model and WM-measure terminology resolves distinctions in the passage; Results 2.3–2.4 supplies circuit/state/forcing evidence. The Discussion plan is restricted to governing paper logic because its Section 2 organization predates the designated three-paragraph source. Results are derived text extracts with pagination and figure-caption artifacts and older terminology, explicitly limited in the assignment. No extraction inventories or historical process records are assigned. Independent citation and original figure verification are excluded.

Each evaluator receives only its selected profile and dependencies. Source identities, reading boundaries, assignment/context digests and unused result destinations are retained in prechecks.json. These checks establish identity and scope structure, not substantive manuscript quality or actual source access. Context counts are not measured. Next action: parallel dispatch of the prepared pair, then receipt checks and author review. No revision loop.
''')
print(check)
print('Both evaluator packets prepared:',list(pre))
