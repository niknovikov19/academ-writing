import json, hashlib, shutil
from pathlib import Path
W=Path(__file__).resolve().parent
F=Path('D:/WORK/Salvador/repo/writing')
M=F/'materials/paper-project-v1/project'
T=W/'work/section-2-revision'
C=T/'contexts/writer-v1'
C.mkdir(parents=True,exist_ok=False)
(T/'outputs').mkdir()
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
def save(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def rel(p): return p.relative_to(W).as_posix()
def template(n): return json.loads(read(F/'templates'/n))
target=M/'manuscript/documents/statements/section-2.md'
shutil.copyfile(target,T/'input-snapshot.md')
task=template('task.json')
task.update(task_id='section-2-revision',manuscript_id='wm-osc-shared',status='preparing',request=read(W/'request.md'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':[{'start':read(target).splitlines()[0],'end':None}],'protected_spans':[]}
task['authority']={'source_ids':['author-request','section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],'decision_ids':[],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':rel(T/'outputs/section-2-candidate.md')}
task['context_ids']=['writer-v1']
task['progress']['candidate_id']='section-2-input'
task['progress']['next_action']='Build/check prepared assignment and dispatch one isolated writer.'
save(T/'task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='section-2-input',task_id=task['task_id'],origin='input_snapshot',source_id='section-2-statements',path=rel(T/'input-snapshot.md'),content_sha256_lf=digest(target),level='statements',view='continuous')
save(T/'input-candidate.json',candidate)
common=[('Development levels','development-levels.md','0.1'),('Assignment boundaries','assignment-boundary.md','0.2'),('Writer receipt and context obligations','writer-receipt.md','0.4'),('Scientific meaning','writing/meaning.md','0.2'),('Argument and information flow','writing/flow.md','0.2'),('Clear academic expression','writing/expression.md','0.2')]
def ref(title,path,location=None,pointer=None): return dict(title=title,path='manuscript/'+path,location=location,pointer=pointer)
start=[ref('Preceding Section 1 statements','documents/statements/section-1.md',pointer='Read the final harmonic-balance paragraph and preceding material needed for continuity.'),ref('Section 2 paragraph and statement roles','documents/annotations/section-2.md',pointer='Paragraph jobs and statement roles for 2:P1–2:P3.'),ref('Section 2 current planning notes','documents/planning-notes/section-2.md',pointer='Form and Section contract.'),ref('Model and rate-shift terminology','documents/terminology/model-and-rate-shifts.md')]
optional=[ref('Discussion paragraph plan','documents/plans/discussion.md',pointer='Governing paper-level logic and Sections 3–4 for the surrounding argument; Section 2 has the replacement described in its current planning notes.'),ref('WM measures terminology','documents/terminology/wm-measures.md'),ref('Wording conventions','documents/terminology/wording.md'),ref('WM circuit Results','documents/results/2-3.md',pointer='Circuit specification and Fig. 3 descriptions. Derived text; original figure PDF is unavailable in this Materials collection.'),ref('State configuration Results','documents/results/2-4.md',pointer='Time-averaged state positions and bistability, Fig. 4 descriptions. Derived text; original figure PDF is unavailable in this Materials collection.')]
a=template('writer-assignment.json')
a['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':rel(T)}
a['target']={'title':'Discussion Section 2 statements — continuous view','path':target.relative_to(M).as_posix(),'location':None}
a['work']={'request':'Revise the Section 2 statements for clarity and logical flow.','development_level':'statements'}
a['boundaries']={'may_change':['Revise wording and the order of argument steps within each of the three paragraphs.'],'must_stay':['Preserve scientific claims and qualifications, and retain the three-paragraph grouping.','Keep the text at statement level.']}
a['output']['deliverable']='The complete revised Section 2 continuous statement plan, with its three paragraph labels and numbered statements.'
a['output']['destination']='outputs/section-2-writer-return.md'
a['materials']['common_instructions']=[dict(title=t,path='instructions/'+p,location=None) for t,p,v in common]
a['materials']['manuscript_context']={'start_here':start,'consult_as_needed':optional}
save(C/'writer-assignment.json',a)
registry=json.loads(read(M/'manuscript/registry.json'))
by_path={'manuscript/'+s['path']:s for s in registry['sources']}
ctx=template('context.json')
ctx.update(context_id='writer-v1',task_id=task['task_id'],role='writer',candidate_id='section-2-input',operation='revise',output_level='statements',scope_ref=rel(T/'task.json')+'#/target',assignment_ref=rel(C/'writer-assignment.json'))
ctx['reading']={'mode':'guided','allowed_sources':None}
ctx['guidance_refs']=[dict(module_id=p,version=v,path=(F/'instructions'/p).as_posix(),content_sha256_lf=digest(F/'instructions'/p),reason='Mandatory writer instruction core.') for t,p,v in common]
refs=[dict(title=a['target']['title'],path=a['target']['path'],location=None,pointer='Revision target.')]+start+optional
ctx['entries']=[dict(source_id=by_path[r['path']]['id'],path=(M/r['path']).as_posix(),location=r['location'],content_sha256_lf=digest(M/r['path']),reason=r['pointer'] or r['title']) for r in refs]
ctx['exclusions']=[{'category':'Historical acceptance and assessments','reason':'Not current author acceptance or evaluation.'},{'category':'Operator-only test records','reason':'Outside supplied task context.'}]
save(C/'context.json',ctx)
sources=[dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='target' if e['source_id']=='section-2-statements' else 'context',authority_limit='Current revision wording' if e['source_id']=='section-2-statements' else 'Scoped manuscript context; historical labels are not current acceptance.') for e in ctx['entries']]
sources += [dict(id='author-request',path='request.md',origin_path='request.md',content_sha256_lf=digest(W/'request.md'),role='author_request',authority_limit='Controls current operation and editing scope.')]
sources += [dict(id=g['module_id'],path=g['path'],origin_path=g['path'],content_sha256_lf=g['content_sha256_lf'],role='shared_instruction',authority_limit='Applies subject to current author request.') for g in ctx['guidance_refs']]
save(T/'sources.json',{'sources':sources})
save(T/'decisions.json',{'decisions':[],'note':'No additional local dialogue decisions. Existing manuscript planning and terminology remain linked in place; current author request controls revision.'})
(T/'preparation.md').write_text('''# Preparation

The exact author request is retained in task.json. This is a same-level revision of the complete Section 2 continuous statement source. Paragraph grouping, claims and qualifications are protected conceptually; no passage was singled out for verbatim preservation. The source is uniquely identified by the manuscript index and registry. Internal statement order remains editable, consistent with the current planning note. The three paragraph labels are planning aids rather than manuscript subsections.

The writer reads the shared target in Materials. One exact management recovery snapshot is bound by input-candidate.json; it is not writer context. The author's separate-candidate placement is recorded separately from the unused writer-return destination. Final placement is deferred.

Start-here context provides preceding same-level argument, focused paragraph/statement roles, current Section 2 scope and model terminology. Optional context supplies the broader neighboring argument, relevant WM terminology and specific Results underlying Figs. 3–4. The broader plan is recommended for surrounding Sections 3–4, with the current Section 2 replacement identified. Historical writing-state, extraction administration, feedback audits and Section 3 source inventories have no present need and are omitted. The original Results PDF and reference full texts are absent from this Materials collection; no independent verification is claimed. This clarity revision does not currently require them. No scientific or scope conflict was identified.

Writer packet: prepared, subject to successful build/check and unchanged identity recheck. Evaluation is not configured: no applicable evaluator profile supplied. A fixed returned candidate and applicable profile would be needed for later evaluation; this gap does not block this one writer dispatch. Runtime requested: gpt-6.1-sol, medium reasoning, fork_turns none. No automatic iteration policy is inferred. Context size is not measured; file links are not observed writer reads.

Next action: check prepared references and dispatch one fresh writer, then receive and record its result. Stop before evaluation or final placement.
''',encoding='utf-8')
print(rel(C/'writer-assignment.json'))
