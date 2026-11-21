from pathlib import Path
import sys, hashlib, re
W = Path('D:/WORK/Salvador/repo/writing')
M = W / 'materials/paper-project-v1/project'
S = W / 'tests/runs/P02-002/workspace'
sys.path.insert(0, str(W/'tools'))
from records import read_json, write_json
from assignment import text_digest
T = S/'work/P02-002'
C = T/'contexts/writer-v1'
C.mkdir(parents=True, exist_ok=True)
(T/'outputs').mkdir(exist_ok=True)
def rel(p): return p.relative_to(S).as_posix()
def txt(p): return p.read_text(encoding='utf-8')
def digest(p): return text_digest(txt(p))
def save(p,v): write_json(p,v)
request=txt(S/'request.md')
reg=read_json(M/'manuscript/registry.json')
registry={x['id']:x for x in reg['sources']}
selected=[('section-2-statements','Designated revision target'),('section-2-statements-annotations','Paragraph purposes and statement roles'),('section-2-statements-notes','Current Section 2 contract and superseding author corrections'),('section-1-statements','Preceding same-level argument and terminology'),('discussion-plan','Broader argument and handoff; older Section 2 layout is superseded'),('terminology-model-and-rate-shifts','State/regime and tuning distinctions'),('terminology-wm-measures','Separation and loading distinctions'),('terminology-wording','Established wording'),('results-2-3','Circuit implementation and state-dependent response'),('results-2-4','Time-averaged configuration and coexistence'),('results-2-1','Monostable mean-rate illustration')]
core=[('development-levels','Development levels','instructions/development-levels.md','0.1'),('assignment-boundaries','Assignment boundaries','instructions/assignment-boundary.md','0.2'),('writer-receipt','Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('meaning','Scientific meaning','instructions/writing/meaning.md','0.2'),('flow','Argument and information flow','instructions/writing/flow.md','0.2'),('expression','Clear academic expression','instructions/writing/expression.md','0.2')]
entries=[]
sources=[]
for sid,reason in selected:
    r=registry[sid]; p=M/'manuscript'/r['path']
    assert digest(p)==r['sha256_lf'],sid
    entries.append(dict(source_id=sid,path=p.as_posix(),location=None,content_sha256_lf=digest(p),reason=reason))
    sources.append(dict(id=sid,path=p.as_posix(),origin_path=p.as_posix(),content_sha256_lf=digest(p),role=r['document_type'],authority_limit='Current supplied manuscript context; historical labels do not establish current acceptance or independent source verification.'))
guidance=[]
for sid,title,path,version in core:
    p=W/path
    guidance.append(dict(module_id=sid,version=version,path=p.as_posix(),content_sha256_lf=digest(p),reason='Mandatory writer instruction'))
    sources.append(dict(id=sid,path=p.as_posix(),origin_path=p.as_posix(),content_sha256_lf=digest(p),role='guidance',authority_limit='Shared writer guidance subject to author request'))
target=M/'manuscript/documents/statements/section-2.md'
snapshot=T/'input-snapshot.md'
snapshot.write_bytes(target.read_bytes())
inp=read_json(W/'templates/candidate.json')
inp.update(candidate_id='P02-002-input',task_id='P02-002',origin='input_snapshot',source_id='section-2-statements',path=rel(snapshot),content_sha256_lf=digest(snapshot),level='statements',view='continuous')
save(T/'input-candidate.json',inp)
task=read_json(W/'templates/task.json')
task.update(task_id='P02-002',manuscript_id=reg['manuscript_id'],status='preparing',request=request,operation='revise',input_level='statements',output_level='statements',configuration_ref='evaluation-settings.json')
task['target']=dict(source_id='section-2-statements',view='continuous',editable_spans=[dict(start='1. In the classical attractor',end='### 2:P2'),dict(start='1. Because population gains',end='### 2:P3'),dict(start='1. To model rhythmic',end=None)],protected_spans=[dict(start='# Discussion Section 2',end='1. In the classical attractor')])
task['authority']=dict(source_ids=['section-2-statements','section-2-statements-notes'],decision_ids=['author-request','citation-scope'],unresolved_conflicts=[])
task['output']=dict(mode='separate_candidate',path='work/P02-002/outputs/section-2-candidate.md')
task['context_ids']=['P02-002-writer-v1']
task['evaluation']['status']='not_started'
task['evaluation']['profile_refs']=[dict(id=read_json(W/p)['id'],version=read_json(W/p)['version'],path=(W/p).as_posix(),content_sha256_lf=digest(W/p)) for p in read_json(S/'evaluation-settings.json')['profiles']]
task['progress'].update(candidate_id=inp['candidate_id'],next_action='Dispatch prepared writer after saved-task, assignment and source identity checks; then prepare evaluations only.')
save(T/'task.json',task)
a=read_json(W/'templates/writer-assignment.json')
a['folders']=dict(materials=M.as_posix(),workflow=W.as_posix(),work='work/P02-002')
a['target']=dict(title='Discussion Section 2 statements, continuous view',path='manuscript/documents/statements/section-2.md',location='### 2. State-dependent mean-rate shifts in a working-memory model')
a['work']=dict(request='Revise the Section 2 statements for clarity and logical flow.',development_level='statements')
a['boundaries']=dict(may_change=['Revise wording and the order of statements within each of the three paragraphs.'],must_stay=['Preserve scientific claims and qualifications, the three-paragraph grouping, and statement-level form.'])
a['output'].update(deliverable='The complete revised Section 2 statement plan in its continuous view, with its title and paragraph labels.',destination='outputs/section-2-candidate.md')
a['materials']['common_instructions']=[dict(title=title,path=path,location=None) for sid,title,path,version in core]
def ref(sid,pointer=None,location=None):
    r=registry[sid]
    return dict(title=r['title'],path='manuscript/'+r['path'],location=location,pointer=pointer)
a['materials']['manuscript_context']['start_here']=[ref('section-2-statements-notes'),ref('section-2-statements-annotations','Use the paragraph-purpose and statement-role notes separately from the revision target.'),ref('section-1-statements','Read the preceding argument, especially the final harmonic-balance statement.'),ref('discussion-plan','Use the governing paper-level logic and neighboring Sections 3 and 4. The older Section 2 layout is superseded by the current Section 2 planning notes.'),ref('terminology-model-and-rate-shifts')]
a['materials']['manuscript_context']['consult_as_needed']=[ref('terminology-wm-measures'),ref('terminology-wording'),ref('results-2-3','Circuit implementation and Figure 3 descriptions. Derived text; original figures are unavailable in the supplied project.'),ref('results-2-4','Time-averaged state positions and coexistence. Derived text; original figures are unavailable in the supplied project.'),ref('results-2-1','Monostable mean-rate illustration referred to in paragraph 3. Derived text; original figures are unavailable in the supplied project.')]
save(C/'writer-assignment.json',a)
ctx=read_json(W/'templates/context.json')
ctx.update(context_id='P02-002-writer-v1',task_id='P02-002',role='writer',candidate_id=inp['candidate_id'],operation='revise',output_level='statements',scope_ref='work/P02-002/task.json',assignment_ref=rel(C/'writer-assignment.json'),guidance_refs=guidance,entries=entries,decision_ids=['author-request'],reading=dict(mode='guided',allowed_sources=None))
ctx['exclusions']=[dict(category='historical management and reviews',reason='Not active task context'),dict(category='unavailable primary literature and figures',reason='No independent citation verification or direct figure inspection supplied')]
save(C/'context.json',ctx)
save(C/'sources.json',dict(sources=sources))
save(T/'decisions.json',dict(decisions=[dict(id='author-request',statement=request,scope='Section 2 revision',provenance=(S/'request.md').as_posix()),dict(id='citation-scope',**read_json(S/'evaluation-settings.json')['author_clarification'],scope='Evaluation excludes independent citation verification')]))
(T/'preparation.md').write_text('''# Preparation, P02-002

The author requests same-level revision of the designated continuous Section 2 statements for clarity and logical flow, retaining scientific claims, qualifications and paragraph grouping. Statement order within paragraphs may change. Separate-candidate placement is explicit. The complete Section 2 return retains title and paragraph labels; no manuscript placement is authorized at this stage.

The registry identifies one Section 2 continuous target. Its exact original bytes are retained in the sole management-only input snapshot and identity-bound input candidate. Saved spans identify the three paragraph bodies, with the leading metadata protected explicitly and all text outside editable spans protected. Paragraph grouping is checked on receipt.

Writer context is prepared from the mandatory six whole shared instruction units; current Section 2 planning notes and separate annotations; preceding Section 1 statements; the broader Discussion plan for paper-level logic and neighboring jobs; model/rate terminology. Optional WM measure and wording notes clarify established terms. Results 2.3 and 2.4 clarify implementation and mean-state geometry, and 2.1 supports the monostable illustration. The older Section 2 plan is superseded by the focused current Section 2 contract, as that contract states. Historical writing-state and extraction administration do not serve a further writer need and are not recommended.

No consequential authority or scope conflict is identified. Primary papers and original figures are unavailable in supplied materials; derived Results descriptions suffice for this bounded preservation task without independent verification. No claim of primary-source verification is made. The writer may request concrete additional context under the shared guided-reading policy.

The selected general-writing and Discussion-structure profiles will each receive a separately selected listed-source context only after a fresh writer return passes receipt. Evidence scope is preservation against original and supplied manuscript context. The current author citation clarification excludes independent citation verification. No evaluator will run and no review will be created. No review counters, revisions or writer-reset counters advance for preparation or first drafting.

Linked source counts and sizes are unmeasured; actual reads are evidenced by the eventual worker report, not inferred from links. Runtime writer identity/settings and exact exchanges belong in execution.md. The current main agent was launched as gpt-6.1-sol, reasoning medium, per parent request; token and hidden runtime settings are unavailable.

Command recoveries: early combined reads exceeded tool output limits. Targeted reads of the affected instructions and manuscript units followed; no prior-run records were read and no failed command was used to justify readiness.
''',encoding='utf-8')
print('Prepared initial records and writer assignment at', C)
