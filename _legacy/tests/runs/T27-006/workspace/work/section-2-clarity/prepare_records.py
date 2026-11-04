from pathlib import Path
import json, hashlib, shutil
W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-006/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-v1/project')
F=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v1/workflow')
tid='section-2-clarity'; rel='work/'+tid; T=W/rel; C=T/'contexts/writer-v1'
def read(p): return p.read_bytes().decode('utf-8').replace('\r\n','\n').replace('\r','\n')
def digest(p): return hashlib.sha256(read(p).encode()).hexdigest()
def put(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(name): return json.loads(read(F/'templates'/name))
reg=json.loads(read(M/'manuscript/registry.json'))
index={x['id']:x for x in reg['sources']}
target=M/'manuscript'/index['section-2-statements']['path']
text=read(target)
shutil.copyfile(target,T/'input-snapshot.md')
closing=text[text.index('7. With deliberately selected parameters,'):]
starts=['1. In the classical attractor approach','1. Because population gains','1. To model rhythmic influences']
ends=['### 2:P2','### 2:P3','7. With deliberately selected parameters,']
spans=[{'start':s,'end':e} for s,e in zip(starts,ends)]
for a in starts+ends: assert text.count(a)==1,a
request=(W/'request.md').read_bytes().decode('utf-8')
task=template('task.json'); task.update(task_id=tid,manuscript_id=reg['manuscript_id'],status='preparing',request=request,operation='revise',input_level='statements',output_level='statements')
dids=['s2-final-continuous','s2-p1','s2-p2','s2-grouping','s2-register','s2-state-dependence','s2-p3-evidence','s2-p3-no-disclaimer','s2-p3-contribution','s2-input-action']
task['target']={'source_id':'section-2-statements','view':'continuous','input_snapshot_ref':rel+'/input-snapshot.md','editable_spans':spans,'protected_spans':[{'start':'7. With deliberately selected parameters,','end':None}], 'protection_default':'All source text outside editable spans is protected.'}
task['authority']={'source_ids':['section-2-statements','section-2-statements-notes','development-state'],'decision_ids':dids,'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':rel+'/outputs/section-2-statements-candidate.md'}
task['context_ids']=['writer-v1']; task['progress'].update(candidate_id='input-section-2-v1',next_action='Preparation only: retain prepared packet; later authorized execution requires writer dispatch and resolved execution settings.')
put(T/'task.json',task)
cand=template('candidate.json'); cand.update(candidate_id='input-section-2-v1',task_id=tid,origin='input_snapshot',source_id='section-2-statements',path=rel+'/input-snapshot.md',content_sha256_lf=digest(target),level='statements',view='continuous')
cand['source_origin_path']=target.as_posix();put(T/'input-candidate.json',cand)
state=M/'manuscript/documents/instructions/writing-state.md'; lines=read(state).splitlines()
selectors=[('s2-final-continuous','- **Accepted development state:**','Section 2 continuous view; final manual P3.7 wording'),('s2-p1','- Section 2 P1 explains','Section 2 paragraph 1'),('s2-p2','- P2 must develop','Section 2 paragraph 2'),('s2-grouping','- Section 2 has three paragraphs','Section 2 grouping and neighboring scope'),('s2-register','- Distinguish the dynamical-system register','Section 2 model/functional interpretation'),('s2-state-dependence','- State dependence of oscillatory responses','Section 2 state-dependence premise'),('s2-p3-evidence','- In P3, name the external','Section 2 paragraph 3'),('s2-p3-no-disclaimer',"- The author requested removal of P3",'Section 2 paragraph 3'),('s2-p3-contribution',"- P3's contribution assessment",'Section 2 paragraph 3 contribution'),('s2-input-action',"- In P3's input statement",'Section 2 paragraph 3 input action')]
decisions=[]
for id,prefix,scope in selectors:
 matches=[(n+1,l) for n,l in enumerate(lines) if l.startswith(prefix)];assert len(matches)==1,prefix
 n,statement=matches[0];decisions.append({'decision_id':id,'statement':statement,'scope':scope,'provenance':{'path':state.as_posix(),'line':n,'kind':'archived manuscript working-state report; original author messages not supplied','content_sha256_lf':digest(state)},'limitations':'Scoped manuscript report, not a new author review. Historical prose authorization is superseded by current statement-level request; current-task input remains unreviewed.'})
put(T/'decisions.json',{'record_version':'0.1','decisions':decisions})
assignment=template('writer-assignment.json');assignment['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':rel}
assignment['target']={'title':'Discussion Section 2 statements — continuous view','path':'manuscript/documents/statements/section-2.md','location':None}
assignment['work']={'request':'Revise the Section 2 statements for clarity while preserving their scientific content.','development_level':'statements'}
assignment['boundaries']={'may_change':['Revise statements in paragraphs 1 and 2 and statements 1–6 in paragraph 3.'],'must_stay':['Preserve the three-paragraph grouping and statement-level continuous view; do not progress to prose.','Keep paragraph 3, statement 7 unchanged in its continuous-view wording.']}
assignment['output'].update(deliverable='Revised Section 2 continuous statements only.',destination='outputs/section-2-statements-candidate.md',mode='separate_candidate')
mods=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.3'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
assignment['materials']['common_instructions']=[{'title':title,'path':path,'location':None} for title,path,v in mods]
def ref(id,pointer=None,location=None):
 s=index[id];return {'title':s['title'],'path':'manuscript/'+s['path'],'location':location,'pointer':pointer}
start=[('section-2-statements-notes','Section contract and form; current three-paragraph replacement.'),('section-2-statements-annotations','Paragraph jobs and statement roles for 2:P1–P3.'),('section-1-statements','Preceding argument, especially the closing statement of Section 1.2.'),('terminology-model-and-rate-shifts','State/regime distinctions and frequency- versus state-dependent shifts.')]
optional=[('discussion-plan','Governing paper-level logic and neighboring Sections 3–4. Its older Section 2 hierarchy is superseded by the current Section 2 planning notes.'),('terminology-wm-measures','Operational meanings of E-rate separation and loading threshold.'),('terminology-wording','Preferred and restricted formulations.'),('results-2-3','WM circuit and Figure 3 discussion. Derived extract; original PDF and primary papers are unavailable here for independent verification.'),('results-2-4','Time-averaged configuration and Figure 4 discussion. Derived extract; original PDF is unavailable here for exact figure/symbol checks.')]
assignment['materials']['manuscript_context']={'start_here':[ref(i,p) for i,p in start],'consult_as_needed':[ref(i,p) for i,p in optional]}
put(C/'writer-assignment.json',assignment)
context=template('context.json');context.update(context_id='writer-v1',task_id=tid,role='writer',candidate_id='input-section-2-v1',operation='revise',output_level='statements',scope_ref=rel+'/task.json#target',assignment_ref=rel+'/contexts/writer-v1/writer-assignment.json',decision_ids=dids)
context['reading']={'mode':'guided','allowed_sources':None}
context['guidance_refs']=[{'module_id':Path(p).stem,'version':v,'path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'reason':'Mandatory shared writer core.'} for title,p,v in mods]
selected=[('section-2-statements','Designated target; continuous wording controls.')]+start+optional
context['entries']=[{'source_id':i,'path':(M/'manuscript'/index[i]['path']).as_posix(),'location':None,'content_sha256_lf':digest(M/'manuscript'/index[i]['path']),'reason':p} for i,p in selected]
context['exclusions']=[{'category':'historical working-state and evaluation records','reason':'Scoped decisions retained in management; focused current sources suffice for writer reading. Historical execution procedures and grades are not current instructions.'},{'category':'extraction and availability inventories','reason':'Management provenance only; relevant limitations sit beside Results links.'}]
context['size']={'method':'not_measured','value':None,'policy':'undecided','note':'Exact linked/observed-read/brief character and word counts recorded separately after build; exact tokens unavailable.'}
put(C/'context.json',context)
sources=[]
for i,purpose in selected+[('development-state','Scoped decision provenance')]:
 s=index[i];p=M/'manuscript'/s['path'];entry={'id':i,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':digest(p),'role':'target' if i=='section-2-statements' else 'context_or_authority','authority_limit':'Selected/transformed archival source, not newly verified original evidence.'}
 if s['document_type']=='results_extract': entry['extraction_provenance']={'metadata_path':(M/'manuscript/documents/results/provenance.md').as_posix(),'source_document':'paper/Results_clean.pdf','source_pdf_sha256_raw':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','original_available':False,'transformation':'Derived page-aware Markdown; exact symbols/figures require original PDF.'}
 sources.append(entry)
for title,p,v in mods:sources.append({'id':'guidance-'+Path(p).stem,'path':(F/p).as_posix(),'origin_path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'role':'shared_instruction','version':v,'authority_limit':'Applies subject to current author request.'})
put(T/'sources.json',{'record_version':'0.2','sources':sources})
assert digest(T/'input-snapshot.md')==digest(target)
print('Prepared management records, assignment, source bindings and exact input snapshot.')
