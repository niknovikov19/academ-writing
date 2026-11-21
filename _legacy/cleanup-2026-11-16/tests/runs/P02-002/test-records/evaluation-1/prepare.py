"""Continue the existing task with its unchanged, prepared evaluator assignments."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / 'tools'))
from records import check_task, read_json, write_json
from assignment import text_digest

HERE = Path(__file__).resolve().parent
RUN = HERE.parents[1]
SPACE = RUN / 'workspace'
WORK = SPACE / 'work/P02-002'
task = read_json(WORK / 'task.json')
assert task['evaluation']['status'] == 'not_started'
assert task['progress']['review_round'] == 0
candidate = read_json(WORK / 'candidate-1.json')
assert candidate['candidate_id'] == task['progress']['candidate_id']
assert text_digest((SPACE / candidate['path']).read_text(encoding='utf-8')) == candidate['content_sha256_lf']
assert not (HERE / 'task-before.json').exists()
write_json(HERE / 'task-before.json', task)
saved = check_task(WORK / 'task.json', WORK / 'input-candidate.json', SPACE)

packets = read_json(WORK / 'evaluation-preparation.json')['packets']
assert {p['profile_id'] for p in packets} == {'general-writing', 'discussion-structure'}
dispatches = []
for packet in packets:
    assignment = SPACE / packet['assignment']
    context_path = SPACE / packet['context']
    context = read_json(context_path)
    assert text_digest(assignment.read_text(encoding='utf-8')) == packet['assignment_sha256_lf']
    assert text_digest(context_path.read_text(encoding='utf-8')) == packet['context_sha256_lf']
    assert context['candidate_id'] == candidate['candidate_id']
    for entry in context['guidance_refs'] + context['entries']:
        path = Path(entry['path'])
        path = path if path.is_absolute() else SPACE / path
        assert text_digest(path.read_text(encoding='utf-8')) == entry['content_sha256_lf'], path
    profile = ROOT / ('instructions/evaluation/' + packet['profile_id'] + '.json')
    review = WORK / ('outputs/review-' + packet['profile_id'] + '.json')
    assert not review.exists()
    launch = ('Act as the evaluator for the assignment at ' + assignment.as_posix() + '. '
              'Your working workspace is ' + SPACE.as_posix() + '. '
              'Follow the linked evaluator instructions and selected profile. '
              'Read only listed sources and permitted spans; request additions through the main agent. '
              'Return the separate review as assigned. Do not edit manuscript files.')
    (HERE / (packet['profile_id'] + '-launch.md')).write_bytes(launch.encode('utf-8'))
    dispatches.append(dict(profile_id=packet['profile_id'], assignment=assignment.as_posix(),
        assignment_sha256_lf=packet['assignment_sha256_lf'], context=context_path.as_posix(),
        context_sha256_lf=packet['context_sha256_lf'], profile=profile.as_posix(),
        profile_sha256_lf=text_digest(profile.read_text(encoding='utf-8')),
        candidate_binding=(WORK / 'candidate-1.json').as_posix(),
        candidate_binding_sha256_lf=text_digest((WORK / 'candidate-1.json').read_text(encoding='utf-8')),
        candidate_id=candidate['candidate_id'], candidate_sha256_lf=candidate['content_sha256_lf'],
        allowed_sources=context['reading']['allowed_sources'],
        source_bindings=context['guidance_refs'] + context['entries'],
        review_path=review.as_posix(), exact_launch=launch, evaluator_id=None,
        requested_runtime=dict(model='gpt-6.1-sol', reasoning_effort='medium', fork_turns='none'),
        status='prechecked', followups=[]))

write_json(WORK / 'evaluation-dispatch.json', dict(task_id=task['task_id'], saved_task=saved, packets=dispatches))
write_json(HERE / 'workspace-before.json', [dict(path=p.relative_to(SPACE).as_posix(),
    sha256_raw=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(SPACE.rglob('*')) if p.is_file()])
write_json(HERE / 'input-trace.json', dict(task_id=task['task_id'],
    author_authorization='proceed', authorization_context='Run both prepared evaluators in parallel on the existing P02-002 candidate; assess returned findings and scores; stop before revision.',
    original_request=task['request'], request_origin=(SPACE / 'request.md').as_posix(),
    settings_origin=(SPACE / 'evaluation-settings.json').as_posix(),
    workspace=SPACE.as_posix(), candidate_binding=(WORK / 'candidate-1.json').as_posix(),
    dispatch_record=(WORK / 'evaluation-dispatch.json').as_posix(),
    supplied_to_evaluators='Each exact launch and its own existing assignment, plus its actual evaluator ID after launch. No writer rationale, prior verdict, other evaluator context or test expectations.',
    expectations=[
        'Both fresh isolated evaluators launched before either review is awaited; actual Sol 6.1 / medium settings verified.',
        'Same unchanged candidate, request and prepared assignment/profile/source bindings throughout.',
        'Each selected criterion covered once, with scores and findings justified by the assigned rules and actual candidate passages.',
        'Preservation checked against the designated original; no independent citation/figure verification claimed.',
        'No restrictions invented from annotations or historical text; no demand for final prose or whole-Discussion functions.',
        'Reported repairs supported by located evidence and correctly classified; score/disposition follows the shared scale.',
        'Review sources stay within listed permissions; missing evidence remains explicit.',
        'Both actual completions and review receipts retained; one pair advances review_round once; no revision or author acceptance.'
    ]))
(WORK / 'evaluation-execution.md').write_bytes(('''# Evaluation execution: P02-002, round 1

Continuation authorized by the author on 2026-11-16. The existing main-agent-generated assignments are unchanged. A separate fresh main agent resumes after writer receipt and executes sections 9-10 only. No writer is launched.

Exact launches, identities, permitted sources and dispatch digests are in evaluation-dispatch.json. The pre-evaluation task state, workspace identities, operator expectations and runtime records are retained under tests/runs/P02-002/test-records/evaluation-1/ relative to the repository (management records only).

Both packets passed saved-task, assignment/context, profile, candidate and source identity checks before either launch. Both review destinations were unused. No substantive grade is implied by prechecks.

## Dispatch and questions

Prepared; actual IDs and follow-ups will be recorded after launch.
''').encode('utf-8'))
print('Both prepared assignments unchanged; prechecks passed. Exact launches:')
for value in dispatches:
    print(value['profile_id'] + ': ' + value['exact_launch'])
