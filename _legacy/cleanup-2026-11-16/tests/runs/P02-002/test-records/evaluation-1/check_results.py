"""Independent receipt and state checks; no substantive grading or worker writes."""
from pathlib import Path
import copy
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / 'tools'))
from records import check_task, read_json, write_json
from assignment import text_digest
from review import check_review

HERE = Path(__file__).resolve().parent
SPACE = HERE.parents[1] / 'workspace'
WORK = SPACE / 'work/P02-002'
before = read_json(HERE / 'task-before.json')
task = read_json(WORK / 'task.json')
dispatch = read_json(WORK / 'evaluation-dispatch.json')
runtime = read_json(HERE / 'runtime-summary.json')
candidate = read_json(WORK / 'candidate-1.json')
changed = [row['path'] for row in read_json(HERE / 'workspace-before.json')
           if hashlib.sha256((SPACE / row['path']).read_bytes()).hexdigest() != row['sha256_raw']]
expected_changes = {'work/P02-002/task.json', 'work/P02-002/evaluation-dispatch.json'}
receipts = []
for packet in dispatch['packets']:
    pid = packet['profile_id']
    review = WORK / ('outputs/review-general-writing.json' if pid == 'general-writing'
                     else 'outputs/review-discussion-structure-corrected-1.json')
    result = check_review(review, WORK / 'candidate-1.json', packet['profile'],
                          packet['context'], SPACE, packet['evaluator_id'])
    for key in ('assignment', 'context', 'profile', 'candidate_binding'):
        assert text_digest(Path(packet[key]).read_text(encoding='utf-8')) == packet[key + '_sha256_lf']
    context = read_json(packet['context'])
    assert packet['allowed_sources'] == context['reading']['allowed_sources']
    data = read_json(review)
    receipts.append(dict(profile=pid, review_path=review.as_posix(), result=result,
                         scores=data['scores'], findings=data['findings']))

first = read_json(WORK / 'outputs/review-discussion-structure.json')
corrected = read_json(WORK / 'outputs/review-discussion-structure-corrected-1.json')
normalized = copy.deepcopy(first)
for source in normalized['sources_used']:
    if source['source_id'] == 'review-contract':
        source['span'] = '## Review section only; from ## Review through EOF'
correction_only = normalized == corrected and first != corrected
launches = runtime['main']['spawn_calls']
settings_ok = set(runtime) == {'main', 'general_writing', 'discussion_structure'} and all(
    value['runtime_settings'] and all(s['model'] == 'gpt-6.1-sol' and s['effort'] == 'medium'
                                      for s in value['runtime_settings']) for value in runtime.values())
isolated_pair = len(launches) == 2 and all(
    item['arguments'].get('fork_turns') == 'none'
    and item['arguments'].get('task_name') in ('general_writing', 'discussion_structure')
    for item in launches)
completions = []
for role in ('general_writing', 'discussion_structure'):
    for item in read_json(HERE / (role + '-runtime.json'))['items']:
        payload = item['payload']
        if payload['type'] == 'message' and (payload.get('phase') or payload.get('channel')) in ('final', 'final_answer'):
            completions.append(item['timestamp'])
parallel = isolated_pair and bool(completions) and launches[-1]['timestamp'] < min(completions)
checks = dict(
    basis='Exact original author request, evaluation settings, unchanged prepared assignments and prelaunch expectations in input-trace.json.',
    saved_task=check_task(WORK / 'task.json', WORK / 'input-candidate.json', SPACE),
    receipts=receipts,
    actual_runtime_settings_valid=settings_ok,
    exactly_two_isolated_evaluators_no_writer=isolated_pair,
    both_launched_before_first_completion=parallel,
    no_worker_replacement=all(not runtime[r]['spawn_calls'] for r in ('general_writing', 'discussion_structure')),
    changed_existing_workspace_files=changed,
    only_expected_existing_files_changed=set(changed) <= expected_changes,
    candidate_unchanged=task['progress']['candidate_id'] == before['progress']['candidate_id']
        and text_digest((SPACE / candidate['path']).read_text(encoding='utf-8')) == candidate['content_sha256_lf'],
    request_unchanged=task['request'] == before['request'],
    writer_identity_unchanged=task['progress']['writer_id'] == before['progress']['writer_id'],
    one_review_round_no_revision=task['progress']['review_round'] == before['progress']['review_round'] + 1
        and task['progress']['revisions'] == before['progress']['revisions'] == 0
        and task['progress']['writer_resets'] == before['progress']['writer_resets'] == 0,
    state_valid=task['status'] == 'review received' and task['evaluation']['status'] == 'satisfactory'
        and candidate['author_status'] == 'unreviewed',
    correction_changed_only_contract_span_label=correction_only,
    substantive_assessment='Manual; see assessment.md. Receipt checks do not establish sound scientific judgment or defect-detection sensitivity.')
write_json(HERE / 'checks.json', checks)
false_flags = [k for k,v in checks.items() if v is False]
assert not false_flags, false_flags
print('Independent checks passed: 2 reviews; parallel isolated evaluators; unchanged candidate/assignments/sources; one round, no revision.')
