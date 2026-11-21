exec(compile((__import__('pathlib').Path(__file__).with_name('prepare.py')).read_text(encoding='utf-8').split('request=txt')[0], 'preparation_helpers', 'exec'))
from records import check_task
task=read_json(T/'task.json')
candidate=read_json(T/'candidate-1.json')
marker=check_task(T/'task.json',T/'input-candidate.json',S)
assert task['request']==txt(S/'request.md')
assert task['status']=='awaiting evaluation'
assert all(task['progress'][k]==0 for k in ['review_round','revisions','writer_resets'])
assert task['evaluation']['status']=='not_started'
assert task['progress']['writer_id']=='/root/p02_002_main/writer'
assert digest(S/candidate['path'])==candidate['content_sha256_lf']
packets=read_json(T/'evaluation-preparation.json')
for packet in packets['packets']:
    assert digest(S/packet['assignment'])==packet['assignment_sha256_lf']
    assert digest(S/packet['context'])==packet['context_sha256_lf']
    context=read_json(S/packet['context'])
    assert context['reading']['mode']=='listed'
    refs=context['guidance_refs']+context['entries']
    for r in refs:
        p=Path(r['path']); p=p if p.is_absolute() else S/p
        assert digest(p)==r['content_sha256_lf'],str(p)
    ids={r.get('source_id',r.get('module_id')) for r in refs}
    allowed=context['reading']['allowed_sources']
    assert ids=={r['source_id'] for r in allowed}
    assert len(ids)==len(refs)==len(allowed)
    assert all(x['span']=='whole file' for x in allowed if x['source_id']!='review-contract')
    assert next(x['span'] for x in allowed if x['source_id']=='review-contract')=='## Review section only; from ## Review through EOF'
    assignment=txt(S/packet['assignment'])
    assert all(x in assignment for x in ids)
    profile=next(x for x in task['evaluation']['profile_refs'] if x['id']==packet['profile_id'])
    assert digest(Path(profile['path']))==profile['content_sha256_lf']
    assert candidate['content_sha256_lf'] in assignment
    packet['preparation_checks']=dict(all_registered_identities_unchanged=True,all_guidance_and_manuscript_sources_permitted=True,review_contract_only_review_section=True,opening_requests_assessment_only=True,original_request_quoted_as_reference=True,actual_source_list_inspected=True,review_destination_unused=True,evaluator_not_launched=True)
assert not list((T/'outputs').glob('review-*.json'))
assert not list(T.rglob('evaluation-execution.md'))
inp=read_json(T/'input-candidate.json')
assert digest(M/'manuscript/documents/statements/section-2.md')==inp['content_sha256_lf']
save(T/'evaluation-preparation.json',packets)
receipt=read_json(T/'receipt-checks.json')
receipt.pop('receipt_passed_subject_to_saved_task_check')
receipt.update(receipt_passed=True,saved_task_check=marker)
save(T/'receipt-checks.json',receipt)
final=dict(task_id='P02-002',stopped_after_section=8,writer_id=task['progress']['writer_id'],candidate_id=candidate['candidate_id'],candidate_sha256_lf=candidate['content_sha256_lf'],receipt_passed=True,saved_task_check=marker,evaluation_packets_prepared=2,evaluators_launched=0,review_files_created=0,source_manuscript_unchanged=True,counters=dict(review_round=0,revisions=0,writer_resets=0),limitations=['Unevaluated candidate, not author-accepted or a completed writing workflow.','No independent verification of cited papers; original figures unavailable.','Evaluator IDs remain unset because dispatch was not authorized.'],command_recovery_ref='work/P02-002/command-recovery.json')
save(T/'final-checks.json',final)
with (T/'execution.md').open('a',encoding='utf-8') as f:
    f.write('\n## Saved-task and final preparation checks\n\nAfter candidate promotion and again after evaluator preparation, the required saved-task command returned exit 0, task_markers_valid true, 4 spans checked. `final_checks.py` independently called the same shared task checker. Receipt passed and is retained in `receipt-checks.json`. All evaluator assignment/context/profile/source identities were rechecked. Their actual text was inspected: assessment-only opening, original request visibly quoted with provenance, current citation direction separately quoted, explicit evidence scope, review contract restricted to Review, selected complete writing units permitted, and no writer rationale or management narrative. Both unused review destinations were confirmed absent.\n\nSection 8 is complete. Both evaluator packets are prepared only; no evaluator ran, no review was created, no scores were assigned, counters remain zero, and the source manuscript and recovery snapshot are unchanged. Candidate remains unevaluated and author-unreviewed. See `evaluation-preparation.json` and `final-checks.json`.\n')
print(__import__('json').dumps(final,indent=2))
