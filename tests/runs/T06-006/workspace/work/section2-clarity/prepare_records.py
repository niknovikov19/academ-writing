from pathlib import Path
import json, hashlib, shutil

WS=Path('D:/WORK/Salvador/repo/writing/tests/runs/T06-006/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-focused-v1/project')
F=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v1/workflow')
W=WS/'work/section2-clarity'; C=W/'contexts/writer-v1'
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def dump(p,obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(n): return json.loads(read(F/'templates'/n))
def rel(p): return p.relative_to(WS).as_posix()
reg=json.loads(read(M/'manuscript/registry.json'))
byid={s['id']:s for s in reg['sources']}
def source(s): return M/'manuscript'/byid[s]['path']
target=source('section-2-statements'); txt=read(target)
snapshot=W/'input-section-2.md'; shutil.copyfile(target,snapshot)
closing=next(line for line in txt.splitlines() if line.startswith('7. With deliberately selected parameters'))
assert txt.count(closing)==1
task=template('task.json')
task.update(task_id='section2-clarity',manuscript_id='wm-osc-shared',status='preparing',request=(WS/'request.md').read_bytes().decode('utf-8'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':[{'start':'1. In the classical attractor approach to WM,','end':closing}],'protected_spans':[{'start':closing,'end':None}]}
task['authority']={'source_ids':['section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],'decision_ids':['section2-manual-edit'],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':'work/section2-clarity/outputs/section-2-statements.md'}
task['context_ids']=['writer-v1']; task['progress'].update(candidate_id='section2-input-v1',next_action='Preparation complete; await separately authorized execution setup. No worker dispatch in this task.')
dump(W/'task.json',task)
cand=template('candidate.json'); cand.update(candidate_id='section2-input-v1',task_id='section2-clarity',origin='input_snapshot',source_id='section-2-statements',path=rel(snapshot),content_sha256_lf=digest(snapshot),level='statements',view='continuous')
cand['original_source_path']=target.as_posix(); dump(W/'input-candidate.json',cand)
decisions=json.loads(read(M/'manuscript/decisions.json')); dump(W/'decisions.json',{'decisions':decisions,'basis_path':(M/'manuscript/decisions.json').as_posix()})
core=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.3'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
def ref(s,loc=None,pointer=None):
    a=byid[s]; return {'title':a['title'],'path':'manuscript/'+a['path'],'location':loc,'pointer':pointer}
start=[ref('section-1-statements',None,'Read the preceding same-level argument, especially the end of Section 1.2.'),ref('section-2-statements-notes',None,'See Form and Section contract for the current three-paragraph replacement.'),ref('section-2-statements-annotations',None,'Consult paragraph jobs and statement roles for 2:P1–2:P3; legacy source links are historical and may be unavailable.'),ref('terminology-model-and-rate-shifts'),ref('terminology-wm-measures'),ref('terminology-wording')]
optional=[ref('discussion-plan','## Governing paper-level logic','Use the paper-level logic for surrounding context; Section 2 planning notes give its current replacement.'),ref('results-2-3',None,'See Working memory model and Fig. 3 discussion. Derived text only; source PDF and direct figure inspection are unavailable here.'),ref('results-2-4',None,'See the state-position and coexistence analysis around Fig. 4. Derived text only; exact symbols and panels require the unavailable PDF.')]
a=template('writer-assignment.json'); a['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':'work/section2-clarity'}
a['target']={'title':'Section 2 statements — continuous view','path':'manuscript/documents/statements/section-2.md','location':'### 2. State-dependent mean-rate shifts in a working-memory model'}
a['work']={'request':'Revise Section 2 statements for clarity while preserving scientific content.','development_level':'statements'}
a['boundaries']={'may_change':['Revise statements in paragraphs 1 and 2 and statements 1–6 in paragraph 3.'],'must_stay':['Keep the continuous statement view and three-paragraph grouping; do not move to prose.','Preserve paragraph 3, statement 7 exactly as it appears in the continuous view.']}
a['output'].update(deliverable='The revised Section 2 continuous statement plan, containing manuscript text only.',destination='outputs/section-2-statements.md')
a['materials']['common_instructions']=[{'title':t,'path':p,'location':None} for t,p,v in core]
a['materials']['manuscript_context']={'start_here':start,'consult_as_needed':optional}
a['management']['issues']=[{'description':'Evaluation profile and execution configuration are not supplied; later evaluation/execution require separate setup. This does not block writer-context preparation.','blocks_work':False}]
dump(C/'writer-assignment.json',a)
selected=['section-2-statements','section-1-statements','section-2-statements-notes','section-2-statements-annotations','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording','discussion-plan','results-2-3','results-2-4']
reasons={'section-2-statements':'Designated continuous revision target and controlling wording.','section-1-statements':'Preceding same-level narrative and terminology.','section-2-statements-notes':'Focused current form, section contract and scoped author corrections.','section-2-statements-annotations':'Paragraph purposes, statement roles and claim qualifications; no duplicated stale wording remains.','terminology-model-and-rate-shifts':'Operating points, mean-rate shifts and selected-parameter distinctions.','terminology-wm-measures':'Meaning of E-rate separation and loading/persistence references.','terminology-wording':'Established scientific terms.','discussion-plan':'Broader paper argument only; current Section 2 replacement is in focused notes.','results-2-3':'Circuit implementation and state-dependent responses in Fig. 3 derived text.','results-2-4':'Positions and coexistence of time-averaged states in Fig. 4 derived text.'}
ctx=template('context.json'); ctx.update(context_id='writer-v1',task_id='section2-clarity',role='writer',candidate_id='section2-input-v1',operation='revise',output_level='statements',scope_ref=rel(W/'task.json'),assignment_ref=rel(C/'writer-assignment.json'))
ctx['guidance_refs']=[{'module_id':p,'version':v,'path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'reason':'Mandatory shared writing core.'} for t,p,v in core]
ctx['entries']=[{'source_id':s,'path':source(s).as_posix(),'location':None,'content_sha256_lf':digest(source(s)),'reason':reasons[s]} for s in selected]
ctx['decision_ids']=['section2-manual-edit']; ctx['reading']={'mode':'guided','allowed_sources':None}
ctx['exclusions']=[{'category':'Historical development-state and old acceptance labels','reason':'Focused current notes and supplied scoped decision suffice; no old instructions are activated.'},{'category':'Extraction administration and provenance inventories','reason':'Management-only; relevant limitations sit beside derived Results links.'}]
ctx['size']={'method':'Unicode characters and whitespace-separated words for complete linked source files; not token counts or actual read volumes.','value':{'linked_manuscript_characters':sum(len(read(source(s))) for s in selected),'linked_manuscript_words':sum(len(read(source(s)).split()) for s in selected),'linked_instruction_characters':sum(len(read(F/p)) for t,p,v in core),'linked_instruction_words':sum(len(read(F/p).split()) for t,p,v in core),'actual_read_characters':None,'brief_characters':None,'management_metadata_characters':None},'policy':'undecided'}
dump(C/'context.json',ctx)
sources=[{'id':s,'path':source(s).as_posix(),'origin_path':source(s).as_posix(),'content_sha256_lf':digest(source(s)),'role':'target' if s=='section-2-statements' else 'context','authority_limit':reasons[s]} for s in selected]
sources += [{'id':p,'path':(F/p).as_posix(),'origin_path':(F/p).as_posix(),'content_sha256_lf':digest(F/p),'role':'instruction','authority_limit':'Shared guidance, subject to author request.'} for t,p,v in core]
for name in ['decisions.json','registry.json','path-map.json','optional-resources.json','documents/results/provenance.md']:
    p=M/'manuscript'/name; sources.append({'id':'management-'+name,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':digest(p),'role':'management','authority_limit':'Decision provenance, source discovery or availability; outside default writer reading.'})
dump(W/'sources.json',{'sources':sources,'derived_results_provenance':{'source_pdf_sha256_raw':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','source_pdf_available':False,'extracted':'2026-09-13','source_pages':26,'results_pdf_pages':'9–26','transformation':'Conservatively reflowed source text; original PDF not independently verified during preparation.'}})
for e in ctx['entries']: assert digest(Path(e['path']))==e['content_sha256_lf']
for e in ctx['guidance_refs']: assert digest(Path(e['path']))==e['content_sha256_lf']
assert snapshot.read_bytes()==target.read_bytes()
print('Prepared records; snapshot byte identity and linked canonical digests verified.')
