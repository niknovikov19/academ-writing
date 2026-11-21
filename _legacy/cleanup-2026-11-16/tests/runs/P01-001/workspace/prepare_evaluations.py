exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
from records import check_task
candidate=read_json(T/'candidate.json')
assert digest(S/candidate['path'])==candidate['content_sha256_lf']
profiles=['general-writing','discussion-structure']
packets=[]
for name in profiles:
    E=T/'contexts'/name;E.mkdir(exist_ok=True)
    profile=read_json(W/f'instructions/evaluation/{name}.json')
    common=[('evaluator','instructions/evaluator.md'),('development-levels','instructions/development-levels.md'),('assignment-boundary','instructions/assignment-boundary.md'),('evaluator-sources','instructions/evaluator-sources.md'),('record-contract','templates/README.md'),(name,f'instructions/evaluation/{name}.json'),('prototype-scoring','instructions/evaluation/scoring.json'),('profile-policy','instructions/evaluation/README.md')]
    common += [(x['id'],x['path']) for x in profile['instruction_refs']]
    sources=[(candidate['candidate_id'],S/candidate['path'],'Fixed candidate'),('section-2-statements',M/'manuscript/documents/statements/section-2.md','Designated original comparison'),('section-1-statements',M/'manuscript/documents/statements/section-1.md','Preceding statement-level argument'),('section-2-notes',M/'manuscript/documents/planning-notes/section-2.md','Section contract and form'),('section-2-annotations',M/'manuscript/documents/annotations/section-2.md','Paragraph/statement roles; explanatory annotations, not fixed wording'),('terminology-model',M/'manuscript/documents/terminology/model-and-rate-shifts.md','State/regime and rate-shift distinctions'),('terminology-wm',M/'manuscript/documents/terminology/wm-measures.md','Measured WM quantities'),('terminology-wording',M/'manuscript/documents/terminology/wording.md','Established wording'),('results-2-3',M/'manuscript/documents/results/2-3.md','Implementation and Fig. 3; supplied text extract'),('results-2-4',M/'manuscript/documents/results/2-4.md','Geometry and coexistence; supplied text extract')]
    if name=='discussion-structure': sources.append(('discussion-plan',M/'manuscript/documents/plans/discussion.md','Section 2 role and neighboring purposes'))
    ctx=read_json(W/'templates/context.json')
    ctx.update(context_id=f'P01-001-{name}-v1',task_id='P01-001',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref=rel(T/'task.json'),assignment_ref=rel(E/'assignment.md'))
    ctx['guidance_refs']=[dict(module_id=i,version=profile['version'] if i==name else 'as linked',path=str(W/p),content_sha256_lf=digest(W/p),reason='Selected profile or complete shared dependency') for i,p in common]
    ctx['entries']=[dict(source_id=i,path=str(p),location=None,content_sha256_lf=digest(p),reason=r) for i,p,r in sources]
    ctx['reading']=dict(mode='listed',allowed_sources=[dict(source_id=i,span='whole file') for i,p in common]+[dict(source_id=i,span='whole file') for i,p,r in sources])
    ctx['exclusions']=['Independent primary-literature verification; writer rationale; other evaluator assignment/results; prior verdicts; test controls; historical process logs']
    save(E/'context.json',ctx)
    guidance='\n'.join(f'- `{i}`: Workflow: `{p}`; permitted span: whole file.' for i,p in common)
    manuscript='\n'.join(f'- `{i}`: {r}. '+('Materials: `'+p.relative_to(M).as_posix()+'`' if M in p.parents else 'Work: `'+p.relative_to(T).as_posix()+'`')+'; permitted span: whole file.' for i,p,r in sources)
    text=f'''# Evaluator assignment

## Text to assess

Candidate: Section 2 statement revision.
File: Work: `{Path(candidate['path']).relative_to('work/P01-001').as_posix()}`.
Location: whole file. Development level: statements; continuous view.

## Author request

Verbatim original request from Workspace request.md:

{txt(S/'request.md')}
Current author directions, verbatim from Workspace author-directions.md:

{txt(S/'author-directions.md')}

## Evaluation

Profile: Workflow: `instructions/evaluation/{name}.json`, version {profile['version']}; assess its four criteria independently using the shared 0–2 scale, with no averages.
Compare with Materials: `manuscript/documents/statements/section-2.md`, whole file.
Scientific evidence scope: preservation against the original and listed manuscript context. Independent verification of cited papers is excluded. This assessment can establish preservation and the assigned writing/structural judgments within supplied evidence; it cannot certify independent scientific correctness of the original or citations. Preserve ordinary attribution and qualification checks.
Apply section-wide guidance to this passage's role, without requiring it to contain the entire Discussion. Statement-level work permits deliberate ordered argument steps without final-prose polish. Supporting annotations are explanatory, not fixed-wording restrictions.

## Return

Review file: Work: `outputs/{name}-review.json` (unused UTF-8 JSON destination).
Follow the review contract in Workflow templates/README.md, Review section. Write only your separate review. Return its path and consequential limitations to the main agent. Do not edit manuscript files or management records.
Review bindings: review_id `P01-001-{name}-review`; task_id `P01-001`; candidate_id `{candidate['candidate_id']}`; candidate_sha256_lf `{candidate['content_sha256_lf']}`; context_id `{ctx['context_id']}`; profile id `{name}`, version `{profile['version']}`. The main agent will provide your evaluator_id in a focused follow-up; do not infer it.

## Instructions and permitted sources

Materials: `{M.as_posix()}`.
Workflow: `{W.as_posix()}`.
Work: `{T.as_posix()}`.
Workspace: `{S.as_posix()}` (origin of verbatim author directions above, not permission for directory discovery).

### Shared instructions

{guidance}

### Manuscript context

{manuscript}

Only listed files and spans are permitted, plus this assignment and evaluator identity follow-up. Links within sources do not expand access. Request additions through the main agent. Do not read another evaluator's assignment/results, writer rationale, prior verdicts, test controls or historical process logs. Retain visible messages/tool outputs for observation; do not export hidden reasoning or system/developer instructions.
'''
    (E/'assignment.md').write_text(text,encoding='utf-8')
    assert not (T/f'outputs/{name}-review.json').exists()
    assert all(digest(e['path'])==e['content_sha256_lf'] for e in ctx['guidance_refs']+ctx['entries'])
    packets.append(dict(profile=name,context=rel(E/'context.json'),context_sha256_lf=digest(E/'context.json'),assignment=rel(E/'assignment.md'),assignment_sha256_lf=digest(E/'assignment.md'),allowed_sources=ctx['reading']['allowed_sources'],source_bindings=ctx['guidance_refs']+ctx['entries'],candidate_binding=candidate,review_path=rel(T/f'outputs/{name}-review.json'),precheck='identities, complete profile dependencies, allowed set, author scope, unused review destination checked'))
save(T/'evaluation-preflight.json',{'packets':packets,'task_check':check_task(T/'task.json',T/'input-candidate.json',S)})
task=read_json(T/'task.json');task['context_ids'] += [f'P01-001-{n}-v1' for n in profiles];save(T/'task.json',task)
print(check_task(T/'task.json',T/'input-candidate.json',S))
print('Both evaluation packets prepared and prechecked before either launch')
