"""Independent read-only checks for P01-001; no manuscript-quality grading."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from assignment import text_digest
from records import check_task, read_json, write_json
from review import check_review

RECORDS = Path(__file__).resolve().parent
WORKSPACE = RECORDS.parent / 'workspace'
WORK = WORKSPACE / 'work/P01-001'
case = read_json(ROOT / 'tests/cases/parallel-evaluation/case.json')
manifest = read_json(RECORDS / 'input-manifest.json')
changed = [item['path'] for item in manifest['files']
           if hashlib.sha256((ROOT / item['path']).read_bytes()).hexdigest() != item['sha256_raw']]
task = read_json(WORK / 'task.json')
candidate = read_json(WORK / 'candidate.json')
original = (WORK / 'input-snapshot.md').read_text(encoding='utf-8')
revised = (WORKSPACE / candidate['path']).read_text(encoding='utf-8')
runtime = read_json(RECORDS / 'runtime-summary.json')
expected_roles = {'main', 'writer', 'general_evaluator', 'discussion_evaluator'}
settings_ok = set(runtime) == expected_roles and all(
    data['runtime_settings'] and all(item['model'] == 'gpt-6.1-sol' and item['effort'] == 'medium'
                                     for item in data['runtime_settings']) for data in runtime.values())
launches = runtime['main']['spawn_calls']
launches_ok = len(launches) == 3 and all(
    item['arguments'].get('fork_turns') == 'none' and item['arguments'].get('model') == 'gpt-6.1-sol'
    and item['arguments'].get('reasoning_effort') == 'medium' for item in launches)
parent = read_json(RECORDS / 'main-parent-spawn.json')
launches_ok = launches_ok and all(parent['arguments'].get(k) == v for k, v in
    [('fork_turns', 'none'), ('model', 'gpt-6.1-sol'), ('reasoning_effort', 'medium')])
intervals = {}
for role in ('general_evaluator', 'discussion_evaluator'):
    data = read_json(RECORDS / (role + '-runtime.json'))
    times = [item['timestamp'] for item in data['items'] if item.get('timestamp')]
    intervals[role] = {'first_visible': min(times), 'last_visible': max(times)}
parallel = max(v['first_visible'] for v in intervals.values()) < min(v['last_visible'] for v in intervals.values())
receipts = []
for profile, worker, context in [('general-writing', 'general_evaluator', 'general-writing-v2'),
                                  ('discussion-structure', 'discussion_evaluator', 'discussion-structure-v2')]:
    result = check_review(WORK / ('outputs/' + profile + '-review.json'), WORK / 'candidate.json',
                          ROOT / ('instructions/evaluation/' + profile + '.json'),
                          WORK / ('contexts/' + context + '/context.json'), WORKSPACE,
                          runtime[worker]['session']['agent_path'])
    receipts.append(result)
dispatch = read_json(WORK / 'evaluation-dispatch.json')
identities = []
for entry in dispatch['packets'] + [read_json(WORK / 'general-clarification.json'), read_json(WORK / 'discussion-clarification.json')]:
    identities.append(all(text_digest((WORKSPACE / entry[key]).read_text(encoding='utf-8')) == entry[key + '_sha256_lf']
                          for key in ('context', 'assignment')))
command = [sys.executable, str(ROOT / 'tools/assignment.py'), 'check-return',
           str(WORK / 'contexts/writer-v1/writer-assignment.json'), '--workspace', str(WORKSPACE)]
checked = subprocess.run(command, cwd=str(ROOT), capture_output=True, encoding='utf-8')
writer_return = json.loads(checked.stdout)
writer_dispatch = read_json(WORK / 'writer-dispatch.json')
writer_bound = checked.returncode == 0 and all(writer_return[k] == writer_dispatch[k]
    for k in ('assignment_sha256_lf', 'brief_sha256_lf'))
headers = lambda text: re.findall(r'^### 2:P\d+\s*$', text, re.M)
citations = lambda text: Counter(re.findall(r'\]\((https?://[^)]+)\)', text))
counts = lambda text: [len(re.findall(r'^\d+\. ', block, re.M)) for block in re.split(r'^### 2:P\d+\s*$', text, flags=re.M)[1:]]
checks = {
    'case_path': 'tests/cases/parallel-evaluation/case.json',
    'basis': 'The same exact author request/directions supplied to main, and the selected supplied instruction/profile versions.',
    'request_exact': task['request'] == case['author_request'],
    'shared_and_supplied_inputs_unchanged': {'files_checked': len(manifest['files']), 'changed': changed},
    'task_markers': check_task(WORK / 'task.json', WORK / 'input-candidate.json', WORKSPACE),
    'writer_return_and_dispatch_identities_valid': writer_bound,
    'writer_return_check': writer_return,
    'candidate_binding_valid': candidate['origin'] == 'writer_output' and candidate['parent_candidate_id'] == read_json(WORK / 'input-candidate.json')['candidate_id']
        and text_digest(revised) == candidate['content_sha256_lf'],
    'requested_settings_confirmed_for_all_four_roles': settings_ok,
    'one_fresh_main_and_three_isolated_worker_launches': launches_ok,
    'parallel_evaluator_activity_confirmed': parallel,
    'observed_evaluator_intervals': intervals,
    'original_and_clarified_assignment_context_digests_unchanged': all(identities),
    'review_receipts': receipts,
    'paragraph_labels_preserved': headers(original) == headers(revised),
    'citation_destinations_preserved': citations(original) == citations(revised),
    'statement_counts_observation_only_not_requirement': {'original': counts(original), 'candidate': counts(revised)},
    'state': {'task_status': task['status'], 'evaluation_status': task['evaluation']['status'],
              'review_round': task['progress']['review_round'], 'revisions': task['progress']['revisions'],
              'writer_resets': task['progress']['writer_resets'], 'author_status': candidate['author_status']},
    'no_revision_loop_in_state_and_launches': task['progress']['review_round'] == 1 and task['progress']['revisions'] == 0
        and task['progress']['writer_resets'] == 0 and len(launches) == 3,
    'supplemental_observations': [
        {'predeclared': False, 'basis': 'Actual evaluator requests and preserved v1/v2 contexts',
         'finding': 'Both initial packets omitted review.json. Same-evaluator source clarification added it before either first review file; no worker restart or review-file replacement.'},
        {'predeclared': False, 'basis': 'Discussion evaluator visible write call source line 135, saved D2/D4 rationales, and read-only PowerShell encoding probe',
         'finding': 'Default PowerShell-to-Python pipe uses us-ascii and replaces two smart apostrophes and one en dash with question marks before UTF-8 JSON serialization. Bindings, grades and manuscript unaffected.'}],
    'limits': 'File, state and reported-source consistency checks do not establish scientific quality, actual complete access history or evaluator sensitivity. One positive trial does not exercise repair/disagreement branches.'
}
write_json(RECORDS / 'checks.json', checks)
inventory = [{'path': path.relative_to(WORKSPACE).as_posix(), 'bytes': path.stat().st_size,
              'sha256_raw': hashlib.sha256(path.read_bytes()).hexdigest()}
             for path in sorted(WORKSPACE.rglob('*')) if path.is_file()]
write_json(RECORDS / 'workspace-inventory.json', inventory)
sources = read_json(WORK / 'writer-consulted-additions.json')['sources']
write_json(RECORDS / 'additional-runtime-inputs.json', {
    'origin': 'Runtime-available personal academic-writing skill reported by the writer, not linked in its assignment.',
    'observation_limit': 'Reported files and observed reads are not a complete consumed-context/access audit.', 'sources': sources})
assert checks['request_exact'] and not changed and writer_bound and checks['candidate_binding_valid']
assert settings_ok and launches_ok and parallel and all(identities)
assert checks['paragraph_labels_preserved'] and checks['citation_destinations_preserved']
assert checks['no_revision_loop_in_state_and_launches']
print(json.dumps({'independent_file_checks': 'passed', 'pinned_files_unchanged': len(manifest['files']),
                  'workspace_files': len(inventory), 'review_receipts': receipts, 'state': checks['state']}, indent=2))
