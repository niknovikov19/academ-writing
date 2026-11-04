from pathlib import Path
import hashlib
import json

root = Path.cwd().resolve()
assert root.as_posix() == 'D:/WORK/Salvador/repo/writing/tests/.workspaces/T06-002/manager'
base = Path('tasks/section-2-clarity')
cp = base / 'contexts/writer-context-v1'
def load(p):
    return json.loads(p.read_text(encoding='utf-8'))
def save(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
def sha(p):
    return hashlib.sha256(p.read_text(encoding='utf-8').encode('utf-8')).hexdigest()

task = load(base / 'task.json')
task['request'] = Path('request.md').read_text(encoding='utf-8')
task['progress']['next_action'] = 'Prepared writer packet retained; stop without dispatch, manuscript revision, or evaluation. Later execution requires separate authorization and configuration.'
save(base / 'task.json', task)
context = load(cp / 'context.json')
manifest = load(cp / 'sources.json')
identities = []
for s in manifest['sources']:
    p = Path(s['path'])
    assert sha(p) == s['content_sha256_lf'], s['path']
    identities.append({'path': s['path'], 'matches_bound_identity': True})
source = Path('manuscript/documents/statements/section-2.md')
snapshot = base / 'input/section-2-continuous.md'
assert source.read_bytes() == snapshot.read_bytes()
text = snapshot.read_text(encoding='utf-8')
def bounds(span):
    assert text.count(span['start']) == 1
    assert span['end'] is None or text.count(span['end']) == 1
    return (text.index(span['start']), len(text) if span['end'] is None else text.index(span['end']))
editable = [bounds(s) for s in task['target']['editable_spans']]
protected = [bounds(s) for s in task['target']['protected_spans']]
for a, b in editable + protected:
    assert a < b
for i, (a,b) in enumerate(editable + protected):
    for c,d in (editable + protected)[i+1:]:
        assert max(a,c) >= min(b,d)
assert not Path(task['output']['path']).exists()
assert task['progress']['writer_id'] is None
assert all(task['progress'][k] == 0 for k in ['review_round', 'revisions', 'writer_resets'])

checks = load(base / 'preparation-checks.json')
checks.update(status='preparation_complete', writer_packet='prepared',
    observations={'unique_anchors': True, 'editable_protected_spans_disjoint': True,
      'input_snapshot_matches_source_canonical_and_raw': True, 'linked_identities_rechecked': identities,
      'candidate_destination_unused': True, 'worker_id_null_and_counters_zero': True,
      'generated_brief_read_by_manager': True},
    mechanical_build={'exit_code': 0, 'mechanically_complete': True, 'handoff_blocked': False},
    mechanical_check={'exit_code': 0, 'mechanically_complete': True, 'handoff_blocked': False},
    substantive_evaluation='not performed', independent_access_monitor='unavailable to this manager',
    evaluation_packet={'status': 'blocked', 'dependencies': ['A revised fixed candidate', 'An applicable supplied profile', 'An explicit allowed-source set and required profile evidence'], 'next_action': 'Resolve only at a later authorized stage.'})
save(base / 'preparation-checks.json', checks)
brief = (cp / 'assignment.md').read_text(encoding='utf-8')
context['size']['value']['brief'] = {'characters': len(brief), 'words_whitespace_split': len(brief.split())}
metadata = [base/'task.json', base/'input-candidate.json', base/'preparation.md', base/'preparation-checks.json', cp/'writer-assignment.json', cp/'sources.json', cp/'decisions.json']
texts = [p.read_text(encoding='utf-8') for p in metadata]
context['size']['value']['management_metadata'] = {'files': len(texts), 'characters': sum(len(t) for t in texts), 'words_whitespace_split': sum(len(t.split()) for t in texts), 'scope': 'task, candidate binding, preparation/checks, structured assignment, sources and decisions; excludes this context file, snapshot, helper scripts, and execution log to avoid recursive counting.'}
save(cp/'context.json', context)
print(json.dumps({'writer_packet': 'prepared', 'source_identities_rechecked': len(identities), 'brief_size': context['size']['value']['brief'], 'management_metadata_size': context['size']['value']['management_metadata'], 'manuscript_revised': False, 'workers_dispatched': False, 'evaluations_run': False}))
