import manage as m
from records import check_task
for p,w in [('general-writing','general'),('discussion-structure','discussion')]:
 path=m.B/'contexts'/f'C02-002-{p}-v02'/'dispatch.json'; d=m.read_json(path)
 d.update(worker_id=f'/root/c02_002_main/{w}_v02',identity_followup=f'Identity-only follow-up: use evaluator_id `/root/c02_002_main/{w}_v02` in your review.')
 m.save(path,d)
t=m.read_json(m.B/'task.json'); t['status']='evaluating'; t['evaluation']['status']='in_progress'; t['context_ids']+=['C02-002-general-writing-v02','C02-002-discussion-structure-v02']; t['progress']['next_action']='Await both fresh independent v02 reviews; no further writer revision permitted.'; m.save(m.B/'task.json',t); check_task(m.B/'task.json',m.B/'input-candidate.json',m.S)
p=m.B/'evaluation-execution.md'; p.write_text(p.read_text(encoding='utf-8')+'\n## v02 dispatch\n\nBoth fresh packets prepared, inspected and source identities pinned before either launch. Both evaluators started before waiting for either review; Sol 6.1/medium with no inherited turns. Exact launches, actual worker IDs, settings, identity follow-ups, assignment/context/source digests and explicit allowed sets: contexts/C02-002-general-writing-v02/dispatch.json and contexts/C02-002-discussion-structure-v02/dispatch.json. Same profiles and scientific evidence scope as v01; no previous reviews, verdicts, writer rationale or repair history supplied. Saved-task check passed. Current candidate is fixed v02, revisions 1; review_round remains 1 until pair receipt.\n',encoding='utf-8')
