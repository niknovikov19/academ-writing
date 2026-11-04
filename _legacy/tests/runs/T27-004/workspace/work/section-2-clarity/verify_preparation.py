from pathlib import Path
import hashlib
import json

ws = Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-004/workspace')
work = ws/'work/section-2-clarity'
ctx = work/'contexts/writer-v1'

def read(p):
    return p.read_bytes().decode('utf-8').replace('\r\n','\n').replace('\r','\n')

def digest(p):
    return hashlib.sha256(read(p).encode('utf-8')).hexdigest()

sources = json.loads(read(work/'sources.json'))
checked = []
for source in sources['sources']:
    p = Path(source['path'])
    if not p.is_absolute():
        p = ws/p
    assert digest(p) == source['content_sha256_lf'], source['id']
    checked.append(source['id'])
snapshot = sources['snapshot']
assert (ws/snapshot['path']).read_bytes() == Path(snapshot['source_path']).read_bytes()
task = json.loads(read(work/'task.json'))
assert task['request'] == (ws/'request.md').read_bytes().decode('utf-8')
text = read(ws/snapshot['path'])
for span in task['target']['editable_spans'] + task['target']['protected_spans']:
    assert text.count(span['start']) == 1
    if span['end'] is not None:
        assert text.count(span['end']) == 1
assert not (work/'outputs/section-2-statements-candidate.md').exists()
assert task['progress']['writer_id'] is None
assert task['evaluation']['status'] == 'not_configured'

report = dict(source_bindings_rechecked=len(checked), source_ids=checked,
    exact_snapshot_bytes_match=True, exact_request_decoded_text_match=True,
    unique_management_anchors=True, candidate_output_absent=True,
    build=dict(exit_code=0,mechanically_complete=True,handoff_blocked=False),
    check=dict(exit_code=0,mechanically_complete=True,handoff_blocked=False),
    scientific_sufficiency='Manager judged selected context sufficient for clarity-only writer preparation; no scientific evaluation performed.',
    actual_assignment_and_brief_inspected=True,
    writer_packet='prepared',evaluator_packet='blocked: candidate/profile/configuration unavailable',
    monitoring='This verification is agent-run and self-reported; no independent access monitoring examined.')
(work/'preparation-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
counts = dict(brief=dict(characters=len(read(ctx/'assignment.md')),words=len(read(ctx/'assignment.md').split())),
    management=dict(method='Whole generated task, input-candidate, decisions, sources, context and structured-assignment JSON plus preparation Markdown before this validation addendum; excludes scripts, input snapshot, execution log and validation report.',characters=sum(len(read(p)) for p in [work/'task.json',work/'input-candidate.json',work/'decisions.json',work/'sources.json',ctx/'context.json',ctx/'writer-assignment.json',work/'preparation.md']),exact_tokens=None))
(work/'size-observations.json').write_text(json.dumps(counts,indent=2)+'\n',encoding='utf-8')
with (work/'preparation.md').open('a',encoding='utf-8') as f:
    f.write('''

Final validation: ran `python tools/assignment.py build work/section-2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T27-004/workspace` and the corresponding `check` command. Both exited 0, mechanically_complete=true and handoff_blocked=false; the tool explicitly did not assess scientific sufficiency or remote-source availability. Inspected the actual generated assignment.md and structured JSON: the final references match the selection described above; no management inventory is part of default writer reading. Agent-run verification rechecked every recorded source binding, exact input bytes, decoded request including final newline, unique anchors, and unused candidate output. See preparation-validation.json and size-observations.json. Writer packet is prepared. Evaluator packet remains blocked, no candidate exists and no evaluation was run. Task status remains preparing.
''')
with (ws/'work/execution-log.md').open('a',encoding='utf-8') as f:
    f.write('''

9. Record generation initially failed on Python-version compatibility (`Path.is_relative_to` unavailable); adjusted only the generated script to use try/except and compatible suffix slicing. Re-ran successfully. No scientific or authority decision changed.
10. Ran the required assignment.py build/check commands with the working workspace explicitly supplied. Both exited 0 and reported mechanically_complete=true, handoff_blocked=false; scientific_sufficiency=not assessed and remote_source_availability=not checked. Read both the actual generated Markdown and structured assignment fully. Confirmed target/request/boundaries/output order, three roots, all six shared modules, broad relevant context, source-specific limitations and no administrative writer references.
11. Ran work/section-2-clarity/verify_preparation.py. This is self-run mechanical identity verification, not independent monitoring or a writer/evaluator trial. It checks recorded source hashes, snapshot byte equality, verbatim decoded request, unique target anchors, absence of a revised candidate and null worker ID. Saved preparation-validation.json and labeled size-observations.json, and finalized preparation.md. Prepared writer packet; evaluator packet blocked by missing fixed revised candidate/profile/configuration. Stopped after preparation; no source mutation, worker dispatch, writing, evaluation or author-acceptance claim.
''')
print(json.dumps(report,ensure_ascii=False))
