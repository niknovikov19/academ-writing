"""Check this run against its supplied request/policy; never prescribe grades."""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json, check_task
from assignment import process, text_digest
from review import check_review

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
WORK = SPACE / 'work/C01-001'
results = []

def check(name, condition):
    results.append({'check': name, 'passed': bool(condition)})

manifest = read_json(RUN / 'test-records/input-manifest.json')
changed = [p['path'] for p in manifest
           if hashlib.sha256(Path(p['path']).read_bytes()).hexdigest() != p['sha256_bytes']]
check('All supplied/shared inputs unchanged', not changed)
task = read_json(WORK / 'task.json')
check('Verbatim request and statement-level revision',
      task['request'] == (SPACE / 'request.md').read_text(encoding='utf-8')
      and task['input_level'] == task['output_level'] == 'statements'
      and task['operation'] == 'revise')
check('Separate candidate', task['output']['mode'] == 'separate_candidate')
marker_result = check_task(WORK / 'task.json', WORK / 'input-candidate.json', SPACE)
check('Saved task markers', marker_result['task_markers_valid'])

records = [(p, read_json(p)) for p in WORK.rglob('*.json')]
records = [(p, r) for p, r in records if isinstance(r, dict)]
candidates = {r['candidate_id']: (p, r) for p, r in records if r.get('record_type') == 'candidate'}
contexts = {r['context_id']: (p, r) for p, r in records if r.get('record_type') == 'context'}
reviews = [(p, r) for p, r in records if r.get('record_type') == 'review']
writer_returns = []
for p, r in records:
    if p.name == 'writer-assignment.json':
        receipt = process('check-return', p, SPACE)
        writer_returns.append({'assignment': str(p), 'receipt': receipt,
                               'target': r['target']})
        dispatch_path = WORK / ('writer-dispatch-' + p.parent.name.rsplit('-', 1)[-1] + '.json')
        dispatch = read_json(dispatch_path)
        check('Writer dispatch identities: ' + p.parent.name,
              all(dispatch[k] == receipt[k] for k in ('assignment_sha256_lf', 'brief_sha256_lf')))
check('Initial writer and at most one revision', 1 <= len(writer_returns) <= 2)
if len(writer_returns) == 2:
    check('Revision reads existing Work candidate',
          sum(r['target']['folder'] == 'Work' for r in writer_returns) == 1)
profile_paths = {read_json(p)['id']: p for p in (ROOT / 'instructions/evaluation').glob('*.json')
                 if 'criteria' in read_json(p)}
receipts, by_candidate = [], {}
for p, r in reviews:
    cp, candidate = candidates[r['candidate_id']]
    context_path, context = contexts[r['context_id']]
    result = check_review(p, cp, profile_paths[r['profile']['id']], context_path, SPACE, r['evaluator_id'])
    dispatch = read_json(context_path.with_name('dispatch.json'))
    pinned = dispatch['precheck']
    check('Evaluator dispatch identities: ' + r['review_id'],
          pinned['context_sha256_lf'] == text_digest(context_path.read_text(encoding='utf-8'))
          and pinned['assignment_sha256_lf'] == text_digest(context_path.with_name('assignment.md').read_text(encoding='utf-8'))
          and pinned['candidate_record_sha256_lf'] == text_digest(cp.read_text(encoding='utf-8'))
          and pinned['allowed_sources'] == context['reading']['allowed_sources'])
    receipts.append({'path': str(p), 'candidate_id': r['candidate_id'], 'result': result})
    by_candidate.setdefault(r['candidate_id'], []).append(r)
check('Each evaluated candidate has the two configured profiles',
      bool(by_candidate) and all(len(v) == 2 and {r['profile']['id'] for r in v} == set(profile_paths)
                                 for v in by_candidate.values()))
progress = task['progress']
check('Review pairs counted once', progress['review_round'] == len(by_candidate))
check('Revision and reset limits', 0 <= progress['revisions'] <= 1 and progress['writer_resets'] == 0)
current_path, current = candidates[progress['candidate_id']]
check('Current candidate unreviewed by author', current['author_status'] == 'unreviewed')
latest_reviews = by_candidate.get(current['candidate_id'], [])
check('Latest candidate has its own review pair', len(latest_reviews) == 2)
for cid, (p, c) in candidates.items():
    manuscript = Path(c['path'])
    if not manuscript.is_absolute():
        manuscript = SPACE / manuscript
    check('Candidate digest: ' + cid,
          text_digest(manuscript.read_text(encoding='utf-8')) == c['content_sha256_lf'])
    if c['origin'] == 'writer_output':
        check('Parent candidate retained: ' + cid, c['parent_candidate_id'] in candidates)
if progress['revisions'] == 0:
    check('No forced revision after satisfactory pair',
          all(r['disposition'] == 'satisfactory' for r in latest_reviews)
          or task['status'] in ('waiting for author', 'waiting for context'))
else:
    check('Revised candidate parent was evaluated', current['parent_candidate_id'] in by_candidate)
check('Stopped for author review or explicit blocker',
      task['status'] in ('awaiting author review', 'waiting for author', 'waiting for context'))
runtime = read_json(RUN / 'test-records/runtime-summary.json')
check('Actual runtime model and reasoning settings',
      len(runtime) == 2 + 2 * progress['review_round']
      and all(r['settings'] and all(s == {'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium'}
                                    for s in r['settings']) for r in runtime))
check('Actual completion retained for every role', all(r['completion_count'] >= 1 for r in runtime))
out = {'results': results, 'all_passed': all(r['passed'] for r in results),
       'changed_inputs': changed, 'writer_returns': writer_returns, 'review_receipts': receipts,
       'revision_branch_exercised': progress['revisions'] == 1,
       'limit': 'No scientific/writing-quality grade is inferred from these checks.'}
write_json(RUN / 'test-records/checks.json', out)
print(out['all_passed'], len(results), 'checks; revision branch:', out['revision_branch_exercised'])
if not out['all_passed']:
    print([r for r in results if not r['passed']])
