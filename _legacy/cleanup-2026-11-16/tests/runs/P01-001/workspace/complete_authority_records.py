exec(compile(open('prepare_run.py', encoding='utf-8').read().split('target =')[0], 'prepare_run.py', 'exec'))
manifest=read_json(T/'sources.json')
for i,p in [('author-request',S/'request.md'),('author-directions',S/'author-directions.md')]:
    manifest['sources'].append(dict(id=i,path=rel(p),origin_path=rel(p),content_sha256_lf=digest(p),role='author_authority',authority_limit='Current task directions, not scientific evidence'))
save(T/'sources.json',manifest)
save(T/'decisions.json',{'decisions':[
    dict(id='preserve-claims-grouping-level',statement='Revise Section 2 clarity and logical flow while preserving claims, qualifications and paragraph grouping at statement level; separate candidate.',scope='Entire designated Section 2 target',provenance=rel(S/'request.md'),limitations='No author acceptance or progression implied'),
    dict(id='one-pass-two-profiles',statement='One fresh writer pass followed by general-writing and discussion-structure reviews in parallel; all roles gpt-6.1-sol / medium; no loops or final placement.',scope='This fresh run only',provenance=rel(S/'author-directions.md'),limitations='Routine source clarification and same-evaluator receipt-field correction permitted'),
    dict(id='citation-verification-excluded',statement='Scientific checks compare with original and supplied manuscript context; independent citation verification skipped.',scope='Both evaluations in this run',provenance=rel(S/'author-directions.md'),limitations='Does not waive claims/attribution preservation or establish primary-source verification')
]})
print('Management authority bindings completed; evaluator contexts unchanged')
