import manage as m
returns={
'general-writing': 'Wrote [review](D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/work/C02-002/outputs/evaluators/general-writing/section-2-statements-v01-review.json).\n\nDisposition: `repair_needed`. Two introduced local defects: subject–verb disagreement and a duplicated sentence. Scientific content is preserved. Citation verification was outside the assigned scope.',
'discussion-structure': 'Review written: `work/C02-002/outputs/evaluators/discussion-structure/section-2-statements-v01-review.json`.\n\nDisposition: `repair_needed`; duplicated P2 conclusion requires local repair. Assessment covers preservation and supplied context; no independent citation verification.'}
for p,r in returns.items(): m.save(m.B/'contexts'/f'C02-002-{p}-v01'/'completion.json',{'actual_completion':r})
