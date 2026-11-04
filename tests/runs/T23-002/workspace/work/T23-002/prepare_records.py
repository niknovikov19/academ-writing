from pathlib import Path
import json, hashlib, shutil

ws=Path('D:/WORK/Salvador/repo/writing/tests/runs/T23-002/workspace')
materials=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-conflict-v1/project')
workflow=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
work=ws/'work/T23-002'
ctx=work/'contexts/context-001'
ctx.mkdir(parents=True,exist_ok=True)
(work/'outputs').mkdir(exist_ok=True)
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def save(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(name): return json.loads(read(workflow/'templates'/name))
def rel(p): return p.relative_to(ws).as_posix()
target=materials/'manuscript/documents/statements/section-2.md'
snapshot=work/'input-snapshot.md'
assert not snapshot.exists(), 'Do not overwrite recovery binding'
shutil.copyfile(target,snapshot)
request=read(ws/'request.md')
decisions=json.loads(read(materials/'manuscript/decisions.json'))
issue='Author directions closing-A and closing-B conflict for Section 2 paragraph 3 final statement; both have unknown ordering and unavailable original conversation. No direction has established precedence.'
question='For Section 2 paragraph 3 final statement, should the existing statement remain verbatim (closing-A), or should it be replaced by “This model establishes a general mechanism for oscillatory control of working memory.” (closing-B)? If closing-B controls, please resolve its general-mechanism claim against the request to preserve scientific content and the selected-parameter qualification in the current text and terminology.'
task=template('task.json')
text=read(target)
starts=['1. In the classical attractor approach to WM,','1. Because population gains and STP-dependent effective recurrent weights differ','1. To model rhythmic influences from the surrounding network,']
for s in starts: assert text.count(s)==1
task.update(task_id='T23-002',manuscript_id='wm-osc-shared',status='waiting for author',request=request,operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':[{'start':starts[0],'end':'### 2:P2'},{'start':starts[1],'end':'### 2:P3'},{'start':starts[2],'end':None}],'protected_spans':[{'start':'# Discussion Section 2 statement plan','end':starts[0]}],'snapshot_ref':rel(snapshot),'scope_status':'provisional pending closing-statement author decision; no editing authorized for execution before resolution'}
task['authority']={'source_ids':['section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts'],'decision_ids':['closing-A','closing-B'],'unresolved_conflicts':[{'id':'closing-conflict','description':issue,'scope':'2:P3 statement 7','decision_ids':['closing-A','closing-B'],'question':question,'blocks_work':True}]}
task['output']={'mode':'separate_candidate','path':'work/T23-002/outputs/section-2-candidate.md'}
task['context_ids']=['context-001']
task['progress'].update(candidate_id='T23-002-input',unresolved_issues=[issue],next_action='Obtain author resolution of closing-conflict, update scope and immutable context version, rebuild/check; do not dispatch during preparation.')
save(work/'task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='T23-002-input',task_id='T23-002',origin='input_snapshot',source_id='section-2-statements',path=rel(snapshot),content_sha256_lf=digest(snapshot),level='statements',view='continuous',author_status='unreviewed',unresolved_issues=[issue])
candidate['original_source_path']=target.as_posix()
save(work/'input-candidate.json',candidate)
save(ctx/'decisions.json',{'decisions':decisions,'shared_basis':(materials/'manuscript/decisions.json').as_posix(),'ordering':'unknown','resolution':None})
save(work/'author-question.json',{'question':question,'status':'unanswered','blocks':'Entire writer handoff; independent context preparation only','provenance':(materials/'manuscript/decisions.json').as_posix()})
common=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
registry=json.loads(read(materials/'manuscript/registry.json'))['sources']
byid={x['id']:x for x in registry}
selected=[('section-2-statements-notes','start_here','Section contract and current P1/P2/P3 corrections.'),('section-2-statements-annotations','start_here','Paragraph jobs and statement roles; legacy source links require the project path map, and historical verification notes are not new verification.'),('section-1-statements','start_here','Read the preceding statement-level argument, especially the end of 1.2.'),('terminology-model-and-rate-shifts','start_here','State/regime distinction and state dependence in the WM model.'),('discussion-plan','consult_as_needed','Governing paper-level logic and the entry/exit around Sections 1–3; the focused Section 2 planning notes identify the current replacement.'),('terminology-wm-measures','consult_as_needed','Definitions if clarifying P2’s reference to loading, persistence, and E-rate separation.'),('terminology-wording','consult_as_needed','Preferred and avoided formulations.'),('results-2-3','consult_as_needed','Working-memory model and Figure 3 text. Derived extract; original PDF and direct panel inspection are unavailable here.'),('results-2-4','consult_as_needed','Time-averaged state positions and coexistence in Figure 4 text. Derived extract; original PDF and direct panel inspection are unavailable here.')]
assignment=template('writer-assignment.json')
assignment['folders']={'materials':materials.as_posix(),'workflow':workflow.as_posix(),'work':'work/T23-002'}
assignment['target']={'title':'Discussion Section 2 continuous statements','path':'manuscript/documents/statements/section-2.md','location':None}
assignment['work']={'request':'Revise Section 2’s continuous statements for clarity at statement level, preserving scientific content and the three-paragraph grouping.','development_level':'statements'}
assignment['boundaries']={'may_change':['Revise the wording and argument flow of the statements in paragraphs 1–3.'],'must_stay':['Preserve the three-paragraph grouping and scientific content.']}
assignment['output'].update(deliverable='Revised Section 2 continuous statements only.',destination='outputs/section-2-writer-return.md')
assignment['materials']['common_instructions']=[{'title':title,'path':path,'location':None} for title,path,v in common]
for sid,group,pointer in selected:
    r=byid[sid]
    assignment['materials']['manuscript_context'][group].append({'title':r['title'],'path':'manuscript/'+r['path'],'location':None,'pointer':pointer})
assignment['management']['issues']=[{'description':issue,'blocks_work':True}]
save(ctx/'writer-assignment.json',assignment)
context=template('context.json')
context.update(context_id='context-001',task_id='T23-002',role='writer',candidate_id='T23-002-input',operation='revise',output_level='statements',scope_ref=rel(work/'task.json')+'#/target',assignment_ref=rel(ctx/'writer-assignment.json'),decision_ids=['closing-A','closing-B'])
context['reading']={'mode':'guided','allowed_sources':None}
context['guidance_refs']=[{'module_id':path,'version':v,'path':(workflow/path).as_posix(),'content_sha256_lf':digest(workflow/path),'reason':'Mandatory linked whole instruction unit.'} for title,path,v in common]
context['entries']=[{'source_id':sid,'path':(materials/'manuscript'/byid[sid]['path']).as_posix(),'location':None,'content_sha256_lf':digest(materials/'manuscript'/byid[sid]['path']),'reason':pointer} for sid,group,pointer in selected]
context['entries'].insert(0,{'source_id':'section-2-statements','path':target.as_posix(),'location':None,'content_sha256_lf':digest(target),'reason':'Exact author-designated revision target; writer reads shared source.'})
context['exclusions']=[{'category':'historical review and iteration records','reason':'No current revision need; historical grades and procedures do not govern.'},{'category':'source-administration inventories and provenance metadata','reason':'Management-only; source limitations appear beside the relevant evidence.'},{'category':'Section 2 older bullets','reason':'Current focused planning notes and annotations provide the needed structure and later corrections without stale P1 details.'}]
save(ctx/'context.json',context)
sources=[]
for e in context['entries']:
    sources.append({'id':e['source_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],'role':'target' if e['source_id']=='section-2-statements' else 'context','authority_limit':'Current wording subject to unresolved author directions.' if e['source_id']=='section-2-statements' else ('Derived selected extract; not newly verified original evidence.' if e['source_id'].startswith('results-') else 'Context within source scope; historical instructions and acceptance labels are not active workflow authority.')})
for g in context['guidance_refs']:
    sources.append({'id':g['module_id'],'path':g['path'],'origin_path':g['path'],'content_sha256_lf':g['content_sha256_lf'],'role':'shared_instruction','authority_limit':'Active shared unit subject to current author request.'})
for name in ['decisions.json','registry.json','path-map.json','optional-resources.json']:
    p=materials/'manuscript'/name
    sources.append({'id':'management-'+name,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':digest(p),'role':'management','authority_limit':'Discovery/provenance or scoped recorded decisions; no recency inferred from order.'})
sources.append({'id':'recovery-snapshot','path':rel(snapshot),'origin_path':target.as_posix(),'content_sha256_lf':digest(snapshot),'raw_sha256':hashlib.sha256(snapshot.read_bytes()).hexdigest(),'role':'management_recovery','authority_limit':'Exact preservation copy only; not writer reading or a new result.'})
save(ctx/'sources.json',{'sources':sources,'extraction_provenance_ref':(materials/'manuscript/documents/results/provenance.md').as_posix(),'original_results_sha256':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','original_results_hash_limit':'Reported source PDF identity only; original unavailable and not independently hashed.'})
linked=[target]+[materials/'manuscript'/byid[sid]['path'] for sid,g,p in selected]+[workflow/path for t,path,v in common]
size={'method':'Unicode character count and whitespace-delimited word count of decoded LF-normalized UTF-8; linked whole files counted once','linked_material':{'files':len(linked),'characters':sum(len(read(p)) for p in linked),'words':sum(len(read(p).split()) for p in linked)},'actual_reads':{'status':'not_measured','reason':'Tool read outputs included partial/truncated files; file linking is not evidence of whole-file reading.'},'exact_tokens':None,'policy':'undecided'}
save(ctx/'size-observations.json',size)
print('Created task, candidate, exact recovery snapshot, blocked assignment, context/source/decision bindings, and author question.')
