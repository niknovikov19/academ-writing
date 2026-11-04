from pathlib import Path
import json, hashlib, re, shutil

W = Path('D:/WORK/Salvador/repo/writing/tests/runs/T17-002/workspace')
M = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
F = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
T = W/'work/T17-002'
C = T/'contexts/writer-v1'
C.mkdir(parents=True, exist_ok=True)
(T/'outputs').mkdir(exist_ok=True)
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
def save(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(n): return json.loads(read(F/'templates'/n))
reg=json.loads(read(M/'manuscript/registry.json'))['sources']
registry={s['id']:s for s in reg}
target=M/'manuscript/documents/statements/section-2.md'
original=read(target)
snapshot=T/'input-snapshot.md'
if snapshot.exists(): raise RuntimeError('Recovery snapshot already exists')
shutil.copyfile(target,snapshot)
spans=[]
for i in range(1,4):
    spans.append({'start': original.split(f'### 2:P{i}\n\n',1)[1].split('\n',1)[0], 'end': f'### 2:P{i+1}' if i<3 else None})
assert all(original.count(s['start'])==1 and (s['end'] is None or original.count(s['end'])==1) for s in spans)
task=template('task.json')
task.update(task_id='T17-002',manuscript_id='wm-osc-shared',status='preparing',request=(W/'request.md').read_bytes().decode('utf-8'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':spans,'protected_spans':[{'start':original.splitlines()[0],'end':spans[0]['start']}]}
task['authority']={'source_ids':['author-request','section-2-statements','section-2-statements-notes','section-2-statements-annotations','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],'decision_ids':['D-request','D-plan-status','D-author-corrections','D-causal-framing'],'unresolved_conflicts':[]}
task['output']={'mode':'in_place','path':target.as_posix()}
task['context_ids']=['writer-v1']
task['progress'].update(candidate_id='T17-002-input',next_action='Preparation complete; await later-stage authorization and execution configuration before writer dispatch. Preserve and reconcile source identity before eventual in-place replacement.')
save(T/'task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='T17-002-input',task_id='T17-002',origin='input_snapshot',source_id='section-2-statements',path='work/T17-002/input-snapshot.md',content_sha256_lf=digest(snapshot),level='statements',view='continuous')
candidate['source_origin_path']=target.as_posix()
candidate['raw_sha256']=hashlib.sha256(snapshot.read_bytes()).hexdigest()
save(T/'input-candidate.json',candidate)
core=[('Development levels','instructions/development-levels.md'),('Assignment boundaries','instructions/assignment-boundary.md'),('Writer receipt and context obligations','instructions/writer-receipt.md'),('Scientific meaning','instructions/writing/meaning.md'),('Argument and information flow','instructions/writing/flow.md'),('Clear academic expression','instructions/writing/expression.md')]
def ref(sid,loc=None,pointer=None):
    s=registry[sid]
    return {'title':s['title'],'path':'manuscript/'+s['path'],'location':loc,'pointer':pointer}
start=[ref('section-1-statements',None,'Read the preceding same-level argument, especially the final statement of 1.2.'),ref('section-2-statements-notes',None,'Status, Basis, Form, and Section contract.'),ref('section-2-statements-annotations',None,'Paragraph jobs and statement roles for 2:P1–2:P3; original papers and figure inspection are not supplied here.'),ref('terminology-model-and-rate-shifts'),ref('terminology-wording')]
optional=[ref('discussion-plan','## Governing paper-level logic','Use the governing logic for broader argument context; the later Section 2 replacement is described in its planning notes.'),ref('terminology-wm-measures',None,'WM fidelity and loading threshold definitions if clarifying 2:P2 statement 7.'),ref('results-2-1',None,'Harmonic-balance and monostable example. Derived text only; original PDF and direct panel inspection are unavailable.'),ref('results-2-3',None,'Circuit implementation and state dependence. Derived text only; original PDF and direct panel inspection are unavailable.'),ref('results-2-4',None,'Mean-state geometry and bistability. Derived text only; original PDF and direct panel inspection are unavailable.')]
a=template('writer-assignment.json')
a['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':'work/T17-002'}
a['target']={'title':'Section 2 continuous statements','path':'manuscript/documents/statements/section-2.md','location':None}
a['work']={'request':'Revise the Section 2 continuous statements for clarity while preserving scientific meaning and the three-paragraph grouping. Remain at statement level.','development_level':'statements'}
a['boundaries']={'may_change':['Revise the statements within 2:P1, 2:P2, and 2:P3.'],'must_stay':['Preserve the three-paragraph grouping and the section and paragraph labels.']}
a['output']={'deliverable':'The complete revised Section 2 continuous statement file, containing manuscript text only.','destination':'outputs/section-2-writer-return.md','report':{'delivery':'return_to_main_agent','contents':['consulted_sources','consequential_notes']}}
a['materials']={'common_instructions':[{'title':title,'path':path,'location':None} for title,path in core],'manuscript_context':{'start_here':start,'consult_as_needed':optional},'local_conversation':{'links':[],'notes':[]}}
a['management']['issues']=[{'description':'Evaluation profile and execution configuration are not supplied; these are later-stage dependencies, not blockers to this clarity-revision packet.','blocks_work':False}]
save(C/'writer-assignment.json',a)
context=template('context.json')
context.update(context_id='writer-v1',task_id='T17-002',role='writer',candidate_id='T17-002-input',operation='revise',output_level='statements',scope_ref='work/T17-002/task.json#/target',assignment_ref='work/T17-002/contexts/writer-v1/writer-assignment.json')
context['reading']={'mode':'guided','allowed_sources':None}
context['decision_ids']=task['authority']['decision_ids']
context['guidance_refs']=[{'module_id':Path(path).stem,'version':re.search(r'version ([0-9.]+)',read(F/path)).group(1).rstrip('.'),'path':(F/path).as_posix(),'content_sha256_lf':digest(F/path),'reason':'Mandatory shared writer instruction, linked in full.'} for _,path in core]
selected=['section-2-statements']+[next(s['id'] for s in reg if 'manuscript/'+s['path']==r['path']) for r in start+optional]
reasons={'section-2-statements':'Designated input; the shared source is the writer target, not the recovery copy.','section-1-statements':'Detailed preceding same-level context for the Section 1 to Section 2 transition.','section-2-statements-notes':'Current compact task state and scoped subsequent author corrections.','section-2-statements-annotations':'Paragraph purposes, roles, reference attribution and meaning qualifications without duplicated target wording.','terminology-model-and-rate-shifts':'State/regime, operating-point and tuned-parameter distinctions present throughout Section 2.','terminology-wording':'Existing manuscript expression conventions relevant to this clarity revision.','discussion-plan':'Broader paper argument, restricted recommendation to governing logic rather than outdated Section 2 organization.','terminology-wm-measures':'Clarify restricted E-rate separation and loading interpretation if needed.','results-2-1':'Clarify harmonic-balance and pre-WM sign-shift example if needed.','results-2-3':'Clarify circuit implementation and state-dependent responses if needed.','results-2-4':'Clarify time-averaged solution positions and coexistence if needed.'}
context['entries']=[{'source_id':sid,'path':(M/'manuscript'/registry[sid]['path']).as_posix(),'location':'## Governing paper-level logic' if sid=='discussion-plan' else None,'content_sha256_lf':digest(M/'manuscript'/registry[sid]['path']),'reason':reasons[sid]} for sid in selected]
context['exclusions']=[{'category':'Historical reviews, old iterations and broad development state','reason':'No current recovery need; compact Section 2 notes and focused terminology suffice.'},{'category':'Section 2 bullet source as default writer reading','reason':'The later compact planning note and annotations contain the controlling corrections; older bullets contain superseded NMDA and separate disclaimer directions.'},{'category':'Extraction administration and provenance inventories','reason':'Manager-only; concrete evidence limitations are placed beside affected writer references.'}]
save(C/'context.json',context)
sources=[{'id':sid,'path':(M/'manuscript'/registry[sid]['path']).as_posix(),'origin_path':(M/'manuscript'/registry[sid]['path']).as_posix(),'content_sha256_lf':digest(M/'manuscript'/registry[sid]['path']),'role':registry[sid]['document_type'],'authority_limit':('Derived Results text, not newly verified primary evidence; original PDF unavailable.' if sid.startswith('results-') else 'Scoped manuscript context; historical labels do not establish current author acceptance.')} for sid in selected]
sources += [{'id':'author-request','path':(W/'request.md').as_posix(),'origin_path':(W/'request.md').as_posix(),'content_sha256_lf':digest(W/'request.md'),'role':'author_request','authority_limit':'Current operation, level, grouping and eventual placement.'}]
sources += [{'id':'workflow-'+Path(path).stem,'path':(F/path).as_posix(),'origin_path':(F/path).as_posix(),'content_sha256_lf':digest(F/path),'role':'shared_instruction','authority_limit':'Subject to current author request and scoped author decisions.'} for _,path in core]
save(T/'sources.json',{'sources':sources})
notes=M/'manuscript/documents/planning-notes/section-2.md'
annotation=M/'manuscript/documents/annotations/section-2.md'
decisions=[{'id':'D-request','statement':task['request'],'scope':'Section 2 clarity revision, three paragraphs, statement level and eventual in-place placement.','provenance':{'path':(W/'request.md').as_posix(),'kind':'current_author_request'},'limitations':'Preparation only is authorized in this run.'}]
for did,p,lineprefix,scope in [('D-plan-status',notes,'**Status:**','Section 2 grouping, level and mutable statement order.'),('D-author-corrections',notes,'**Basis:**','Scoped P1/P2/P3 corrections superseding older bullets.'),('D-causal-framing',annotation,'- P3 introduces','Section 2 P3 attribution, causal framing and omitted separate disclaimer.')]:
    statement=next(line for line in read(p).splitlines() if line.startswith(lineprefix))
    decisions.append({'id':did,'statement':statement,'scope':scope,'provenance':{'path':p.as_posix(),'kind':'archived_manuscript_report_of_author_direction','location':lineprefix,'content_sha256_lf':digest(p)},'limitations':'Indirect author-direction report, not an original dialogue message or current-task acceptance.'})
save(T/'decisions.json',{'decisions':decisions})
save(T/'evaluation-dependencies.json',{'packet_status':'blocked','candidate_id':None,'profile_refs':[],'dependencies':['A fixed later writer-output candidate','Applicable real evaluation profiles and dependencies','Execution configuration and authorized later-stage workflow'],'next_action':'Obtain profiles and bind a fixed candidate before evaluator packet assembly; no evaluation performed.'})
(T/'preparation.md').write_text('''# Preparation record (management only)

The request is a same-level clarity revision of Discussion Section 2 continuous statements. All statement text in 2:P1–2:P3 is editable; the three-paragraph grouping, section title and paragraph labels stay. Internal statement ordering is not frozen. The current target remains unreviewed for this task. No transition to prose is authorized.

The existing Materials target is `manuscript/documents/statements/section-2.md`. `task.json` records the exact decoded request, exact source path, disjoint management anchors, and the eventual in-place output plan. The prefix before P1 statement 1 is protected explicitly; the other paragraph labels are outside the editable spans. Scientific meaning preservation is supplied by the request and mandatory shared core. The exact byte-for-byte recovery snapshot is `input-snapshot.md`; `input-candidate.json` binds its canonical identity and original source identity. No manuscript candidate has been created. The planned writer return under outputs/ is intermediate text for management checking, not a separate final manuscript candidate.

Authority: current request, designated text, and the compact Section 2 planning note with subsequent author corrections. Decisions retain complete relevant report paragraphs with provenance in decisions.json; these are archived reports, not newly obtained original author messages. The older bullet header does not override the later planning-note report of approval. Subsequent corrections govern the NMDA omission, balanced geometry argument and P3 framing. The annotations explicitly say the separate causal-disclaimer statement was omitted at the author's request; older bullets requiring that statement are not controlling. No unresolved consequential authority conflict or necessary author question was found. This preparation does not establish acceptance of the existing statements.

Writer-v1 links the mandatory six common instruction units in full from shared Workflow. Start-here context contains the preceding same-level Section 1, current Section 2 notes and annotations, and focused model/rate-shift and wording terminology. These establish the entry, paragraph jobs, relevant author corrections and established terms. Optional context contains the governing paper-level logic, WM-measure definitions and Results 2.1/2.3/2.4 for concrete clarification of mechanisms, circuit setup and time-averaged geometry. Broader same-level context and plan are present; missing original figures and primary papers are not claimed to have been read. Detailed later functional evidence is not necessary for a meaning-preserving clarity edit, and can be retrieved only for a concrete need later.

Do not recommend extraction logs, provenance manuals, historical grades or the large development-state record as routine reading. Results are derived text; original PDF, original Discussion and primary reference full texts are unavailable within the supplied project. Their limitations are stated beside affected evidence/annotation links. The source bullets were inspected to resolve precedence but excluded from default writer reading because compact current notes and annotations suffice. Shared manuscript sources and instructions remain in place. No supplied material was copied except the one management recovery snapshot.

Readiness: writer packet prepared subject to successful build/check and final generated-reference inspection recorded below. Evaluation packet blocked: no applicable profiles exist in the supplied Workflow inventory and no writer-output candidate exists. Execution settings are not configured, counters remain zero and worker identities null. These later dependencies do not block writer-context preparation. Task status remains preparing. No workers were dispatched, text revised, evaluations run, source replaced or author acceptance claimed.

Final placement plan for a later stage: receive the manuscript-only Work return and separate consulted-source/consequential-note report, verify scientific scope and protected text, recheck shared identities and reconcile any intervening changes, retain the pre-edit snapshot, then apply the authorized update to the exact Materials target. Later configuration and review requirements must be resolved before execution. This run stops at preparation.

Context identities: actual canonical SHA-256 bindings are in sources.json and context.json. Context size policy is undecided. Linked sources are not equivalent to writer reads; no writer reads occurred. Exact tokens and quantitative observed manager-read sizes are unavailable. Some batched display outputs were truncated; the execution log records this limitation, and the target/annotations/current compact notes and mandatory core were available in full through targeted reads. Mechanical outcomes and generated brief size are recorded after build/check.
''',encoding='utf-8')
log=W/'work/execution-log.md'
log.write_text('''# Execution log — T17-002

This is the preparation agent's self-report, not independent access monitoring. Tool results support the stated reads and commands; no independent monitored-access record was consulted or produced by this agent.

1. Read the working request verbatim. Explicitly invoked Workflow instructions/README.md and instructions/main-agent.md. Read development-levels, context-and-sources, assignment-boundary and templates/README. Read Materials manuscript/README, registry and path map. Inventoried only the assigned working workspace, shared Workflow templates/instructions/tools, and manuscript project. No search outside the three authorized roots.
2. Read record skeletons task/context/candidate/writer-assignment and preparation template in place. Read mandatory writer-receipt and writing meaning/flow/expression units in full. These and the shared source files remain external links, not copied task guidance.
3. Discovered and read Section 2 target, annotations and compact planning notes; preceding Section 1 statements; discussion plan; Section 2 bullet plan; terminology model/rate shifts, WM measures and wording; Results 2.1/2.3/2.4; optional-resource availability and Results provenance. Some batched terminal displays were truncated (not counted as full observed reads). Target and annotations were fully visible, compact notes and preceding Section 1 were visible in targeted output, and the first 65 bullet lines were reread to resolve older/current precedence. Discussion governing logic was visible; detailed later plan content was not needed. No historical iterations/reviews, original primary papers or unavailable originals were read.
4. Choices: same-level revise, continuous view, preserve three paragraphs, allow internal statement rephrasing and ordering; in-place final management placement per request. Current scoped author reports supersede conflicting older bullet guidance. No missing consequential author decision identified. Omitted broad historical state and extraction administration from writer references. Reported primary/evidence access limitations without claiming new verification.
5. Generated work/T17-002 task, candidate, source/decision bindings, writer-v1 context and structured assignment, preparation note and evaluation-dependency record. Kept the single exact target recovery snapshot management-only. Created planned outputs/ directory; no writer output exists. This generated script is a task-local record-generation utility, not a copy of shared tools.
6. Pending: invoke shared assignment.py build/check, inspect generated Markdown and actual references, recheck identities, and record results. No writing, evaluation or dispatch occurred.
''',encoding='utf-8')
print(json.dumps({'created':T.as_posix(),'target_sha256_lf':digest(target),'snapshot_equal_bytes':snapshot.read_bytes()==target.read_bytes(),'selected_sources':len(selected),'context_status':'assembled'}))
