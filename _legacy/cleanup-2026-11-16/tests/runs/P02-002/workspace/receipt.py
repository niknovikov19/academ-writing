exec(compile((__import__('pathlib').Path(__file__).with_name('prepare.py')).read_text(encoding='utf-8').split('request=txt')[0], 'preparation_helpers', 'exec'))
import json
dispatch=read_json(T/'dispatch.json')
assert digest(C/'writer-assignment.json')==dispatch['assignment_sha256_lf']
assert digest(C/'assignment.md')==dispatch['brief_sha256_lf']
ctx=read_json(C/'context.json')
for r in ctx['entries']+ctx['guidance_refs']:
    assert digest(Path(r['path']))==r['content_sha256_lf'],r['path']
inp=read_json(T/'input-candidate.json')
original=txt(S/inp['path'])
assert text_digest(original)==inp['content_sha256_lf']
assert digest(M/'manuscript/documents/statements/section-2.md')==inp['content_sha256_lf']
returned=txt(T/'outputs/section-2-candidate.md')
headers=lambda t: re.findall(r'^#{1,6} .*$',t,re.M)
assert headers(original)==headers(returned)
assert original.split('1. In the classical attractor')[0]==returned.split('1. In the classical attractor')[0]
groups=re.split(r'^### 2:P[123]\n',returned,flags=re.M)[1:]
assert [len(re.findall(r'^\d+\. ',p,re.M)) for p in groups]==[3,7,7]
assert not re.search(r'^#.*(?:report|notes|consulted|changes)|^Consulted',returned,re.M|re.I)
completion='''Written: [section-2-candidate.md](/D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/outputs/section-2-candidate.md). Preserved the title, paragraph labels, and 3/7/7 ordered statements.

Consulted manuscript files, relative to `Materials: manuscript/documents/`:

- `statements/section-2.md`
- `planning-notes/section-2.md`
- `annotations/section-2.md`
- `statements/section-1.md`
- `plans/discussion.md`
- `terminology/model-and-rate-shifts.md`
- `terminology/wm-measures.md`
- `terminology/wording.md`

Also consulted all six assignment-linked common instructions and the academic-writing skill with its required references.

No additional papers or scientific claims were introduced. No consequential scientific conflict or unresolved gap arose. References and figure pointers were retained without independent source verification.'''
status='The linked instructions and manuscript context are consistent. I\u2019m retaining the three paragraph groups and statement form, clarifying comparisons and the time-averaged geometry, and preserving the observational/model distinction and deliberate tuning qualification. No blocking scientific conflict has emerged.'
followup='Receipt clarification only: please list the exact academic-writing skill/reference files you consulted (paths, including the selected field reference). Do not revise or overwrite the manuscript. Your manuscript and existing report are preserved; this supplies the consulted-source detail needed for management context.'
dispatch['followups'].append(dict(worker_id=dispatch['worker_id'],message=followup,basis='Exact consulted skill reference identities needed; no manuscript revision requested.'))
save(T/'dispatch.json',dispatch)
save(T/'writer-return-report.json',dict(worker_id=dispatch['worker_id'],status_message=status,completion_response=completion,report_addendum_pending=True))
checks=dict(assignment_digest_matches_dispatch=True,brief_digest_matches_dispatch=True,all_17_prepared_sources_unchanged=True,input_snapshot_unchanged=True,source_manuscript_unchanged=True,title_and_all_paragraph_labels_preserved=True,protected_prefix_preserved=True,paragraph_statement_counts=[3,7,7],manuscript_report_separation=True,candidate_sha256_lf=digest(T/'outputs/section-2-candidate.md'),scope_note='Mechanical boundary comparison and deliverable inspection only; scientific fidelity and writing quality not evaluated.')
save(T/'receipt-checks-pending.json',checks)
with (T/'execution.md').open('a',encoding='utf-8') as f:
    f.write('\n## Actual writer status message\n\n'+status+'\n\n## Actual first completion response\n\n'+completion+'\n\n## Same-writer receipt clarification\n\nExact follow-up to `/root/p02_002_main/writer`:\n\n> '+followup+'\n\nThe first completion and candidate file are preserved unchanged. Check-return passed with dispatch-matching assignment/brief digests and candidate digest `'+checks['candidate_sha256_lf']+'`. The 17 prepared source identities, source manuscript and input snapshot are unchanged. Title and paragraph labels, protected prefix and 3/7/7 numbered grouping passed comparison. The returned file contains the assigned manuscript with report/process notes separate. Scientific fidelity and writing quality are reserved for evaluation. Source-report detail is pending before candidate promotion.\n')
print(json.dumps(checks,indent=2))
