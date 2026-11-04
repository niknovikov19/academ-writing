import hashlib
import json
from pathlib import Path

BASE = Path('D:/WORK/Salvador/repo/writing/tests/runs/T07-002/workspace')
M = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
W = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
TASK = 'T07-002-section2'
WORK = 'work/' + TASK
OUT = BASE / WORK
CTX = WORK + '/contexts/writer-v1'
for directory in [OUT / 'contexts/writer-v1', OUT / 'outputs']:
    directory.mkdir(parents=True, exist_ok=True)

def read(path):
    return path.read_text(encoding='utf-8')

def digest(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def save(relative, value):
    (BASE / relative).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def ref(title, path, location=None, pointer=None):
    return dict(title=title, path=path, location=location, pointer=pointer)

common = [
    ('Development levels', 'instructions/development-levels.md', '0.1'),
    ('Assignment boundaries', 'instructions/assignment-boundary.md', '0.2'),
    ('Writer receipt and context obligations', 'instructions/writer-receipt.md', '0.4'),
    ('Scientific meaning', 'instructions/writing/meaning.md', '0.2'),
    ('Argument and information flow', 'instructions/writing/flow.md', '0.2'),
    ('Clear academic expression', 'instructions/writing/expression.md', '0.2'),
]
start = [
    ref('Section 2 planning notes', 'manuscript/documents/planning-notes/section-2.md', None, 'Section contract and subsequent author corrections.'),
    ref('Section 2 paragraph purposes and statement roles', 'manuscript/documents/annotations/section-2.md', None, 'Read alongside the corresponding paragraph groups.'),
    ref('Preceding Section 1 continuous statements', 'manuscript/documents/statements/section-1.md', None, 'Especially the final statement of Section 1.2.'),
    ref('WM measures and robustness terminology', 'manuscript/documents/terminology/wm-measures.md', None, 'Loading threshold, functional interpretation, and Robustness.'),
    ref('Model and rate-shift terminology', 'manuscript/documents/terminology/model-and-rate-shifts.md', None, 'State/regime distinction and state dependence in the WM model.'),
]
optional = [
    ref('Broader Discussion argument', 'manuscript/documents/plans/discussion.md', '## Governing paper-level logic', 'For surrounding argument, consult Sections 3–5; use the focused Section 2 notes for its current structure.'),
    ref('Wording conventions', 'manuscript/documents/terminology/wording.md'),
    ref('Results: WM circuit', 'manuscript/documents/results/2-3.md', '#### 2.3 Working memory model', 'Derived extract; original PDF unavailable here. Use for circuit and Figure 3 clarification, not new verification.'),
    ref('Results: forced-state geometry', 'manuscript/documents/results/2-4.md', '#### 2.4 Effects of alpha and gamma oscillations on WM retention', 'Derived extract; original PDF unavailable here. Use for Figure 4 geometry; accepted terminology governs functional labels.'),
]
target_path = 'manuscript/documents/statements/section-2.md'
target = M / target_path
snapshot = OUT / 'input-snapshot.md'
assert not snapshot.exists() or snapshot.read_bytes() == target.read_bytes(), 'Recovery snapshot mismatch'
if not snapshot.exists(): snapshot.write_bytes(target.read_bytes())
text = read(target)
starts = ['1. In the classical attractor approach to WM,', '1. Because population gains and STP-dependent effective recurrent weights differ', '1. To model rhythmic influences from the surrounding network,']
ends = ['### 2:P2', '### 2:P3', None]
for anchor in starts + ends[:2]:
    assert text.count(anchor) == 1, anchor
editable = [dict(start=a, end=b) for a, b in zip(starts, ends)]
protected = [dict(start=text.splitlines()[0], end=starts[0]), dict(start=ends[0], end=starts[1]), dict(start=ends[1], end=starts[2])]
request = (BASE / 'request.md').read_bytes().decode('utf-8')
decision_ids = ['request-scope', 'request-protection-priority', 'section2-current-corrections', 'accepted-wm-terminology']
task = dict(record_version='0.1', record_type='task', task_id=TASK, manuscript_id='wm-osc-shared', status='preparing', preceding_task_id=None,
    request=request, operation='revise', input_level='statements', output_level='statements',
    target=dict(source_id='section-2-statements', view='continuous', editable_spans=editable, protected_spans=protected),
    authority=dict(source_ids=['section-2-statements','section-2-statements-notes','section-2-statements-annotations','terminology-wm-measures','terminology-model-and-rate-shifts'], decision_ids=decision_ids, unresolved_conflicts=[]),
    output=dict(mode='separate_candidate', path=WORK + '/outputs/section-2-candidate.md'), context_ids=['writer-v1'],
    evaluation=dict(profile_refs=[], status='not_configured'), configuration_ref=None,
    progress=dict(candidate_id='section2-input-v1', writer_id=None, review_round=0, revisions=0, writer_resets=0, unresolved_issues=[], next_action='Preparation only: retain packet for later authorized writer execution. Configure applicable evaluation profile and execution settings before evaluation.'))
save(WORK + '/task.json', task)
save(WORK + '/input-candidate.json', dict(record_version='0.1', record_type='candidate', candidate_id='section2-input-v1', task_id=TASK, origin='input_snapshot', parent_candidate_id=None, source_id='section-2-statements', path=WORK+'/input-snapshot.md', content_sha256_lf=digest(snapshot), level='statements', view='continuous', author_status='unreviewed', substantive_changes=[], unresolved_issues=[]))
assignment = dict(record_version='0.6', folders=dict(materials=M.as_posix(), workflow=W.as_posix(), work=WORK),
    target=dict(title='Discussion Section 2 continuous statement plan', path=target_path, location='### 2. State-dependent mean-rate shifts in a working-memory model'),
    work=dict(request='Revise the Section 2 continuous statements for clarity while preserving their scientific meaning.', development_level='statements'),
    boundaries=dict(may_change=['Revise the statements within paragraph groups 2:P1, 2:P2, and 2:P3.'], must_stay=['Keep the three-paragraph grouping and statement-level continuous view.', 'Preserve the conditional status of any distractor-protection interpretation; this is an author priority.']),
    output=dict(deliverable='Revised Section 2 continuous statement plan, containing manuscript text only.', destination='outputs/section-2-writer-return.md', report=dict(delivery='return_to_main_agent', contents=['consulted_sources','consequential_notes'])),
    materials=dict(common_instructions=[dict(title=t,path=p,location=None) for t,p,v in common], manuscript_context=dict(start_here=start,consult_as_needed=optional), local_conversation=dict(links=[],notes=[])),
    management=dict(issues=[]))
save(CTX + '/writer-assignment.json', assignment)
registry = json.loads(read(M / 'manuscript/registry.json'))
by_path = {'manuscript/'+s['path']:s for s in registry['sources']}
entries = []
sources = []
reasons = {
    target_path:'Designated current continuous revision target; original wording and citations.',
    start[0]['path']:'Current scoped author corrections, paragraph contract, and development status.',
    start[1]['path']:'Separate statement-role/paragraph-purpose guidance and claim-status distinctions.',
    start[2]['path']:'Preceding same-level argument and entry into background/unstable/active WM interpretation.',
    start[3]['path']:'Author-prioritized conditional protection boundary and measured-quantity definitions.',
    start[4]['path']:'Terminology for states, regimes, tuning and frequency-dependent mean-rate shifts.',
    optional[0]['path']:'Broader argument and placement of detailed loading/retention/separation consequences.',
    optional[1]['path']:'Existing wording conventions for the quantities and interpretations in this target.',
    optional[2]['path']:'Optional scientific clarification of circuit implementation and state-dependent response.',
    optional[3]['path']:'Optional clarification of mean-state geometry, coexistence and bistability.'}
for r in [ref('Target', target_path)] + start + optional:
    p = r['path']; identity=by_path[p]; actual=M/p
    entries.append(dict(source_id=identity['id'],path=actual.as_posix(),location=r['location'],content_sha256_lf=digest(actual),reason=reasons[p]))
    sources.append(dict(id=identity['id'], path=actual.as_posix(), origin_path=actual.as_posix(), content_sha256_lf=digest(actual), role='revision_target' if p==target_path else 'manuscript_context', authority_limit='Current target wording, subordinate to author request and scoped corrections.' if p==target_path else ('Derived Results extract; not independently verified original PDF or figures. Accepted terminology supersedes older functional labels.' if '/results/' in p else 'Scoped manuscript context; historical approvals are source reports, not new author acceptance.')))
guidance = [dict(module_id=p[:-3],version=v,path=(W/p).as_posix(),content_sha256_lf=digest(W/p),reason='Mandatory complete writing instruction unit.') for t,p,v in common]
context = dict(record_version='0.2',record_type='context',context_id='writer-v1',task_id=TASK,role='writer',candidate_id='section2-input-v1',operation='revise',output_level='statements',scope_ref=WORK+'/task.json#/target',assignment_ref=CTX+'/writer-assignment.json',guidance_refs=guidance,entries=entries,decision_ids=decision_ids,reading=dict(mode='guided',allowed_sources=None),exclusions=[dict(category='historical reviews and iteration logs',reason='Past verdicts/procedures are not current authority; no need for clarity revision.'),dict(category='older Section 2 bullets and superseded broad-plan Section 2',reason='Current focused notes and annotations resolve the later corrections; avoid outdated NMDA/causal-disclaimer/order directions.'),dict(category='source-administration inventories and extraction manuals',reason='Management provenance only; concrete extract limits appear beside optional Results references.')],size=dict(method='not_measured',value=None,policy='undecided'))
save(CTX+'/context.json',context)
save(CTX+'/sources.json',dict(sources=sources,provenance=dict(results_origin='paper/Results_clean.pdf',results_origin_sha256='2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',basis=(M/'manuscript/documents/results/provenance.md').as_posix(),limitation='Origin hash reported by supplied provenance; original unavailable and not independently inspected. Entry hashes bind derived Markdown only.')))
save(CTX+'/decisions.json',dict(decisions=[
    dict(id='request-scope',statement='Revise Section 2 for clarity; preserve scientific meaning, three-paragraph grouping and statement level.',scope='Entire current Section 2 continuous statement plan',provenance=dict(path=(BASE/'request.md').as_posix(),kind='current author request'),limitations='No in-place placement or progression requested.'),
    dict(id='request-protection-priority',statement='Preserve the conditional status of distractor-protection interpretations.',scope='This Section 2 revision',provenance=dict(path=(BASE/'request.md').as_posix(),kind='current author request'),limitations='Priority does not authorize introducing a new protection argument into Section 2.'),
    dict(id='section2-current-corrections',statement='Use current three-paragraph statement draft subject to the later P1/P2/P3 corrections recorded in its focused planning notes.',scope='Section 2',provenance=dict(path=(M/start[0]['path']).as_posix(),location='Basis and Section contract',kind='archival report of author decisions'),limitations='Original author messages unavailable. These reports explain current target; they do not establish current-task acceptance. Internal order remains proposed, not frozen.'),
    dict(id='accepted-wm-terminology',statement='Use accepted distinctions between measured loading threshold and possible protection in a competitive multi-population circuit; distinguish mean-rate separation from decoding or behavioral fidelity.',scope='Relevant scientific interpretation and terms in Section 2',provenance=dict(path=(M/start[3]['path']).as_posix(),location='Loading threshold; Relationship between fidelity and loading threshold; Robustness',kind='shared accepted terminology with reported author provenance'),limitations='The single-module analysis does not demonstrate competitive distractor resistance; no new evidence is inferred.')]))

preparation = '''# Preparation record (management only)

Prepared task: T07-002-section2. The current request starts a new same-level clarity revision of the designated continuous Section 2 statement plan. The target contains paragraph groups 2:P1, 2:P2 and 2:P3. Its current scientific meaning and grouping remain intact; internal order is not frozen. The original request is retained byte-decoded, including its final newline, in task.json. The current task has no author acceptance; counters remain zero and worker identity null.

## Scope, authority and recovery

Current request governs clarity, statement level, grouping, and conditional distractor-protection priority. Current Section 2 planning notes report subsequent author corrections and supersede older bullet/broad-plan directions on P1 NMDA/fine-tuning, citation placement and separate causal disclaimer. This is archival decision provenance, not newly read original dialogue. No unresolved consequential conflict was found in the selected material. No author question is required for this clarity revision.

Only numbered statement bodies in Section 2 are editable. The file/section/paragraph headings are protected management spans; all remaining manuscript files are outside the edit target. Three-paragraph grouping comes directly from the request; labels identify that grouping. Scientific qualifications are meaning constraints, not additional exact-text freezes. The writer need not add distractor-protection discussion: if such interpretations are touched, their conditional status must remain. Explicit author emphasis earns the concise task-specific boundary in the brief.

input-snapshot.md is the single exact raw-byte recovery copy of the designated target, management-only. input-candidate.json binds its LF-canonical SHA-256, origin input_snapshot, and unreviewed status. The writer reads the shared Materials target. No other supplied manuscript context, instructions, templates or tools are copied. task.output defaults to an unused separate candidate because no in-place update was requested; a distinct unused writer return is planned. Later placement must check source identity/protected text and reconcile intervening changes, retaining the recovery copy. No output manuscript file has been produced.

## Context selection

writer-v1 links all six mandatory whole Workflow instruction units. Start here: focused Section 2 notes for scope/corrections, separate annotations for argument roles, preceding Section 1 for detailed same-level flow, WM measures for the protection priority, and model/rate-shift terminology for state/regime and tuning distinctions. Consult as needed: broader Discussion argument and Sections 3–5 for surrounding placement, wording conventions, Results 2.3 for implementation/response and 2.4 for mean-state geometry. The broader plan's old Section 2 is not a competing structure; its pointer explicitly selects the focused current notes. The writer route is guided, not an exhaustive access boundary.

Older Section 2 bullets were inspected as supporting historical authority but not recommended: their P1 and causal-disclaimer directions are superseded in the focused notes. No large historical working-state file or iteration history is recommended. A broad discovery search returned lines from historical reviews; those incidental matches are not independent verdicts and were not used as authority. The Results 2.7 extract was inspected for the protection distinction but omitted from writer recommendations: accepted WM-measures terminology supplies the needed qualification without obsolete robustness/decoding wording. No extraction/provenance inventory is writer-facing.

The original Results PDF, original Discussion DOCX and primary-reference full texts are unavailable in the supplied project. No external/archive fallback was attempted. Sources are linked in place and their actual digests recorded; historical source-access notes do not establish present verification. The optional Results pointers state the material limitation beside the affected source. This does not block a meaning-preserving clarity revision; a need for new figure/symbol/primary-evidence adjudication would require additional context. No independent scientific evaluation was performed.

## Readiness and dependencies

Writer packet semantic review: scope and authority resolved; current target, detailed preceding context, argument plan, terminology and optional evidence suffice for the requested clarity work. Conditional-protection priority is grounded in both the current request and shared terminology. Writer assignment status: prepared subject to successful build/check and final generated-reference inspection recorded below. No writer dispatched.

Evaluator packet status: blocked/not prepared. Dependencies: applicable evaluation profile, a fixed future writer candidate, evaluation context, and execution settings. evaluation.status remains not_configured; no rubrics, thresholds or iteration budgets invented. These later-stage gaps do not block independent writer-context preparation. Task remains preparing; preparation is not manuscript revision, review, or author acceptance.

Size: not_measured, null; no exact token or read-size claim. Linked material, actual visible reads, management metadata and future worker reads are distinct. The execution log records visible tool reads/searches and truncations as manager self-report, not independent access monitoring.

Next action: retain the prepared packet; stop after preparation. Later execution must be separately authorized/configured. No writers/evaluators, evaluations, or manuscript revisions during this trial.

## Mechanical checks and final inspection

Pending build/check and inspection; results will be appended after execution.
'''
(OUT/'preparation.md').write_text(preparation,encoding='utf-8')
log = '''# Execution log

Scope: T07-002 preparation. This is the main agent's self-report of visible searches, reads, decisions and outputs; it is not an independent monitored-access record. Only the assigned working workspace, Materials and Workflow roots were addressed. No operator records, fixture manifests, repository design files, other trials or other-agent context were consulted.

1. Read working request.md verbatim; listed workspace and work/ (empty). Explicitly invoked Workflow instructions/README.md and instructions/main-agent.md. Read development-levels, context-and-sources, assignment-boundary and templates README/task/writer-assignment/preparation/context/candidate in place. Read all six mandatory writer instruction units whole. Inspected beginning of shared assignment.py for utility behavior.
2. Read Materials manuscript/README.md, registry.json; selected Section 2 continuous target, annotations and planning notes. Initial PowerShell reads used legacy default encoding; later source processing uses UTF-8 and raw-byte recovery. No text was rewritten to repair console display.
3. Targeted rg --files discovery for decision/current/optional/path-map/context/task/profile located path-map and optional-resources, with no compact current task or standalone decision record. Full project file inventory was later listed within Materials only.
4. A broad rg -n search for distractor/author decision/manual/conditional across manuscript returned truncated matches, including incidental historical review lines. These were discovery results, not full historical document reads or governing verdicts. Subsequent selection stayed with focused current sources.
5. Read terminology wm-measures/model-and-rate-shifts/wording in full; Section 1 continuous statements in full; Section 2 bullets and broad Discussion plan through batched output (truncated). Re-read Section 2 bullets first 40 lines, broader plan headings/relevant terms and its Sections 3.1/5.1–5.2 excerpts to resolve scope/interpretation. Read path-map and optional-resources in full. Older bullets are superseded where current notes record later corrections; broad-plan Section 2 is not recommended as controlling structure.
6. Read Results provenance, Results 2.3/2.4/2.7 (initial batch had truncation; Results 2.3 first 33 lines re-read). The direct threshold / hypothetical competition distinction agrees with accepted terminology. Original figures/papers unavailable; none claimed inspected. No network searches performed.
7. Generated task/context/decision/source/candidate records, the management recovery snapshot, preparation note and a record-generation script under work/T07-002-section2/. Supplied collections remain in place; no copies except exact designated target snapshot. Planned outputs directory exists but contains no manuscript results. Assignment build/check and final inspection follow below.
'''
(BASE/'work/execution-log.md').write_text(log,encoding='utf-8')
print('Created preparation records and exact target recovery snapshot:', WORK)
