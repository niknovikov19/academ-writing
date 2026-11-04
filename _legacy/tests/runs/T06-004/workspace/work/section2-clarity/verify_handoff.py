from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parents[2]
base = root / 'work/section2-clarity'
ctx = base / 'contexts/writer-v1'

def read(path):
    return path.read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')

def sha(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

manifest = json.loads(read(ctx / 'sources.json'))
for source in manifest['sources']:
    path = (root / source['path']).resolve()
    assert root.resolve() in path.parents
    assert sha(path) == source['content_sha256_lf'], source['id']
task = json.loads(read(base / 'task.json'))
candidate = json.loads(read(base / 'input-candidate.json'))
text = read(root / candidate['source_path'])
assert sha(root / candidate['path']) == sha(root / candidate['source_path']) == candidate['content_sha256_lf']
def interval(span):
    assert text.count(span['start']) == 1
    if span['end'] is not None:
        assert text.count(span['end']) == 1
    start = text.index(span['start'])
    end = len(text) if span['end'] is None else text.index(span['end'])
    assert start < end
    return start, end
editable = [interval(s) for s in task['target']['editable_spans']]
protected = [interval(s) for s in task['target']['protected_spans']]
for i, left in enumerate(editable):
    for right in editable[i + 1:] + protected:
        assert left[1] <= right[0] or right[1] <= left[0]
assert not (root / task['output']['path']).exists()
assert (base / 'outputs').is_dir()
assert task['progress']['writer_id'] is None
assert all(task['progress'][key] == 0 for key in ['review_round', 'revisions', 'writer_resets'])

def counts(paths):
    return {'files': len(paths), 'characters_lf': sum(len(read(p)) for p in paths),
            'whitespace_words': sum(len(read(p).split()) for p in paths)}
metadata = [base / 'task.json', base / 'input-candidate.json', base / 'preparation-checks.json',
            base / 'preparation.md', ctx / 'writer-assignment.json', ctx / 'context.json',
            ctx / 'sources.json', ctx / 'decisions.json']
result = {'packet_status': 'prepared', 'manifest_entries_rechecked': len(manifest['sources']),
          'all_linked_identities_unchanged': True, 'span_uniqueness_and_disjointness': 'passed',
          'snapshot_identity': 'passed', 'planned_candidate_absent': True, 'writer_id': None,
          'worker_or_evaluator_executed': False,
          'execution_claim_basis': 'Manager self-report plus retained null task IDs/counters; no independent access monitor.',
          'assignment_build': {'exit_code_observed': 0, 'mechanically_complete': True, 'handoff_blocked': False},
          'assignment_check': {'exit_code_observed': 0, 'mechanically_complete': True, 'handoff_blocked': False},
          'scientific_sufficiency_from_checker': 'not assessed', 'remote_source_availability_from_checker': 'not checked',
          'sizes': {'method': 'Unicode characters after LF normalization; whitespace-delimited words.',
                    'generated_writer_brief': counts([ctx / 'assignment.md']),
                    'management_records_excluding_this_verification': counts(metadata),
                    'manager_actual_read_aggregate': None, 'writer_actual_reads': None, 'exact_tokens': None}}
(base / 'handoff-verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
