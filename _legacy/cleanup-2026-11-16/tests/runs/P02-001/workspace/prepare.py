from pathlib import Path
import sys
W = Path('D:/WORK/Salvador/repo/writing')
S = W/'tests/runs/P02-001/workspace'
M = W/'materials/paper-project-v1/project'
sys.path.insert(0,str(W/'tools'))
from records import read_json, write_json
from assignment import text_digest
T = S/'work/P02-001'
C = T/'contexts/writer-v1'
C.mkdir(parents=True)
(T/'outputs').mkdir()
def rel(p): return p.relative_to(S).as_posix()
def digest(p): return text_digest(p.read_text(encoding='utf-8'))
def save(p,v): write_json(p,v)
def template(n): return read_json(W/'templates'/n)
target = M/'manuscript/documents/statements/section-2.md'
(T/'input-snapshot.md').write_bytes(target.read_bytes())
ic=template('candidate.json')
ic.update(candidate_id='P02-001-input',task_id='P02-001',origin='input_snapshot',source_id='section-2-statements',path=rel(T/'input-snapshot.md'),content_sha256_lf=digest(target),level='statements',view='continuous')
save(T/'input-candidate.json',ic)
task=template('task.json')
task.update(task_id='P02-001',manuscript_id='wm-osc-shared',status='preparing',request=(S/'request.md').read_text(encoding='utf-8'),operation='revise',input_level='statements',output_level='statements',configuration_ref='evaluation-settings.json')
task['target'].update(source_id='section-2-statements',view='continuous',editable_spans=[{'start':'1. In the classical attractor approach','end':'### 2:P2'},{'start':'1. Because population gains','end':'### 2:P3'},{'start':'1. To model rhythmic influences','end':None}])
task['authority']['source_ids']=['author-request','section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording']
task['output'].update(path=rel(T/'outputs/section-2-candidate.md'))
task['context_ids']=['P02-001-writer-v1']
task['evaluation']['status']='not_started'
task['progress'].update(candidate_id=ic['candidate_id'],next_action='Check prepared writer assignment and dispatch one fresh writer.')
save(T/'task.json',task)
common=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument flow','instructions/writing/flow.md','0.2'),('Expression','instructions/writing/expression.md','0.2')]
refs=[('section-1-statements','Discussion Section 1 statements','statements/section-1.md',None,'Read the preceding argument, especially the final harmonic-balance statements.'),('section-2-statements-notes','Section 2 planning notes','planning-notes/section-2.md',None,'Current Section contract and Form.'),('section-2-statements-annotations','Section 2 supporting annotations','annotations/section-2.md',None,'Paragraph jobs and statement roles; explanations are supporting context, not fixed wording.'),('terminology-model-and-rate-shifts','Model and mean-rate terminology','terminology/model-and-rate-shifts.md',None,'Levels that must remain distinct and State dependence in the WM model.'),('terminology-wm-measures','WM measures','terminology/wm-measures.md',None,'Definitions of active-background E-rate separation and loading threshold.'),('terminology-wording','Wording conventions','terminology/wording.md',None,None),('results-2-3','Results: working memory model','results/2-3.md',None,'Model implementation and Fig. 3. Derived text, with interleaved PDF-page material and legacy terminology; use current terminology notes.'),('results-2-4','Results: oscillations and retention','results/2-4.md',None,'Time-averaged configuration and coexistence in Fig. 4. Derived text retains legacy robustness wording; use current WM-measure definitions.')]
a=template('writer-assignment.json')
a['folders'].update(materials=M.as_posix(),workflow=W.as_posix(),work='work/P02-001')
a['target'].update(title='Discussion Section 2 statements, continuous view',path='manuscript/documents/statements/section-2.md',location='### 2. State-dependent mean-rate shifts in a working-memory model')
a['work'].update(request='Revise the Section 2 statements for clarity and logical flow.',development_level='statements')
a['boundaries'].update(may_change=['Revise wording and order of statements within each of the three paragraphs.'],must_stay=['Preserve scientific claims and qualifications, the three paragraph groups, and statement-level presentation.'])
a['output'].update(deliverable='The complete revised Section 2 continuous statement plan, including its existing title and paragraph labels; manuscript text only.',destination='outputs/section-2-candidate.md')
a['materials']['common_instructions']=[dict(title=t,path=p,location=None) for t,p,v in common]
for i,(sid,title,p,loc,pointer) in enumerate(refs):
    a['materials']['manuscript_context']['start_here' if i<4 else 'consult_as_needed'].append(dict(title=title,path='manuscript/documents/'+p,location=loc,pointer=pointer))
save(C/'writer-assignment.json',a)
ctx=template('context.json')
ctx.update(context_id='P02-001-writer-v1',task_id='P02-001',role='writer',candidate_id=ic['candidate_id'],operation='revise',output_level='statements',scope_ref=rel(T/'task.json')+'#/target',assignment_ref=rel(C/'writer-assignment.json'))
ctx['reading'].update(mode='guided',allowed_sources=None)
ctx['guidance_refs']=[dict(module_id=Path(p).stem,version=v,path=(W/p).as_posix(),content_sha256_lf=digest(W/p),reason='Mandatory writer core') for t,p,v in common]
entries=[('section-2-statements',target,'Revision target')]+[(sid,M/'manuscript/documents'/p,pointer or title) for sid,title,p,l,pointer in refs]
ctx['entries']=[dict(source_id=sid,path=p.as_posix(),location=None,content_sha256_lf=digest(p),reason=r) for sid,p,r in entries]
ctx['exclusions']=[dict(category='historical reviews and management state',reason='Not current manuscript authority or needed context.')]
save(C/'context.json',ctx)
sources=[dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='manuscript',authority_limit=e['reason']) for e in ctx['entries']]
sources += [dict(id=g['module_id'],path=g['path'],origin_path=g['path'],content_sha256_lf=g['content_sha256_lf'],role='guidance',authority_limit='Reusable writer instructions') for g in ctx['guidance_refs']]
sources.append(dict(id='author-request',path='request.md',origin_path='request.md',content_sha256_lf=digest(S/'request.md'),role='author_request',authority_limit='Operation, preservation, level and placement'))
save(C/'sources.json',{'sources':sources})
save(T/'decisions.json',{'decisions':[{'id':'citation-scope','statement':'citations should be a separate evaluation, usually low-priority. skip for now','scope':'Evaluation only; ordinary attribution and literature-function checks remain.','provenance':read_json(S/'evaluation-settings.json')['author_clarification']['origin']}]})
(T/'preparation.md').write_text('''# P02-001 preparation

The exact request is retained in task.json. This is a same-level revision of the designated continuous Section 2 statements, returning a separate complete candidate. Claims, qualifications and paragraph grouping are protected by meaning, while title and paragraph labels remain outside editable spans. Internal statement reordering is permitted. There is no instruction to freeze individual statements.

The target is selected by the manuscript index and registry, not a search for newer drafts. The single exact input snapshot is management-only. Shared files remain in place. Planning notes provide the focused current section contract and broader handoff; Section 1 provides the preceding same-level argument. Annotations explain roles independently of mutable wording. Model terminology is recommended initially to distinguish state, regime and mean-rate configuration. WM measures and wording notes resolve concrete terminology needs; Results 2.3 and 2.4 are optional scientific clarification for implementation and geometry. No historical development-state inventory, extraction manual, older plan or literature verification is recommended. The large Discussion plan was inspected for broader logic but is not linked because its older Section 2 structure is superseded by the focused current notes.

Writer packet: prepared pending mechanical checks. No consequential conflict identified in preparation. Source identities are pinned in the context and source manifest. Context sizes are not measured; linked files do not claim actual reads.

Evaluation dependencies: one completed identity-bound writer candidate; the selected general-writing and discussion-structure profiles and their full dependencies. Evidence scope is preservation against original and supplied context, with no independent citation verification. Prepare evaluation only after receipt; no evaluator dispatch is authorized by this task. Review counters, revisions and writer resets remain zero.

Command recovery: initial combined reads exceeded the tool output budget; the main-agent receipt section and selected scientific notes were re-read in focused commands. No failed write, discarded candidate or replacement worker occurred.
''',encoding='utf-8')
