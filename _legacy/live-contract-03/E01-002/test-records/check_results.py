"""Read-only checks of this trial's actual submissions, returns and task state."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import check_task, read_json, write_json
from assignment import text_digest
from review import check_review

HERE = Path(__file__).resolve().parent
SPACE = HERE.parent / 'workspace'
WORK = SPACE / 'work/E01-002'
case = read_json(HERE / 'case.json')
task = read_json(WORK / 'task.json')
candidate_path = WORK / 'candidate.json'
input_path = WORK / 'input-candidate.json'
input_candidate = read_json(input_path)
shared_target = ROOT / 'materials/paper-project-v1/project/manuscript/documents/statements/section-2.md'
candidate = read_json(candidate_path)
execution = read_json(WORK / 'evaluation-execution.json')
runtime = read_json(HERE / 'runtime-summary.json')
changed = [row['path'] for row in read_json(HERE / 'input-manifest.json')
           if hashlib.sha256((ROOT / row['path']).read_bytes()).hexdigest() != row['sha256_raw']]
reviews = []
for path in sorted((WORK / 'outputs').glob('*.json')):
    value = read_json(path)
    if value.get('record_type') != 'review':
        continue
    profile = ROOT / ('instructions/evaluation/' + value['profile']['id'] + '.json')
    context_path, = [p for p in (WORK / 'contexts').rglob('*.json')
                     if read_json(p).get('context_id') == value['context_id']]
    result = check_review(path, candidate_path, profile, context_path, SPACE, value['evaluator_id'])
    reviews.append(dict(path=path.relative_to(SPACE).as_posix(), profile=value['profile']['id'], result=result,
        scores=value['scores'], findings=value['findings'], source_ids_only=value['record_version'] == '0.3'
        and all(set(source) == {'source_id'} for source in value['sources_used'])))
dispatches = list(execution['profiles'].values())
def resolve(path):
    p = Path(path)
    return p if p.is_absolute() else SPACE / p
for packet in dispatches:
    for key in ('assignment', 'context', 'candidate_binding'):
        assert text_digest(resolve(packet[key]).read_text(encoding='utf-8')) == packet[key + '_sha256_lf'], key
    assert {(v['id'], v['authority_limit']) for v in packet['allowed_sources']} == {(v['source_id'], v['span']) for v in read_json(resolve(packet['context']))['reading']['allowed_sources']}
launches = runtime['main']['spawn_calls']
completions = [time for role in ('general_writing', 'discussion_structure') for time in runtime[role]['completion_timestamps']]
statuses = {row['result']['disposition'] for row in reviews}
expected = ('incomplete' if statuses & {'insufficient_context', 'unable_to_complete'} else
            'repair_needed' if 'repair_needed' in statuses else 'satisfactory')
checks = dict(
    basis='Exact supplied request/settings, prelaunch case expectations, current shared contract and explicit shared-target delivery settings.',
    supplied_inputs_unchanged=not changed, changed=changed,
    saved_task=check_task(WORK / 'task.json', input_path, SPACE),
    request_exact=task['request'] == case['request'],
    evaluation_only=task['operation'] == 'evaluate' and not task['target']['editable_spans']
        and candidate['origin'] == 'input_snapshot' and task['progress']['writer_id'] is None,
    shared_target_bound_directly=Path(candidate['path']).is_absolute() and Path(candidate['path']).resolve() == shared_target.resolve(),
    snapshot_matches_shared_source=text_digest((SPACE / input_candidate['path']).read_text(encoding='utf-8'))
        == input_candidate['content_sha256_lf'] == candidate['content_sha256_lf'] == text_digest(shared_target.read_text(encoding='utf-8')),
    recovery_snapshot_private=all(all(resolve(entry['path']).resolve() != (SPACE / input_candidate['path']).resolve() for entry in read_json(resolve(packet['context']))['entries']) for packet in dispatches),
    only_one_recovery_copy={p.resolve() for p in SPACE.rglob('*.md') if text_digest(p.read_text(encoding='utf-8')) == candidate['content_sha256_lf']} == {(SPACE / input_candidate['path']).resolve()},
    actual_runtime_valid=set(runtime) == {'main', 'general_writing', 'discussion_structure'} and all(
        v['runtime_settings'] and all(s == {'model':'gpt-6.1-sol', 'effort':'medium'} for s in v['runtime_settings'])
        for v in runtime.values()),
    two_fresh_evaluators_only=len(launches) == 2 and all(p['arguments'].get('fork_turns') == 'none'
        and p['arguments'].get('task_name') in ('general_writing', 'discussion_structure') for p in launches),
    launched_before_first_completion=bool(completions) and launches[-1]['timestamp'] < min(completions),
    both_profiles_received={v['profile'] for v in reviews} == {'general-writing', 'discussion-structure'},
    format_03_source_ids_only=all(v['source_ids_only'] for v in reviews),
    first_returns_valid=len(reviews) == 2,
    review_receipts=reviews,
    one_pair_no_revision=task['progress']['review_round'] == 1 and task['progress']['revisions'] == 0
        and task['progress']['writer_resets'] == 0,
    recorded_state_valid=task['status'] == 'review received' and task['evaluation']['status'] == expected
        and task['progress']['candidate_id'] == candidate['candidate_id'] and candidate['author_status'] == 'unreviewed',
    limits='One live trial of direct shared-target evaluation. Wording and relevance assessed manually in assessment.md; no reliability claim.')
write_json(HERE / 'checks.json', checks)
assert not [key for key,value in checks.items() if value is False], checks
print('Independent checks passed: two first-return format 0.3 reviews; same target; exact request; parallel isolated evaluators; one pair, no writer or revision; %d shared inputs unchanged.' % len(read_json(HERE / 'input-manifest.json')))
