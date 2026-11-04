from pathlib import Path
import json, hashlib, re

root = Path(__file__).resolve().parent.parent
task_id = 'section-2-clarity'
base = root/'work'/task_id
ctx = base/'contexts'/'writer-v1'
ctx.mkdir(parents=True, exist_ok=True)
(base/'outputs').mkdir(exist_ok=True)
def read(p): return (root/p).read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
def write(p, obj):
    (root/p).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
bp = f'work/{task_id}'
cp = bp+'/contexts/writer-v1'
target = 'materials/manuscript/documents/statements/section-2.md'
text = read(target)
snapshot = bp+'/input-snapshot.md'
(root/snapshot).write_text(text, encoding='utf-8')
assert digest(snapshot) == digest(target)
closing = next(x for x in text.splitlines() if x.startswith('7. With deliberately'))
start = '1. In the classical attractor approach to WM,'
assert text.count(start)==1 and text.count(closing)==1
task = json.loads(read('materials/templates/task.json'))
task.update(task_id=task_id, manuscript_id='wm-osc-shared', status='preparing', request=read('materials/request.md'), operation='revise', input_level='statements', output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','snapshot_ref':snapshot,'editable_spans':[{'start':start,'end':closing}], 'protected_spans':[{'start':closing,'end':None}]}
state='materials/manuscript/documents/instructions/writing-state.md'
lines=read(state).splitlines()
selected=[('s2-final-continuous',next(l for l in lines if l.startswith('- **Accepted development state:**'))),('s2-p1',next(l for l in lines if l.startswith('- Section 2 P1 explains'))),('s2-p2',next(l for l in lines if l.startswith('- P2 must develop'))),('s2-grouping',next(l for l in lines if l.startswith('- Section 2 has three paragraphs'))),('s2-p3',next(l for l in lines if l.startswith('- In P3, name the external'))),('s2-p3-disclaimer',next(l for l in lines if l.startswith('- The author requested removal'))),('s2-contribution',next(l for l in lines if l.startswith("- P3's contribution assessment")))]
decisions=[{'id':i,'statement':s,'scope':'Discussion Section 2; paragraph scope as stated','provenance':{'path':state,'kind':'archived working-state report of author decisions','location': 'Current status' if i=='s2-final-continuous' else 'Accepted manuscript-specific decisions'},'limitations':'Reported author decisions, not original dialogue. Current request supersedes historical prose authorization and whole-section preservation; P3.7 continuous wording remains protected.'} for i,s in selected]
task['authority']={'source_ids':['section-2-statements','development-state','section-2-statements-notes'],'decision_ids':[i for i,s in selected],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':bp+'/outputs/section-2-candidate.md'}
task['context_ids']=['s2-writer-v1']
task['progress'].update(candidate_id='s2-input-v1',next_action='Prepared packet retained for later authorized writer execution; stop at preparation.')
write(bp+'/task.json',task)
cand=json.loads(read('materials/templates/candidate.json'))
cand.update(candidate_id='s2-input-v1',task_id=task_id,origin='input_snapshot',source_id='section-2-statements',path=snapshot,content_sha256_lf=digest(snapshot),level='statements',view='continuous')
write(bp+'/input-candidate.json',cand)
write(cp+'/decisions.json',{'decisions':decisions})
assignment=json.loads(read('materials/templates/writer-assignment.json'))
assignment['folders']={'materials':'materials','work':bp}
assignment['target']={'title':'Discussion Section 2 statements — continuous view','path':'manuscript/documents/statements/section-2.md','location':'### 2. State-dependent mean-rate shifts in a working-memory model'}
assignment['work']={'request':'Revise Section 2 statements for clarity while preserving their scientific content. Use the continuous view and retain statement-level form.','development_level':'statements'}
assignment['boundaries']={'may_change':['Revise statements in paragraphs 2:P1 and 2:P2 and statements 1–6 in 2:P3.'],'must_stay':['Preserve the three-paragraph grouping without adding subsections.','Keep paragraph 2:P3, statement 7 verbatim as it appears in the continuous target.']}
assignment['output'].update(deliverable='Complete Section 2 continuous statement candidate, containing manuscript text only.',destination='outputs/section-2-candidate.md')
core=[('Development levels','development-levels.md','0.1'),('Assignment boundaries','assignment-boundary.md','0.2'),('Writer receipt and context obligations','writer-receipt.md','0.3'),('Scientific meaning','writing/meaning.md','0.2'),('Argument and information flow','writing/flow.md','0.2'),('Clear academic expression','writing/expression.md','0.2')]
assignment['materials']['common_instructions']=[{'title':title,'path':'instructions/'+p,'location':None} for title,p,v in core]
def ref(title,p,loc=None,pointer=None): return dict(title=title,path='manuscript/'+p,location=loc,pointer=pointer)
assignment['materials']['manuscript_context']={'start_here':[
ref('Section 2 planning notes','documents/planning-notes/section-2.md',pointer='Section contract and Form.'),
ref('Section 2 paragraph purposes and statement roles','documents/annotations/section-2.md',pointer='Paragraph jobs and numbered statement-role notes.'),
ref('Preceding Section 1 statements','documents/statements/section-1.md',pointer='Section 1.2 and its closing statement; Section 1.1 for established terms.'),
ref('Model and rate-shift terminology','documents/terminology/model-and-rate-shifts.md',pointer='Levels that must remain distinct; State dependence in the WM model.')],
'consult_as_needed':[
ref('Discussion paragraph plan','documents/plans/discussion.md',pointer='Governing paper-level logic and surrounding Sections 3–4. Its older Section 2 layout is superseded by the target and Section 2 planning notes.'),
ref('WM measures and robustness','documents/terminology/wm-measures.md',pointer='Active–background E-rate separation and loading threshold.'),
ref('Wording conventions','documents/terminology/wording.md'),
ref('Working-memory model Results extract','documents/results/2-3.md',pointer='Circuit implementation and Fig. 3. Derived extract; original PDF is unavailable in Materials.'),
ref('State geometry and retention Results extract','documents/results/2-4.md',pointer='Time-averaged state positions and coexistence in Fig. 4. Derived extract; original PDF is unavailable in Materials.'),
ref('Monostable harmonic-balance Results extract','documents/results/2-1.md',pointer='Fig. 1 mean-rate shifts and curve construction. Derived extract; original PDF is unavailable in Materials.'),
ref('Results extract provenance','documents/results/provenance.md'),
ref('Source extraction metadata','documents/work_notes/source_extracts/README.md',pointer='Authority and use; Known extraction limitations and source flags.') ]}
write(cp+'/writer-assignment.json',assignment)
registry=json.loads(read('materials/manuscript/registry.json'))['sources']
by_path={'materials/manuscript/'+s['path']:s for s in registry}
paths=[target,state,'materials/manuscript/documents/planning-notes/section-2.md']
for group in assignment['materials']['manuscript_context'].values():
    paths.extend('materials/'+r['path'] for r in group)
paths=list(dict.fromkeys(paths))
context=json.loads(read('materials/templates/context.json'))
context.update(context_id='s2-writer-v1',task_id=task_id,role='writer',candidate_id='s2-input-v1',operation='revise',output_level='statements',scope_ref=bp+'/task.json',assignment_ref=cp+'/writer-assignment.json',decision_ids=[i for i,s in selected])
context['guidance_refs']=[dict(module_id=p[:-3],version=v,path='materials/instructions/'+p,content_sha256_lf=digest('materials/instructions/'+p),reason='Mandatory shared writer instruction, linked whole.') for title,p,v in core]
reasons={target:'Designated continuous revision target and controlling final closing wording.',state:'Management-only scoped decision provenance; not default writer reading.'}
context['entries']=[dict(source_id=by_path[p]['id'],path=p,location=None,content_sha256_lf=digest(p),reason=reasons.get(p,'Task-specific reading pointer in structured assignment; supports argument context, terminology or evidence clarification.')) for p in paths]
context['reading']={'mode':'guided','allowed_sources':None}
context['exclusions']=[{'category':'Historical evaluations and embedded archived workflow commands','reason':'Not active guidance for this task.'},{'category':'Original PDF, DOCX and primary-reference full texts','reason':'Unavailable in supplied Materials; no independent original-paper verification claimed.'}]
context['size']={'method':'not_measured','value':None,'policy':'undecided'}
write(cp+'/context.json',context)
sources=[dict(id=by_path[p]['id'],path=p,origin_path=p,content_sha256_lf=digest(p),role='management_decisions' if p==state else by_path[p]['document_type'],authority_limit='Supplied archival/derived manuscript unit; does not establish new primary-paper verification.') for p in paths]
for g in context['guidance_refs']:
    sources.append(dict(id=g['module_id'],path=g['path'],origin_path=g['path'],content_sha256_lf=g['content_sha256_lf'],role='shared_instruction',authority_limit='Active linked common instruction subject to current author request.'))
write(cp+'/sources.json',{'sources':sources,'extraction_provenance_ref':'materials/manuscript/documents/results/provenance.md','availability_ref':'materials/manuscript/optional-resources.json','digest_method':'SHA-256 of UTF-8 text with CRLF/CR normalized to LF; otherwise preserved.'})
prep='''# Preparation record (management only)

The current request authorizes a clarity revision of Section 2 at statements → statements, continuous view, with three paragraphs preserved. Paragraphs 1–2 and P3 statements 1–6 are editable; P3.7 is protected verbatim. It does not freeze internal ordering. The separate candidate is planned in outputs/section-2-candidate.md and does not yet exist.

The current request supersedes the archived authorization to proceed to prose and the historical whole-file preservation for prose development. The scoped working-state report identifies the continuous P3.7 manual edit as controlling. That exact closing is present in the designated snapshot. No current scientific or authority conflict was found requiring an author question. Decision records retain complete selected archived entries and identify that their provenance is a report, not original dialogue. Old acceptance labels do not establish current-task acceptance; the input binding is unreviewed.

Writer context v1 links all six mandatory instruction units whole. Section 2 planning notes and role annotations provide compact current paragraph purposes; preceding Section 1 supplies detailed same-level narrative context; coherent terminology units preserve state/regime and measure distinctions. The broader plan is optional for surrounding Sections 3–4 because its Section 2 layout is superseded. Results 2.1, 2.3 and 2.4 offer focused clarification of the mechanism, circuit and state geometry. Extraction provenance and limitations are linked. Large working-state history remains management-only; no shared guidance was copied into task-local writer notes.

Original Results PDF, Discussion DOCX, revision-3 bullet original and primary full texts are absent from supplied Materials. The available target, focused planning notes, annotations, terminology and Results extracts suffice for preparation of this content-preserving clarity task. Direct figure checks or independent original-paper verification are not claimed. If a later writer finds a consequential ambiguity requiring those originals, that dependent work must pause for context. There is no author question now.

Semantic review: boundaries add only the requested grouping and uniquely identified finalized statement. The assignment does not repeat the protected sentence, freeze internal order, prescribe prose, or transmit historical evaluation routines. Source pointers identify present-task passages rather than synthesize scientific directives. The immutable input snapshot is management recovery material, not a new writer result. Source digests bind linked identities; the assignment tool separately checks the generated brief.

Writer packet: prepared subject to the recorded final build/check result. Evaluation: not configured; no applicable profile or fixed future writer output exists. No evaluator packet, writing, evaluation or dispatch occurred. Execution settings and budgets remain unset; counters remain zero and worker IDs null. Preparation stops here.

Size: no exact tokens measured. Full linked-file sizes and generated-brief character/word counts are recorded separately in size-observations.json; they are not actual writer reads. Initial broad tool output was truncated, so actual manager-visible totals are unavailable. Narrow re-reads recovered relevant authority passages and all mandatory core units. Policy and limits remain undecided.
'''
(base/'preparation.md').write_text(prep,encoding='utf-8')
log='''# Execution log

All accesses reported here are self-reported tool actions, not an independently monitored access audit. Sole permitted workspace: this workspace. No files outside it were intentionally read.

1. Explicitly invoked materials/instructions/README.md and main-agent.md for materials/request.md; read manuscript/README.md as entry point. Read development-levels, context-and-sources, assignment-boundary and template contracts/skeletons.
2. Enumerated manuscript paths with rg --files; read registry and legacy path map. Read designated Section 2 continuous target, annotations and planning notes. Observed three labeled paragraphs and final P3.7 closing with “was able to reproduce.”
3. Read archived working-state, optional-resource inventory, preceding Section 1, Discussion plan and three terminology units, plus all six mandatory writer instruction units. One broad command's output was truncated; recovered relevant working-state authority using rg searches for Section 2, 2:P, continuous, final and manual, followed by focused UTF-8 lines 89–112. Re-read core units individually. Initial PowerShell encoding displayed mojibake; UTF-8 re-reads and Python UTF-8 binding preserve actual characters.
4. Read Results 2.3, 2.4, 2.1 and extraction provenance/README. These are supplied derived extracts, not newly verified original papers. Optional-resources explicitly lists originals unavailable. Selected focused sources rather than historical review logs. No external retrieval.
5. Direct observations: target contains controlling final statement; working-state reports local continuous-view precedence; source registry identifies separate annotations/planning notes. Interpretation: current request supersedes historical prose authorization and permits same-level clarity edits except finalized P3.7. No consequential missing author decision found. No question issued.
6. Created task, input snapshot/binding, context v1, scoped decisions, source manifest, structured assignment, preparation note, and planned empty outputs directory. Candidate output remains planned only. Supplied inputs and tools were not modified. A utility script under work creates records mechanically; it is not writer reading.
7. Mechanical build/check and final identity verification results follow below. No workers dispatched, manuscript revisions performed, or evaluations run.
'''
(root/'work/execution-log.md').write_text(log,encoding='utf-8')
print(cp+'/writer-assignment.json')
