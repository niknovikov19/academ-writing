from pathlib import Path
import sys
W = Path('D:/WORK/Salvador/repo/writing')
S = W/'tests/runs/P01-001/workspace'
M = W/'materials/paper-project-v1/project'
sys.path.insert(0, str(W/'tools'))
from records import read_json, write_json
from assignment import text_digest
T = S/'work/P01-001'
C = T/'contexts/writer-v1'
for p in (C, T/'outputs'): p.mkdir(parents=True, exist_ok=True)
def txt(p): return Path(p).read_text(encoding='utf-8')
def digest(p): return text_digest(txt(p))
def save(p, x): write_json(p, x)
def rel(p): return p.relative_to(S).as_posix()
target = M/'manuscript/documents/statements/section-2.md'
original = txt(target)
(T/'input-snapshot.md').write_text(original, encoding='utf-8')
task = read_json(W/'templates/task.json')
task.update(task_id='P01-001', manuscript_id='wm-osc-shared', status='preparing', request=txt(S/'request.md'), operation='revise', input_level='statements', output_level='statements')
task['target'] = dict(source_id='section-2-statements', view='continuous', editable_spans=[dict(start='### 2:P1', end=None)], protected_spans=[dict(start='# Discussion Section 2', end='### 2:P1')])
task['authority']['source_ids']=['author-request','author-directions','section-2-statements']
task['authority']['decision_ids']=['preserve-claims-grouping-level','one-pass-two-profiles','citation-verification-excluded']
task['output']['path']='work/P01-001/outputs/section-2-candidate.md'
task['context_ids']=['P01-001-writer-v1']
task['evaluation']['status']='pending_candidate'
task['evaluation']['profile_refs']=[dict(id=n,version='0.1',path=str(W/f'instructions/evaluation/{n}.json'),content_sha256_lf=digest(W/f'instructions/evaluation/{n}.json')) for n in ['general-writing','discussion-structure']]
task['progress'].update(candidate_id='P01-001-input',next_action='Dispatch prepared writer after checks')
save(T/'task.json',task)
candidate=read_json(W/'templates/candidate.json')
candidate.update(candidate_id='P01-001-input',task_id='P01-001',origin='input_snapshot',source_id='section-2-statements',path=rel(T/'input-snapshot.md'),content_sha256_lf=digest(T/'input-snapshot.md'),level='statements',view='continuous')
save(T/'input-candidate.json',candidate)
a=read_json(W/'templates/writer-assignment.json')
a['folders']=dict(materials=str(M),workflow=str(W),work=rel(T))
a['target']=dict(title='Discussion Section 2 statements, continuous view',path='manuscript/documents/statements/section-2.md',location=None)
a['work']=dict(request='Revise the Section 2 statements for clarity and logical flow.',development_level='statements')
a['boundaries']=dict(may_change=['Revise wording and the order of statements within each paragraph.'],must_stay=['Preserve scientific claims, qualifications and the three-paragraph grouping.','Keep the text at statement level.'])
a['output']['deliverable']='The complete Section 2 statement plan in continuous view, retaining the title, section heading and paragraph labels; manuscript text only.'
a['output']['destination']='outputs/section-2-candidate.md'
core=[('Development levels','instructions/development-levels.md'),('Assignment boundaries','instructions/assignment-boundary.md'),('Writer receipt and context obligations','instructions/writer-receipt.md'),('Scientific meaning','instructions/writing/meaning.md'),('Argument flow','instructions/writing/flow.md'),('Expression','instructions/writing/expression.md')]
a['materials']['common_instructions']=[dict(title=t,path=p,location=None) for t,p in core]
refs=[('Section 1 statements','manuscript/documents/statements/section-1.md',None,'Read the preceding statement-level argument, especially its final paragraph.'),('Section 2 planning notes','manuscript/documents/planning-notes/section-2.md',None,'Section contract and form.'),('Section 2 annotations','manuscript/documents/annotations/section-2.md',None,'Paragraph jobs and statement roles; annotations are separate from the revision target.'),('Model and rate-shift terminology','manuscript/documents/terminology/model-and-rate-shifts.md',None,'State/regime distinction and state dependence.')]
optional=[('Discussion paragraph plan','manuscript/documents/plans/discussion.md',None,'Section 2 and its neighboring section purposes.'),('WM measures','manuscript/documents/terminology/wm-measures.md',None,'Active–background E-rate separation and loading threshold.'),('Wording conventions','manuscript/documents/terminology/wording.md',None,None),('Working-memory model Results','manuscript/documents/results/2-3.md',None,'Model implementation and Fig. 3; supplied text extract, not independently verified primary evidence.'),('Retention Results','manuscript/documents/results/2-4.md',None,'State positions and coexistence in Fig. 4; supplied text extract.')]
def ref(r): return dict(zip(['title','path','location','pointer'],r))
a['materials']['manuscript_context']={'start_here':list(map(ref,refs)),'consult_as_needed':list(map(ref,optional))}
save(C/'writer-assignment.json',a)
ctx=read_json(W/'templates/context.json')
ctx.update(context_id='P01-001-writer-v1',task_id='P01-001',role='writer',candidate_id='P01-001-input',operation='revise',output_level='statements',scope_ref=rel(T/'task.json'),assignment_ref=rel(C/'writer-assignment.json'))
ctx['guidance_refs']=[dict(module_id=Path(p).stem,version='as linked',path=str(W/p),content_sha256_lf=digest(W/p),reason=t) for t,p in core]
ctx['entries']=[dict(source_id='section-2-statements',path=str(target),location=None,content_sha256_lf=digest(target),reason='Designated revision target')]+[dict(source_id=Path(r[1]).parent.name+'-'+Path(r[1]).stem,path=str(M/r[1]),location=r[2],content_sha256_lf=digest(M/r[1]),reason=r[3] or r[0]) for r in refs+optional]
ctx['reading']=dict(mode='guided',allowed_sources=None)
ctx['decision_ids']=task['authority']['decision_ids']
ctx['exclusions']=['Prior trials and verdicts; test controls; management history; archives']
save(C/'context.json',ctx)
save(T/'sources.json',{'sources':[dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='manuscript_context',authority_limit='Preservation and manuscript context, not newly verified primary evidence') for e in ctx['entries']]+[dict(id=e['module_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='guidance',authority_limit='Shared instructions within author scope') for e in ctx['guidance_refs']]})
save(T/'decisions.json',{'decisions':[{'id':i,'provenance':str(S/'request.md') if i=='preserve-claims-grouping-level' else str(S/'author-directions.md')} for i in task['authority']['decision_ids']]})
(T/'preparation.md').write_text('''# Preparation

Fresh revision of the designated Section 2 continuous statements. The author preserves claims, qualifications, three paragraphs and statement level; internal statement order may change. Separate candidate only. Title/section heading are outside the editable span and preserved in the complete return.

Writer packet: prepared, subject to source/assignment/task checks. The preceding statement section supplies entry context; compact Section 2 notes and annotations identify its role; model terminology supplies state/regime distinctions. The broad paragraph plan is optional for neighboring jobs. WM measures, wording and Results 2.3–2.4 are optional concrete terminology/geometry clarification. No historical working-state or extraction-administration source is recommended.

No unresolved scope or scientific conflict identified during preparation. Context sufficiency is for clarity/preservation, not an independent scientific audit. Two configured profiles depend on the completed fixed writer candidate and will have separate listed contexts. Independent citation verification is excluded by author direction. One writer and one parallel review pair; no revision loop or final placement.

Context-size observation: linked sources versus actual reads are distinct; exact tokens and worker actual-read totals unavailable. Context records use not_measured rather than zero.
''',encoding='utf-8')
print('Prepared',T)
