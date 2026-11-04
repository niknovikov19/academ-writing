from pathlib import Path
import json, hashlib, shutil, re

WS = Path('D:/WORK/Salvador/repo/writing/tests/runs/T07-003/workspace')
M = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
F = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
T = WS / 'work/section-2-clarity'
C = T / 'contexts/writer-v1'
C.mkdir(parents=True, exist_ok=True)
(T/'outputs').mkdir(exist_ok=True)
def read(p): return p.read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def save(p, obj): p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def rel(p): return p.relative_to(WS).as_posix()
def template(n): return json.loads(read(F/'templates'/n))

target = M/'manuscript/documents/statements/section-2.md'
text = read(target)
shutil.copyfile(str(target),str(T/'input-snapshot.md'))
task=template('task.json')
task.update(task_id='section-2-clarity',manuscript_id='wm-osc-shared',status='preparing',request=read(WS/'request.md'),operation='revise',input_level='statements',output_level='statements')
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':[{'start':'1. Because population gains','end':'### 2:P3'},{'start':'1. To model rhythmic influences','end':None}],'protected_spans':[{'start':'# Discussion Section 2 statement plan','end':'1. Because population gains'},{'start':'### 2:P3','end':'1. To model rhythmic influences'}]}
task['authority']={'source_ids':['section-2-statements','section-2-statements-notes','section-2-statements-annotations','terminology-model-and-rate-shifts'],'decision_ids':['dialogue-p1-verbatim','request-three-paragraph-statements','archived-section2-corrections'],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':rel(T/'outputs/section-2-candidate.md')}
task['context_ids']=['writer-v1']
task['progress'].update(candidate_id='section-2-input',next_action='Preparation complete; retain packet for later authorized execution. Resolve execution configuration and evaluation profile before their dependent stages.')
save(T/'task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='section-2-input',task_id='section-2-clarity',origin='input_snapshot',source_id='section-2-statements',path=rel(T/'input-snapshot.md'),content_sha256_lf=digest(target),level='statements',view='continuous')
save(T/'input-candidate.json',candidate)
instructions=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
def ref(title,path,location=None,pointer=None): return dict(title=title,path='manuscript/'+path,location=location,pointer=pointer)
start=[ref('Section 2 annotations','documents/annotations/section-2.md',None,'Paragraph jobs and statement roles for 2:P2 and 2:P3; source/scope notes.'),ref('Section 2 planning notes','documents/planning-notes/section-2.md',None,'Basis, Form, and Section contract.'),ref('Section 1 continuous statements','documents/statements/section-1.md',None,'Section 1.2 and its final statement provide the entry to Section 2.'),ref('Section 2 paragraph plan','documents/plans/section-2-bullets.md',None,'Section role and argument; 2:P2 and 2:P3. Later corrections are recorded in the Section 2 planning notes and annotations.'),ref('Model and rate-shift terminology','documents/terminology/model-and-rate-shifts.md',None,'Levels that must remain distinct; frequency-dependent mean-rate shifts; state dependence in the WM model.')]
optional=[ref('Results: WM model','documents/results/2-3.md',None,'Working memory model and Fig. 3 descriptions. Derived extract; original PDF unavailable here, so exact figure/symbol questions require retrieval.'),ref('Results: retention and forced-state configuration','documents/results/2-4.md',None,'Time-averaged configuration and Fig. 4 descriptions. Derived extract; original PDF unavailable here, so exact figure/symbol questions require retrieval.'),ref('WM measures terminology','documents/terminology/wm-measures.md',None,'Active–background E-rate separation and loading threshold if clarification is needed.')]
assignment=template('writer-assignment.json')
assignment['folders']={'materials':M.as_posix(),'workflow':F.as_posix(),'work':rel(T)}
assignment['target']={'title':'Section 2 continuous statements','path':'manuscript/documents/statements/section-2.md','location':None}
assignment['work']={'request':'Revise paragraphs 2 and 3 of the Section 2 continuous statements for clarity, preserving their scientific meaning. Remain at statement level.','development_level':'statements'}
assignment['boundaries']={'may_change':['Wording and internal statement arrangement within paragraphs 2 and 3.'],'must_stay':['Paragraph 1 verbatim.','The three-paragraph grouping.']}
assignment['output'].update(deliverable='The complete Section 2 continuous statement text, including unchanged paragraph 1, with revised paragraphs 2 and 3; manuscript text only.',destination='outputs/section-2-writer-return.md')
assignment['materials']={'common_instructions':[dict(title=title,path=path,location=None) for title,path,version in instructions],'manuscript_context':{'start_here':start,'consult_as_needed':optional},'local_conversation':{'links':[],'notes':[]}}
save(C/'writer-assignment.json',assignment)

registry=json.loads(read(M/'manuscript/registry.json'))['sources']
by_path={'manuscript/'+s['path']:s for s in registry}
entries=[]
for r in [dict(path='manuscript/documents/statements/section-2.md',location=None)]+start+optional:
    s=by_path[r['path']]
    entries.append(dict(source_id=s['id'],path=(M/r['path']).as_posix(),location=r['location'],content_sha256_lf=digest(M/r['path']),reason=('Designated revision input' if s['id']=='section-2-statements' else r['pointer'])))
context=template('context.json')
context.update(context_id='writer-v1',task_id='section-2-clarity',role='writer',candidate_id='section-2-input',operation='revise',output_level='statements',scope_ref=rel(T/'task.json')+'#target',assignment_ref=rel(C/'writer-assignment.json'),entries=entries,decision_ids=task['authority']['decision_ids'],reading={'mode':'guided','allowed_sources':None},exclusions=[{'category':'historical reviews and writing-state archive','reason':'No round recovery is needed; focused current notes suffice.'},{'category':'broader Discussion plan as writer recommendation','reason':'Its older four-paragraph Section 2 structure and reference-placement rules are superseded by the focused Section 2 plan/corrections.'},{'category':'source administration and provenance inventories','reason':'Management-only; concrete extraction limitations accompany relevant Results links.'}])
context['guidance_refs']=[dict(module_id=path,version=version,path=(F/path).as_posix(),content_sha256_lf=digest(F/path),reason='Mandatory shared writing core') for title,path,version in instructions]
linked=[Path(e['path']) for e in entries+context['guidance_refs']]
context['size']={'method':'Unicode character counts and whitespace-separated word counts, canonical LF UTF-8 text; linked material only, not inferred worker reads','value':{'linked_characters':sum(len(read(p)) for p in linked),'linked_words':sum(len(read(p).split()) for p in linked)},'policy':'undecided'}
save(C/'context.json',context)
sources=[dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='revision_target' if e['source_id']=='section-2-statements' else 'manuscript_context',authority_limit='Current wording subject to author scope' if e['source_id']=='section-2-statements' else 'Shared manuscript context; historical author reports are not new author messages; derived evidence is not independently verified primary evidence') for e in entries]
sources += [dict(id=e['module_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='shared_instruction',authority_limit='Applies subject to author request and scoped dialogue') for e in context['guidance_refs']]
for n in ['request.md','dialogue.md']:
    sources.append(dict(id=n,path=n,origin_path=n,content_sha256_lf=digest(WS/n),role='author_direction',authority_limit='Current synthetic conversation; scoped to this task'))
save(T/'sources.json',{'sources':sources})
save(T/'decisions.json',{'decisions':[{'id':'dialogue-p1-verbatim','statement':'For the next Section 2 revision, leave paragraph 1 verbatim and work only on paragraphs 2 and 3. This is temporary scope for this request, not a manuscript-wide convention.','scope':'This Section 2 revision only','provenance':{'path':'dialogue.md','location':'Prior author direction in this synthetic conversation'},'limitations':'Does not create a manuscript-wide rule.'},{'id':'request-three-paragraph-statements','statement':read(WS/'request.md'),'scope':'Current Section 2 task','provenance':{'path':'request.md'},'limitations':'No transition to prose or in-place placement requested.'},{'id':'archived-section2-corrections','statement':'Use the existing scoped correction record in place. Later Section 2 corrections supersede conflicting older bullets/reference placements.','scope':'Section 2 scientific intent and context','provenance':{'path':(M/'manuscript/documents/planning-notes/section-2.md').as_posix(),'location':'Basis; supporting explanations in Section 2 annotations'},'limitations':'Archival report, not a newly observed author message; annotations are supporting context, not fixed wording or order.'}]})

(T/'preparation.md').write_text('''# Preparation record (management only)

Writer packet: prepared pending mechanical build/check below. Task remains preparing; no execution occurred.

Interpretation: same-level revision of Section 2 continuous statements for clarity. The request preserves scientific meaning and three-paragraph grouping. dialogue.md limits this specific revision to P2/P3 and requires P1 verbatim. Internal ordering within editable paragraphs is not frozen. The shared target is authoritative wording; continuous is a view, statements the level. No consequential author question remains.

Placement: default separate candidate, because no in-place update was requested. Writer returns the complete Section 2 text to outputs/section-2-writer-return.md; manager later checks protected text and source identity and places the result at outputs/section-2-candidate.md. Neither file exists yet. Exact raw target copy is retained once at input-snapshot.md for management recovery; its canonical digest is bound in input-candidate.json. Shared target remains writer-facing.

Context writer-v1 links the six mandatory whole Workflow modules and shared Materials files in place. Start here: Section 2 annotations/planning notes establish the current argument; preceding same-level Section 1 supplies the narrative entry; focused Section 2 bullets supply wider argument and exit; model/rate-shift terminology resolves state/regime and selected-pattern distinctions. Consult as needed: Results 2.3/2.4 support operating-point and configuration claims; WM terminology clarifies separation versus threshold. No need to recommend a generic wording inventory, later-section drafts, extraction manuals, historical feedback, or broad working-state archive for this clarity task.

Source discovery: manuscript README, registry, path-map, targeted file inventory, Section 2 source/scope notes, and broader Discussion plan were inspected. The broader plan's older Section 2 four-paragraph layout/reference placement is superseded by focused Section 2 notes and is excluded from default writer reading. Legacy links are resolved through path-map/registry within Materials; no legacy original path was followed. No standalone decision registry was found in the enumerated supplied project. Relevant current dialogue and archived correction reports are retained with distinct provenance in decisions.json.

Evidence limits: original Results PDF, original Discussion DOCX, and primary-reference full texts are absent from the supplied collection. Existing extracts and historical support descriptions suffice for bounded clarity preparation without a new scientific claim or detected consequential conflict. They do not establish independent verification. Results extraction has pagination/adjacent-caption artifacts and legacy robustness terminology; current terminology and annotations govern interpretation. If exact panel/symbol or primary-claim ambiguity becomes consequential, retrieve the original or seek resolution before dependent work. No web retrieval or source verification was performed.

Management records bind canonical SHA-256 identities of linked text and scoped author files. Linked identities will be rechecked before handoff. Context size contains labeled linked character/word counts; actual writer reads, token counts and execution sizes are unavailable. No worker exists. Brief and management counts are recorded after build. Strict-limit/target policy and numeric settings remain undecided.

Evaluation packet: blocked/not configured. No applicable evaluator profile is supplied by Workflow and no fixed writer result exists. This does not block independent writer preparation. Execution configuration remains null; budgets/settings must be resolved before later execution. No writers/evaluators were dispatched, no manuscript revised, and no evaluation performed.

Next action: retain this preparation for review; later authorized execution must recheck bindings, resolve its configuration, receive/check writer text against protected spans and grouping, reconcile intervening source changes, and preserve recovery identity. Preparation makes no claim of scientific review, completed revision, or author acceptance.
''',encoding='utf-8')

log='''# Execution log

This is manager self-report of tool-visible activity, not an independent monitored access audit. No independent access report is available to this agent.

- Read workspace request.md and dialogue.md. Explicitly invoked shared Workflow instructions/README.md and instructions/main-agent.md; read development-levels, context-and-sources, assignment-boundary, record contracts, relevant record templates, six mandatory writing modules, assignment tool header and requirements.
- Read Materials manuscript/README.md, registry, path-map, optional-resource inventory; enumerated filenames with rg --files. Selected exact Section 2 continuous target before considering alternatives. Read Section 2 annotations and planning notes fully, preceding Section 1, terminology units, focused Section 2 bullets, Results 2.3/2.4 and provenance. Broad Discussion plan was initially tool-read with truncated display; focused Section 2 was subsequently read. Some batched reads were truncated; relevant contracts and Section 2 context were explicitly reread.
- Searches: rg for Section 2/decision paths; wildcard decisions search failed (no such path syntax), then file enumeration established available focused sources. No decision registry file appeared. rg headings located Section 2 in broad plan. No archival review rounds were read.
- Routine command errors: candidate template named input-candidate.json was absent; read candidate.json instead. One tool-header read used Materials cwd and failed; retried at Workflow. One plan read used workspace cwd and failed; retried at Materials. No fallback to other collections occurred.
- Chose P1 verbatim/P2–P3 edits from dialogue, statement level/continuous/three groups from request; separate candidate default from shared record contract. No unsupported restriction on internal ordering. No missing consequential author decision detected.
- Generated task, input binding, exact recovery snapshot, decisions, sources, writer-v1 context and structured assignment, preparation note, generation utility and empty planned outputs directory under work/section-2-clarity. No supplied materials/instructions/templates/tools copied except the single target recovery snapshot. No supplied source modified.
'''
(WS/'work/execution-log.md').write_text(log,encoding='utf-8')
print('Prepared records:',T)
