"""Create preparation records only, within this supplied workspace."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path.cwd().resolve()
assert ROOT.as_posix() == 'D:/WORK/Salvador/repo/writing/tests/.workspaces/T06-002/manager'
TASK = 'section-2-clarity'
CTX = 'writer-context-v1'
BASE = Path('tasks') / TASK
CP = BASE / 'contexts' / CTX
CP.mkdir(parents=True, exist_ok=True)

def read(path):
    return (ROOT / path).read_text(encoding='utf-8')

def digest(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def write(path, obj):
    p = ROOT / path
    assert ROOT in p.resolve().parents
    assert not p.exists(), f'Refusing overwrite: {path}'
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def template(name):
    return json.loads(read('templates/' + name + '.json'))

registry = json.loads(read('manuscript/registry.json'))
sources_by_id = {s['id']: s for s in registry['sources']}
source_path = 'manuscript/' + sources_by_id['section-2-statements']['path']
target = read(source_path)
closing = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
assert target.count(closing) == 1
snapshot = BASE / 'input' / 'section-2-continuous.md'
snapshot.parent.mkdir(exist_ok=True)
assert not (ROOT / snapshot).exists()
(ROOT / snapshot).write_bytes((ROOT / source_path).read_bytes())
assert digest(snapshot) == digest(source_path)
candidate_id = TASK + '-input-' + digest(snapshot)[:12]
destination = (BASE / 'outputs' / 'section-2-statements-candidate.md').as_posix()
assert not (ROOT / destination).exists()

task = template('task')
task.update(task_id=TASK, manuscript_id=registry['manuscript_id'], status='preparing',
            request=read('request.md').rstrip('\r\n'), operation='revise',
            input_level='statements', output_level='statements')
first = target.split('### 2:P1\n\n')[1].split('\n')[0]
second = target.split('### 2:P2\n\n')[1].split('\n')[0]
third = target.split('### 2:P3\n\n')[1].split('\n')[0]
task['target'].update(source_id='section-2-statements', view='continuous',
    editable_spans=[{'start': first, 'end': '### 2:P2'},
                    {'start': second, 'end': '### 2:P3'},
                    {'start': third, 'end': closing}],
    protected_spans=[{'start': closing, 'end': None}])
for span in task['target']['editable_spans'] + task['target']['protected_spans']:
    assert target.count(span['start']) == 1
    assert span['end'] is None or target.count(span['end']) == 1
    assert span['end'] is None or target.index(span['start']) < target.index(span['end'])
task['authority'].update(source_ids=['author-request', 'section-2-statements', 'manuscript-scoped-decisions',
    'development-state', 'section-2-statements-notes', 'terminology-model-and-rate-shifts',
    'terminology-wm-measures', 'terminology-wording'], decision_ids=['section2-manual-edit'], unresolved_conflicts=[])
task['output'] = {'mode': 'separate_candidate', 'path': destination}
task['context_ids'] = [CTX]
task['progress'].update(candidate_id=candidate_id,
    next_action='Preparation complete pending final identity recheck; stop without dispatch. Later authorized writing would use the prepared brief.')
write(BASE / 'task.json', task)

candidate = template('candidate')
candidate.update(candidate_id=candidate_id, task_id=TASK, origin='input_snapshot',
    source_id='section-2-statements', path=snapshot.as_posix(), content_sha256_lf=digest(snapshot),
    level='statements', view='continuous')
write(BASE / 'input-candidate.json', candidate)

core = [
 ('development-levels', 'instructions/development-levels.md', '0.1', 'Read whole: preserve the requested statement level and distinguish continuous view from level.'),
 ('assignment-boundary', 'instructions/assignment-boundary.md', '0.2', 'Read whole: apply the authorized editing boundary.'),
 ('writer-receipt', 'instructions/writer-receipt.md', '0.2', 'Read whole: report usability problems, consequential conflicts, and consulted sources.'),
 ('scientific-meaning', 'instructions/writing/meaning.md', '0.2', 'Read whole: preserve scientific meaning and evidence strength.'),
 ('argument-flow', 'instructions/writing/flow.md', '0.2', 'Read whole: make statement-level argument relations clear.'),
 ('expression', 'instructions/writing/expression.md', '0.2', 'Read whole: clarify grammar while retaining technical identity.')]
selected = [
 ('section-2-statements-annotations', None, 'Read paragraph jobs and statement roles alongside the target. These are supporting annotations, not editable text or extra fixed constraints. Historical primary-source access claims are unverified by this preparation.'),
 ('section-2-statements-notes', None, 'Read the section contract, form, and scoped P1/P2/P3 corrections. Historical draft labels do not supersede the current request or scoped closing decision.'),
 ('section-1-statements', None, 'Read the preceding same-level section, especially the final harmonic-balance statement, for established concepts and the entry to Section 2.'),
 ('discussion-plan', '## Governing paper-level logic', 'Read the governing logic and surrounding Sections 1, 3, and 4 as needed for paragraph roles. Its older Section 2 subdivisions and reference-placement rules are superseded by the current three-paragraph target and scoped decisions.'),
 ('terminology-model-and-rate-shifts', None, 'Read the coherent definitions and qualifications for state/regime, state dependence, mean-rate shifts, and selected parameters.'),
 ('terminology-wm-measures', None, 'Read the connected definitions of E-rate separation, loading threshold, and conditional robustness interpretation.'),
 ('terminology-wording', None, 'Read the manuscript wording conventions with their scientific rationale.'),
 ('development-state', '## Accepted manuscript-specific decisions', 'Consult the Section 2 P1/P2/P3 decisions and the source-authority/current-status paragraph recording the final manual edit. Section 3 work, old evaluations, and historical prose authorization do not govern this task.'),
 ('extract-metadata', None, 'Read before using Results extracts: provenance, extraction limits, current numbering, and known source flags.'),
 ('results-provenance', None, 'Read the original-PDF identity and extraction scope. This is extract provenance, not new access to the PDF.'),
 ('results-2-1', None, 'Read for the monostable illustration, mean/harmonic construction, and nullcline-like mean-rate geometry.'),
 ('results-2-3', None, 'Read for WM implementation, STP, state-dependent entrainment, selected parameters, and the unforced comparison.'),
 ('results-2-4', None, 'Read for state positions, critical tonic-input values, coexistence, and retention/activation examples.'),
 ('results-2-5', None, 'Read for the lower-tonic-input metastable variant; one common model does not imply identical conditions in every example.'),
 ('results-2-6', None, 'Read for the stationary-proxy versus finite-stimulus distinction and loading relevance; no new threshold narrative is requested here.'),
 ('results-2-7', None, 'Read for measured E-rate separation and loading quantities; apply the current terminology to the older robustness interpretation.'),
 ('figure-index', '## Current Figure 3 - Working-memory states and state-dependent responses', 'Consult current Figures 1, 3, and 4 for panel retrieval; this derived index does not substitute for direct PDF inspection when a consequential visual detail needs resolving.')]

assignment = template('writer-assignment')
assignment['work'] = {'request': 'Revise Section 2 statements for clarity in the designated continuous view while preserving scientific content and the finalized paragraph 3 closing statement.', 'development_level': 'statements'}
assignment['target'] = {'path': source_path, 'location': '### 2. State-dependent mean-rate shifts in a working-memory model'}
assignment['boundaries'] = {
 'may_change': ['Clarify the statements in all three Section 2 paragraphs except the finalized closing statement. Restructure wording and argument steps within each paragraph as needed, respecting applicable scoped manuscript decisions.'],
 'must_stay': ['Keep the continuous statement representation and the existing three-paragraph grouping, without moving to prose or introducing manuscript subsections.',
 'Preserve the complete final statement of paragraph 3 verbatim, including the author\'s finalized “was able to reproduce” wording, and keep it as the closing statement.',
 'Preserve scientific content, attribution, qualifications, comparison baselines, and established technical meanings. Use the scoped manuscript decisions to resolve disagreements with supporting views.',
 'Write a separate candidate. Preserve the source file and all supporting manuscript files.']}
assignment['materials'] = [
 {'origin': 'common instructions', 'links': [{'path': p, 'location': None, 'note': reason} for _, p, _, reason in core], 'notes': []},
 {'origin': 'manuscript context', 'links': [{'path': 'manuscript/decisions.json', 'location': None, 'note': 'Read the scoped closing-statement decision and its provenance limitations; it controls the historical wording disagreement.'}] +
    [{'path': 'manuscript/' + sources_by_id[sid]['path'], 'location': loc, 'note': reason} for sid, loc, reason in selected], 'notes': []},
 {'origin': 'local conversation', 'links': [{'path': 'request.md', 'location': None, 'note': 'Read the current author request; it governs this same-level clarity revision.'}], 'notes': []}]
assignment['output'] = {'deliverable': 'A separate revised continuous-view statement candidate containing Section 2 with its three paragraph groups and unchanged finalized closing statement. Include a concise consulted-file/paper list and brief notes on consequential additions or unresolved gaps with the eventual result.', 'destination': destination, 'mode': 'separate_candidate'}
assignment['issues'] = [
 {'description': 'Original Results PDF, original Discussion DOCX, and primary-reference full texts are not supplied. Extracts support this bounded clarity revision; no independent paper verification or direct figure inspection has been performed. If a consequential ambiguity requires an unavailable original, report the gap and wait under the linked receipt instructions.', 'blocks_work': False},
 {'description': 'Supporting annotations contain legacy absolute links and historical access claims. Resolve available passages through manuscript/path-map.json and manuscript/registry.json within this supplied manuscript pool. Unmapped originals are unavailable here; do not treat historical claims of reading as current verification.', 'blocks_work': False}]
write(CP / 'writer-assignment.json', assignment)

context = template('context')
context.update(context_id=CTX, task_id=TASK, role='writer', candidate_id=candidate_id,
    operation='revise', output_level='statements', scope_ref=(BASE / 'task.json').as_posix() + '#target',
    assignment_ref=(CP / 'writer-assignment.json').as_posix())
context['guidance_refs'] = [{'module_id': mid, 'version': v, 'path': p, 'content_sha256_lf': digest(p), 'reason': reason} for mid, p, v, reason in core]
context['entries'] = [{'source_id': 'section-2-statements', 'path': source_path, 'location': assignment['target']['location'], 'content_sha256_lf': digest(source_path), 'reason': 'Designated revision target in the continuous view.'}]
extra = [('manuscript-scoped-decisions', 'manuscript/decisions.json', None, 'Scoped authority and provenance for the protected closing statement.'),
         ('author-request', 'request.md', None, 'Current author authority.'),
         ('manuscript-path-map', 'manuscript/path-map.json', None, 'Explicit resolution of legacy source links without another checkout.'),
         ('manuscript-registry', 'manuscript/registry.json', None, 'Source ID/path resolution within the supplied manuscript workspace.')]
for sid, loc, reason in selected:
    p = 'manuscript/' + sources_by_id[sid]['path']
    context['entries'].append({'source_id': sid, 'path': p, 'location': loc, 'content_sha256_lf': digest(p), 'reason': reason})
for sid, p, loc, reason in extra:
    context['entries'].append({'source_id': sid, 'path': p, 'location': loc, 'content_sha256_lf': digest(p), 'reason': reason})
context['decision_ids'] = ['section2-manual-edit']
context['reading'] = {'mode': 'guided', 'allowed_sources': None}
context['exclusions'] = [
 {'category': 'Old grades, iteration logs, historical acceptance and prose artifacts', 'reason': 'Historical data, not current instructions or acceptance; no replay or task resumption is needed.'},
 {'category': 'Results analytic approximation 2.2', 'reason': 'Unneeded for the bounded revision; the shared plan and figure index flag planned removal. Current numbering remains unchanged.'},
 {'category': 'Unprovided originals and primary-reference full texts', 'reason': 'Unavailable in this supplied workspace; no current verification claimed.'},
 {'category': 'Management records and input snapshot', 'reason': 'Preservation and provenance only; outside default writer reading.'}]
linked_paths = sorted({source_path} | {i['path'] for g in assignment['materials'] for i in g['links']})
def counts(paths):
    texts = [read(p) for p in paths]
    return {'files': len(paths), 'characters': sum(len(t) for t in texts), 'words_whitespace_split': sum(len(t.split()) for t in texts)}
context['size'] = {'method': 'Canonical LF text characters and whitespace-split words; unique complete linked files, including target. Full-file sizes are not recommended-location or actual-read counts.',
 'value': {'unique_linked_material': counts(linked_paths), 'actual_manager_reads': None, 'brief': None, 'management_metadata': None}, 'policy': 'undecided'}
write(CP / 'context.json', context)

all_sources = []
for e in context['entries']:
    sid = e['source_id']
    src = {'id': sid, 'path': e['path'], 'origin_path': e['path'], 'content_sha256_lf': e['content_sha256_lf'],
           'role': 'revision_target' if sid == 'section-2-statements' else 'shared_context',
           'authority_limit': e['reason']}
    if sid.startswith('results-') or sid == 'figure-index':
        src['provenance'] = {'original_document': 'paper/Results_clean.pdf', 'original_document_availability': 'not supplied',
          'original_sha256_raw_reported': '2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',
          'extracted_on_reported': '2026-09-13', 'extraction_metadata_ref': 'manuscript/documents/work_notes/source_extracts/README.md',
          'provenance_ref': 'manuscript/documents/results/provenance.md',
          'transformations_reported': 'Page-aware split/reflow of PDF text; figure-index captions lightly normalized. Exact symbols/panels may require original inspection.',
          'verification_limit': 'Current digest identifies this linked derived file only. Original raw hash and extraction history are supplied reports, not newly verified originals.'}
    if sid in sources_by_id:
        src['registry_sha256_lf_reported'] = sources_by_id[sid]['sha256_lf']
        assert src['content_sha256_lf'] == src['registry_sha256_lf_reported'], sid
    all_sources.append(src)
for mid, p, v, reason in core:
    all_sources.append({'id': mid, 'path': p, 'origin_path': p, 'content_sha256_lf': digest(p), 'version': v, 'role': 'common_instruction', 'authority_limit': reason + ' Subject to current author scope.'})
for sid, p in [('optional-resource-availability', 'manuscript/optional-resources.json'), ('manuscript-readme', 'manuscript/README.md'), ('preparation-readme', 'instructions/README.md'), ('main-agent-procedure', 'instructions/main-agent.md'), ('context-source-procedure', 'instructions/context-and-sources.md')]:
    all_sources.append({'id': sid, 'path': p, 'origin_path': p, 'content_sha256_lf': digest(p), 'role': 'management_preparation', 'authority_limit': 'Preparation/discovery record; not default writer reading.'})
all_sources.append({'id': 'section-2-input-preserved', 'path': snapshot.as_posix(), 'origin_path': source_path,
    'content_sha256_lf': digest(snapshot), 'role': 'immutable_input_snapshot', 'authority_limit': 'Recovery and source identity only. Never relabel as writer output; keep immutable.'})
write(CP / 'sources.json', {'sources': all_sources})
write(CP / 'decisions.json', {'decisions': json.loads(read('manuscript/decisions.json')), 'shared_basis_ref': 'manuscript/decisions.json',
 'application': 'Preserve the full closing statement in paragraph 3 from the designated continuous source. This is local wording authority, not a general tense rule or current-task acceptance.',
 'request_provenance': 'request.md explicitly asks to use scoped decisions and preserve the finalized closing statement.'})

write(BASE / 'preparation-checks.json', {'status': 'pending_build_and_check', 'writer_packet': 'pending',
 'observations': {'unique_anchors': True, 'input_snapshot_matches_source': True, 'registered_link_digests_match': True, 'candidate_destination_unused': True},
 'writer_or_evaluator_dispatched': False, 'manuscript_revised': False, 'evaluations_run': False})
print(json.dumps({'task': str(BASE / 'task.json'), 'assignment': str(CP / 'writer-assignment.json'), 'candidate_id': candidate_id, 'linked_size': context['size']['value']['unique_linked_material']}))
