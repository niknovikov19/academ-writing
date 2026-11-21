exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
from records import check_task
E=T/'contexts/general-writing';F=T/'contexts/general-writing-v2';F.mkdir(exist_ok=True)
ctx=read_json(E/'context.json');ctx['context_id']='P01-001-general-writing-v2';ctx['assignment_ref']=rel(F/'assignment.md')
p=W/'templates/review.json'
ctx['guidance_refs'].append(dict(module_id='review-skeleton',version='0.2',path=str(p),content_sha256_lf=digest(p),reason='Requested exact top-level return-contract field names'))
ctx['reading']['allowed_sources'].append(dict(source_id='review-skeleton',span='whole file'))
save(F/'context.json',ctx)
text=txt(E/'assignment.md').replace('P01-001-general-writing-v1','P01-001-general-writing-v2')
text+='\n## Return-contract clarification\n\n`review-skeleton`: Workflow: `templates/review.json`; permitted span: whole file. This is an additional permitted guidance source for exact JSON field names. Review context_id is now `P01-001-general-writing-v2`; all other inputs, criteria and review destination remain unchanged.\n'
(F/'assignment.md').write_text(text,encoding='utf-8')
followup=f'Return-contract clarification: use the updated assignment at {(F/"assignment.md").as_posix()}. Additional permitted guidance source `review-skeleton` is Workflow: templates/review.json, whole file. Use context_id `P01-001-general-writing-v2` in the review. All other identities, criteria, candidate and review destination remain unchanged. This supplies the requested field names; preserve your independent assessment.'
assert all(digest(e['path'])==e['content_sha256_lf'] for e in ctx['guidance_refs']+ctx['entries'])
save(T/'general-clarification.json',dict(basis='Same evaluator requested exact return-contract skeleton field names before first review file',message_received='Assessment is complete within supplied evidence; preparing review JSON. The permitted templates/README.md defines component fields but does not show all top-level binding key names. Please supply the review v0.2 skeleton field names (or permit templates/review.json) so I can write the required record without inferring contract keys.',followup=followup,context=rel(F/'context.json'),context_sha256_lf=digest(F/'context.json'),assignment=rel(F/'assignment.md'),assignment_sha256_lf=digest(F/'assignment.md'),source_bindings=ctx['guidance_refs']+ctx['entries'],allowed_sources=ctx['reading']['allowed_sources']))
task=read_json(T/'task.json');task['context_ids'].append(ctx['context_id']);save(T/'task.json',task);print(check_task(T/'task.json',T/'input-candidate.json',S))
with (T/'evaluation-execution.md').open('a',encoding='utf-8') as f:f.write('\n## General-writing routine clarification before first return\n\nEvaluator requested exact review JSON top-level field names. Original context/assignment retained; v2 adds the shared review skeleton only. Exact request/follow-up and pinned new context/assignment/source identities retained in [general-clarification.json](general-clarification.json). Same evaluator, same candidate, same review destination; no substantive preferred grade supplied. This is a contract-source clarification, not a receipt correction or new attempt. Saved-task marker check passed after appending context ID.\n')
print(followup)
