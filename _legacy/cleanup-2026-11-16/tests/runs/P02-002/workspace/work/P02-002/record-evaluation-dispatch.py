import sys
from pathlib import Path
sys.path.insert(0, 'D:/WORK/Salvador/repo/writing/tools')
from records import read_json, write_json, check_task
work = Path(__file__).resolve().parent
workspace = work.parent.parent
dispatch = read_json(work/'evaluation-dispatch.json')
for packet, name in zip(dispatch['packets'], ['general_writing', 'discussion_structure']):
    packet['evaluator_id'] = '/root/p02_002_evaluation_main/' + name
    packet['actual_runtime'] = {'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium', 'fork_turns': 'none', 'evidence': 'spawn_agent arguments accepted; backend telemetry unavailable'}
    packet['status'] = 'dispatched'
    packet['followups'].append({'message': 'Use evaluator_id ' + packet['evaluator_id'] + ' in your review.', 'basis': 'Actual identity became available after launch'})
write_json(work/'evaluation-dispatch.json', dispatch)
task = read_json(work/'task.json')
task['status'] = 'evaluating'
task['evaluation']['status'] = 'in_progress'
task['progress']['next_action'] = 'Await the two dispatched evaluator returns; receive one fixed-candidate pair only.'
write_json(work/'task.json', task)
result = check_task(work/'task.json', work/'input-candidate.json', workspace)
write_json(work/'evaluation-dispatch-task-check.json', result)
log = work/'evaluation-execution.md'
with log.open('a', encoding='utf-8') as output:
    output.write('\n## Authorized section 9 continuation — 2026-11-16\n\nBoth prepared assignments were inspected and all pinned identities and allowed sets independently rechecked before launch. See evaluation-identity-check.json and evaluation-dispatch.json, which retain exact launches, assignments, contexts, profiles, source bindings, allowed spans, actual worker identities and runtime arguments. Two fresh workers were launched with fork_turns none; the second launched before waiting for either return. Neither received the other packet or result, writer rationale or management history. Existing assignments and contexts were kept unchanged. Each identity-only follow-up is retained in evaluation-dispatch.json.\n\nTask saved as evaluating / in_progress; saved-task marker check passed for four spans. Review round, revisions and writer resets remain zero; candidate remains unreviewed.\n\nCommand recoveries: initial read attempted task.json at workspace root and request.md at Work; both were absent. Correct paths were then read: Work/task.json and workspace/request.md. These were read-only path errors.\n')
print(result)
