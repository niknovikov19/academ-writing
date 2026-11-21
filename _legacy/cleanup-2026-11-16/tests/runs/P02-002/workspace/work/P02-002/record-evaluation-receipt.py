import sys
from pathlib import Path
sys.path.insert(0, 'D:/WORK/Salvador/repo/writing/tools')
from records import read_json, write_json, check_task
from assignment import text_digest
work = Path(__file__).resolve().parent
workspace = work.parent.parent
workflow = 'D:/WORK/Salvador/repo/writing'
dispatch = read_json(work/'evaluation-dispatch.json')
messages = {
    'general-writing': 'Created [review-general-writing.json](/D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/outputs/review-general-writing.json).\n\nDisposition: satisfactory. G1–G4 each score 2; no required repairs identified.\n\nAssessment covers preservation and supplied manuscript context. Independent citation verification was excluded; figure checks relied on derived Results descriptions.',
    'discussion-structure': 'Created [review-discussion-structure.json](/D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/outputs/review-discussion-structure.json).\n\nDisposition: `satisfactory`; D1–D4 each scored 2, with no required repairs. Citation verification was excluded; figure checks used supplied Results text and descriptions.',
    'corrected': 'Corrected return: [review-discussion-structure-corrected-1.json](/D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/outputs/review-discussion-structure-corrected-1.json).\n\nThe exact permitted span label now matches the section actually consulted. Original review and substantive judgment remain unchanged.'
}
correction_message = 'Receipt check of your original review failed: Unlisted, duplicate or out-of-span consulted source. The review-contract sources_used span is `## Review through EOF`; the permitted label in your assignment is `## Review section only; from ## Review through EOF`. Please check that the report accurately describes your actual consulted span and correct the receipt field using the exact permitted label if appropriate. Preserve your first review unchanged. Save a separate corrected return at D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/outputs/review-discussion-structure-corrected-1.json and return its path. Do not change your substantive judgment to satisfy receipt.'
records = []
for packet in dispatch['packets']:
    profile = packet['profile_id']
    paths = [packet['review_path']]
    if profile == 'discussion-structure':
        paths.append(str(work/'outputs/review-discussion-structure-corrected-1.json'))
        packet['followups'].append({'message': correction_message, 'basis': 'Original receipt failed exact source-span label check; same evaluator, new output path, no preferred judgment supplied'})
    attempts = []
    for index, path in enumerate(paths):
        review = read_json(path)
        digest = text_digest(Path(path).read_text(encoding='utf-8'))
        valid = profile != 'discussion-structure' or index == 1
        result = {'receipt_valid': True, 'review_id': review['review_id'], 'disposition': review['disposition'], 'review_sha256_lf': digest, 'checks': 'identity, coverage and score consistency only; not scientific/writing quality or an access audit'} if valid else {'receipt_valid': False, 'error': 'Unlisted, duplicate or out-of-span consulted source'}
        command = f'python tools/review.py {Path(path).relative_to(Path(workflow)).as_posix()} --candidate tests/runs/P02-002/workspace/work/P02-002/candidate-1.json --profile instructions/evaluation/{profile}.json --context tests/runs/P02-002/workspace/work/P02-002/contexts/evaluation-{profile}-v1/context.json --workspace tests/runs/P02-002/workspace --evaluator {packet["evaluator_id"]}'
        attempts.append({'path': path, 'review_sha256_lf': digest, 'completion_message': messages['corrected' if index else profile], 'command': command, 'command_workdir': workflow, 'result': result})
    accepted = read_json(paths[-1])
    packet['status'] = 'received'
    records.append({'profile_id': profile, 'evaluator_id': packet['evaluator_id'], 'attempts': attempts, 'accepted_path': paths[-1], 'accepted_sha256_lf': attempts[-1]['review_sha256_lf'], 'disposition': accepted['disposition'], 'scores': {item['criterion_id']: item['value'] for item in accepted['scores']}, 'unresolved_issues': []})
original = read_json(paths[0])
corrected = read_json(paths[1])
original['sources_used'][5]['span'] = corrected['sources_used'][5]['span']
assert original == corrected, 'Unexpected substantive correction'
receipt = {'task_id': 'P02-002', 'candidate_id': 'P02-002-candidate-1', 'round': 1, 'reviews': records, 'pair_status': 'satisfactory', 'independent_main_assessment': 'Both reviews cover their four assigned criteria exactly once with substantive, passage-specific rationales and no findings, required repairs or evidence gaps within the authorized preservation/context scope. Their reasons align with the original request and current Section 2 planning-note contract: preserve grouping and scientific qualifications at statement level; no demand for polished prose or whole-Discussion functions. No repair-authority question, duplicate finding or consequential scientific disagreement was raised. No independent substantive regrading was substituted. Source reports stay within the pinned allowed sets after the Discussion label correction; this is not an access audit.', 'limits': ['Independent citation verification excluded by author', 'Original figures unavailable; checks rely on derived Results text and figure descriptions', 'Satisfactory within assigned scope does not establish independent scientific correctness, publication readiness or author acceptance'], 'receipt_problems': ['Discussion original source-span label did not exactly match allowed label; same evaluator supplied separate corrected return; original retained; substantive fields unchanged'], 'command_recoveries': ['Initial read-only path errors for workspace/task.json and Work/request.md recovered by reading Work/task.json and workspace/request.md', 'git diff --no-index returned 1 because the two receipt files differ by the span label; this is expected diff status, not a failed receipt check']}
write_json(work/'evaluation-receipts.json', receipt)
write_json(work/'evaluation-dispatch.json', dispatch)
task = read_json(work/'task.json')
assert task['progress']['review_round'] == 0 and task['evaluation']['status'] == 'in_progress'
assert task['progress']['candidate_id'] == 'P02-002-candidate-1'
assert task['progress']['revisions'] == task['progress']['writer_resets'] == 0
assert read_json(work/'candidate-1.json')['author_status'] == 'unreviewed'
task['status'] = 'review received'
task['evaluation']['status'] = 'satisfactory'
task['progress']['review_round'] += 1
task['progress']['next_action'] = 'Stop after this received evaluation pair. Await author review of candidate and review rationales; no revision loop or final manuscript placement authorized.'
write_json(work/'task.json', task)
result = check_task(work/'task.json', work/'input-candidate.json', workspace)
write_json(work/'evaluation-receipt-task-check.json', result)
with (work/'evaluation-execution.md').open('a', encoding='utf-8') as output:
    output.write('\n## Section 10 receipt — one pair\n\n')
    for record in records:
        output.write('### ' + record['profile_id'] + '\n\n')
        for attempt in record['attempts']:
            output.write('Actual completion message:\n\n' + attempt['completion_message'] + '\n\nReview: `' + attempt['path'] + '`; canonical digest `' + attempt['review_sha256_lf'] + '`.\n\nCommand from Workflow root:\n\n```powershell\n' + attempt['command'] + '\n```\n\nResult: `' + str(attempt['result']) + '`.\n\n')
        if record['profile_id'] == 'discussion-structure':
            output.write('Exact same-evaluator correction follow-up:\n\n' + correction_message + '\n\nOnly the reported source-span label changed; a file comparison confirmed all substantive fields unchanged. Original preserved.\n\n')
    output.write('### Main-agent receipt assessment\n\n' + receipt['independent_main_assessment'] + '\n\nDispatched assignment/context/profile/source/candidate identities and exact allowed sets were rechecked before each receipt; see evaluation-receipt-identity-check-1.json through -3.json. Saved-task checks passed for all four spans before acceptance and after the final saved update. See evaluation-receipts.json for immutable review bindings and limitations. No manuscript, original, shared source, prepared assignment or context was changed.\n\nPair: satisfactory. G1=2, G2=2, G3=2, G4=2; D1=2, D2=2, D3=2, D4=2. No required repair findings; no scores averaged. Task is review received, evaluation satisfactory, review_round 1. Candidate identity and author_status unreviewed, writer identity, revisions 0 and writer_resets 0 are unchanged. This is not author acceptance. Stop here pending author review; no revision or final placement.\n\nAdditional command recovery: git diff --no-index returned status 1 for the expected one-line source-span correction. Both receipt checks themselves returned their explicit results recorded above.\n')
print(result)
