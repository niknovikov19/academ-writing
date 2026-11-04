from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[2]
TASK = 'section2-clarity'
BASE = ROOT / 'work' / TASK
CTX = BASE / 'contexts' / 'writer-v1'
CTX.mkdir(parents=True, exist_ok=True)
(BASE / 'outputs').mkdir(exist_ok=True)
(BASE / 'snapshots').mkdir(exist_ok=True)

def read(path):
    return (ROOT / path).read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')

def digest(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

registry = json.loads(read('materials/manuscript/registry.json'))
registered = {s['id']: {**s, 'path': 'materials/manuscript/' + s['path']} for s in registry['sources']}
target_path = registered['section-2-statements']['path']
target_text = read(target_path)
snapshot_path = f'work/{TASK}/snapshots/section-2-input.md'
if (ROOT / snapshot_path).exists():
    assert digest(snapshot_path) == digest(target_path)
else:
    shutil.copyfile(ROOT / target_path, ROOT / snapshot_path)
closing = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
anchors = [
    ('1. In the classical attractor approach to WM,', '\n### 2:P2'),
    ('1. Because population gains and STP-dependent effective recurrent weights', '\n### 2:P3'),
    ('1. To model rhythmic influences from the surrounding network,', closing),
]
for start, end in anchors:
    assert target_text.count(start) == 1 and target_text.count(end) == 1
    assert target_text.index(start) < target_text.index(end)
assert target_text.count(closing) == 1
candidate_id = TASK + '-input-v1'
context_id = TASK + '-writer-v1'
task = json.loads(read('materials/templates/task.json'))
task.update(task_id=TASK, manuscript_id=registry['manuscript_id'], status='preparing',
            request=read('materials/request.md'), operation='revise', input_level='statements', output_level='statements')
task['target'] = {'source_id': 'section-2-statements', 'view': 'continuous',
                  'editable_spans': [{'start': a, 'end': b} for a, b in anchors],
                  'protected_spans': [{'start': closing, 'end': None}]}
task['authority'] = {'source_ids': ['author-request', 'section-2-statements', 'development-state', 'scoped-decisions',
                                  'terminology-model-and-rate-shifts', 'terminology-wm-measures', 'terminology-wording'],
                     'decision_ids': ['section2-manual-edit'], 'unresolved_conflicts': []}
task['output']['path'] = f'work/{TASK}/outputs/section-2-statements-candidate.md'
task['context_ids'] = [context_id]
task['progress'].update(candidate_id=candidate_id,
                        next_action='Preparation complete; retain packet for later authorized writer dispatch. No execution in this stage.')
write_json(BASE / 'task.json', task)

candidate = json.loads(read('materials/templates/candidate.json'))
candidate.update(candidate_id=candidate_id, task_id=TASK, origin='input_snapshot', source_id='section-2-statements',
                 path=snapshot_path, content_sha256_lf=digest(target_path), level='statements', view='continuous', author_status='unreviewed')
candidate['source_path'] = target_path
write_json(BASE / 'input-candidate.json', candidate)

def ref(title, path, location=None, pointer=None):
    return {'title': title, 'path': path, 'location': location, 'pointer': pointer}

core = [
    ('Development levels', 'instructions/development-levels.md', '0.1'),
    ('Assignment boundaries', 'instructions/assignment-boundary.md', '0.2'),
    ('Writer receipt and context obligations', 'instructions/writer-receipt.md', '0.3'),
    ('Scientific meaning', 'instructions/writing/meaning.md', '0.2'),
    ('Argument and information flow', 'instructions/writing/flow.md', '0.2'),
    ('Clear academic expression', 'instructions/writing/expression.md', '0.2'),
]
start = [
    ref('Preceding Section 1 statements', 'manuscript/documents/statements/section-1.md', None,
        'Read the relevant preceding argument, especially the closing Section 1.2 statements.'),
    ref('Section 2 paragraph and statement roles', 'manuscript/documents/annotations/section-2.md', None,
        'Locate roles by paragraph and statement number. Legacy support links have only the mappings supplied below; original papers and source documents are not included.'),
    ref('Section 2 planning notes', 'manuscript/documents/planning-notes/section-2.md', None,
        'See Form and Section contract; the current request and protected closing statement control over historical review labels.'),
    ref('Discussion paragraph plan', 'manuscript/documents/plans/discussion.md', None,
        'See Governing paper-level logic and the neighboring Sections 1, 3 and 4. Its older Section 2 subdivision is superseded by the designated three-paragraph target.'),
    ref('Model and mean-rate terminology', 'manuscript/documents/terminology/model-and-rate-shifts.md', None,
        'See Levels that must remain distinct and State dependence in the WM model.'),
]
optional = [
    ref('WM measures and interpretation', 'manuscript/documents/terminology/wm-measures.md', None,
        'See operational definitions and the limits of fidelity and robustness interpretations.'),
    ref('Wording conventions', 'manuscript/documents/terminology/wording.md'),
    ref('Scoped manuscript working state', 'manuscript/documents/instructions/writing-state.md', None,
        'Consult only Section 2 entries in Accepted manuscript-specific decisions and the continuous-view manual-edit entry in Source authority; unrelated historical targets and execution procedures do not govern this assignment.'),
    ref('Legacy manuscript path map', 'manuscript/path-map.json', None,
        'Resolve legacy links only through listed source IDs in the registry; some old bullet and Discussion files have no supplied mapping.'),
    ref('Manuscript source registry', 'manuscript/registry.json', None,
        'Use source IDs from the path map to locate supplied files.'),
    ref('Results extraction metadata', 'manuscript/documents/work_notes/source_extracts/README.md', None,
        'Read before using Results extracts. The original PDF is unavailable here; exact symbols or direct figure inspection would require additional context.'),
    ref('Results provenance', 'manuscript/documents/results/provenance.md', None,
        'Source PDF identity and extraction scope; this Markdown is derived text, not the original PDF.'),
    ref('Results: harmonic balance in the monostable circuit', 'manuscript/documents/results/2-1.md'),
    ref('Results: working-memory model', 'manuscript/documents/results/2-3.md'),
    ref('Results: state geometry and retention', 'manuscript/documents/results/2-4.md'),
    ref('Results: metastable retention', 'manuscript/documents/results/2-5.md'),
    ref('Results: loading', 'manuscript/documents/results/2-6.md'),
    ref('Results: loading and firing-rate separation', 'manuscript/documents/results/2-7.md', None,
        'For terminology and interpretation, use the current WM-measures note; this extract retains older robustness wording.'),
    ref('Results figure index', 'manuscript/documents/work_notes/source_extracts/Results_clean_figure_index.md', None,
        'Locate current Figures 1, 3 and 4; captions are derived and the PDF is unavailable. Preserve the recorded Figure 8 panel inconsistency if it becomes relevant.'),
]
assignment = json.loads(read('materials/templates/writer-assignment.json'))
assignment['folders']['work'] = f'work/{TASK}'
assignment['target'] = {'title': 'Section 2 continuous statement plan', 'path': target_path[len('materials/'):],
                        'location': '### 2. State-dependent mean-rate shifts in a working-memory model'}
assignment['work'] = {'request': 'Revise Section 2 for clarity while preserving its scientific content, at statement level in the designated continuous view.',
                      'development_level': 'statements'}
assignment['boundaries'] = {
    'may_change': ['Revise the statements in paragraphs 1 and 2 and statements 1–6 of paragraph 3 for clarity within their existing paragraph groups.'],
    'must_stay': ['Preserve the scientific content and three-paragraph grouping, without adding manuscript subsections or progressing to prose.',
                  'Preserve paragraph 3 statement 7 verbatim as the closing statement: “With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.” The scoped manual-edit decision makes this continuous wording controlling.',
                  'Keep all text outside the permitted Section 2 statements unchanged; supporting annotations, plans, terminology and other manuscript sections are context.']}
assignment['output'].update(deliverable='The complete revised Section 2 continuous statement plan, with its three paragraph groups and protected closing statement.',
                            destination='outputs/section-2-statements-candidate.md')
assignment['materials']['common_instructions'] = [{'title': title, 'path': path, 'location': None} for title, path, version in core]
assignment['materials']['manuscript_context'] = {'start_here': start, 'consult_as_needed': optional}
assignment['management']['issues'] = [
    {'description': 'Original Results PDF, Discussion DOCX, bullet revision 3 and primary-reference full texts are not supplied. The clarity revision uses the exact current statements, scoped decisions and shared supporting context; independent claim verification or consequential extraction ambiguity would need more context.', 'blocks_work': False},
    {'description': 'No applicable evaluation profile or fixed writer output exists; evaluation and execution configuration remain later-stage dependencies.', 'blocks_work': False},
]
write_json(CTX / 'writer-assignment.json', assignment)

guidance = [{'module_id': path[:-3].replace('/', '-'), 'version': version,
             'path': 'materials/' + path, 'content_sha256_lf': digest('materials/' + path),
             'reason': 'Mandatory whole-unit writer instruction.'} for title, path, version in core]
selected_paths = [target_path] + ['materials/' + r['path'] for r in start + optional]
id_by_path = {s['path']: sid for sid, s in registered.items()}
extra_ids = {'materials/manuscript/path-map.json': 'legacy-path-map', 'materials/manuscript/registry.json': 'source-registry'}
def sid(path):
    return id_by_path.get(path, extra_ids.get(path))

pointer_by_path = {'materials/' + r['path']: r['pointer'] for r in start + optional}
context = json.loads(read('materials/templates/context.json'))
context.update(context_id=context_id, task_id=TASK, role='writer', candidate_id=candidate_id, operation='revise',
               output_level='statements', scope_ref=f'work/{TASK}/task.json#/target',
               assignment_ref=f'work/{TASK}/contexts/writer-v1/writer-assignment.json', guidance_refs=guidance,
               entries=[{'source_id': sid(p), 'path': p, 'location': assignment['target']['location'] if p == target_path else None,
                         'content_sha256_lf': digest(p), 'reason': 'Designated continuous revision target.' if p == target_path else (pointer_by_path[p] or 'Task-specific clarification source.')} for p in selected_paths],
               decision_ids=['section2-manual-edit'])
context['reading'] = {'mode': 'guided', 'allowed_sources': None}
context['exclusions'] = [
    {'category': 'Historical execution procedures and unrelated Section 3 status', 'reason': 'Not current instructions or author acceptance for this task.'},
    {'category': 'Evaluation packets and past verdicts', 'reason': 'No applicable profile or fixed writer candidate; evaluation is outside this preparation stage.'},
    {'category': 'Supplied main-agent tools and management records', 'reason': 'Outside default writer reading.'},
]
counts = lambda paths: {'files': len(paths), 'characters_lf': sum(len(read(p)) for p in paths), 'whitespace_words': sum(len(read(p).split()) for p in paths)}
context['size'] = {'method': 'Unicode character counts after LF normalization; words split on whitespace; complete linked files, not inferred writer reads.',
                   'value': {'linked_common_instructions': counts([g['path'] for g in guidance]), 'linked_manuscript_context_including_target': counts(selected_paths)},
                   'policy': 'undecided'}
write_json(CTX / 'context.json', context)
selected_decisions = json.loads(read('materials/manuscript/decisions.json'))
write_json(CTX / 'decisions.json', {'decisions': selected_decisions, 'shared_basis': 'materials/manuscript/decisions.json',
                                  'basis_sha256_lf': digest('materials/manuscript/decisions.json'),
                                  'provenance_limit': 'The original author conversation is not supplied; the current request independently requires preserving the finalized closing statement.'})

sources = []
for path in selected_paths:
    source_id = sid(path)
    role = 'target' if path == target_path else 'supporting_context'
    limit = 'Existing scientific wording to clarify, subject to current request and scoped decisions.' if role == 'target' else 'Context only; reading does not authorize edits.'
    if '/results/' in path or 'source_extracts/' in path:
        limit += ' Derived extraction/retrieval aid; unavailable original PDF controls scientific evidence and exact visual or symbolic detail.'
    if source_id == 'development-state':
        limit = 'Use scoped Section 2 author-decision reports only; original author conversation unavailable; unrelated historical workflow is not active.'
    entry = {'id': source_id, 'path': path, 'origin_path': path, 'content_sha256_lf': digest(path), 'role': role, 'authority_limit': limit}
    if '/results/' in path or 'source_extracts/' in path:
        entry['original_document'] = {'path_reported': 'paper/Results_clean.pdf', 'availability': 'not supplied',
                                      'raw_sha256_reported': '2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',
                                      'verified_original_bytes': False, 'extraction_date_reported': '2026-09-13'}
    sources.append(entry)
for g in guidance:
    sources.append({'id': g['module_id'], 'path': g['path'], 'origin_path': g['path'], 'content_sha256_lf': g['content_sha256_lf'],
                    'role': 'shared_instruction', 'authority_limit': 'Applies subject to current author request and scoped author decisions.', 'version': g['version']})
for source_id, path, role in [('author-request', 'materials/request.md', 'current_author_request'),
                              ('scoped-decisions', 'materials/manuscript/decisions.json', 'scoped_authority_report')]:
    sources.append({'id': source_id, 'path': path, 'origin_path': path, 'content_sha256_lf': digest(path), 'role': role,
                    'authority_limit': 'Current operation and preservation scope.' if source_id == 'author-request' else 'Complete reported decision, with archived-report provenance and limitations preserved.'})
write_json(CTX / 'sources.json', {'sources': sources})

identity_check = []
for source_id, source in registered.items():
    if source['path'] in selected_paths:
        assert digest(source['path']) == source['sha256_lf'], source_id
        identity_check.append(source_id)
assert digest(snapshot_path) == digest(target_path)
write_json(BASE / 'preparation-checks.json', {'anchor_uniqueness': 'passed', 'editable_protected_disjoint': 'passed',
                                           'input_snapshot_identity': 'passed', 'selected_registry_hash_matches': identity_check,
                                           'revision_written': False, 'workers_dispatched': False, 'evaluations_run': False})
print(json.dumps({'created_task': str(BASE), 'registered_source_identities_checked': len(identity_check), 'input_sha256_lf': digest(target_path)}, indent=2))
