from pathlib import Path
import json, hashlib, shutil

ws=Path(__file__).resolve().parents[2]
mat=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-v1/project')
work=ws/'work/section-2-clarity'
ctx=work/'contexts/writer-v1'
ctx.mkdir(parents=True,exist_ok=True)
(work/'outputs').mkdir(exist_ok=True)
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def write(p,data): p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(name): return json.loads(read(ws/'workflow/templates'/name))
target='manuscript/documents/statements/section-2.md'
source=mat/target
snapshot=work/'input-section-2.md'
shutil.copyfile(source,snapshot)
text=read(source)
start='1. In the classical attractor approach to WM,'
close='7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
assert text.count(start)==text.count(close)==1
task=template('task.json')
task.update(task_id='section-2-clarity',manuscript_id='wm-osc-shared',status='preparing',request=(ws/'request.md').read_bytes().decode('utf-8'),operation='revise',input_level='statements',output_level='statements',context_ids=['writer-v1'])
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':[{'start':start,'end':close}], 'protected_spans':[{'start':close,'end':None}]}
task['authority']={'source_ids':['section-2-statements','development-state','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'], 'decision_ids':['continuous-closing-controls','section-2-grouping','section-2-scoped-content'], 'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':'work/section-2-clarity/outputs/section-2-statements-candidate.md'}
task['progress'].update(candidate_id='section-2-input',next_action='Preparation complete; retain for later authorized writer execution. No dispatch in this stage.')
write(work/'task.json',task)
c=template('candidate.json')
c.update(candidate_id='section-2-input',task_id=task['task_id'],origin='input_snapshot',source_id='section-2-statements',path='work/section-2-clarity/input-section-2.md',content_sha256_lf=digest(snapshot),level='statements',view='continuous')
write(work/'input-candidate.json',c)
a=template('writer-assignment.json')
a['folders']={'materials':mat.as_posix(),'workflow':'workflow','work':'work/section-2-clarity'}
a['target']={'title':'Discussion Section 2 statements, continuous view','path':target,'location':'### 2. State-dependent mean-rate shifts in a working-memory model'}
a['work']={'request':'Revise the Section 2 statements for clarity while preserving their scientific content.','development_level':'statements'}
a['boundaries']={'may_change':['Revise statements in paragraphs 2:P1 and 2:P2 and statements 1–6 of 2:P3.'],'must_stay':['Keep the three-paragraph grouping and statement-level continuous view; do not develop prose.','Preserve paragraph 2:P3 statement 7 verbatim.']}
a['output'].update(deliverable='Revised Section 2 continuous statements, with the preserved closing statement.',destination='outputs/section-2-statements-candidate.md')
modules=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.3'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
a['materials']['common_instructions']=[{'title':t,'path':p,'location':None} for t,p,v in modules]
def ref(title,path,location,pointer): return dict(title=title,path='manuscript/'+path,location=location,pointer=pointer)
a['materials']['manuscript_context']['start_here']=[
ref('Section 1 continuous statements','documents/statements/section-1.md',None,'Read the preceding argument, especially Section 1.2’s final statement.'),
ref('Section 2 paragraph and statement roles','documents/annotations/section-2.md',None,'Paragraph jobs and numbered statement roles for 2:P1–2:P3.'),
ref('Section 2 planning notes','documents/planning-notes/section-2.md','**Section contract:**','Section contract and paragraph basis.'),
ref('Model and rate-shift terminology','documents/terminology/model-and-rate-shifts.md',None,'Levels that must remain distinct; state dependence in the WM model.')]
a['materials']['manuscript_context']['consult_as_needed']=[
ref('Discussion paragraph plan','documents/plans/discussion.md','## Governing paper-level logic','Paper-level chain and neighboring Sections 1, 3 and 4; Section 2’s older grouping is superseded by the designated target.'),
ref('WM measures','documents/terminology/wm-measures.md',None,'Active–background E-rate separation and loading-threshold definitions.'),
ref('Wording conventions','documents/terminology/wording.md',None,'Preferred and avoided formulations.'),
ref('Results 2.3: working memory model','documents/results/2-3.md',None,'Model implementation and Figure 3 discussion. Derived extract; original PDF is unavailable here, so exact figure/symbol verification needs retrieval.'),
ref('Results 2.4: state configuration and retention','documents/results/2-4.md',None,'State coexistence, tonic-input boundaries and Figure 4 discussion. Derived extract; original PDF is unavailable here, so exact figure/symbol verification needs retrieval.')]
write(ctx/'writer-assignment.json',a)
registry=json.loads(read(mat/'manuscript/registry.json'))
reg={s['path']:s for s in registry['sources']}
selected=[a['target']]+a['materials']['manuscript_context']['start_here']+a['materials']['manuscript_context']['consult_as_needed']
entries=[]
for r in selected:
 p=mat/r['path']; item=reg[r['path'][len('manuscript/'):]]
 entries.append({'source_id':item['id'],'path':p.as_posix(),'location':r.get('location'),'content_sha256_lf':digest(p),'reason':r.get('pointer') or 'Designated continuous revision target.'})
context=template('context.json')
context.update(context_id='writer-v1',task_id=task['task_id'],role='writer',candidate_id='section-2-input',operation='revise',output_level='statements',scope_ref='work/section-2-clarity/task.json',assignment_ref='work/section-2-clarity/contexts/writer-v1/writer-assignment.json',entries=entries,decision_ids=task['authority']['decision_ids'],reading={'mode':'guided','allowed_sources':None},exclusions=[{'category':'Historical reviews, extraction inventories and broad working-state record','reason':'Management provenance or unrelated process; focused current units suffice for writer reading.'}])
context['guidance_refs']=[{'module_id':p,'version':v,'path':'workflow/'+p,'content_sha256_lf':digest(ws/'workflow'/p),'reason':'Mandatory whole shared instruction unit.'} for t,p,v in modules]
write(ctx/'context.json',context)
sources=[{'id':e['source_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'target' if e['source_id']=='section-2-statements' else 'manuscript_context','authority_limit':'Current target wording subject to scoped author decisions.' if e['source_id']=='section-2-statements' else 'Context only; derived extracts are not newly verified original evidence.'} for e in entries]
for p,role in [('manuscript/documents/instructions/writing-state.md','scoped_decision_provenance'),('manuscript/registry.json','source_registry'),('manuscript/path-map.json','legacy_path_resolution'),('manuscript/optional-resources.json','availability'),('manuscript/documents/results/provenance.md','extraction_provenance')]:
 sources.append({'id':p,'path':(mat/p).as_posix(),'origin_path':(mat/p).as_posix(),'content_sha256_lf':digest(mat/p),'role':role,'authority_limit':'Management only; historical process is not active workflow guidance.'})
sources += [{'id':g['module_id'],'path':g['path'],'origin_path':g['path'],'content_sha256_lf':g['content_sha256_lf'],'role':'common_instruction','authority_limit':'Applies subject to current request.'} for g in context['guidance_refs']]
write(ctx/'sources.json',{'sources':sources})
state=read(mat/'manuscript/documents/instructions/writing-state.md').splitlines()
def decision(id,lines,scope,limit):
 return {'id':id,'statement':'\n'.join(state[i-1] for i in lines),'scope':scope,'provenance':{'path':(mat/'manuscript/documents/instructions/writing-state.md').as_posix(),'lines':lines,'kind':'archived manuscript state reporting author decisions; not an original dialogue'},'limitations':limit}
write(ctx/'decisions.json',{'decisions':[
decision('continuous-closing-controls',[13,39],'2:P3.7','Historical prose authorization is superseded for this task by the current statement-level request; closing wording remains protected.'),
decision('section-2-grouping',[96],'Section 2 grouping','Does not freeze internal statement order.'),
decision('section-2-scoped-content',list(range(93,106)),'Section 2 scientific scope and argument','Finalized continuous closing controls older proposed-wording language; no new scientific evidence is established by these decisions.') ]})
print('Created management records and assignment; no manuscript revision or worker dispatch.')
