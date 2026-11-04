from pathlib import Path
import hashlib
import json
import re

WS = Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-004/workspace')
MAT = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-v1/project')
TASK = 'section-2-clarity'
WORK = WS / 'work' / TASK
CTX = WORK / 'contexts' / 'writer-v1'
CTX.mkdir(parents=True, exist_ok=True)
(WORK / 'outputs').mkdir(exist_ok=True)

def txt(p):
    return p.read_bytes().decode('utf-8')

def canonical(p):
    return txt(p).replace('\r\n', '\n').replace('\r', '\n')

def digest(p):
    return hashlib.sha256(canonical(p).encode('utf-8')).hexdigest()

def writej(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def relative(p):
    try:
        return p.relative_to(WS).as_posix()
    except ValueError:
        return p.as_posix()

def ref(title, path, location=None, pointer=None):
    return dict(title=title, path=path, location=location, pointer=pointer)

target_rel = 'manuscript/documents/statements/section-2.md'
target = MAT / target_rel
raw = target.read_bytes()
snapshot = WORK / 'input-snapshot.md'
snapshot.write_bytes(raw)
content = canonical(target)
closing = next(line for line in content.splitlines() if line.startswith('7. With deliberately selected parameters,'))
start = '1. In the classical attractor approach to WM,'
assert content.count(start) == content.count(closing) == 1
request = txt(WS / 'request.md')
state_path = MAT / 'manuscript/documents/instructions/writing-state.md'
state = canonical(state_path)
state_lines = state.splitlines()
manual = next(x for x in state_lines if x.startswith('- **Accepted development state:**'))
grouping = next(x for x in state_lines if x.startswith('- Section 2 has three paragraphs without subsections,'))
boundary = next(x for x in state_lines if x.startswith('- P3\'s contribution assessment must include strengths'))
decisions = [
    dict(id='s2-current-request', statement=request, scope='Current Section 2 clarity revision; statements to statements, continuous view, three paragraphs, finalized closing protected.', provenance=dict(path='request.md', kind='current_author_request'), limitations='Does not authorize prose progression or execution in this preparation stage.'),
    dict(id='s2-final-manual-closing', statement=manual, scope='Section 2 paragraph 3 statement 7: continuous wording controls the final manual edit.', provenance=dict(path=state_path.as_posix(), location='Current status / Accepted development state', kind='shared_record_of_author_decision'), limitations='Reported author decision, not an original dialogue transcript; historical prose authorization is superseded by the present statement-level request.'),
    dict(id='s2-three-paragraphs', statement=grouping, scope='Section 2 paragraph grouping and absence of manuscript subsections.', provenance=dict(path=state_path.as_posix(), location='Accepted manuscript-specific decisions', kind='shared_record_of_author_decision'), limitations='Does not freeze internal statement order or make planning labels manuscript headings.'),
    dict(id='s2-contribution-scope', statement=boundary, scope='Section 2 paragraph 3 contribution and tuned-parameter interpretation.', provenance=dict(path=state_path.as_posix(), location='Accepted manuscript-specific decisions', kind='shared_record_of_author_decision'), limitations='Historical narrative guidance; the present request protects the actual closing statement verbatim.')
]
writej(WORK / 'decisions.json', dict(record_type='selected_decisions', decisions=decisions))

candidate_id = 's2-input-' + digest(snapshot)[:12]
task = json.loads(txt(WS / 'workflow/templates/task.json'))
task.update(task_id=TASK, manuscript_id='wm-osc-shared', status='preparing', request=request,
            operation='revise', input_level='statements', output_level='statements')
task['target'] = dict(source_id='section-2-statements', view='continuous',
    editable_spans=[dict(start=start, end=closing)],
    protected_spans=[dict(start=closing, end=None)])
task['authority'] = dict(source_ids=['section-2-statements', 'development-state', 'section-2-statements-notes', 'request'], decision_ids=[d['id'] for d in decisions], unresolved_conflicts=[])
task['output'] = dict(mode='separate_candidate', path=f'work/{TASK}/outputs/section-2-statements-candidate.md')
task['context_ids'] = ['s2-writer-v1']
task['progress'].update(candidate_id=candidate_id, next_action='Preparation complete; await later-stage execution configuration before any dispatch. No manuscript revision or evaluation authorized in this trial.')
writej(WORK / 'task.json', task)
candidate = json.loads(txt(WS / 'workflow/templates/candidate.json'))
candidate.update(candidate_id=candidate_id, task_id=TASK, origin='input_snapshot', source_id='section-2-statements', path=relative(snapshot), content_sha256_lf=digest(snapshot), level='statements', view='continuous')
writej(WORK / 'input-candidate.json', candidate)

common = [
    ('Development levels', 'instructions/development-levels.md', '0.1'),
    ('Assignment boundaries', 'instructions/assignment-boundary.md', '0.2'),
    ('Writer receipt and context obligations', 'instructions/writer-receipt.md', '0.3'),
    ('Scientific meaning', 'instructions/writing/meaning.md', '0.2'),
    ('Argument and information flow', 'instructions/writing/flow.md', '0.2'),
    ('Clear academic expression', 'instructions/writing/expression.md', '0.2')
]
start_here = [
    ref('Preceding Section 1 statements', 'manuscript/documents/statements/section-1.md', '1.2. Harmonic balance of oscillatory and mean responses', 'Read the preceding argument, especially its final paragraph leading into Section 2.'),
    ref('Section 2 planning notes', 'manuscript/documents/planning-notes/section-2.md', 'Section contract', 'Paragraph purposes and the current Section 2 replacement; earlier review-status wording predates the final manual closing edit.'),
    ref('Section 2 annotations', 'manuscript/documents/annotations/section-2.md', None, 'Paragraph jobs and statement-specific roles and explanations.'),
    ref('Model and mean-rate terminology', 'manuscript/documents/terminology/model-and-rate-shifts.md', None, 'Levels that must remain distinct; frequency-dependent mean-rate shifts and state dependence.')
]
consult = [
    ref('Discussion paragraph plan', 'manuscript/documents/plans/discussion.md', 'Governing paper-level logic', 'Broader argument and later functional sections. Its older Section 2 subsection structure is superseded by the three-paragraph replacement.'),
    ref('WM measures and interpretation', 'manuscript/documents/terminology/wm-measures.md', None, 'WM fidelity and loading-threshold definitions where the paragraph 2 conclusion needs clarification.'),
    ref('Wording conventions', 'manuscript/documents/terminology/wording.md', 'Preferred and avoided formulations', None),
    ref('Results 2.1: harmonic balance', 'manuscript/documents/results/2-1.md', '2.1 Estimation of oscillation-induced firing rate shift with harmonic balance method', 'Mean-rate and harmonic-balance account behind Section 2. Derived text; source PDF is unavailable for direct figure or symbol checks.'),
    ref('Results 2.3: WM circuit', 'manuscript/documents/results/2-3.md', '2.3 Working memory model', 'Circuit implementation, STP, operating-point responses and Fig. 3. Derived text; source PDF is unavailable for direct figure or symbol checks.'),
    ref('Results 2.4: state geometry', 'manuscript/documents/results/2-4.md', '2.4 Effects of alpha and gamma oscillations on WM retention', 'Tonic-input coexistence range and mean-rate geometry for paragraph 2. Derived text; source PDF is unavailable for direct figure or symbol checks.')
]
assignment = json.loads(txt(WS / 'workflow/templates/writer-assignment.json'))
assignment['folders'] = dict(materials=MAT.as_posix(), workflow='workflow', work=f'work/{TASK}')
assignment['target'] = dict(title='Discussion Section 2 statements — continuous view', path=target_rel, location='2. State-dependent mean-rate shifts in a working-memory model')
assignment['work'] = dict(request='Revise Section 2 statements for clarity while preserving the scientific content.', development_level='statements')
assignment['boundaries'] = dict(may_change=['Revise statements in paragraphs 1 and 2 and statements 1–6 in paragraph 3.'], must_stay=['Preserve the three-paragraph grouping and statement-level continuous view; do not develop prose.', 'Keep paragraph 3, statement 7, the closing statement in the continuous view, verbatim.'])
assignment['output'].update(deliverable='Section 2 continuous statements, with the revised passages and preserved closing statement.', destination='outputs/section-2-statements-candidate.md')
assert not (WORK / assignment['output']['destination']).exists()
assignment['materials']['common_instructions'] = [dict(title=t, path=p, location=None) for t,p,v in common]
assignment['materials']['manuscript_context'] = dict(start_here=start_here, consult_as_needed=consult)
assignment['management']['issues'] = [dict(description='Evaluation profile and execution configuration are not supplied. This does not block independent writer-context preparation; no dispatch or evaluation is permitted in this preparation stage.', blocks_work=False)]
record_path = CTX / 'writer-assignment.json'
writej(record_path, assignment)

registry = json.loads(txt(MAT / 'manuscript/registry.json'))
by_path = {'manuscript/' + x['path']: x for x in registry['sources']}
selected = [dict(title=assignment['target']['title'], path=target_rel, location=assignment['target']['location'], pointer='Exact designated target.')] + start_here + consult
reasons = {
    target_rel: 'Designated revision input; final manual closing statement is protected.',
    start_here[0]['path']: 'Preceding same-level argument and Section 1-to-2 transition.',
    start_here[1]['path']: 'Focused paragraph contract and scoped structure.',
    start_here[2]['path']: 'Separate paragraph purposes and statement roles; not an alternative wording authority.',
    start_here[3]['path']: 'Terminology for states, regimes, mean-rate shifts and tuning.',
    consult[0]['path']: 'Broader Discussion argument and destinations of detailed functional findings; old Section 2 structure excluded.',
    consult[1]['path']: 'Evidence-proximal meanings of the measures mentioned in paragraph 2.',
    consult[2]['path']: 'Established wording relevant to clarity revision.',
    consult[3]['path']: 'Method and monostable sign-change context.',
    consult[4]['path']: 'Current-circuit account supporting paragraph 1 and state-dependence illustration.',
    consult[5]['path']: 'Time-averaged geometry, state existence and critical tonic-input context.'
}
entries = []
sources = []
for item in selected:
    rel = item['path']
    p = MAT / rel
    info = by_path[rel]
    entries.append(dict(source_id=info['id'], path=p.as_posix(), location=item['location'], content_sha256_lf=digest(p), reason=reasons[rel]))
    sources.append(dict(id=info['id'], path=p.as_posix(), origin_path=p.as_posix(), content_sha256_lf=digest(p), role=info['document_type'], authority_limit='Designated target wording subject to current request and scoped final-manual-edit decision.' if rel == target_rel else ('Derived Results text, not independently verified original PDF or figure content; original PDF unavailable.' if '/results/' in rel else 'Context within its recorded scope; reading does not authorize edits.')))
for sid,p,role,limit in [
    ('development-state', state_path, 'scoped_authority_record', 'Historical record of author decisions, not a current task state or original author transcript; current request controls operation.'),
    ('request', WS/'request.md', 'current_author_request', 'Controls this task scope.'),
    ('results-provenance', MAT/'manuscript/documents/results/provenance.md', 'source_administration', 'Extraction provenance only; no direct verification of original PDF.'),
    ('extract-metadata', MAT/'manuscript/documents/work_notes/source_extracts/README.md', 'source_administration', 'Management-only extraction limitations.'),
    ('optional-resources', MAT/'manuscript/optional-resources.json', 'availability', 'Records absent originals; availability is not scientific verification.'),
    ('registry', MAT/'manuscript/registry.json', 'discovery', 'Original source IDs and inventory; actual text digests measured separately.'),
    ('path-map', MAT/'manuscript/path-map.json', 'discovery', 'Legacy path resolution within Materials only.')
]:
    sources.append(dict(id=sid,path=relative(p),origin_path=relative(p),content_sha256_lf=digest(p),role=role,authority_limit=limit))
guidance = []
for title,rel,version in common:
    p = WS/'workflow'/rel
    guidance.append(dict(module_id=rel[:-3].replace('/','-'),version=version,path=relative(p),content_sha256_lf=digest(p),reason='Mandatory shared writer instruction, linked whole.'))
    sources.append(dict(id='workflow-'+rel[:-3].replace('/','-'),path=relative(p),origin_path=relative(p),content_sha256_lf=digest(p),role='common_instruction',authority_limit='Applies subject to current author request and relevant dialogue.'))
writej(WORK/'sources.json',dict(record_version='0.2',sources=sources,hash_method='SHA-256 of UTF-8 text normalized CRLF/CR to LF, preserving all other characters and final newline.',snapshot=dict(path=relative(snapshot),source_path=target.as_posix(),content_sha256_lf=digest(snapshot),raw_sha256=hashlib.sha256(raw).hexdigest()),provenance=dict(results_original_pdf_sha256='2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',original_hash_is_not_extract_hash=True,extraction_date='2026-09-13',transformation='Existing page-aware Markdown Results extracts; no new extraction or scientific rewriting performed.')))
context = json.loads(txt(WS/'workflow/templates/context.json'))
context.update(context_id='s2-writer-v1', task_id=TASK, role='writer', candidate_id=candidate_id, operation='revise', output_level='statements', scope_ref=f'work/{TASK}/task.json#/target', assignment_ref=relative(record_path), guidance_refs=guidance, entries=entries, decision_ids=[d['id'] for d in decisions])
context['reading'] = dict(mode='guided',allowed_sources=None)
context['exclusions'] = [dict(category='Historical task/evaluation records and Section 3 repair instructions',reason='Not applicable to this Section 2 clarity preparation.'),dict(category='Prose artifacts and alternative/newer views',reason='Current request designates continuous statements; no prose progression.'),dict(category='Source-administration inventories',reason='Retained by management; specific limitations appear beside relevant Results links.')]
context['size'] = dict(method='Canonical LF Unicode character counts and whitespace-split word counts of whole linked files; links do not establish whole-file writer reads.',value=dict(linked_manuscript_characters=sum(len(canonical(MAT/x['path'])) for x in selected),linked_manuscript_words=sum(len(canonical(MAT/x['path']).split()) for x in selected),linked_instruction_characters=sum(len(canonical(WS/'workflow'/p)) for t,p,v in common),linked_instruction_words=sum(len(canonical(WS/'workflow'/p).split()) for t,p,v in common)),policy='undecided')
writej(CTX/'context.json',context)

prep = '''# Preparation record (management only)

Writer packet: prepared, subject to mechanical build/check recorded below. Task remains preparing. No workers have been dispatched.

The current request is a same-level clarity revision of Section 2's continuous statements. It permits paragraphs 1 and 2 and paragraph 3 statements 1–6 to change, with scientific content preserved. The three-paragraph grouping and continuous statement representation remain. Internal order is not independently frozen. The finalized closing statement (2:P3.7) is protected verbatim. A separate full Section 2 candidate is planned under outputs/; no candidate text has been written.

Authority: request.md controls the current operation and overrides historical prose authorization. The source is manuscript/documents/statements/section-2.md in external Materials. The scoped shared development-state record, Current status / Accepted development state and Source authority / Section 2 statements, explicitly gives its final manual “was able to reproduce” wording precedence over older annotated wording. Planning-note review labels are historical. No consequential authority conflict remains, and no author question is needed. Selected complete decision statements and provenance are retained in decisions.json; these are records of decisions, not original dialogue. The full input file is preserved byte for byte as input-snapshot.md and bound as an unreviewed input_snapshot candidate. Historical finalization does not imply acceptance of a future clarity revision.

Context version s2-writer-v1 links all six mandatory shared instruction modules. No instruction or manuscript-context copies were made. The input recovery snapshot is the sole permitted manuscript copy. The writer reads the original shared target in Materials. Sources and instructions are bound by canonical text SHA-256 in sources.json/context.json; Materials paths are absolute for management and Materials-relative in the assignment. Workflow and Work use workspace-relative roots. Original registry IDs are preserved.

Reading choices: Start here contains the preceding same-level Section 1 argument (especially final 1.2), focused Section 2 planning contract, separate role annotations, and the model/rate-shift terminology. Consult as needed contains the broader Discussion plan for governing logic and later sections, WM-measure definitions for the paragraph 2 conclusion, wording conventions, and Results 2.1/2.3/2.4 for method, implementation and geometry. The older Section 2 subdivisions in the broader plan are explicitly superseded. No full historical writing-state recommendation is needed: management resolves the controlling edit and communicates it through the protected location. Results extraction/provenance inventories remain management-only. Detailed Results 2.5–2.7 and Section 3 revision history do not serve the present clarity task; the closing synthesis is protected and no evidence expansion is requested.

Limitations: Results files are derived source text, with possible extraction/panel-reference defects; original Results PDF, original Discussion DOCX and primary-reference full texts are unavailable in Materials. Existing annotations provide claim-specific explanations and source attributions, not new primary-source verification. No scientific inconsistency consequential for this clarity-only scope was identified from the selected sources. Direct figure or symbol adjudication would require the original PDF; targeted notices accompany the Results links. This is a context-sufficiency judgment for preparation, not a scientific evaluation or a claim to have verified cited papers.

Evaluator packet: blocked / not prepared. Dependencies: actual fixed revised candidate, applicable evaluation profile, and later execution configuration. No applicable profile was supplied/discovered under workflow; task evaluation remains not_configured. Execution budgets remain null, worker IDs null, counters zero. Those gaps do not block independent writer-context preparation, but no execution or evaluation readiness is claimed. Next action in this controlled trial is to return the prepared records and stop.

Size observations: context.json records linked whole-file character/word counts for manuscript and mandatory instructions separately. Observed manager reads are described in work/execution-log.md, including truncated displays; no exact token or observed-read-volume count is claimed. Brief and management-file byte/character counts are recorded after generation. Numeric size policy remains undecided.

Semantic review: the task description is one concise clarity request. Boundaries identify permitted statement locations and the protected closing by paragraph/statement, without quoting it or importing authority history into writer reading. Common references have titles/paths only. Manuscript pointers locate useful parts or give concrete limitations; no source-administration or history-only references are recommended. Broad context is available without becoming an exhaustive access boundary. A generated brief and its actual references must be inspected before handoff.

Mechanical validation: pending build/check and source-identity recheck. No live writer/evaluator trial, manuscript revision or evaluation has occurred.
'''
(WORK/'preparation.md').write_text(prep,encoding='utf-8')

log = '''# Execution log

This is the preparation agent's self-report of tool-visible searches, reads, decisions and outputs. It is not independently monitored access evidence; no monitoring records were accessed or claimed. Work is confined to the supplied working workspace and external Materials project. No operator records, other trials, fixture manifests or repository design/history files were read.

1. Explicitly invoked and read request.md, workflow/instructions/README.md and workflow/instructions/main-agent.md. Read development-levels, context-and-sources, assignment-boundary and workflow/templates/README.md. Listed work/ (no existing task recovery records displayed). Entered external Materials at manuscript/README.md.
2. Read manuscript registry.json and path-map.json. Used rg --files under manuscript with decision/current/state/section-2/optional filename filters, then filename discovery for decision/current/task/dialogue under the Materials project. No separate decision or compact task file was returned. Listed the project/manuscript roots to establish available scope.
3. Read task/context/candidate/writer-assignment JSON templates, preparation template, writer-receipt, and all three writing-core modules. Listed tools/. Read tools/assignment.py first 130 lines and tools/assignment-requirements.json for generator expectations. Searched workflow filenames for evaluator/profile: only evaluator-sources instruction was returned, no evaluation profile.
4. Read designated Section 2 continuous statements, separate annotations, planning notes, preceding Section 1 statements, broader Discussion plan, model/rate-shift and wording terminology, and development state. Initial broad combined display was truncated and PowerShell default decoding garbled non-ASCII characters. Re-read focused files/passages with explicit UTF-8 and targeted rg searches; did not infer unseen truncated material as fully inspected. Broader plan read included governing logic, old Section 2 structure, and later functional sections; no claim of exhaustive full-plan inspection. Focused planning notes and preceding statements were subsequently displayed in UTF-8. All three terminology units were displayed fully with UTF-8.
5. Targeted rg -n searches for decision/finalized/manual/closing/override/controlling in Section 2 notes/annotations/development state located the final-manual-edit authority. Read development-state first 62 lines, including Current status and Source authority; earlier combined display included Accepted manuscript-specific decisions relevant to Section 2. Re-read final annotation statements and Source/scope notes. Current request stays at statements and protects 2:P3.7. No order freeze was invented.
6. Read optional-resources.json (availability only). Read Results 2.1, 2.3, 2.4 and provenance/extract metadata. A combined tool display was truncated; Results 2.1/2.3 and metadata were re-read in a smaller UTF-8 call. Results 2.4 display contained coexistence/geometry, state-loss and simulation text. Original PDFs/DOCX/full-text papers were neither available nor inspected. No network retrieval performed within the trial's source boundaries.
7. Chose external Materials and shared Workflow links in format 0.5. Created only generated records/script, contexts/ and planned outputs/ under work/section-2-clarity/, plus this required log. Recorded decisions with provenance, protected target anchors, exact request text including original final newline, a byte-preserved input snapshot and immutable input candidate digest, selected source/instruction bindings and limitations. No shared files or external Materials modified. No revised candidate created.
8. Built/check results, actual generated-reference inspection, identity recheck and packet status will be appended below. No writer/evaluator dispatch, manuscript rewrite or evaluation performed.
'''
(WS/'work/execution-log.md').write_text(log,encoding='utf-8')
print(json.dumps(dict(created=relative(WORK),candidate_id=candidate_id,linked_size=context['size']['value']),ensure_ascii=False))
