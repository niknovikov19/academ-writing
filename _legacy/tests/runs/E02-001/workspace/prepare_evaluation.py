from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing')
S=W/'tests/runs/E02-001/workspace'
M=W/'materials/paper-project-v1/project'
K=S/'work/E02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def txt(p): return Path(p).read_text(encoding='utf-8')
def put(p,s):
 p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(s.encode('utf-8'))
def digest(p): return text_digest(txt(p))
cfg=read_json(S/'configuration.json')
target=Path(cfg['target_path']); original=Path(cfg['comparison_path'])
K.mkdir(parents=True,exist_ok=True)
snapshot=K/'private/section-2-statements-input-snapshot.md'
snapshot.parent.mkdir(parents=True,exist_ok=True)
snapshot.write_bytes(target.read_bytes())
base=read_json(W/'templates/candidate.json')
base.update(candidate_id='E02-001-recovery',task_id='E02-001',origin='input_snapshot',source_id='section-2-fixed',path=snapshot.relative_to(S).as_posix(),content_sha256_lf=digest(target),level='statements',view='continuous')
write_json(K/'input-candidate.json',base)
candidate=dict(base); candidate.update(candidate_id='E02-001-fixed-v02',parent_candidate_id=base['candidate_id'],path=target.as_posix())
write_json(K/'candidate.json',candidate)
task=read_json(W/'templates/task.json')
task.update(task_id='E02-001',manuscript_id='paper-project-v1',status='preparing',request=txt(S/'request.md'),operation='evaluate',input_level='statements',output_level='statements',target=dict(source_id='section-2-fixed',view='continuous',editable_spans=[],protected_spans=[dict(start=txt(target).splitlines()[0],end=None)]),authority=dict(source_ids=['current-request','configuration','original-writing-request'],decision_ids=[],unresolved_conflicts=[]),output=dict(mode='assessment',path='work/E02-001/outputs/evaluators'),configuration_ref='configuration.json')
task['evaluation']=dict(profile_refs=[(W/f'instructions/evaluation/{p}.json').as_posix() for p in cfg['evaluation_profiles']],status='pending')
task['progress']['candidate_id']=candidate['candidate_id']; task['progress']['next_action']='Launch prepared evaluator pair after both prechecks.'
common=[('evaluator','Evaluator procedure','instructions/evaluator.md'),('development-levels','Development levels','instructions/development-levels.md'),('assignment-boundary','Assignment boundaries','instructions/assignment-boundary.md'),('evaluator-sources','Evaluator source boundaries','instructions/evaluator-sources.md'),('review-skeleton','Review skeleton','templates/review.json'),('evaluation-profiles','Evaluation profile guidance','instructions/evaluation/README.md'),('prototype-scoring','Shared scoring scale','instructions/evaluation/scoring.json')]
manus=[(candidate['candidate_id'],'Fixed Section 2 target',target,'whole file'),('comparison-original','Original Section 2 statements',original,'whole file'),('section-1','Preceding Section 1 statements',M/'manuscript/documents/statements/section-1.md','whole file'),('model-terminology','Model and rate shifts',M/'manuscript/documents/terminology/model-and-rate-shifts.md','whole file'),('wm-measures','WM measures and scope',M/'manuscript/documents/terminology/wm-measures.md','whole file'),('section-2-annotations','Section 2 paragraph jobs and statement roles',M/'manuscript/documents/annotations/section-2.md','from heading ### 2:P1 through the end of ### 2:P3, stopping before ## Source and scope notes'),('discussion-logic','Paper argument progression',M/'manuscript/documents/plans/discussion.md','only ## Governing paper-level logic: the bold arrow sequence, stopping before *Summary of results*')]
for n in ['2-1','2-3','2-4','2-5','2-6','2-7']:
 manus.append(('results-'+n,'Results '+n,M/f'manuscript/documents/results/{n}.md','whole file'))
dispatch=[]
for profileid in cfg['evaluation_profiles']:
 profile=read_json(W/f'instructions/evaluation/{profileid}.json')
 C=K/'contexts'/profileid; C.mkdir(parents=True,exist_ok=True)
 out=K/f'outputs/evaluators/{profileid}/section-2-statements-v02-review.json'; out.parent.mkdir(parents=True,exist_ok=True)
 assert not out.exists()
 guidance=common+[(profileid,profile['title'],f'instructions/evaluation/{profileid}.json')]+[(i['id'],i['id'].replace('-',' ').title(),i['path']) for i in profile['instruction_refs']]
 bindings=[dict(module_id=i,path=(W/p).as_posix(),version=(profile['version'] if i==profileid else None),content_sha256_lf=digest(W/p)) for i,t,p in guidance]
 bindings.append(dict(module_id='review-contract',path=(W/'templates/README.md').as_posix(),version=None,content_sha256_lf=digest(W/'templates/README.md')))
 entries=[dict(source_id=i,path=p.as_posix(),content_sha256_lf=digest(p),title=t) for i,t,p,b in manus]
 allowed=[dict(source_id=i,span='whole file') for i,t,p in guidance]+[dict(source_id='review-contract',span='only ## Review, through the end of the file')]+[dict(source_id=i,span=b) for i,t,p,b in manus]
 context=read_json(W/'templates/context.json'); context.update(context_id=f'E02-001-{profileid}-v01',task_id='E02-001',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref='request.md',assignment_ref=(C/'assignment.md').relative_to(S).as_posix(),guidance_refs=bindings,entries=entries,reading=dict(mode='listed',allowed_sources=allowed),exclusions=['Other profiles, prior reviews and writer rationale','Unlisted files and linked external papers','Private recovery snapshot and management records'])
 write_json(C/'context.json',context)
 lines=['# Evaluator assignment','', 'Assess the fixed Section 2 candidate using the selected profile and return a review without revising the manuscript.','',f'Materials folder: {M.as_posix()}.','',f'Workflow folder: {W.as_posix()}.','',f'Work folder: {K.as_posix()}.','', '## Text to assess','', 'Candidate: Discussion Section 2 statement plan, all three paragraphs.','',target.as_posix(),'', 'Development level: statements; continuous view.','', '## Original writing task — reference for assessment','']
 lines += ['> '+l for l in txt(S/'writing-request.md').splitlines()]
 lines += ['',f'Origin: {(S/"writing-request.md").as_posix()} (provenance only).','','## Evaluation','',f'Evaluation profile: {profileid}, version {profile["version"]}; Workflow/instructions/evaluation/{profileid}.json.','',f'Comparison source: {original.as_posix()}, whole file, to check preservation and attribute changes.','', 'Check preservation of scientific claims, qualifications, paragraph grouping and statement level against the comparison original and listed manuscript context. The writing task allowed clarification and logical-flow changes within the preserved paragraph grouping. Assess deliberate grammar and ordered argument steps at statement level.','', 'Score the current text under the selected profile. Describe supported improvements or regressions separately in completion_note, naming the comparison original. A difference from the comparison is not required for a satisfactory score.','', 'Scientific evidence scope: preservation against the supplied original and manuscript context; independent citation verification is excluded. This assessment cannot establish independent correctness of the original claims or cited papers. Results are supplied text extracts; no source figure images are supplied. Annotations aid interpretation and impose no new fixed wording.','','## Return','',f'Review file: outputs/evaluators/{profileid}/section-2-statements-v02-review.json (relative to Work).','', 'Use review format 0.3 in the linked review skeleton and Review field contract. Each sources_used entry contains only source_id from the list below. Write only this review file. Return its path and consequential limitations to the main agent.','','## Instructions and permitted sources','','### Shared instructions','','All entries in this group permit whole-file reading:','']
 lines += [f'- `{i}` — {t}: Workflow/{p}.' for i,t,p in guidance]
 lines += ['', '- `review-contract` — Review field contract: Workflow/templates/README.md, only the ## Review section through EOF.','','### Manuscript and local context','']
 for i,t,p,b in manus:
  path='candidate path above' if i==candidate['candidate_id'] else ('comparison path above' if i=='comparison-original' else 'Materials/'+p.relative_to(M).as_posix())
  lines.append(f'- `{i}` — {t}: {path}; permitted boundary: {b}.')
 lines += ['', 'Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls, historical process logs or management records.','','### Review identifiers','',f'- review_id: E02-001-{profileid}-review-v01','- task_id: E02-001',f'- candidate_id: {candidate["candidate_id"]}',f'- candidate_sha256_lf: {candidate["content_sha256_lf"]}',f'- context_id: {context["context_id"]}',f'- profile: {{"id": "{profileid}", "version": "{profile["version"]}"}}','- evaluator_id: supplied by main agent in an identity-only follow-up after launch.','']
 put(C/'assignment.md','\n'.join(lines))
 manifest=dict(context_id=context['context_id'],guidance=bindings,manuscript=entries,reading=allowed)
 write_json(C/'sources.json',manifest)
 launch=f'Act as the evaluator. Read the Markdown assignment at {(C/"assignment.md").as_posix()}. Use {S.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, comparison source, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment\'s Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.'
 pre=dict(profile_id=profileid,assignment_path=(C/'assignment.md').as_posix(),assignment_sha256_lf=digest(C/'assignment.md'),context_path=(C/'context.json').as_posix(),context_sha256_lf=digest(C/'context.json'),sources_path=(C/'sources.json').as_posix(),sources_sha256_lf=digest(C/'sources.json'),profile_sha256_lf=digest(W/f'instructions/evaluation/{profileid}.json'),candidate_sha256_lf=digest(target),original_sha256_lf=digest(original),review_path=out.as_posix(),review_destination_unused=not out.exists(),launch=launch,worker_id=None,settings=dict(fork_turns='none',model='gpt-6.1-sol',reasoning_effort='medium',other_runtime_settings='unavailable'),followups=[],precheck='All linked paths and canonical digests verified; whole-file and restricted boundaries registered; assignment inspected for assessment-only task, quoted request, complete profile dependencies and field contract permission.')
 for e in bindings+entries: assert digest(e['path'])==e['content_sha256_lf']
 dispatch.append(pre);task['context_ids'].append(context['context_id'])
write_json(K/'task.json',task)
check=check_task(K/'task.json',K/'input-candidate.json',S)
write_json(K/'prelaunch.json',dict(saved_task_check=check,pair_prepared_before_launch=True,dispatch=dispatch,candidate_binding_sha256_lf=digest(K/'candidate.json'),input_binding_sha256_lf=digest(K/'input-candidate.json'),configuration_sha256_lf=digest(S/'configuration.json')))
put(K/'preparation.md','# Evaluation preparation\n\nEvaluation only. The current request and original writing task are retained verbatim. The fixed target is bound directly with origin input_snapshot; a single private byte-exact recovery snapshot is management-only. No writer is assigned. No manuscript edits or revision are authorized.\n\nBoth profile packets are prepared and independently prechecked before launch. Shared rules, profiles, templates and manuscript sources remain in place. Section 1 supplies preceding same-level context; the governing paper-logic passage supplies broader argument; Section 2 annotations supply paragraph purposes without treating historical process as active direction. The comparison original enables preservation attribution. Model/WM terminology separates mean geometry, regimes and functional interpretation. Results 2.1 and 2.3–2.7 cover monostable sign reversal, circuit states, coexistence, loading, retention and rate separation. Planning notes and source-extraction administration are omitted because focused scientific units suffice. The annotations are restricted to the three paragraph-role sections, excluding source/scope history. Linked papers are not permitted and independent verification is excluded.\n\nNo blocking evidence or authority conflict was identified during preparation. Reviewers must request any additional evidence needed. Figures are available only as supplied text captions, so no visual verification can be claimed. Context size policy remains undecided; linked whole-file size and actual evaluator access are distinct and no exact token measurement is available.\n\nNext: launch both fresh evaluators without waiting, retain IDs and exact follow-ups, check saved task, receive the two independent reviews. Author status remains unreviewed.\n')
print(check)
print([(d['profile_id'],d['assignment_path']) for d in dispatch])
