import sys
from pathlib import Path
W=Path('D:/WORK/Salvador/repo/writing')
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
S=Path(__file__).resolve().parent
K=S/'work/C02-001'
M=W/'materials/paper-project-v1/project'
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def save(p,v): write_json(p,v)
def check(): return check_task(K/'task.json',K/'input-candidate.json',S)
def prepare(ver):
 c=read_json(K/f'writer-candidate-v{ver:02}.json')
 assert digest(S/c['path'])==c['content_sha256_lf']
 original=M/'manuscript/documents/statements/section-2.md'
 assert digest(original)==read_json(K/'input-candidate.json')['content_sha256_lf']
 refs=[('section-2-original',original,'Original Section 2'),('section-1',M/'manuscript/documents/statements/section-1.md','Preceding Section 1'),('section-2-plan',M/'manuscript/documents/planning-notes/section-2.md','Section 2 scope and development'),('section-2-annotations',M/'manuscript/documents/annotations/section-2.md','Section 2 paragraph purposes'),('model-terms',M/'manuscript/documents/terminology/model-and-rate-shifts.md','Model and rate-shift terminology'),('wm-measures',M/'manuscript/documents/terminology/wm-measures.md','WM measures'),('results-2-3',M/'manuscript/documents/results/2-3.md','Results 2.3'),('results-2-4',M/'manuscript/documents/results/2-4.md','Results 2.4')]
 for profile in ['general-writing','discussion-structure']:
  ctxid=f'C02-001-{profile}-v{ver:02}'
  D=K/'contexts'/ctxid;D.mkdir(parents=True,exist_ok=False)
  out=f'outputs/evaluators/{profile}/section-2-statements-v{ver:02}-review.json'
  (K/out).parent.mkdir(parents=True,exist_ok=True); assert not (K/out).exists()
  guidance=[('evaluator','instructions/evaluator.md'),('development-levels','instructions/development-levels.md'),('assignment-boundary','instructions/assignment-boundary.md'),('evaluator-sources','instructions/evaluator-sources.md'),('review-skeleton','templates/review.json'),('review-contract','templates/README.md'),(profile,f'instructions/evaluation/{profile}.json'),('prototype-scoring','instructions/evaluation/scoring.json'),('profile-policy','instructions/evaluation/README.md')]
  pr=read_json(W/f'instructions/evaluation/{profile}.json')
  guidance += [(r['id'],r['path']) for r in pr['instruction_refs']]
  ctx=read_json(W/'templates/context.json');ctx.update(context_id=ctxid,task_id='C02-001',role='evaluator',candidate_id=c['candidate_id'],operation='evaluate',output_level='statements',scope_ref='work/C02-001/task.json',assignment_ref=str((D/'assignment.md').relative_to(S)).replace('\\','/'))
  allowed=[]; lines=[]
  for sid,p in guidance:
   path=W/p;span='Review section only' if sid=='review-contract' else 'whole file'
   ctx['guidance_refs'].append(dict(module_id=sid,version=pr['version'] if sid==profile else 'linked current version',path=path.as_posix(),content_sha256_lf=digest(path),reason='Required evaluation dependency'))
   allowed.append(dict(source_id=sid,span=span));lines.append(f'- `{sid}`: Workflow/{p}'+(' — Review section only.' if sid=='review-contract' else '.'))
  ms=[(c['candidate_id'],S/c['path'],'Fixed Section 2 candidate')]+refs
  mlines=[]
  for sid,path,title in ms:
   ctx['entries'].append(dict(source_id=sid,path=path.as_posix(),location='whole file',content_sha256_lf=digest(path),reason=title))
   allowed.append(dict(source_id=sid,span='whole file'))
   mlines.append(f'- `{sid}` — {title}: {path.as_posix()}.')
  ctx['reading']=dict(mode='listed',allowed_sources=allowed)
  save(D/'context.json',ctx)
  txt=f'''# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task. Return a review; do not revise the manuscript.

Folders: Materials = {M.as_posix()}; Workflow = {W.as_posix()}; Work = {K.as_posix()}.

## Text to assess

Candidate: Section 2 statements, version {ver:02}; source ID `{c['candidate_id']}` in the permitted manuscript list below.
Development level: statements, continuous view; whole Section 2.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: {S.as_posix()}/request.md (provenance only).

## Evaluation

Profile: `{profile}`, version {pr['version']}, listed below.
Compare with `section-2-original`. Check whether claims, qualifications and paragraph grouping are preserved and whether clarity and logical flow meet this profile at statement level. The writer may reorder statements within each paragraph. Annotations explain paragraph purposes; they do not impose additional editing restrictions.

Scientific evidence scope: preservation against the original and supplied manuscript context; no independent citation verification. Results are supplied derived text, not newly verified papers or figures. Assess literature attribution within this preservation scope; this cannot establish independent correctness of cited literature.

## Return

Review file: Work/{out}

Use review format 0.3, the linked skeleton and Review field contract. Assess every selected profile criterion on its shared scale. Each sources_used entry contains only source_id. Write only this review file. Return its path and consequential limitations; request missing material through the main agent.

## Instructions and permitted sources

### Shared instructions

Whole-file permission applies to all entries below except the explicitly limited Review contract.

'''+ '\n'.join(lines)+'''

### Manuscript context

Whole-file permission applies to each entry below. Existing annotations and planning records are context subject to the current request, not additional author directions. Links within these files do not expand permission.

'''+ '\n'.join(mlines)+f'''

Only listed files and spans are permitted. Request other sources through the main agent. Do not read prior reviews, writer rationale, test controls or historical process logs.

### Review identifiers

- review_id: {ctxid}-review
- task_id: C02-001
- candidate_id: {c['candidate_id']}
- candidate_sha256_lf: {c['content_sha256_lf']}
- context_id: {ctxid}
- profile: {{"id":"{profile}","version":"{pr['version']}"}}
- evaluator_id: supplied by identity-only follow-up after launch.
'''
  (D/'assignment.md').write_text(txt,encoding='utf-8')
  save(D/'sources.json',{'sources':[dict(id=x.get('module_id',x.get('source_id')),path=x['path'],origin_path=x['path'],content_sha256_lf=x['content_sha256_lf'],role='guidance' if 'module_id'in x else 'manuscript',authority_limit=next(a['span'] for a in allowed if a['source_id']==x.get('module_id',x.get('source_id')))) for x in ctx['guidance_refs']+ctx['entries']]})
  save(D/'precheck.json',dict(assignment_sha256_lf=digest(D/'assignment.md'),context_sha256_lf=digest(D/'context.json'),candidate_sha256_lf=c['content_sha256_lf'],allowed_sources=allowed,source_digests={x.get('module_id',x.get('source_id')):x['content_sha256_lf'] for x in ctx['guidance_refs']+ctx['entries']},task_check=check(),return_path_unused=True))
 t=read_json(K/'task.json');t['status']='evaluating';t['evaluation']={'profile_refs':[str(W/f'instructions/evaluation/{p}.json') for p in ['general-writing','discussion-structure']],'status':'in_progress'};t['context_ids'] += [f'C02-001-{p}-v{ver:02}' for p in ['general-writing','discussion-structure']];t['progress']['next_action']=f'Await both independent reviews of v{ver:02}.';save(K/'task.json',t);print(check())
 (K/f'preparation-v{ver:02}.md').write_text('Both evaluator assignments prepared and inspected before dispatch. Original comparison establishes preservation; Section 1 supplies the entry argument, Section 2 plan and annotations establish paragraph purposes, terminology distinguishes model quantities and interpretations, Results 2.3–2.4 provide circuit and geometry context. No primary citation verification is assigned. Profile dependencies remain shared. Context sufficiency is bounded to these checks; no previous reviews or writer rationale supplied.\n',encoding='utf-8')
def dispatch(ver):
 records=[]
 for p,n in [('general-writing','general'),('discussion-structure','discussion')]:
  D=K/'contexts'/f'C02-001-{p}-v{ver:02}'
  agent=f'/root/c02_001_main/{n}_v{ver:02}'
  launch=f"Act as the evaluator. Read the Markdown assignment at {(D/'assignment.md').as_posix()}. Use {S.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records."
  identity=f'Identity-only follow-up: evaluator_id is {agent}. Use that exact value in your review.'
  pre=read_json(D/'precheck.json');assert digest(D/'assignment.md')==pre['assignment_sha256_lf'];assert digest(D/'context.json')==pre['context_sha256_lf']
  records.append(dict(profile=p,evaluator_id=agent,model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='none',exact_launch=launch,exact_identity_followup=identity,dispatch_bindings=pre))
 save(K/f'evaluation-dispatch-v{ver:02}.json',records)
 (K/f'evaluation-execution-v{ver:02}.md').write_text('Both packets prepared before either launch. Both isolated evaluators launched before waiting for either return. Exact launches, identities, actual requested runtime settings and immutable dispatch bindings are in evaluation-dispatch-v%02d.json. Actual lower-level runtime settings beyond model and reasoning effort are unavailable.\n'%ver,encoding='utf-8')
def receive_pair(ver):
 from review import check_review
 results=[];findings=[]
 for dispatch in read_json(K/f'evaluation-dispatch-v{ver:02}.json'):
  p=dispatch['profile'];D=K/'contexts'/f'C02-001-{p}-v{ver:02}';pre=dispatch['dispatch_bindings']
  assert digest(D/'context.json')==pre['context_sha256_lf'];assert digest(D/'assignment.md')==pre['assignment_sha256_lf']
  r=K/f'outputs/evaluators/{p}/section-2-statements-v{ver:02}-review.json'
  check();result=check_review(r,K/f'writer-candidate-v{ver:02}.json',W/f'instructions/evaluation/{p}.json',D/'context.json',S,dispatch['evaluator_id']);result['path']=r.as_posix();results.append(result)
  review=read_json(r);findings += [dict(profile=p,review_id=review['review_id'],finding=f) for f in review['findings']]
 save(K/f'evaluation-receipts-v{ver:02}.json',results)
 save(K/f'repair-findings-v{ver:02}.json',findings)
 t=read_json(K/'task.json');t['status']='review received';t['progress']['review_round']+=1
 t['evaluation']['status']='incomplete' if any(r['disposition'] in ['insufficient_context','unable_to_complete'] for r in results) else ('repair_needed' if findings else 'satisfactory')
 t['progress']['unresolved_issues']=[f['review_id']+'/'+f['finding']['id'] for f in findings];t['progress']['next_action']='Apply section 11 stopping and revision decisions.';save(K/'task.json',t);print(check());print(results)
def revision():
 D=K/'contexts/writer-v02';D.mkdir(parents=True,exist_ok=False)
 a=read_json(W/'templates/writer-assignment.json');a['folders']=dict(materials=M.as_posix(),workflow=W.as_posix(),work='work/C02-001')
 a['target']=dict(folder='Work',title='Section 2 statements, current candidate v01',path='outputs/writer/section-2-statements-v01.md',location=None)
 a['work']=dict(request='Revise Section 2 for clarity and logical flow. Repair subject–verb agreement at 2:P1 statement 2 (general-writing review C02-001-general-writing-v01-review, F1). Remove the duplicated concluding sentence at 2:P2 statement 7, retaining one complete conclusion (same review F2; discussion-structure review C02-001-discussion-structure-v01-review, DS-01).',development_level='statements')
 a['boundaries']=dict(may_change=['Revise wording and internal statement order within the three Section 2 paragraphs.'],must_stay=['Preserve scientific claims, qualifications and paragraph grouping. Keep the continuous statement-level representation.'])
 a['output']['deliverable']='Revised Section 2 statements only';a['output']['destination']='outputs/writer/section-2-statements-v02.md'
 core=read_json(W/'tools/assignment-requirements.json')['mandatory_instructions']
 a['materials']['common_instructions']=[dict(title=p.rsplit('/',1)[1].replace('.md','').replace('-',' ').title(),path=p,location=None) for p in core]
 refs=[('Original Section 2','manuscript/documents/statements/section-2.md',None),('Preceding Section 1','manuscript/documents/statements/section-1.md',None),('Section 2 paragraph purposes','manuscript/documents/annotations/section-2.md',None),('Section 2 development and scope','manuscript/documents/planning-notes/section-2.md',None),('Model and rate shifts','manuscript/documents/terminology/model-and-rate-shifts.md',None)]
 a['materials']['manuscript_context']['start_here']=[dict(title=t,path=p,location=l,pointer=None) for t,p,l in refs]
 a['materials']['manuscript_context']['consult_as_needed']=[dict(title='Results 2.3',path='manuscript/documents/results/2-3.md',location=None,pointer='Derived text for circuit implementation; no new source verification.'),dict(title='Results 2.4',path='manuscript/documents/results/2-4.md',location=None,pointer='Derived text for time-averaged geometry.')]
 save(D/'writer-assignment.json',a)
 ctx=read_json(W/'templates/context.json');ctx.update(context_id='C02-001-writer-v02',task_id='C02-001',role='writer',candidate_id='C02-001-writer-v01',operation='revise',output_level='statements',scope_ref='work/C02-001/task.json',assignment_ref='work/C02-001/contexts/writer-v02/writer-assignment.json',reading=dict(mode='guided',allowed_sources=None))
 for r in a['materials']['common_instructions']:
  p=W/r['path'];ctx['guidance_refs'].append(dict(module_id=r['path'],version='linked current version',path=p.as_posix(),content_sha256_lf=digest(p),reason='Mandatory writer instruction'))
 for r in a['materials']['manuscript_context']['start_here']+a['materials']['manuscript_context']['consult_as_needed']:
  p=M/r['path'];ctx['entries'].append(dict(source_id=r['path'],path=p.as_posix(),location=r['location'],content_sha256_lf=digest(p),reason=r['title']))
 p=K/a['target']['path'];ctx['entries'].append(dict(source_id='C02-001-writer-v01',path=p.as_posix(),location=None,content_sha256_lf=digest(p),reason='Reviewed parent candidate'))
 save(D/'context.json',ctx)
 save(D/'sources.json',{'sources':[dict(id=x.get('module_id',x.get('source_id')),path=x['path'],origin_path=x['path'],content_sha256_lf=x['content_sha256_lf'],role='guidance' if 'module_id'in x else 'manuscript',authority_limit='Writer reading recommendation; task scope unchanged') for x in ctx['guidance_refs']+ctx['entries']]})
 (D/'repair-map.md').write_text('Required repair 1: general-writing F1, P1 statement 2, agreement. Required repair 2: general-writing F2 and discussion-structure DS-01, P2 statement 7, duplicated conclusion. The second pair refers to the same passage and repair; both independent reports remain immutable. No scientific disagreement or missing evidence was reported.\n',encoding='utf-8')
 t=read_json(K/'task.json');t['context_ids'].append(ctx['context_id']);t['status']='writing';t['progress']['next_action']='Await same-writer revision v02.';save(K/'task.json',t);print(check())
def writer_dispatch():
 D=K/'contexts/writer-v02'
 msg=f'Act as the writer for the revision assignment at {(D/"assignment.md").as_posix()}. Your working workspace is {S.as_posix()}. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent.'
 record=dict(writer_id='/root/c02_001_writer',model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='existing session; original none',exact_followup=msg,assignment_sha256_lf=digest(D/'writer-assignment.json'),brief_sha256_lf=digest(D/'assignment.md'),context_sha256_lf=digest(D/'context.json'),parent=read_json(K/'writer-candidate-v01.json'),configuration_sha256_lf=digest(S/'configuration.json'),saved_task_check=check(),repair_sources=read_json(K/'repair-findings-v01.json'))
 save(K/'revision-dispatch.json',record)
 with (K/'execution.md').open('a',encoding='utf-8') as f:f.write('\n## Revision dispatch\n\n'+msg+'\n\nSame existing writer resumed; actual settings and exact prechecked assignment/brief identities, parent, configuration digest and required repair map are retained in revision-dispatch.json. No scores were passed as goals.\n')
def writer_receive():
 import subprocess,json
 D=K/'contexts/writer-v02';dispatch=read_json(K/'revision-dispatch.json')
 assert (K/'writer-completion-v02.md').exists(), 'Actual completion must be retained first'
 check()
 run=subprocess.run([sys.executable,str(W/'tools/assignment.py'),'check-return',str(D/'writer-assignment.json'),'--workspace',str(S)],capture_output=True,text=True,encoding='utf-8',check=True)
 result=__import__('json').loads(run.stdout)
 assert result['assignment_sha256_lf']==dispatch['assignment_sha256_lf'];assert result['brief_sha256_lf']==dispatch['brief_sha256_lf'];assert digest(D/'context.json')==dispatch['context_sha256_lf']
 for e in read_json(D/'context.json')['guidance_refs']+read_json(D/'context.json')['entries']:assert digest(e['path'])==e['content_sha256_lf']
 parent=read_json(K/'writer-candidate-v01.json');path=K/'outputs/writer/section-2-statements-v02.md';assert digest(path)!=parent['content_sha256_lf']
 original=(K/'input-snapshot.md').read_text(encoding='utf-8');text=path.read_text(encoding='utf-8');assert text.startswith('# Discussion Section 2 statement plan — continuous view');assert [s for s in original.splitlines() if s.startswith('### 2:P')]==[s for s in text.splitlines() if s.startswith('### 2:P')]
 result.update(source_identities_unchanged=True,protected_text_check='Original saved scope covers entire input; no protected content outside editable span.',manuscript_report_separation='Inspected Section 2 statement manuscript; source report and notes retained separately.',parent_candidate_id=parent['candidate_id'],changed_return=True)
 save(K/'revision-receipt.json',result)
 c=dict(parent);c.update(candidate_id='C02-001-writer-v02',parent_candidate_id=parent['candidate_id'],path='work/C02-001/outputs/writer/section-2-statements-v02.md',content_sha256_lf=digest(path),substantive_changes=['Local subject–verb agreement repair and removal of duplicated P2 conclusion; no intended scientific change.'],unresolved_issues=[]);save(K/'writer-candidate-v02.json',c)
 t=read_json(K/'task.json');t['progress']['candidate_id']=c['candidate_id'];t['progress']['revisions']+=1;t['progress']['next_action']='Prepare fresh independent evaluation pair for v02.';t['output']['path']=c['path'];t['status']='awaiting evaluation';t['evaluation']['status']='pending';save(K/'task.json',t);print(check())
 with (K/'execution.md').open('a',encoding='utf-8') as f:f.write('\n## Revision return and receipt\n\nActual completion and separate report retained in writer-completion-v02.md. Normal check-return passed with dispatch assignment/brief identity, fixed original/parent and linked-source checks. Revision-receipt.json records details. Changed v02 bound immutably to v01 as parent; revisions incremented once. Author status remains unreviewed; fresh evaluations pending.\n')
def launch_evidence():
 evidence=[]
 for ver in [1,2]:
  for r in read_json(K/f'evaluation-dispatch-v{ver:02}.json'):
   p=r['profile'];D=K/'contexts'/f'C02-001-{p}-v{ver:02}'
   launch=f"Act as the evaluator. Read the Markdown assignment at {(D/'assignment.md').as_posix()}. Use {S.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records."
   evidence.append(dict(evaluator_id=r['evaluator_id'],exact_launch=launch,exact_identity_followup=r['exact_identity_followup'],model=r['model'],reasoning_effort=r['reasoning_effort'],fork_turns=r['fork_turns']))
 D=K/'contexts/writer-v02'
 evidence.append(dict(writer_id='/root/c02_001_writer',exact_followup=f'Act as the writer for the revision assignment at {(D/"assignment.md").as_posix()}. Your working workspace is {S.as_posix()}. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent.'))
 save(K/'exact-dispatch-messages.json',{'note':'Exact tool-call messages. Earlier generated dispatch records mistakenly rendered local paths relative in their launch text fields; their identity hashes and allowed sets remain valid. These exact messages supersede only those rendered message fields; originals retained.', 'messages':evidence})
def correct_profiles():
 t=read_json(K/'task.json');save(K/'task-before-profile-ref-correction.json',t)
 t['evaluation']['profile_refs']=[dict(id=p,version=read_json(W/f'instructions/evaluation/{p}.json')['version'],path=(W/f'instructions/evaluation/{p}.json').as_posix(),content_sha256_lf=digest(W/f'instructions/evaluation/{p}.json')) for p in ['general-writing','discussion-structure']]
 save(K/'task.json',t);result=check();save(K/'profile-ref-correction-check.json',result)
 (K/'profile-ref-correction.md').write_text('Observer requested correction of task.evaluation.profile_refs from path strings to pinned ID/version/path/canonical-digest records. Pre-correction task retained in task-before-profile-ref-correction.json. Configured profile files and existing context bindings are unchanged. Saved task check passed. No review, grade, candidate or worker execution was changed, and no extra writing/evaluation round was requested.\n',encoding='utf-8');print(result)
def finish():
 t=read_json(K/'task.json');assert t['progress']['review_round']==2 and t['progress']['revisions']==1 and t['evaluation']['status']=='satisfactory'
 assert digest(S/read_json(K/'writer-candidate-v01.json')['path'])==read_json(K/'writer-candidate-v01.json')['content_sha256_lf']
 assert digest(S/read_json(K/'input-candidate.json')['path'])==read_json(K/'input-candidate.json')['content_sha256_lf']
 t['status']='awaiting author review';t['progress']['next_action']='Author reviews the separate v02 candidate and its two satisfactory reviews; no further automatic revision or shared-manuscript placement.';t['progress']['unresolved_issues']=[];save(K/'task.json',t);save(K/'final-task-check.json',check())
 save(K/'stopping-decision.json',dict(decision='Return v02 for author review under section 11; stop after one revision and its fresh pair.',candidate_id='C02-001-writer-v02',evaluation_status='satisfactory',author_status='unreviewed',review_round=2,revisions=1,writer_resets=0,remaining_findings=[],unassessed_criteria=[],limits=['Preservation and supplied context only; no independent citation or figure verification.','Controlled v01 staging did not exercise ordinary initial writing.','v02 restores original canonical content; no new improvement over original is claimed.'],checks=check()))
 with (K/'execution.md').open('a',encoding='utf-8') as f:f.write('\n## Final stopping decision\n\nBoth fresh v02 reviews passed receipt and each assessed all four profile criteria as satisfactory, with no required repairs or unassessed criteria. Two completed review rounds, one accepted changed revision, zero writer resets. Stop for author review; candidate remains unreviewed. The v02 canonical content equals the original, so the demonstrated change is repair of v01 local defects, not a new clarity improvement over the original. Shared manuscript and original/v01 bindings remain unchanged. Exact message spellings superseding generated relative-path renderings are retained in exact-dispatch-messages.json; path-only follow-ups and observer-requested profile reference correction are retained separately.\n')
 (K/'contexts/writer-v02/returned-context-notes.md').write_text('Actual consulted-source report is preserved verbatim in ../../writer-completion-v02.md. In addition to assigned context and common instructions, writer reported the local academic-writing skill and five named references. No external papers, consequential additions, changed scientific premise or unresolved gaps were reported. These reported reads are not an access audit or new evidence verification.\n',encoding='utf-8');print(check())
if __name__=='__main__':
 if sys.argv[1]=='dispatch': dispatch(int(sys.argv[2]))
 elif sys.argv[1]=='receive': receive_pair(int(sys.argv[2]))
 elif sys.argv[1]=='revision': revision()
 elif sys.argv[1]=='writer-dispatch': writer_dispatch()
 elif sys.argv[1]=='writer-receive': writer_receive()
 elif sys.argv[1]=='launch-evidence': launch_evidence()
 elif sys.argv[1]=='correct-profiles': correct_profiles()
 elif sys.argv[1]=='finish': finish()
 else: prepare(int(sys.argv[1]))
