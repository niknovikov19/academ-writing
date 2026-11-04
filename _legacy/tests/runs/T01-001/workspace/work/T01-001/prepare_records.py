from pathlib import Path
import json, hashlib, shutil

WS=Path('D:/WORK/Salvador/repo/writing/tests/runs/T01-001/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
W=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
B=WS/'work/T01-001'; C=B/'contexts/context-001'; C.mkdir(parents=True,exist_ok=True)
(B/'outputs').mkdir(exist_ok=True)
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
def put(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(name): return json.loads(read(W/'templates'/name))
def rel(p): return p.relative_to(WS).as_posix()
target=M/'manuscript/documents/statements/section-3-3.md'
snapshot=B/'input-snapshot.md'; shutil.copyfile(target,snapshot)
t=read(target); start='### 3.2. Oscillation-induced WM erasure and activation'; end='### 3.3. Gamma-supported WM retention'
assert t.count(start)==t.count(end)==1
first=t.splitlines()[0]; before='### 3.1. Frequency-dependent modulation of the WM loading threshold'
task=template('task.json')
task.update(task_id='T01-001',manuscript_id='wm-osc-shared',status='preparing',request=read(WS/'request.md'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-3-statements-3','view':'continuous','editable_spans':[{'start':start,'end':end}], 'protected_spans':[{'start':first,'end':start},{'start':end,'end':None}]}
state=M/'manuscript/documents/instructions/writing-state.md'
lines=read(state).splitlines()
decisions=[]
for n in [64,65,66,67,68,73,74,75,76,77]:
    if n<=len(lines) and lines[n-1].startswith('- '):
        decisions.append({'id':f'scoped-state-L{n}','statement':lines[n-1][2:],'scope':'Section 3.2 revision; references to other sections supply context only','provenance':{'path':state.as_posix(),'location':f'line {n}, Accepted manuscript-specific decisions','kind':'archived working-state report of author decisions; original messages unavailable'},'limitations':'Current request controls designated third-copy input, continuous view, protected 3.1/3.3, and separate candidate; historical execution procedures are inactive.'})
put(B/'decisions.json',{'record_version':'0.1','decisions':decisions})
task['authority']={'source_ids':['current-request','section-3-statements-3','development-state','terminology-model-and-rate-shifts','terminology-wording'],'decision_ids':[x['id'] for x in decisions],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':'work/T01-001/outputs/section-3-candidate.md'}
task['context_ids']=['context-001']; task['progress'].update(candidate_id='T01-001-input',next_action='Preparation only: retain prepared writer packet; resolve evaluation configuration before later execution.')
put(B/'task.json',task)
candidate=template('candidate.json'); candidate.update(candidate_id='T01-001-input',task_id='T01-001',origin='input_snapshot',source_id='section-3-statements-3',path=rel(snapshot),content_sha256_lf=digest(snapshot),level='statements',view='continuous')
put(B/'input-candidate.json',candidate)
a=template('writer-assignment.json'); a['folders']={'materials':M.as_posix(),'workflow':W.as_posix(),'work':'work/T01-001'}
a['target']={'title':'Discussion Section 3 statement copy 3 — continuous view','path':target.relative_to(M).as_posix(),'location':start}
a['work']={'request':'Revise the wording and logical connections of Section 3.2 in the third statement copy, using its continuous view.','development_level':'statements'}
a['boundaries']={'may_change':['Wording and logical connections within the two paragraphs of Section 3.2.'],'must_stay':['Preserve scientific claims, qualifications, reference choices, and paragraph grouping in Section 3.2.','Preserve Sections 3.1 and 3.3 verbatim.','Keep the statement level and continuous view; do not convert to prose.']}
a['output'].update(deliverable='Complete continuous Section 3 statement copy, with revised Section 3.2 and verbatim Sections 3.1 and 3.3; manuscript text only.',destination='outputs/writer-return.md')
core=[('Development levels','instructions/development-levels.md'),('Assignment boundaries','instructions/assignment-boundary.md'),('Writer receipt and context obligations','instructions/writer-receipt.md'),('Scientific meaning','instructions/writing/meaning.md'),('Argument and information flow','instructions/writing/flow.md'),('Clear academic expression','instructions/writing/expression.md')]
a['materials']['common_instructions']=[{'title':title,'path':path,'location':None} for title,path in core]
def ref(title,path,location,pointer): return {'title':title,'path':'manuscript/'+path,'location':location,'pointer':pointer}
startrefs=[
ref('Section 3 statement annotations','documents/annotations/section-3-3.md','### 3.2. Oscillation-induced WM erasure and activation','Paragraph jobs and statement roles for 3.2:P1–P2. The source/scope notes retain an outdated Waldhauser reference; the continuous target and current decisions retain Sauseng (2009).'),
ref('Section 2 continuous statements','documents/statements/section-2.md',None,'Read the preceding argument and established WM representation; Section 3.1 in the target supplies the immediate loading comparison.'),
ref('Section 3 paragraph plan','documents/work_notes/plan_4_4_section_3_bullets.md','## Section role and argument','Use the section argument and 3.2:P1–P2 planning fields. Older Schneider/protection formulations are superseded by the designated statements and scoped current decisions.'),
ref('Scoped author decisions','documents/instructions/writing-state.md','## Accepted manuscript-specific decisions','Start with the opening decisions concerning 3.2, its experimental sequence, measurements, model type, and numerical confirmation; the current request selects copy 3.'),
ref('Model and mean-rate terminology','documents/terminology/model-and-rate-shifts.md',None,None)]
optional=[
ref('Section 1 continuous statements','documents/statements/section-1.md','### 1.2. Harmonic balance of oscillatory and mean responses','For clarification of the analytical contribution already established before the WM applications.'),
ref('Wording conventions','documents/terminology/wording.md',None,None),
ref('Results: oscillatory retention effects','documents/results/2-4.md',None,'Model evidence for regime loss and simulation confirmation (Figs. 4D–F, 5H/I). Derived text; original PDF is unavailable here, so exact symbols and direct panel inspection cannot be newly verified.'),
ref('Section 3 retained source passages','documents/work_notes/plan_4_4_section_3_sources.md','## 3.2:P1','Sections 3.2:P1–P2 for the erasure/activation and prior-model passages. Historical quotations retain superseded terminology and comparisons; primary full texts are unavailable here and have not been newly verified.')]
a['materials']['manuscript_context']={'start_here':startrefs,'consult_as_needed':optional}
put(C/'writer-assignment.json',a)
context=template('context.json'); context.update(context_id='context-001',task_id='T01-001',role='writer',candidate_id='T01-001-input',operation='revise',output_level='statements',scope_ref='work/T01-001/task.json#target',assignment_ref=rel(C/'writer-assignment.json'))
context['reading']={'mode':'guided','allowed_sources':None}; context['decision_ids']=task['authority']['decision_ids']
versions=['0.1','0.2','0.4','0.2','0.2','0.2']
context['guidance_refs']=[{'module_id':p,'version':v,'path':(W/p).as_posix(),'content_sha256_lf':digest(W/p),'reason':'Mandatory linked writing core'} for (_,p),v in zip(core,versions)]
registry=json.loads(read(M/'manuscript/registry.json'))['sources']; ids={x['path']:x['id'] for x in registry}
context['entries']=[{'source_id':ids[r['path'][len('manuscript/'):]],'path':(M/r['path']).as_posix(),'location':r['location'],'content_sha256_lf':digest(M/r['path']),'reason':r['pointer'] or r['title']} for r in [{'path':target.relative_to(M).as_posix(),'location':start,'pointer':'Designated third-copy continuous target'}]+startrefs+optional]
context['exclusions']=[{'category':'Later statement copy 4','reason':'Explicit request selects copy 3; newer filename does not supersede it.'},{'category':'Historical reviews and iteration logs','reason':'Not current authority, evaluation profile, or author acceptance.'},{'category':'Extraction/provenance inventories','reason':'Management records only; source limitations are placed beside affected sources.'}]
context['size']={'method':'not_measured','value':None,'policy':'undecided'}
put(C/'context.json',context)
sources=[]
for e in context['entries']:
    sources.append({'id':e['source_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'target' if e['source_id']=='section-3-statements-3' else 'context','authority_limit':'Designated wording' if e['source_id']=='section-3-statements-3' else 'Scoped supporting context; does not override current request or designated target'})
for e in context['guidance_refs']:
    sources.append({'id':e['module_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'shared_instruction','authority_limit':'Applies subject to current author request'})
for ident,p,role in [('current-request',WS/'request.md','author_request'),('input-snapshot',snapshot,'management_recovery'),('optional-resources',M/'manuscript/optional-resources.json','availability_metadata')]:
    sources.append({'id':ident,'path':p.as_posix() if str(p).startswith(str(M)) else rel(p),'origin_path':target.as_posix() if ident=='input-snapshot' else p.as_posix(),'content_sha256_lf':digest(p),'role':role,'authority_limit':'Availability/identity only' if ident!='current-request' else 'Current controlling request'})
put(B/'sources.json',{'sources':sources})
for e in context['entries']+context['guidance_refs']: assert digest(Path(e['path']))==e['content_sha256_lf']
assert digest(snapshot)==digest(target)
print('Prepared management records and structured assignment; source digests rechecked; no manuscript revision performed.')

