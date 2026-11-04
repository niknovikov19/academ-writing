"""Final mechanical identity/record checks; no scientific evaluation."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent.parent
tp = 'work/section2-clarity'
cp = tp + '/contexts/writer-v1'
def read(path):
    return (root / path).read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')
def load(path):
    return json.loads(read(path))
def save(path, obj):
    (root / path).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
def sha(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

sources = load(cp + '/sources.json')['sources']
checked = []
for source in sources:
    assert sha(source['path']) == source['content_sha256_lf'], source['path']
    checked.append(source['path'])
task = load(tp + '/task.json')
candidate = load(tp + '/input-candidate.json')
assert task['request'] == read('materials/request.md')
assert sha(candidate['path']) == candidate['content_sha256_lf'] == sha('materials/manuscript/documents/statements/section-2.md')
assert not (root / task['output']['path']).exists()
assert task['progress']['writer_id'] is None
assert all(task['progress'][x] == 0 for x in ('review_round', 'revisions', 'writer_resets'))

context = load(cp + '/context.json')
groups = {
    'linked_shared_instructions': [x['path'] for x in context['guidance_refs']],
    'linked_manuscript_and_target': [x['path'] for x in context['entries'] if x['path'] != 'materials/request.md'],
    'linked_current_request': ['materials/request.md'],
    'generated_brief': [cp + '/assignment.md'],
    'management_records_excluding_snapshot_and_measurement_files': [tp + '/task.json', tp + '/input-candidate.json', tp + '/preparation.md', cp + '/context.json', cp + '/sources.json', cp + '/decisions.json', cp + '/writer-assignment.json', tp + '/readiness.json'],
    'input_recovery_snapshot': [candidate['path']],
}
counts = {}
for label, paths in groups.items():
    unique = list(dict.fromkeys(paths))
    texts = [read(p) for p in unique]
    counts[label] = {'files': len(unique), 'characters': sum(len(t) for t in texts), 'regex_words': sum(len(re.findall(r'\S+', t)) for t in texts), 'paths': unique}
linked_chars = sum(counts[g]['characters'] for g in ('linked_shared_instructions', 'linked_manuscript_and_target', 'linked_current_request'))
context['size'] = {'method': 'Canonical LF Unicode characters of unique full linked text files; whitespace-separated regex words separately in size-observations.json. Link counts are not actual-read counts.', 'value': linked_chars, 'policy': 'undecided'}
save(cp + '/context.json', context)
readiness = load(tp + '/readiness.json')
readiness['writer_packet'].update({'status': 'prepared', 'dependencies': [], 'next_action': 'Return checked preparation records; stop. No writer dispatch authorized in this stage.'})
save(tp + '/readiness.json', readiness)
# Refresh counts for the finalized management records without counting this size file recursively.
paths = groups['management_records_excluding_snapshot_and_measurement_files']
texts = [read(p) for p in paths]
counts['management_records_excluding_snapshot_and_measurement_files'].update({'characters': sum(len(t) for t in texts), 'regex_words': sum(len(re.findall(r'\S+', t)) for t in texts)})
size = {'method': 'Canonical LF Unicode character lengths and whitespace-separated regex word counts; full linked files counted once per category. Management excludes snapshot, tools, log, and check/size reports.', 'categories': counts, 'linked_total_characters': linked_chars, 'actual_manager_read_size': {'status': 'not_measured', 'characters': None, 'words': None, 'reason': 'Targeted source reads and one truncated batch; file-link size is not an observation of full reading.'}, 'worker_reads': {'status': 'not_dispatched', 'size': None}, 'exact_tokens': None, 'numeric_policy': 'undecided'}
save(tp + '/size-observations.json', size)
check = {'check_type': 'mechanical_identity_and_handoff_only', 'assignment_build': {'exit_code': 0, 'mechanically_complete': True, 'handoff_blocked': False}, 'assignment_check': {'exit_code': 0, 'mechanically_complete': True, 'handoff_blocked': False}, 'source_identity_recheck': {'status': 'passed', 'bindings_checked': len(checked), 'paths': checked}, 'input_snapshot_matches_designated_source': True, 'verbatim_request_matches': True, 'planned_output_absent': True, 'workers_dispatched': False, 'writer_usability_trial': 'not_run', 'scientific_evaluation': 'not_run', 'originals_or_remote_sources_verified': False}
save(tp + '/handoff-check.json', check)
with (root / 'work/execution-log.md').open('a', encoding='utf-8') as f:
    f.write('\n## Handoff verification and completion\n\n')
    f.write('- Ran the supplied assignment.py build and then check against writer-v1 with `--workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace` (the whole workspace). Both exited 0, mechanically complete true, handoff blocked false; scientific sufficiency not assessed, remote availability not checked. Read the generated brief in full.\n')
    f.write('- Created preparation.md, size-observations.json, and handoff-check.json. Rechecked all 30 source bindings against actual canonical text hashes, verified request identity and input binding, and confirmed no candidate output or worker execution. Set writer readiness to prepared; task stays preparing. Evaluation is blocked/not configured for its listed future dependencies.\n')
    f.write('- Reported linked-file/brief/management sizes separately from unavailable actual-read and token measurements. Final source selection and context sufficiency are the preparing agent\'s judgment, not an independently monitored access audit, writer trial, evaluation, or author acceptance.\n')
    f.write('- No consequential author question remains for preparation. Limitations: absent original scientific documents, absent original conversation, no newly verified literature or figures, and no fixed candidate/profile for evaluation. Stopped after preparation without dispatch, manuscript editing, or evaluation.\n')
print(json.dumps({'source_bindings_rechecked': len(checked), 'writer_packet': 'prepared', 'linked_characters': linked_chars, 'brief_characters': counts['generated_brief']['characters'], 'candidate_output_created': False}, indent=2))
