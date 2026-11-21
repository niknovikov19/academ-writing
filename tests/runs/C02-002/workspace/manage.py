from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C02-002/workspace'; B=S/'work/C02-002'; M=W/'materials/paper-project-v1/project'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json
from assignment import text_digest
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def save(p,v): write_json(p,v)
def prepare(version):
 c=read_json(B/f'writer-candidate-{version}.json')
 for profile in ['general-writing','discussion-structure']:
  cid=f'C02-002-{profile}-{version}'; d=B/'contexts'/cid; d.mkdir(parents=True,exist_ok=True)
  out=B/'outputs/evaluators'/profile/f'section-2-statements-{version}-review.json'; out.parent.mkdir(parents=True,exist_ok=True); assert not out.exists()
  guidance=[('evaluator','instructions/evaluator.md'),('development-levels','instructions/development-levels.md'),('assignment-boundary','instructions/assignment-boundary.md'),('evaluator-sources','instructions/evaluator-sources.md'),('review-skeleton','templates/review.json'),('review-contract','templates/README.md'),(profile,f'instructions/evaluation/{profile}.json'),('prototype-scoring','instructions/evaluation/scoring.json'),('evaluation-profiles','instructions/evaluation/README.md')]
  guidance+= [('writing-rules','instructions/writing-rules.md')] if profile=='general-writing' else [('paper-architecture','instructions/paper-architecture.md'),('paper-architecture-discussion','instructions/paper-architecture-discussion.md')]
  manuscript=[(c['candidate_id'],S/c['path']),('section-2-original',M/'manuscript/documents/statements/section-2.md'),('section-2-annotations',M/'manuscript/documents/annotations/section-2.md'),('section-2-planning',M/'manuscript/documents/planning-notes/section-2.md'),('section-1-statements',M/'manuscript/documents/statements/section-1.md'),('model-terminology',M/'manuscript/documents/terminology/model-and-rate-shifts.md'),('wm-measures',M/'manuscript/documents/terminology/wm-measures.md')]
  context=read_json(W/'templates/context.json'); context.update(context_id=cid,task_id='C02-002',role='evaluator',candidate_id=c['candidate_id'],operation='evaluate',output_level='statements',scope_ref='work/C02-002/task.json',assignment_ref=(d/'assignment.md').relative_to(S).as_posix())
  for sid,rel in guidance:
   p=W/rel; span='Review section only' if sid=='review-contract' else 'whole file'
   context['guidance_refs'].append(dict(module_id=sid,path=p.as_posix(),content_sha256_lf=digest(p)))
  context['entries']=[dict(source_id=sid,path=p.as_posix(),content_sha256_lf=digest(p)) for sid,p in manuscript]
  context['reading']={'mode':'listed','allowed_sources':[dict(source_id=sid,span='Review section only' if sid=='review-contract' else 'whole file') for sid,_ in guidance+manuscript]}
  save(d/'context.json',context)
  txt=f'''# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task below. Return a review without revising the manuscript.

Folders: Materials = {M.as_posix()}; Workflow = {W.as_posix()}; Work = {B.as_posix()}.

## Text to assess

Title: Discussion Section 2 statements, continuous view
File: Work/outputs/writer/section-2-statements-{version}.md
Location: whole file
Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: {S.as_posix()}/request.md (provenance only).

## Evaluation

Profile: {profile}, version 0.1, Workflow/instructions/evaluation/{profile}.json.
Comparison original: Materials/manuscript/documents/statements/section-2.md, whole file.
Check whether clarity and logical flow improve while scientific claims, qualifications, paragraph grouping and statement level are preserved. Reordering statements within a paragraph was permitted. Assess this three-paragraph section within its assigned role; annotations and planning notes provide context rather than new editing restrictions.
Scientific evidence scope: preservation against the original and supplied manuscript context; no independent citation verification. Shared annotations contain selected-source accounts, not newly verified primary papers. No external retrieval is authorized.

## Return

Review file: Work/outputs/evaluators/{profile}/section-2-statements-{version}-review.json
Use format 0.3 from the linked skeleton and Review field contract. Assess every criterion using the shared scoring scale. Each sources_used entry contains only source_id. Write only the assigned review file; return its path and consequential limitations. Do not edit manuscripts or workflow records.

## Instructions and permitted sources

Shared guidance below permits whole-file reading except review-contract, which permits only the Review section.
'''
  for sid,rel in guidance: txt+=f'- `{sid}` — {sid.replace("-"," ")}: Workflow/{rel}'+(' (Review section only)' if sid=='review-contract' else '')+'\n'
  txt+='\nManuscript context below permits whole-file reading. IDs are defined once here.\n'
  for sid,p in manuscript:
   path='Work/'+p.relative_to(B).as_posix() if B in p.parents else 'Materials/'+p.relative_to(M).as_posix()
   txt+=f'- `{sid}` — {sid.replace("-"," ")}: {path}\n'
  txt+=f'''\nOnly listed files/spans are permitted; links do not expand access. Request additional sources through main. Do not read prior verdicts, writer rationale, test controls or process logs.

## Review identifiers

review_id: {cid}-review
task_id: C02-002
candidate_id: {c['candidate_id']}
candidate_sha256_lf: {c['content_sha256_lf']}
context_id: {cid}
profile: {{"id":"{profile}","version":"0.1"}}
evaluator_id: supplied by identity-only follow-up after launch.
'''
  (d/'assignment.md').write_text(txt,encoding='utf-8')
  bindings={str(p):digest(p) for _,p in manuscript}; bindings.update({str(W/r):digest(W/r) for _,r in guidance}); bindings[str(d/'context.json')]=digest(d/'context.json'); bindings[str(d/'assignment.md')]=digest(d/'assignment.md')
  launch=f'Act as the evaluator. Read the Markdown assignment at {(d/"assignment.md").as_posix()}. Use {S.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment\'s Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.'
  save(d/'dispatch.json',dict(launch=launch,model='gpt-6.1-sol',reasoning_effort='medium',fork_turns='none',worker_id=None,bindings=bindings,allowed_sources=context['reading']['allowed_sources'],prepared=True))
 print('Prepared both assignments and pinned all sources for',version)
def validate_pair(version):
 from review import check_review
 from records import check_task
 check_task(B/'task.json',B/'input-candidate.json',S)
 results=[]
 for profile,worker in [('general-writing','general'),('discussion-structure','discussion')]:
  d=B/'contexts'/f'C02-002-{profile}-{version}'; dispatch=read_json(d/'dispatch.json')
  for p,h in dispatch['bindings'].items(): assert digest(p)==h, 'Changed dispatch source: '+p
  r=B/'outputs/evaluators'/profile/f'section-2-statements-{version}-review.json'
  result=check_review(r,B/f'writer-candidate-{version}.json',W/f'instructions/evaluation/{profile}.json',d/'context.json',S,f'/root/c02_002_main/{worker}_{version}')
  save(d/'receipt.json',result); results.append(result)
 t=read_json(B/'task.json'); t['progress']['review_round']+=1; t['status']='review received'; t['evaluation']['status']='satisfactory' if all(r['disposition']=='satisfactory' for r in results) else ('repair_needed' if all(r['disposition'] in ['satisfactory','repair_needed'] for r in results) else 'incomplete'); t['progress']['next_action']='Apply section 11 stopping decision.'; save(B/'task.json',t); check_task(B/'task.json',B/'input-candidate.json',S)
 print(results)
if __name__=='__main__':
 if sys.argv[1]=='validate': validate_pair(sys.argv[2])
 else: prepare(sys.argv[1])

