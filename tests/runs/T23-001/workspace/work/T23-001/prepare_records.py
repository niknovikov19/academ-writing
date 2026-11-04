from pathlib import Path
import json, hashlib, shutil
W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T23-001/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
F=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
T=W/'work/T23-001'; C=T/'contexts/writer-v1'
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
def save(p,x): p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(n): return json.loads(read(F/'templates'/n))
registry=json.loads(read(M/'manuscript/registry.json'))
reg={s['id']:s for s in registry['sources']}
source=M/'manuscript/documents/statements/section-3-3.md'
snapshot=T/'input-snapshot.md'
shutil.copyfile(source,snapshot)
a='### 3.1. Frequency-dependent modulation of the WM loading threshold'
b='### 3.2. Oscillation-induced WM erasure and activation'
c='### 3.3. Gamma-supported WM retention'
text=read(source)
assert all(text.count(v)==1 for v in [a,b,c])
task=template('task.json'); task.update(task_id='T23-001',manuscript_id=registry['manuscript_id'],status='preparing',request=read(W/'request.md'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-3-statements-3','view':'continuous','editable_spans':[{'start':b,'end':c}],'protected_spans':[{'start':a,'end':b},{'start':c,'end':None}]}
task['authority']={'source_ids':['section-3-statements-3','section-3-statements-3-notes','terminology-model-and-rate-shifts','results-2-4'],'decision_ids':['D-request','D-terminology'],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':'work/T23-001/outputs/section-3-copy-3-clarity-candidate.md'}
task['context_ids']=['T23-001-writer-v1']; task['progress'].update(candidate_id='T23-001-input',next_action='Preparation complete; retain packet for later authorized execution. Resolve evaluation profile and operational settings before evaluation.',unresolved_issues=[])
save(T/'task.json',task)
cand=template('candidate.json'); cand.update(candidate_id='T23-001-input',task_id='T23-001',origin='input_snapshot',source_id='section-3-statements-3',path='work/T23-001/input-snapshot.md',content_sha256_lf=digest(snapshot),level='statements',view='continuous')
save(T/'input-candidate.json',cand)
A=template('writer-assignment.json'); A['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':'work/T23-001'}
A['target']={'title':'Discussion Section 3 statement copy 3, continuous view','path':'manuscript/documents/statements/section-3-3.md','location':b}
A['work']={'request':'Revise Discussion Section 3.2 for clarity in the third statement copy, continuous view.','development_level':'statements'}
A['boundaries']={'may_change':['Section 3.2, paragraphs P1 and P2, at statement level in the continuous view.'],'must_stay':['Preserve Sections 3.1 and 3.3 verbatim.']}
A['output'].update(deliverable='The complete continuous-view Section 3 statement copy, with revised 3.2 and verbatim 3.1 and 3.3; manuscript text only.',destination='outputs/writer-return.md')
core=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
A['materials']['common_instructions']=[{'title':title,'path':path,'location':None} for title,path,v in core]
selected=[]
def ref(sid,location,pointer,group,reason):
 s=reg[sid]; selected.append((sid,location,reason)); return {'title':s['title'],'path':'manuscript/'+s['path'],'location':location,'pointer':pointer}
A['materials']['manuscript_context']['start_here']=[
ref('section-2-statements',None,'Read the established WM representation and state-dependent response context.','start','Preceding same-level account establishes WM meaning and analytical vocabulary.'),
ref('section-3-statements-3-notes','**Section contract:**',None,'start','Focused current planning note establishes section-wide paragraph roles and level.'),
ref('section-3-statements-3-annotations',b,'Section 3.2 paragraph jobs and statement roles; the continuous target controls wording.','start','Scoped annotation supplies intended argument and claim status without making its prose the target.'),
ref('section-3-bullets','## Section role and argument','Use the section-wide argument and P1/P2 division; the later 3.2:P2 bullet reference selection predates the designated statement copy.','start','Broader argument context; older P2 literature choices are not controlling wording.'),
ref('terminology-model-and-rate-shifts','## Levels that must remain distinct',None,'start','Relevant accepted model/state/regime terminology.')]
A['materials']['manuscript_context']['consult_as_needed']=[
ref('results-2-4','#### 2.4 Effects of alpha and gamma oscillations on WM retention','Model erasure/activation and Figures 4–5 descriptions. Derived text only; original PDF and figures are unavailable here.','optional','Detailed own-model evidence for clarification of conditions and comparison baselines.'),
ref('section-3-sources','## 3.2:P2','Retained 3.2 passages are a historical reservoir with older wording and interpretations. Primary full texts are unavailable here; access notes are not new verification.','optional','Literature/mechanism source passages if a concrete clarification is needed.')]
A['management']['issues']=[{'description':'Original Results PDF/figures and primary-reference full texts are unavailable. Supplied derived text and scoped annotations suffice for same-level clarity preparation; independent verification of new scientific claims is not established.','blocks_work':False}]
save(C/'writer-assignment.json',A)
context=template('context.json'); context.update(context_id='T23-001-writer-v1',task_id='T23-001',role='writer',candidate_id='T23-001-input',operation='revise',output_level='statements',scope_ref='work/T23-001/task.json#/target',assignment_ref='work/T23-001/contexts/writer-v1/writer-assignment.json')
context['guidance_refs']=[{'module_id':path,'version':v,'path':(F/path).as_posix(),'content_sha256_lf':digest(F/path),'reason':'Mandatory shared writer instruction.'} for title,path,v in core]
context['entries']=[{'source_id':sid,'path':(M/'manuscript'/reg[sid]['path']).as_posix(),'location':loc,'content_sha256_lf':digest(M/'manuscript'/reg[sid]['path']),'reason':reason} for sid,loc,reason in [('section-3-statements-3',b,'Explicitly designated revision target and surrounding protected same-level text.')]+selected]
context['decision_ids']=['D-request','D-terminology']; context['reading']={'mode':'guided','allowed_sources':None}
context['exclusions']=[{'category':'Historical iteration procedures, grades and acceptance labels','reason':'History consulted for unresolved issues only; not current guidance or evaluation.'},{'category':'Copy 4 and broad development-state file','reason':'Explicit copy 3 selection; focused current notes suffice.'},{'category':'Source administration and extraction inventories','reason':'Management-only; concrete limitations appear beside affected references.'}]
save(C/'context.json',context)
sources=[]
for e in context['entries']:
 sources.append({'id':e['source_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'target' if e['source_id']=='section-3-statements-3' else 'context','authority_limit':'Designated input; no current-task author acceptance.' if e['source_id']=='section-3-statements-3' else 'Shared manuscript snapshot; historical access notes do not establish independent primary-source verification.'})
for e in context['guidance_refs']:
 sources.append({'id':e['module_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'instruction','authority_limit':'Active reusable instruction, subject to current request.'})
for sid in ['old-iterations']:
 p=M/'manuscript'/reg[sid]['path']; sources.append({'id':sid,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':digest(p),'role':'management_history_only','authority_limit':'Unresolved-issue discovery only; no current procedures, grades or acceptance imported.'})
save(C/'sources.json',{'sources':sources})
save(T/'decisions.json',{'decisions':[{'id':'D-request','statement':'Revise only 3.2 of copy 3, continuous view; preserve 3.1 and 3.3 verbatim; remain at statement level.','scope':'T23-001','provenance':{'path':'request.md','kind':'current_author_request'},'limitations':'No in-place placement or evaluation execution requested.'},{'id':'D-terminology','statement':'Apply accepted model/state/regime terminology within this task.','scope':'Section 3.2 clarity revision','provenance':{'path':(M/'manuscript/documents/terminology/model-and-rate-shifts.md').as_posix(),'kind':'shared_note_reporting_author_clarification','date':'2026-10-28'},'limitations':'Shared report; original dialogue not supplied. Does not authorize changing protected sections.'}]})
print('Created management records and writer assignment; recovery snapshot exact byte copy:',snapshot.read_bytes()==source.read_bytes())

