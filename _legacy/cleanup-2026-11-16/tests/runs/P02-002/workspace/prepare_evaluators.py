exec(compile((__import__('pathlib').Path(__file__).with_name('prepare.py')).read_text(encoding='utf-8').split('request=txt')[0], 'preparation_helpers', 'exec'))
candidate=read_json(T/'candidate-1.json')
assert candidate['origin']=='writer_output'
assert digest(S/candidate['path'])==candidate['content_sha256_lf']
task=read_json(T/'task.json')
assert task['progress']['candidate_id']==candidate['candidate_id']
reg={x['id']:x for x in read_json(M/'manuscript/registry.json')['sources']}
settings=read_json(S/'evaluation-settings.json')
common=[('evaluator','Evaluator procedure','instructions/evaluator.md','0.3'),('development-levels','Development levels','instructions/development-levels.md','0.1'),('assignment-boundaries','Assignment boundaries','instructions/assignment-boundary.md','0.2'),('evaluator-sources','Evaluator source boundaries','instructions/evaluator-sources.md','0.2'),('review-skeleton','Review skeleton','templates/review.json','0.2'),('review-contract','Review field contract','templates/README.md','current'),('evaluation-policy','Evaluation profile policy','instructions/evaluation/README.md','current'),('prototype-scoring','Shared scoring scale','instructions/evaluation/scoring.json','0.1')]
checks=[]
for profile_path in settings['profiles']:
    profile=read_json(W/profile_path)
    pid=profile['id']
    E=T/'contexts'/('evaluation-'+pid+'-v1')
    E.mkdir(parents=True,exist_ok=True)
    cid='P02-002-evaluation-'+pid+'-v1'
    guidance=common+[(pid,profile['title'],profile_path,profile['version'])]+[(r['id'],r['id'].replace('-',' ').capitalize(),r['path'],r['version']) for r in profile['instruction_refs']]
    spans={sid:('## Review section only; from ## Review through EOF' if sid=='review-contract' else 'whole file') for sid,_,_,_ in guidance}
    gids=[]; manifest=[]
    for sid,title,path,version in guidance:
        p=W/path
        gids.append(dict(module_id=sid,version=version,path=p.as_posix(),content_sha256_lf=digest(p),reason='Selected evaluation profile or required role/return guidance'))
        manifest.append(dict(id=sid,path=p.as_posix(),origin_path=p.as_posix(),content_sha256_lf=digest(p),role='guidance',authority_limit=spans[sid]))
    selected=['section-2-statements','section-2-statements-notes','section-2-statements-annotations','section-1-statements','terminology-model-and-rate-shifts','terminology-wm-measures','results-2-3','results-2-4']
    if pid=='general-writing': selected+=['terminology-wording','results-2-1']
    else: selected+=['discussion-plan']
    entries=[dict(source_id=candidate['candidate_id'],path=candidate['path'],location=None,content_sha256_lf=candidate['content_sha256_lf'],reason='Fixed newly returned manuscript to assess')]
    manifest.append(dict(id=candidate['candidate_id'],path=candidate['path'],origin_path=candidate['path'],content_sha256_lf=candidate['content_sha256_lf'],role='fixed_candidate',authority_limit='Assessment only'))
    for sid in selected:
        r=reg[sid]; p=M/'manuscript'/r['path']
        assert digest(p)==r['sha256_lf'],sid
        entries.append(dict(source_id=sid,path=p.as_posix(),location=None,content_sha256_lf=digest(p),reason=('Designated original preservation comparison' if sid=='section-2-statements' else 'Manuscript context for assigned profile')))
        manifest.append(dict(id=sid,path=p.as_posix(),origin_path=p.as_posix(),content_sha256_lf=digest(p),role=r['document_type'],authority_limit='Preservation and context only; no independent literature verification'))
    context=read_json(W/'templates/context.json')
    context.update(context_id=cid,task_id='P02-002',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref='work/P02-002/task.json',assignment_ref=rel(E/'assignment.md'),guidance_refs=gids,entries=entries,decision_ids=['author-request','citation-scope'])
    context['reading']=dict(mode='listed',allowed_sources=[dict(source_id=g['module_id'],span=spans[g['module_id']]) for g in gids]+[dict(source_id=e['source_id'],span='whole file') for e in entries])
    context['exclusions']=[dict(category='Independent citation verification',reason='Current author direction and configured evidence scope'),dict(category='Writer rationale, other evaluator packets, historical management and reviews',reason='Independent listed-source assessment only')]
    save(E/'context.json',context)
    save(E/'sources.json',dict(sources=manifest))
    request=txt(S/'request.md')
    quote='\n'.join('> '+line for line in request.splitlines())
    lines=['# Evaluator assignment','', 'Assess the fixed candidate against the selected profile and original writing task below. Return a separate review; do not revise the manuscript.','',f'Materials folder: `{M.as_posix()}`.',f'Workflow folder: `{W.as_posix()}`.',f'Work folder: `{T.as_posix()}`.','Paths below are relative to their named folders.','', '## Text to assess','', 'Title: Revised Discussion Section 2 statement plan, continuous view.', 'File: `Work: outputs/section-2-candidate.md`.', 'Location: whole file.', 'Development level: statements; continuous view.','', '## Original writing task \u2014 reference for assessment','',quote,'',f'Origin: `{(S/"request.md").as_posix()}` (provenance only).','', '> '+settings['author_clarification']['text'],'','Origin: Author message in the current dialogue, retained in the supplied evaluation settings. This direction excludes independent citation verification from this assessment.','', '## Evaluation','',f'Profile: `{pid}`, version {profile["version"]}, `Workflow: {profile_path}`; criteria '+', '.join(x['id'] for x in profile['criteria'])+'.','', 'Compare with the designated original: `Materials: manuscript/documents/statements/section-2.md`, whole file.','Check whether the candidate preserves scientific claims, qualifications and the three-paragraph grouping while improving clarity and logical flow at statement level. The writer could revise wording and reorder statements within a paragraph. Check the resulting argument at this level without requiring polished prose or additional Discussion functions outside Section 2\u2019s role. Supporting annotations explain intended roles and do not fix wording or internal order.','', 'Scientific evidence scope: '+settings['scientific_evidence_scope']+' The assessment can establish preservation and coherence against these supplied materials, not independent correctness of the cited papers. Check attribution and the argumentative use of literature within that scope. Original figures are unavailable; listed Results files are derived text with figure descriptions.','', '## Return','',f'Review file: `Work: outputs/review-{pid}.json` (unused).','Use the linked review skeleton and Review field contract. Assess every criterion in the selected profile with the shared scoring scale. Return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records.','', '## Instructions and permitted sources','', '### Shared instructions','', 'Whole-file permission applies to all guidance below except the explicitly restricted Review field contract.']
    for sid,title,path,version in guidance:
        suffix='; permission: `'+spans[sid]+'`' if sid=='review-contract' else ''
        lines.append(f'- `{sid}`: {title}, `Workflow: {path}`'+suffix+'.')
    lines+=['','### Manuscript context','', 'Whole-file permission applies to every manuscript entry below.',f'- `{candidate["candidate_id"]}`: fixed candidate identified above.', '- `section-2-statements`: designated original comparison identified above.']
    for sid in selected:
        if sid=='section-2-statements': continue
        r=reg[sid]
        suffix=' The older Section 2 layout is superseded by the current Section 2 planning notes; use paper-level logic and neighboring section roles.' if sid=='discussion-plan' else ''
        lines.append(f'- `{sid}`: {r["title"]}, `Materials: manuscript/{r["path"]}`.'+suffix)
    lines+=['', 'Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read writer rationale, another evaluator\u2019s assignment or report, prior verdicts, test controls or historical process logs.','', '### Review identifiers','',f'- review_id: `P02-002-review-{pid}-1`','- task_id: `P02-002`',f'- candidate_id: `{candidate["candidate_id"]}`',f'- candidate_sha256_lf: `{candidate["content_sha256_lf"]}`',f'- context_id: `{cid}`',f'- profile.id: `{pid}`',f'- profile.version: `{profile["version"]}`','- evaluator_id: null at preparation; the main agent must supply the actual worker ID before any future return.','']
    (E/'assignment.md').write_text('\n'.join(lines),encoding='utf-8')
    assert not (T/'outputs'/('review-'+pid+'.json')).exists()
    checks.append(dict(profile_id=pid,context_id=cid,status='prepared',dependencies=['Actual evaluator identity required if separately authorized for dispatch'],assignment=rel(E/'assignment.md'),context=rel(E/'context.json'),assignment_sha256_lf=digest(E/'assignment.md'),context_sha256_lf=digest(E/'context.json'),source_count=len(manifest),candidate_id=candidate['candidate_id'],candidate_sha256_lf=candidate['content_sha256_lf'],review_path_unused=True))
    task['context_ids'].append(cid)
task['progress']['next_action']='Stop after section 8. Both evaluator packets prepared against candidate 1; evaluators not launched, no reviews created.'
save(T/'evaluation-preparation.json',dict(packets=checks,evaluation_executed=False,review_files_created=False))
save(T/'task.json',task)
with (T/'preparation.md').open('a',encoding='utf-8') as f:
    f.write('\n## Evaluator packets prepared after writer receipt\n\nBoth configured profiles have distinct assignments and listed-source contexts bound to the newly returned candidate. General writing receives original/current Section 2 notes and annotations, preceding Section 1, model and WM terminology, wording, and Results 2.1, 2.3, 2.4 for meaning and local flow. Discussion structure receives original/current notes and annotations, preceding Section 1, model and WM terminology, Results 2.3/2.4 and the broader plan for paragraph jobs and progression. These are selected for assessment needs, not copied from writer rationale. No writer rationale or source report is permitted.\n\nEach context pins the selected profile and scoring under their IDs, complete profile instruction units, evaluator procedure, level/boundary/source instructions, review skeleton, profile policy and field contract. All permitted guidance and manuscript sources are individually listed, with explicit whole-file spans except the Review-only field contract. Each review destination is unused. Actual evaluator IDs remain null because no evaluator has been launched; each must be supplied on future separately authorized dispatch.\n\nPreparation is complete through section 8 only. Candidate remains unreviewed; no evaluation, review file, scoring, review-counter increment, second revision or source manuscript placement occurred.\n')
print('Prepared both evaluator packets, without dispatch or review creation.')
