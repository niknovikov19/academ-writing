"""Create preparation records only, using supplied workspace-local material."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent.parent
TASK_ID = 'section2-clarity'
TASK = ROOT / 'work' / TASK_ID
CONTEXT = TASK / 'contexts' / 'writer-v1'
OUTPUT = TASK / 'outputs'
CONTEXT.mkdir(parents=True, exist_ok=True)
OUTPUT.mkdir(parents=True, exist_ok=True)

def read(path):
    return (ROOT / path).read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')

def digest(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def save(path, obj):
    (ROOT / path).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

tp = f'work/{TASK_ID}'
cp = f'{tp}/contexts/writer-v1'
target_path = 'materials/manuscript/documents/statements/section-2.md'
target = read(target_path)
request = read('materials/request.md')
closing = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
assert target.count(closing) == 1
assert target.endswith(closing + '\n')
snapshot_path = f'{cp}/input-snapshot.md'
(ROOT / snapshot_path).write_bytes((ROOT / target_path).read_bytes())
assert digest(snapshot_path) == digest(target_path)

editable = [
    {'start': '1. In the classical attractor approach to WM,', 'end': '### 2:P2'},
    {'start': '1. Because population gains and STP-dependent effective recurrent weights', 'end': '### 2:P3'},
    {'start': '1. To model rhythmic influences from the surrounding network,', 'end': closing},
]
protected = [
    {'start': '# Discussion Section 2 statement plan — continuous view', 'end': editable[0]['start']},
    {'start': '### 2:P2', 'end': editable[1]['start']},
    {'start': '### 2:P3', 'end': editable[2]['start']},
    {'start': closing, 'end': None},
]
intervals = []
for kind, spans in [('editable', editable), ('protected', protected)]:
    for span in spans:
        for anchor in (span['start'], span['end']):
            assert anchor is None or target.count(anchor) == 1, anchor
        a = target.index(span['start'])
        b = len(target) if span['end'] is None else target.index(span['end'])
        assert a < b
        intervals.append((a, b, kind))
ordered = sorted(intervals)
assert ordered[0][0] == 0 and ordered[-1][1] == len(target)
assert all(a[1] == b[0] for a, b in zip(ordered, ordered[1:]))

common = [
    ('development-levels', '0.1', 'instructions/development-levels.md', 'Identify statements as the level and continuous as the view.'),
    ('assignment-boundary', '0.2', 'instructions/assignment-boundary.md', 'Apply author scope and editing boundaries.'),
    ('writer-receipt', '0.2', 'instructions/writer-receipt.md', 'Check usability and report consulted sources and consequential gaps.'),
    ('scientific-meaning', '0.2', 'instructions/writing/meaning.md', 'Preserve evidence, attribution, comparisons, conditions, and claim strength.'),
    ('argument-flow', '0.2', 'instructions/writing/flow.md', 'Revise ordered argument steps with preceding text and broader plan in view.'),
    ('expression', '0.2', 'instructions/writing/expression.md', 'Improve clarity while remaining at statement level.'),
]

def link(path, note, location=None):
    return {'path': path, 'location': location, 'note': note}

manuscript_links = [
    link('manuscript/decisions.json', 'Read the scoped closing-statement decision and its provenance limits; it controls the historical view disagreement.'),
    link('manuscript/documents/planning-notes/section-2.md', 'Read the Section contract and Basis for the accepted replacement and subsequent corrections; its draft status is historical.'),
    link('manuscript/documents/annotations/section-2.md', 'Read the paragraph jobs and statement roles separately from the target. Repeated legacy sentences were removed; these explanations add no fixed editing constraints.'),
    link('manuscript/documents/statements/section-1.md', 'Read the preceding same-level section, especially the end of 1.2, to recover terminology and the entry into Section 2.'),
    link('manuscript/documents/plans/discussion.md', 'Read Governing paper-level logic and neighboring Sections 1, 3, and 4 for placement. Its older Section 2 subdivision and reference placement are superseded by the current replacement.'),
    link('manuscript/documents/terminology/model-and-rate-shifts.md', 'Read the coherent definitions of model, states, regimes, parameter selection, and frequency/state-dependent mean-rate shifts.'),
    link('manuscript/documents/terminology/wm-measures.md', 'Read the connected WM measures and interpretation limits; these qualify P2 and the closing contribution.'),
    link('manuscript/documents/terminology/wording.md', 'Read existing manuscript terminology conventions.'),
    link('manuscript/documents/work_notes/source_extracts/README.md', 'Read before using the extracts; note extraction and panel-label limits.'),
    link('manuscript/documents/results/provenance.md', 'Read Results origin and extraction scope; this is derived text, not the source PDF.'),
    link('manuscript/documents/results/2-1.md', 'Consult the monostable harmonic-balance and mean-rate-shift evidence for P2 and P3.'),
    link('manuscript/documents/results/2-3.md', 'Read the WM circuit, STP, state dependence, and selected frequency effects for P1/P2/P3.'),
    link('manuscript/documents/results/2-4.md', 'Read the time-averaged positions, state-existence boundaries, and bistable interval for P2.'),
    link('manuscript/documents/results/2-5.md', 'Consult the changed tonic-input condition for metastable retention when interpreting the common-model contribution.'),
    link('manuscript/documents/results/2-6.md', 'Consult the distinction between settled-response analysis, tonic-offset estimates, and finite-stimulus simulations.'),
    link('manuscript/documents/results/2-7.md', 'Consult direct separation/loading quantities; use current terminology rather than its historical robustness framing.'),
    link('manuscript/documents/work_notes/source_extracts/Results_clean_figure_index.md', 'Consult current Figures 1, 3, and 4 first. Captions/index are derived aids; retain current numbering and do not imply new visual inspection.'),
    link('manuscript/path-map.json', 'Resolve legacy absolute source links to the supplied source pool; an unmapped or absent original remains unavailable.'),
    link('manuscript/optional-resources.json', 'Check availability: original PDF, DOCX, and primary full texts are not included. Historical access notes do not establish fresh verification.'),
]
assignment = json.loads(read('materials/templates/writer-assignment.json'))
assignment.update({
    'folders': {'materials': 'materials', 'work': tp},
    'work': {'request': 'Revise Section 2 statements for clarity in the designated continuous view, preserving scientific content, the three-paragraph grouping, and the finalized closing statement.', 'development_level': 'statements'},
    'target': {'path': 'manuscript/documents/statements/section-2.md', 'location': '2. State-dependent mean-rate shifts in a working-memory model'},
    'boundaries': {
        'may_change': ['Revise the wording and clarity of the ordered statements in paragraphs 2:P1 and 2:P2 and statements 1–6 of 2:P3.', 'Improve the argument flow within each existing paragraph as warranted by the request and scoped manuscript decisions; internal order is not frozen wholesale.'],
        'must_stay': ['Work at statement level in the continuous view, retaining the existing three-paragraph grouping.', 'Preserve the scientific content, including attribution, citations, comparisons, conditions, scope, and claim strength.', 'Keep the complete final statement of 2:P3 verbatim in its closing position, including “was able to reproduce”; the scoped decision resolves the historical annotated-view disagreement.', 'Edit only the designated Section 2 statements; supporting annotations, preceding Section 1, plans, and other manuscript files remain context.'],
    },
    'materials': [
        {'origin': 'common instructions', 'links': [link(p, reason) for _, _, p, reason in common], 'notes': []},
        {'origin': 'manuscript context', 'links': manuscript_links, 'notes': []},
        {'origin': 'local conversation', 'links': [link('request.md', 'Current author request; controls this revision and excludes prose progression.')], 'notes': []},
    ],
    'output': {'deliverable': 'A separate Markdown candidate containing the continuous Section 2 ordered statements in three paragraphs. Return a concise consulted-file/paper list and notes on consequential additions or unresolved gaps with the result.', 'destination': 'outputs/section-2-statements-candidate.md', 'mode': 'separate_candidate'},
    'issues': [{'description': 'Original Results PDF, Discussion DOCX, original author conversation, and primary-reference full texts are absent from the supplied pool. Existing notes report earlier checks; this packet makes no new verification claim. Clarity revision can use the supplied sources while preserving content; request context if a consequential ambiguity needs an unavailable original.', 'blocks_work': False}],
})
save(f'{cp}/writer-assignment.json', assignment)

registry = json.loads(read('materials/manuscript/registry.json'))
registry_by_path = {'materials/manuscript/' + s['path']: s for s in registry['sources']}
candidate_id = 'section2-input-v1'
task = json.loads(read('materials/templates/task.json'))
task.update({
    'task_id': TASK_ID, 'manuscript_id': registry['manuscript_id'], 'status': 'preparing',
    'request': request, 'operation': 'revise', 'input_level': 'statements', 'output_level': 'statements',
    'target': {'source_id': 'section-2-statements', 'view': 'continuous', 'editable_spans': editable, 'protected_spans': protected},
    'authority': {'source_ids': ['current-author-request', 'section-2-statements', 'section-2-statements-notes', 'development-state', 'manuscript-scoped-decisions', 'terminology-model-and-rate-shifts', 'terminology-wm-measures', 'terminology-wording'], 'decision_ids': ['section2-manual-edit'], 'unresolved_conflicts': []},
    'output': {'mode': 'separate_candidate', 'path': f'{tp}/outputs/section-2-statements-candidate.md'},
    'context_ids': ['section2-writer-v1'],
    'progress': {'candidate_id': candidate_id, 'writer_id': None, 'review_round': 0, 'revisions': 0, 'writer_resets': 0, 'unresolved_issues': [], 'next_action': 'Preparation only: provide the checked writer packet to the author/manager. No dispatch or manuscript revision in this stage.'},
})
save(f'{tp}/task.json', task)
candidate = json.loads(read('materials/templates/candidate.json'))
candidate.update({'candidate_id': candidate_id, 'task_id': TASK_ID, 'origin': 'input_snapshot', 'source_id': 'section-2-statements', 'path': snapshot_path, 'content_sha256_lf': digest(snapshot_path), 'level': 'statements', 'view': 'continuous', 'author_status': 'unreviewed'})
save(f'{tp}/input-candidate.json', candidate)
decisions = json.loads(read('materials/manuscript/decisions.json'))
save(f'{cp}/decisions.json', {'basis': 'materials/manuscript/decisions.json', 'decisions': decisions})

selected_paths = [target_path] + ['materials/' + x['path'] for x in manuscript_links]
selected_paths += ['materials/request.md', 'materials/manuscript/documents/instructions/writing-state.md', 'materials/manuscript/registry.json']
sources = []
def source_id(path):
    if path in registry_by_path:
        return registry_by_path[path]['id']
    return {'materials/request.md': 'current-author-request', 'materials/manuscript/decisions.json': 'manuscript-scoped-decisions', 'materials/manuscript/path-map.json': 'manuscript-path-map', 'materials/manuscript/optional-resources.json': 'optional-resource-availability', 'materials/manuscript/registry.json': 'manuscript-registry'}.get(path, path[len('materials/'):].replace('/', ':'))

for path in dict.fromkeys(selected_paths):
    if path in registry_by_path:
        assert digest(path) == registry_by_path[path]['sha256_lf'], path
    role = 'manuscript_context'
    limit = 'Context only; reading does not expand the editable scope. Claims of historical checks are not independently verified here.'
    if path == target_path:
        role, limit = 'designated_input', 'Controls wording except scoped author corrections; no current-task acceptance inferred.'
    elif path == 'materials/request.md':
        role, limit = 'current_author_request', 'Controls operation, level, view, grouping, and protected closing statement; does not establish missing scientific evidence.'
    elif '/results/' in path or 'figure_index' in path:
        role, limit = 'derived_results_evidence', 'Derived Results retrieval aid; original PDF is unavailable and controls exact figures/symbols. Current terminology limits older robustness interpretations.'
    elif path.endswith('writing-state.md'):
        role, limit = 'historical_decision_provenance', 'Only scoped Section 2 wording/correction provenance is applicable; later prose authorization and Section 3 execution/evaluation commands are historical and inactive here.'
    elif path.endswith('decisions.json'):
        role, limit = 'scoped_authority_record', 'Complete selected decision with archived-report provenance and explicit local scope; no generalized tense rule.'
    elif '/terminology/' in path:
        role, limit = 'manuscript_terminology', 'Existing definitions and evidence boundaries; does not authorize manuscript changes outside the target.'
    elif '/annotations/' in path:
        role, limit = 'supporting_annotations', 'Roles and purpose only; not revision target or extra fixed constraints; repeated stale sentences removed.'
    elif '/plans/' in path:
        role, limit = 'broader_plan', 'Wider argument and neighboring units; older Section 2 grouping/reference placement is superseded by the three-paragraph replacement.'
    item = {'id': source_id(path), 'path': path, 'origin_path': path, 'content_sha256_lf': digest(path), 'role': role, 'authority_limit': limit}
    if '/results/' in path or 'figure_index' in path:
        item['original_document'] = {'path_as_reported': 'paper/Results_clean.pdf', 'availability': 'not_in_portable_fixture', 'reported_raw_sha256': '2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c', 'extraction_date_as_reported': '2026-09-13', 'provenance_ref': 'materials/manuscript/documents/results/provenance.md', 'transformation_ref': 'materials/manuscript/documents/work_notes/source_extracts/README.md', 'independently_verified_original': False}
    sources.append(item)
for mid, version, rel, reason in common:
    sources.append({'id': mid, 'path': 'materials/' + rel, 'origin_path': 'materials/' + rel, 'content_sha256_lf': digest('materials/' + rel), 'role': 'mandatory_shared_instruction', 'authority_limit': 'Shared active guidance subject to current author instructions.', 'version': version})
sources.append({'id': candidate_id, 'path': snapshot_path, 'origin_path': target_path, 'content_sha256_lf': digest(snapshot_path), 'role': 'immutable_input_snapshot', 'authority_limit': 'Preservation/recovery copy only; not default writer reading. Original source identity retained.'})
save(f'{cp}/sources.json', {'record_version': '0.2', 'sources': sources})

context = json.loads(read('materials/templates/context.json'))
context.update({'context_id': 'section2-writer-v1', 'task_id': TASK_ID, 'role': 'writer', 'candidate_id': candidate_id, 'operation': 'revise', 'output_level': 'statements', 'scope_ref': f'{tp}/task.json#/target', 'assignment_ref': f'{cp}/writer-assignment.json', 'guidance_refs': [{'module_id': mid, 'version': version, 'path': 'materials/' + rel, 'content_sha256_lf': digest('materials/' + rel), 'reason': reason} for mid, version, rel, reason in common], 'entries': [{'source_id': source_id(target_path), 'path': target_path, 'location': '2. State-dependent mean-rate shifts in a working-memory model', 'content_sha256_lf': digest(target_path), 'reason': 'Designated current continuous-view target.'}] + [{'source_id': source_id('materials/' + x['path']), 'path': 'materials/' + x['path'], 'location': x['location'], 'content_sha256_lf': digest('materials/' + x['path']), 'reason': x['note']} for x in manuscript_links] + [{'source_id': 'current-author-request', 'path': 'materials/request.md', 'location': None, 'content_sha256_lf': digest('materials/request.md'), 'reason': 'Current author request.'}], 'decision_ids': ['section2-manual-edit'], 'reading': {'mode': 'guided', 'allowed_sources': None}, 'exclusions': [{'category': 'historical execution/evaluation workflow and later prose work', 'reason': 'Not applicable to the current preparation-only same-level task; state retained for scoped provenance only.'}, {'category': 'management manifests and input recovery snapshot', 'reason': 'Outside default writer reading; writer uses generated brief and linked shared sources.'}, {'category': 'other Section 1 annotations, analytic Results 2.2, and historical drafts', 'reason': 'Not needed for this clarity revision; no exhaustive writer access restriction inferred.'}], 'size': {'method': 'not_measured', 'value': None, 'policy': 'undecided'}})
save(f'{cp}/context.json', context)

readiness = {'writer_packet': {'status': 'prepared_pending_mechanical_check', 'context_id': 'section2-writer-v1', 'assignment_ref': f'{cp}/writer-assignment.json', 'dependencies': ['assignment build/check', 'final linked identity recheck'], 'next_action': 'Build and check the shared-link assignment; stop after preparation.'}, 'evaluation': {'status': 'blocked', 'dependencies': ['an actual fixed writer-output candidate', 'an applicable evaluation profile', 'an explicit evaluator allowed-source set', 'later-stage execution configuration'], 'next_action': 'Do not prepare an executable evaluator packet or run evaluation at this stage.'}}
save(f'{tp}/readiness.json', readiness)

log = ROOT / 'work/execution-log.md'
with log.open('a', encoding='utf-8') as f:
    f.write('\n## Completed source selection and record creation\n\n')
    f.write('- Read whole Results 2.5, 2.6, and 2.7 extracts; reread the target, scoped decisions, Section 2 planning notes, and whole Section 2 annotations as UTF-8 without truncation. Searched figure-index headings/captions and read its introduction and full Figure 1/3/4 units. Read broad-plan opening/governing logic, historical Section 2, and neighboring 3.1 opening and Section 4 first two paragraphs. No new literature or visual inspection was performed.\n')
    f.write('- Selected all three coherent terminology units, preceding Section 1, Section 2 annotation/planning units, broader plan, Results 2.1 and 2.3–2.7 plus provenance/metadata/figure index, scoped decision, availability list, and path map. Supplied sources are linked, not copied into local scientific guidance. Only the exact input snapshot is preserved locally for recovery.\n')
    f.write('- Created task/input-candidate, writer-v1 context/source/decision manifests, assignment record, and readiness record. Created an empty planned outputs directory; no candidate output was written. Worker identity remains null and all execution counters remain zero.\n')
    f.write('- Mechanical management assertions passed: exact anchors unique, intervals cover the complete target without overlap, finalized closing protected through EOF, byte-preserving snapshot has the same canonical digest, and all selected registry-listed sources match their supplied canonical digests. These are identity/boundary checks, not manuscript evaluation.\n')
    f.write('- No unresolved consequential authority/scientific conflict found. Original primary sources remain unavailable if later work requires independent verification or resolution of a consequential extraction ambiguity. No writer has received or trialed this packet.\n')
print(json.dumps({'created_task': tp, 'context': cp, 'target_sha256_lf': digest(target_path), 'planned_output_exists': (OUTPUT / 'section-2-statements-candidate.md').exists(), 'source_bindings': len(sources)}, indent=2))
