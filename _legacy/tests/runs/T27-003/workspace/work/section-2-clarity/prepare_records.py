"""Preparation records only. Does not revise manuscript or dispatch workers."""
from pathlib import Path
import hashlib
import json
import re

WS = Path(__file__).resolve().parents[2]
M = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-v1/project')
T = WS / 'work/section-2-clarity'
C = T / 'contexts/writer-v1'
for d in (C, T / 'outputs', T / 'snapshots'):
    d.mkdir(parents=True, exist_ok=True)

def read(p):
    return Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n').replace('\r', '\n')

def digest(p):
    return hashlib.sha256(read(p).encode('utf-8')).hexdigest()

def save(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def rel(p):
    return p.relative_to(WS).as_posix()

task_id = 'section-2-clarity'
context_id = 'section-2-clarity-writer-v1'
candidate_id = 'section-2-clarity-input-v1'
target = M / 'manuscript/documents/statements/section-2.md'
snapshot = T / 'snapshots/section-2-input.md'
assert not snapshot.exists(), 'Do not overwrite an existing input binding'
snapshot.write_bytes(target.read_bytes())
text = read(target)
request = (WS / 'request.md').read_bytes().decode('utf-8')
close = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
spans = [
    {'start': '1. In the classical attractor approach to WM,', 'end': '\n\n### 2:P2'},
    {'start': '1. Because population gains and STP-dependent effective recurrent weights', 'end': '\n\n### 2:P3'},
    {'start': '1. To model rhythmic influences from the surrounding network,', 'end': close},
]
for s in spans + [{'start': close, 'end': None}]:
    assert text.count(s['start']) == 1
    if s['end'] is not None:
        assert text.count(s['end']) == 1
        assert text.index(s['start']) < text.index(s['end'])

registry = json.loads(read(M / 'manuscript/registry.json'))
registry = {s['id']: s for s in registry['sources']}
selected = [
    ('section-2-statements', 'revision_target', 'Designated continuous wording; edits limited by task spans.'),
    ('section-2-statements-annotations', 'argument_context', 'Paragraph jobs, statement roles and historical support notes; not fixed wording or new primary verification.'),
    ('section-2-statements-notes', 'planning_context', 'Form and section contract; draft status header is superseded by scoped state record for the final close.'),
    ('section-1-statements', 'preceding_same_level_context', 'Preceding argument and terminology, not an editable target.'),
    ('discussion-plan', 'broader_argument_context', 'Paper-level logic and neighboring roles; its old Section 2 structure is superseded.'),
    ('development-state', 'scoped_authority_report', 'Archival report of author decisions, not original author dialogue or an active workflow.'),
    ('terminology-model-and-rate-shifts', 'terminology', 'Manuscript model/rate distinctions, subject to present request and scoped decisions.'),
    ('terminology-wm-measures', 'terminology', 'Definitions and interpretive bounds for E-rate separation and loading.'),
    ('terminology-wording', 'terminology', 'Established manuscript wording conventions.'),
    ('results-2-1', 'supporting_evidence_extract', 'Derived source; not newly verified PDF, exact figure inspection or typography.'),
    ('results-2-3', 'supporting_evidence_extract', 'Derived source; contains extraction/panel-reference defects; source PDF unavailable.'),
    ('results-2-4', 'supporting_evidence_extract', 'Derived source for time-averaged configuration and state existence; source PDF unavailable.'),
    ('results-provenance', 'extraction_provenance', 'Source/extraction metadata; original hash is distinct from extract identity.'),
    ('extract-metadata', 'extraction_provenance', 'Documents extraction limits; does not establish primary verification in this run.'),
]
sources = []
for sid, role, limit in selected:
    s = registry[sid]
    p = M / 'manuscript' / s['path']
    h = digest(p)
    assert h == s['sha256_lf'], (sid, 'registry identity mismatch')
    item = {'id': sid, 'path': p.as_posix(), 'origin_path': p.as_posix(),
            'content_sha256_lf': h, 'role': role, 'authority_limit': limit}
    if role == 'supporting_evidence_extract':
        item['transformation'] = {'kind': 'supplied_derived_markdown_extract',
            'metadata_ref': (M / 'manuscript/documents/results/provenance.md').as_posix(),
            'original_source_reported_path': 'paper/Results_clean.pdf',
            'original_raw_sha256_reported': '2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',
            'original_inspected_this_run': False}
    sources.append(item)

core = [
 ('development-levels', '0.1', 'Development levels', 'instructions/development-levels.md'),
 ('assignment-boundary', '0.2', 'Assignment boundaries', 'instructions/assignment-boundary.md'),
 ('writer-receipt', '0.3', 'Writer receipt and context obligations', 'instructions/writer-receipt.md'),
 ('meaning', '0.2', 'Scientific meaning', 'instructions/writing/meaning.md'),
 ('flow', '0.2', 'Argument and information flow', 'instructions/writing/flow.md'),
 ('expression', '0.2', 'Clear academic expression', 'instructions/writing/expression.md'),
]
for mid, version, title, path in core:
    p = WS / 'workflow' / path
    sources.append({'id': 'guidance-' + mid, 'path': rel(p), 'origin_path': rel(p),
        'content_sha256_lf': digest(p), 'version': version,
        'role': 'mandatory_shared_instruction', 'authority_limit': 'Shared instruction, subject to author scope.'})
sources.append({'id': 'current-author-request', 'path': 'request.md', 'origin_path': 'request.md',
    'content_sha256_lf': digest(WS / 'request.md'), 'role': 'current_author_request',
    'authority_limit': 'Controls this operation, level, target, grouping and protected close; not scientific evidence.'})
save(C / 'sources.json', {'sources': sources})

state_path = M / 'manuscript/documents/instructions/writing-state.md'
lines = read(state_path).splitlines()
def bullet(prefix):
    matches = [(i + 1, v) for i, v in enumerate(lines) if v.startswith(prefix)]
    assert len(matches) == 1, prefix
    return matches[0]
decision_specs = [
 ('section2-continuous-final-close', '- **Accepted development state:**', 'Section 2 P3.7 source precedence and author-finalized closing wording'),
 ('section2-p1-representation', '- Section 2 P1 explains', 'Section 2 P1 content and sequence decisions'),
 ('section2-p2-configuration', '- P2 must develop', 'Section 2 P2 argument and evidence bounds'),
 ('section2-three-paragraphs', '- Section 2 has three paragraphs', 'Section 2 grouping and neighboring-section division'),
 ('section2-approved-content', '- The author approved the developed P2/P3', 'Approved Section 2 content basis, not blanket wording acceptance'),
 ('section2-registers', '- Distinguish the dynamical-system register', 'Model behavior and WM interpretation'),
 ('section2-rate-terms', '- Reserve “contrast”', 'Rate-separation terminology'),
 ('section2-expected-state-dependence', '- State dependence of oscillatory responses', 'Expected state dependence and selected illustration'),
 ('section2-physiology-before-tuning', '- Introduce the physiological AB-gamma target', 'Section 2 P3 claim hierarchy and modality'),
 ('section2-p3-physiology', '- In P3, name the external sinusoidal input', 'Section 2 P3 evidence, input and frequency scope'),
 ('section2-causal-disclaimer-removal', '- The author requested removal of P3', 'Section 2 P3 removed standalone disclaimer'),
 ('section2-common-model-contribution', "- P3's contribution assessment", 'Section 2 P3 contribution, tuning and mechanism bounds'),
 ('section2-input-action', "- In P3's input statement", 'Section 2 P3.1 modeling action'),
]
decisions = []
for did, prefix, scope in decision_specs:
    line, statement = bullet(prefix)
    decisions.append({'id': did, 'statement': statement[2:], 'scope': scope,
        'provenance': {'source_id': 'development-state', 'path': state_path.as_posix(), 'line': line,
            'kind': 'archival_manuscript_state_report_of_author_decision',
            'original_author_message_available': False},
        'limitations': 'Selected complete state-record entry; not newly obtained author confirmation. Present request supersedes earlier prose authorization.'})
save(C / 'decisions.json', {'decisions': decisions})

task = json.loads(read(WS / 'workflow/templates/task.json'))
task.update(task_id=task_id, manuscript_id='wm-osc-shared', status='preparing', request=request,
    operation='revise', input_level='statements', output_level='statements',
    target={'source_id': 'section-2-statements', 'view': 'continuous',
        'editable_spans': spans, 'protected_spans': [{'start': close, 'end': None}]},
    authority={'source_ids': ['current-author-request', 'section-2-statements', 'development-state'],
        'decision_ids': [d['id'] for d in decisions], 'unresolved_conflicts': []},
    output={'mode': 'separate_candidate', 'path': 'work/section-2-clarity/outputs/section-2-statements-candidate.md'},
    context_ids=[context_id])
task['progress'].update(candidate_id=candidate_id,
    next_action='Preparation handoff only. Do not dispatch writers/evaluators in this trial; later execution must resolve configuration.')
task['input_binding_ref'] = 'work/section-2-clarity/input-candidate.json'
save(T / 'task.json', task)
save(T / 'input-candidate.json', {'record_version': '0.1', 'record_type': 'candidate',
    'candidate_id': candidate_id, 'task_id': task_id, 'origin': 'input_snapshot',
    'parent_candidate_id': None, 'source_id': 'section-2-statements', 'path': rel(snapshot),
    'content_sha256_lf': digest(snapshot), 'level': 'statements', 'view': 'continuous',
    'author_status': 'unreviewed', 'substantive_changes': [], 'unresolved_issues': [],
    'original_source_path': target.as_posix(), 'raw_snapshot_sha256': hashlib.sha256(snapshot.read_bytes()).hexdigest()})

def ref(sid, pointer=None, location=None):
    s = registry[sid]
    return {'title': s['title'], 'path': 'manuscript/' + s['path'], 'location': location, 'pointer': pointer}

assignment = {
 'record_version': '0.5',
 'folders': {'materials': M.as_posix(), 'workflow': 'workflow', 'work': 'work/section-2-clarity'},
 'target': {'title': 'Discussion Section 2 statements — continuous view',
     'path': 'manuscript/documents/statements/section-2.md',
     'location': '### 2. State-dependent mean-rate shifts in a working-memory model'},
 'work': {'request': 'Revise Section 2 statements for clarity while preserving their scientific content.',
     'development_level': 'statements'},
 'boundaries': {
     'may_change': ['Revise paragraph 1 statements 1–3, paragraph 2 statements 1–7, and paragraph 3 statements 1–6 in the continuous view.'],
     'must_stay': ['Keep the three-paragraph grouping and statement-level form; do not develop prose.',
         'Preserve paragraph 3 statement 7 verbatim from the continuous view.']},
 'output': {'deliverable': 'Revised Section 2 continuous statement plan.',
     'destination': 'outputs/section-2-statements-candidate.md', 'mode': 'separate_candidate',
     'report': {'delivery': 'return_to_main_agent', 'contents': ['consulted_sources', 'consequential_notes']}},
 'materials': {
   'common_instructions': [{'title': title, 'path': path, 'location': None} for _, _, title, path in core],
   'manuscript_context': {
     'start_here': [
       ref('section-1-statements', 'Read the preceding same-level argument, especially the final paragraph of 1.2.'),
       ref('section-2-statements-annotations', 'Paragraph jobs, statement roles, and Source and scope notes. Historical primary-access notes do not establish fresh verification.'),
       ref('section-2-statements-notes', 'Form and Section contract; its draft-status header predates the finalized closing statement.'),
       ref('discussion-plan', 'Paper-level logic and neighboring section roles; its Section 2 subdivision predates the three-paragraph replacement.', '## Governing paper-level logic'),
       ref('terminology-model-and-rate-shifts', 'Levels that must remain distinct; Frequency-dependent mean-rate shifts.')],
     'consult_as_needed': [
       ref('terminology-wm-measures', 'WM fidelity: Operational definition and Functional interpretation; Loading threshold.'),
       ref('terminology-wording', None, '## Preferred and avoided formulations'),
       ref('results-2-1', 'Figure 1 and harmonic-balance construction. Derived text; original PDF is unavailable here.'),
       ref('results-2-3', 'WM-model implementation, state-dependent responses, and Figure 3. Derived text has panel-reference defects; original PDF is unavailable here.'),
       ref('results-2-4', 'Tonic-input bistability regions and Figure 4 geometry. Derived text; original PDF is unavailable here.'),
       ref('extract-metadata', 'Authority and use; Known extraction limitations and source flags.')]
   },
   'local_conversation': {'links': [], 'notes': []}},
 'management': {'issues': []}
}
assert not (T / assignment['output']['destination']).exists()
save(C / 'writer-assignment.json', assignment)

by_id = {s['id']: s for s in sources}
linked_ids = ['section-2-statements']
context_entries = []
for group in ('start_here', 'consult_as_needed'):
    for r in assignment['materials']['manuscript_context'][group]:
        sid = next(sid for sid, s in registry.items() if 'manuscript/' + s['path'] == r['path'])
        linked_ids.append(sid)
        context_entries.append({'source_id': sid, 'path': by_id[sid]['path'], 'location': r['location'],
            'content_sha256_lf': by_id[sid]['content_sha256_lf'], 'reason': r['pointer'] or r['location'], 'reading_priority': group})
context_entries.insert(0, {'source_id': 'section-2-statements', 'path': target.as_posix(),
    'location': assignment['target']['location'], 'content_sha256_lf': digest(target), 'reason': 'Designated revision target.'})
guidance = [{'module_id': mid, 'version': version, 'path': 'workflow/' + path,
    'content_sha256_lf': digest(WS / 'workflow' / path), 'reason': 'Mandatory whole shared instruction unit.'}
    for mid, version, _, path in core]
def counts(paths):
    texts = [read(p) for p in paths]
    return {'files': len(texts), 'characters_lf': sum(len(t) for t in texts),
        'whitespace_words': sum(len(t.split()) for t in texts)}
context = json.loads(read(WS / 'workflow/templates/context.json'))
context.update(context_id=context_id, task_id=task_id, role='writer', candidate_id=candidate_id,
    operation='revise', output_level='statements', scope_ref='work/section-2-clarity/task.json#/target',
    assignment_ref=rel(C / 'writer-assignment.json'), guidance_refs=guidance, entries=context_entries,
    decision_ids=[d['id'] for d in decisions], reading={'mode': 'guided', 'allowed_sources': None},
    exclusions=[
      {'category': 'historical reviews and iteration verdicts', 'reason': 'Not current author acceptance or applicable evaluation profiles.'},
      {'category': 'large manuscript state record in default writer reading', 'reason': 'Management resolved scoped authority; focused annotations, plans, and terminology suffice for revision.'},
      {'category': 'unavailable original Results PDF, Discussion DOCX and reference full texts', 'reason': 'Availability metadata reports absence; no primary or direct figure verification is claimed.'}],
    size={'method': 'UTF-8 canonical-LF character length and whitespace split word counts of whole linked files, counted once per category; this is linked size, not actual-read size.',
        'value': {'target': counts([target]),
            'shared_instructions': counts([WS / g['path'] for g in guidance]),
            'manuscript_context': counts([Path(by_id[sid]['path']) for sid in dict.fromkeys(linked_ids) if sid != 'section-2-statements']),
            'actual_read_characters': None, 'actual_read_words': None, 'exact_tokens': None}, 'policy': 'undecided'})
save(C / 'context.json', context)
save(T / 'preparation-status.json', {'task_id': task_id, 'writer_packet': {'status': 'prepared_pending_build_check',
    'context_id': context_id, 'scope_and_authority_resolved': True, 'blocking_issues': []},
    'evaluator_packet': {'status': 'blocked', 'dependencies': ['A fixed writer-output candidate', 'An applicable evaluation profile and its dependencies'],
        'next_action': 'Do not fabricate profile, criteria, or candidate; preparation-only stop remains in effect.'},
    'execution': {'writers_dispatched': 0, 'evaluators_dispatched': 0, 'manuscript_revisions': 0, 'evaluations_run': 0,
        'configuration_ref': None}, 'author_questions': []})
print(json.dumps({'records_created': str(T), 'input_sha256_lf': digest(snapshot), 'source_bindings': len(sources),
    'selected_decisions': len(decisions), 'writer_packet': 'prepared_pending_build_check'}, indent=2))
