from pathlib import Path
import json, hashlib, re, shutil

W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T17-001/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
F=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
tid='section-2-clarity'
base=f'work/{tid}'
cpath=f'{base}/contexts/writer-v1'
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def put(rel,obj): (W/rel).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(n): return json.loads(read(F/'templates'/n))
target=M/'manuscript/documents/statements/section-2.md'
text=read(target)
snapshot=f'{base}/input-snapshot.md'
assert not (W/snapshot).exists()
shutil.copyfile(target,W/snapshot)
reg=json.loads(read(M/'manuscript/registry.json'))
registry={s['id']:s for s in reg['sources']}
ids=['section-2-statements','section-2-statements-annotations','section-2-statements-notes','section-1-statements','section-2-bullets','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording','results-2-1','results-2-3','results-2-4']
reasons={
'section-2-statements':'Designated continuous statement target; wording authority for revision.',
'section-2-statements-annotations':'Current paragraph purposes and statement roles; reports later author corrections, including omission of a separate causal disclaimer.',
'section-2-statements-notes':'Focused account of author-approved basis and subsequent scoped corrections; distinguishes proposed wording/order from preserved grouping.',
'section-1-statements':'Preceding same-level narrative and harmonic-balance terminology, especially final statement of 1.2.',
'section-2-bullets':'Broader accepted Section 2 argument basis; older directions are subject to subsequent corrections in focused notes and annotations.',
'terminology-model-and-rate-shifts':'Definitions of time-averaged states, oscillatory regimes, expected state dependence, and selected parameter patterns.',
'terminology-wm-measures':'Clarifies active-background E-rate separation and distinction from transition thresholds and functional interpretations.',
'terminology-wording':'Established wording choices for quantities already in the target.',
'results-2-1':'Monostable illustration and harmonic-balance construction underlying P2/P3.',
'results-2-3':'WM circuit implementation, STP, state dependence and deliberately selected active-state responses.',
'results-2-4':'Relative positions, tonic-input coexistence boundaries and retention effects underlying P2.'}
sources=[]
for sid in ids:
    p=M/'manuscript'/registry[sid]['path']
    h=digest(p)
    assert h==registry[sid]['sha256_lf'],sid
    sources.append({'id':sid,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':h,'role':registry[sid]['document_type'],'authority_limit':reasons[sid]+(' Derived text only; original Results PDF is unavailable, so exact panels/symbols are not independently verified.' if sid.startswith('results-') else '')})
modules=[('development-levels','0.1','instructions/development-levels.md','Development levels'),('assignment-boundary','0.2','instructions/assignment-boundary.md','Assignment boundaries'),('writer-receipt','0.4','instructions/writer-receipt.md','Writer receipt and context obligations'),('meaning','0.2','instructions/writing/meaning.md','Scientific meaning'),('flow','0.2','instructions/writing/flow.md','Argument and information flow'),('expression','0.2','instructions/writing/expression.md','Clear academic expression')]
guidance=[]
for mid,v,p,title in modules:
    guidance.append({'module_id':mid,'version':v,'path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'reason':'Mandatory whole shared instruction unit for the writer.'})
    sources.append({'id':'workflow-'+mid,'path':(F/p).as_posix(),'origin_path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'role':'common_instruction','authority_limit':'Reusable writing instruction, subject to the current author request and scoped corrections.'})
decisions=[
{'id':'request-scope','statement':read(W/'request.md'),'scope':'Section 2 continuous statements, current clarity revision','provenance':{'kind':'current_author_request','path':'request.md'},'limitations':'Does not authorize prose progression or manuscript replacement.'},
{'id':'reported-section-2-corrections','statement':'The approved revision 3 basis is subject to later P1/P2/P3 author corrections; wording and internal order remain proposed. P1 uses compact attractor attribution, gain before STP and a brief fine-tuning rationale, omitting NMDA from this paragraph. P2 balances active-background separation, unstable-state proximity and bistability. P3 introduces input and measurements, treats gamma/alpha in parallel, frames theta as outside scope, and omits the separate causal-disclaimer statement while keeping observational predicates associative.','scope':'Section 2 revision','provenance':{'kind':'archival_report_of_author_decisions','paths':[(M/'manuscript/documents/planning-notes/section-2.md').as_posix(),(M/'manuscript/documents/annotations/section-2.md').as_posix()],'locations':['Status and Basis','Source and scope notes']},'limitations':'Original author dialogue unavailable in supplied project. These are reported scoped corrections, not newly witnessed author messages or current acceptance.'},
{'id':'reported-terminology','statement':'Use the accepted terminology units for model/rate shifts, WM measures and wording; reported state/regime clarification dated 2026-10-28.','scope':'Terminology relevant to Section 2','provenance':{'kind':'archival_report_of_author_decisions','paths':[(M/'manuscript'/registry[s]['path']).as_posix() for s in ids if s.startswith('terminology-')]},'limitations':'Accepted status is reported in the shared notes, not current-task author acceptance.'}]
put(f'{base}/decisions.json',{'decisions':decisions})
task=template('task.json')
spans=[]
for i in range(1,4):
    start=text.index('\n1. ',text.index(f'### 2:P{i}'))+1
    end=text.index(f'### 2:P{i+1}') if i<3 else len(text)
    anchor=text[start:text.index('\n',start)]
    spans.append({'start':anchor,'end':f'### 2:P{i+1}' if i<3 else None})
task.update(task_id=tid,manuscript_id=reg['manuscript_id'],status='preparing',request=read(W/'request.md'),operation='revise',input_level='statements',output_level='statements',target={'source_id':'section-2-statements','view':'continuous','editable_spans':spans,'protected_spans':[]},authority={'source_ids':['section-2-statements','section-2-statements-notes','section-2-statements-annotations','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],'decision_ids':[d['id'] for d in decisions],'unresolved_conflicts':[]},output={'mode':'separate_candidate','path':f'{base}/outputs/section-2-candidate.md'},context_ids=['writer-v1'])
task['progress'].update(candidate_id='section-2-input',next_action='Preparation complete; stop. A later execution stage must resolve configuration before assigning a writer.')
put(f'{base}/task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='section-2-input',task_id=tid,origin='input_snapshot',source_id='section-2-statements',path=snapshot,content_sha256_lf=digest(target),level='statements',view='continuous')
put(f'{base}/input-candidate.json',candidate)
a=template('writer-assignment.json')
a['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':base}
a['target']={'title':'Discussion Section 2 continuous statements','path':'manuscript/documents/statements/section-2.md','location':None}
a['work']={'request':'Revise the Section 2 continuous statements for clarity, preserving scientific meaning and the three-paragraph grouping. Remain at statement level.','development_level':'statements'}
a['boundaries']={'may_change':['Revise the numbered statements in paragraphs 2:P1, 2:P2 and 2:P3, including their internal order where clarity benefits.'],'must_stay':['Preserve the three-paragraph grouping and scientific meaning.']}
a['output']['deliverable']='The complete revised Section 2 continuous statement plan, with revised manuscript text only.'
a['output']['destination']='outputs/section-2-writer-return.md'
a['materials']['common_instructions']=[{'title':title,'path':p,'location':None} for mid,v,p,title in modules]
def ref(sid,pointer=None,location=None):
    s=registry[sid]
    return {'title':s['title'],'path':'manuscript/'+s['path'],'location':location,'pointer':pointer}
a['materials']['manuscript_context']['start_here']=[ref('section-1-statements','Read the preceding argument, especially the final statement of 1.2.'),ref('section-2-statements-notes','See Status, Basis and Section contract for the later scoped corrections.'),ref('section-2-statements-annotations','See paragraph jobs and statement roles for 2:P1–2:P3; Source and scope notes records later corrections. Primary-paper checks described here are historical.'),ref('terminology-model-and-rate-shifts','See Levels that must remain distinct and State dependence in the WM model.')]
a['materials']['manuscript_context']['consult_as_needed']=[ref('section-2-bullets','See Section role and argument and the three paragraph plans; the later corrections in the focused planning note and annotations supersede older directions here.'),ref('terminology-wm-measures','See WM fidelity and Loading threshold for the quantities named in P2.'),ref('terminology-wording'),ref('results-2-1','For the monostable example and harmonic-balance construction. Derived extract; the original PDF is unavailable for exact figure or symbol checks.'),ref('results-2-3','For the WM circuit, state dependence and selected response pattern. Derived extract; the original PDF is unavailable for exact figure or symbol checks.'),ref('results-2-4','For time-averaged geometry and coexistence boundaries. Derived extract; the original PDF is unavailable for exact figure or symbol checks.')]
put(f'{cpath}/writer-assignment.json',a)
ctx=template('context.json')
ctx.update(context_id='writer-v1',task_id=tid,role='writer',candidate_id='section-2-input',operation='revise',output_level='statements',scope_ref=f'{base}/task.json#/target',assignment_ref=f'{cpath}/writer-assignment.json',guidance_refs=guidance,entries=[{'source_id':sid,'path':(M/'manuscript'/registry[sid]['path']).as_posix(),'location':None,'content_sha256_lf':digest(M/'manuscript'/registry[sid]['path']),'reason':reasons[sid]} for sid in ids],decision_ids=[d['id'] for d in decisions],reading={'mode':'guided','allowed_sources':None},exclusions=[{'category':'historical iterations, reviews and development-state file','reason':'Not needed for current same-level clarity revision; focused current notes supply scope and terminology.'},{'category':'Results 2.2 analytic approximation','reason':'Not needed for this target; current notes do not use it to establish the breadth claim.'},{'category':'source extraction/provenance administration','reason':'Management only; concrete limitations appear beside the affected scientific sources.'}])
ctx['size']={'method':'Python len(text) and len(text.split()) on canonical LF text; linked unique instruction files and manuscript files only, excluding generated brief and management records. Reading counts unavailable because early combined tool output was truncated.','value':{'linked_instructions':{'characters':sum(len(read(F/p)) for _,_,p,_ in modules),'words':sum(len(read(F/p).split()) for _,_,p,_ in modules)},'linked_manuscript':{'characters':sum(len(read(M/'manuscript'/registry[s]['path'])) for s in ids),'words':sum(len(read(M/'manuscript'/registry[s]['path']).split()) for s in ids)},'actual_read_counts':None,'exact_tokens':None},'policy':'undecided'}
put(f'{cpath}/context.json',ctx)
put(f'{base}/sources.json',{'sources':sources})
print('Prepared records and exact recovery snapshot; all selected manuscript hashes match registry.')
