from pathlib import Path
import sys, hashlib
ROOT = Path('D:/WORK/Salvador/repo/writing')
WS = ROOT / 'tests/runs/E01-001/workspace'
MAT = ROOT / 'materials/paper-project-v1/project'
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json
from assignment import text_digest
WORK = WS / 'work/E01-001'
WORK.mkdir(parents=True, exist_ok=True)
(WORK / 'contexts').mkdir(exist_ok=True)
(WORK / 'outputs').mkdir(exist_ok=True)
target = MAT / 'manuscript/documents/statements/section-2.md'
snapshot = WORK / 'input-section-2.md'
snapshot.write_bytes(target.read_bytes())
assert snapshot.read_bytes() == target.read_bytes()
dig = text_digest(snapshot.read_text(encoding='utf-8'))
candidate_id = 'E01-001-input-v1'
candidate = read_json(ROOT / 'templates/candidate.json')
candidate.update(candidate_id=candidate_id, task_id='E01-001', origin='input_snapshot', source_id='section-2-statements', path='work/E01-001/input-section-2.md', content_sha256_lf=dig, level='statements', view='continuous')
candidate['source_origin_path'] = str(target)
write_json(WORK / 'input-candidate.json', candidate)
request = (WS / 'request.md').read_text(encoding='utf-8')
task = read_json(ROOT / 'templates/task.json')
task.update(task_id='E01-001', manuscript_id='wm-osc-shared', status='preparing', request=request, operation='evaluate', input_level='statements', output_level='statements', configuration_ref='evaluation-settings.json')
task['target'] = dict(source_id='section-2-statements', view='continuous', editable_spans=[], protected_spans=[dict(start=snapshot.read_text(encoding='utf-8').splitlines()[0], end=None)])
task['authority']['source_ids'] = ['current-evaluation-request', 'evaluation-settings']
task['output'] = dict(mode='assessment', path='work/E01-001/outputs')
task['progress']['candidate_id'] = candidate_id
task['progress']['next_action'] = 'Precheck both evaluator packets, then dispatch the authorized pair.'
task['evaluation']['status'] = 'prepared'
common = [
 ('evaluator', 'instructions/evaluator.md', '0.4'),
 ('development-levels', 'instructions/development-levels.md', '0.1'),
 ('assignment-boundary', 'instructions/assignment-boundary.md', '0.2'),
 ('evaluator-sources', 'instructions/evaluator-sources.md', '0.3'),
 ('review-skeleton', 'templates/review.json', '0.3'),
 ('review-contract', 'templates/README.md', None),
 ('prototype-scoring', 'instructions/evaluation/scoring.json', '0.1'),
 ('evaluation-policy', 'instructions/evaluation/README.md', None),
]
manuscript = [
 ('section-1-statements', 'manuscript/documents/statements/section-1.md', 'Preceding same-level argument and entry into Section 2.'),
 ('section-2-notes', 'manuscript/documents/planning-notes/section-2.md', 'Compact section contract and statement representation; historical directions are data, not new author constraints.'),
 ('section-2-annotations', 'manuscript/documents/annotations/section-2.md', 'Separate paragraph-purpose and statement-role interpretation; cannot supply missing logic or verify citations.'),
 ('terminology-model', 'manuscript/documents/terminology/model-and-rate-shifts.md', 'State, regime, parameter choice and mean-rate distinctions.'),
 ('terminology-wm', 'manuscript/documents/terminology/wm-measures.md', 'Definitions of loading and active-background separation and their interpretive limits.'),
] + [('results-2-'+str(n), 'manuscript/documents/results/2-'+str(n)+'.md', reason) for n, reason in [
 (1,'Monostable mean-rate shift and harmonic-balance construction.'),
 (3,'WM implementation, state dependence and selected band response.'),
 (4,'State configuration, coexistence and persistence consequences.'),
 (5,'Metastable retention qualification for common-model contribution.'),
 (6,'Loading consequences and distinction from tonic-input analysis.'),
 (7,'Active-background rate separation and functional interpretation; terminology notes supersede historical robustness wording.')]]
sources = []
for role, slug, profile_file in [('general_writing','general-writing','instructions/evaluation/general-writing.json'),('discussion_structure','discussion-structure','instructions/evaluation/discussion-structure.json')]:
 profile = read_json(ROOT / profile_file)
 profile_dig = text_digest((ROOT / profile_file).read_text(encoding='utf-8'))
 task['evaluation']['profile_refs'].append(dict(id=profile['id'],version=profile['version'],path=str(ROOT/profile_file),content_sha256_lf=profile_dig))
 cid = 'E01-001-'+slug+'-context-v1'
 task['context_ids'].append(cid)
 assignment = WORK / (role+'-assignment-v1.md')
 context = read_json(ROOT / 'templates/context.json')
 context.update(context_id=cid, task_id='E01-001', role='evaluator', candidate_id=candidate_id, operation='evaluate', output_level='statements', scope_ref='work/E01-001/task.json', assignment_ref=assignment.relative_to(WS).as_posix())
 guide = common + [(profile['id'],profile_file,profile['version'])] + [(x['id'],x['path'],x['version']) for x in profile['instruction_refs']]
 for sid, rel, version in guide:
  p = ROOT / rel
  context['guidance_refs'].append(dict(module_id=sid,version=version,path=str(p),content_sha256_lf=text_digest(p.read_text(encoding='utf-8')),reason='Assigned role, review contract or profile dependency.'))
  context['reading']['allowed_sources'] = context['reading']['allowed_sources'] or []
  context['reading']['allowed_sources'].append(dict(source_id=sid,span='Review section only' if sid=='review-contract' else 'whole file'))
 context['entries'].append(dict(source_id=candidate_id,path=candidate['path'],location='whole Section 2',content_sha256_lf=dig,reason='Fixed existing input snapshot; no writer output or preservation comparison.'))
 context['reading']['allowed_sources'].append(dict(source_id=candidate_id,span='whole file'))
 for sid, rel, reason in manuscript:
  p = MAT / rel
  context['entries'].append(dict(source_id=sid,path=str(p),location='whole file',content_sha256_lf=text_digest(p.read_text(encoding='utf-8')),reason=reason))
  context['reading']['allowed_sources'].append(dict(source_id=sid,span='whole file'))
 context['reading']['mode'] = 'listed'
 context['exclusions'] = ['Independent citation verification and original-figure audit.','Prior reviews, other evaluator packet, management records and linked unlisted files.']
 context['size'] = dict(method='linked UTF-8 text character counts; whole-file lengths even for restricted Review contract',value=sum(len(Path(e['path'] if Path(e['path']).is_absolute() else WS/e['path']).read_text(encoding='utf-8')) for e in context['guidance_refs']+context['entries']),policy='undecided')
 write_json(WORK / 'contexts' / (role+'-context-v1.json'), context)
 quote = '\n'.join('> '+line for line in request.splitlines())
 lines = [f'# {profile["title"]}: evaluator assignment', '', 'Assess the fixed existing Section 2 input and return a review. Do not revise the manuscript.', '', f'Folders: Materials = `{MAT.as_posix()}`; Workflow = `{ROOT.as_posix()}`; Work = `{WORK.as_posix()}`.', '', '## Text to assess', '', f'Candidate: existing Section 2 statements, `Work/input-section-2.md`, whole file.', f'Shared source provenance: `{target.as_posix()}`. The supplied fixed snapshot is the text to assess.', 'Development level: statements; continuous view.', '', '## Current evaluation request - reference for assessment', '', quote, '', f'Origin: `{(WS / "request.md").as_posix()}` (provenance only). This is the current evaluation request. No earlier writing request or separate draft was supplied.', '', '## Evaluation', '', f'Profile: `{profile["id"]}`, version `{profile["version"]}`, linked below.', 'Assess scientific formulation and coherence against the supplied manuscript context. No revision-preservation comparison is available or requested. Check grammar and argument at statement level, without requiring final-prose polish.', 'Scientific evidence scope: formulation and coherence against existing manuscript context, with no independent citation verification or original-figure audit. Source extracts and annotations do not independently verify cited papers. Check attribution and claim qualifications within this scope.', '', '## Return', '', f'Write only `Work/outputs/{role}-review-v1.json`.', 'Use review format 0.3 and the linked skeleton and Review field contract. Each sources_used entry contains only source_id. Assess every criterion with the shared scoring scale. Return the review path and consequential limitations. Do not write replacement manuscript text or edit workflow records.', '', '## Instructions and permitted sources', '', 'All entries below permit whole-file reading except review-contract, which permits only the Review section (from the heading `## Review` to EOF). Links inside sources do not expand permission.', '', '### Shared guidance', '']
 lines += [f'- `{sid}`: [{sid}](Workflow/{rel})' for sid,rel,version in guide]
 lines += ['', '### Manuscript context', '', f'- `{candidate_id}`: fixed Section 2 input, identified above at `Work/input-section-2.md`.']
 lines += [f'- `{sid}`: [{sid}](Materials/{rel}). {reason}' for sid,rel,reason in manuscript]
 lines += ['', 'Only the listed sources and spans are permitted. Request missing evidence through the main agent. Do not read other assignments, reviews, historical logs or management records.', '', '### Review identifiers', '', f'- review_id: E01-001-{slug}-review-v1', '- task_id: E01-001', f'- candidate_id: {candidate_id}', f'- candidate_sha256_lf: {dig}', f'- context_id: {cid}', f'- profile.id: {profile["id"]}', f'- profile.version: {profile["version"]}', '- evaluator_id: supplied in an identity-only follow-up after launch.', '']
 # Resolve readable links to actual shared files; named roots remain explanatory.
 brief = '\n'.join(lines).replace('](Workflow/', ']('+ROOT.as_posix()+'/').replace('](Materials/', ']('+MAT.as_posix()+'/')
 assignment.write_text(brief, encoding='utf-8')
 sources.append(dict(role=role,assignment=str(assignment),context=str(WORK/'contexts'/(role+'-context-v1.json'))))
write_json(WORK / 'task.json', task)
manifest = dict(record_version='0.1', sources=[])
seen = set()
for item in sources:
 c = read_json(item['context'])
 for e in c['guidance_refs']+c['entries']:
  sid = e.get('module_id',e.get('source_id'))
  if sid in seen: continue
  seen.add(sid)
  manifest['sources'].append(dict(id=sid,path=e['path'],origin_path=str(target) if sid==candidate_id else e['path'],content_sha256_lf=e['content_sha256_lf'],role='candidate' if sid==candidate_id else 'guidance' if 'module_id' in e else 'manuscript_context',authority_limit=e['reason']))
write_json(WORK/'sources-v1.json', manifest)
(WORK/'preparation.md').write_text('# Evaluation preparation\n\nEvaluation-only existing input, not writer output. Both packets use the same exact current evaluation request and fixed statement-level input. Context includes the preceding same-level argument, compact current section contract, separate role annotations, terminology and Results 2.1/2.3-2.7. These serve entry flow, claim formulation, geometry and common-model contribution. The broader Discussion plan was excluded because its Section 2 structure is superseded by the current compact section notes. Source extraction administration, historical review audit, other Section 3 versions and papers are excluded. No independent citation or figure verification. No personal academic-writing rubric is supplied: only the configured reusable profile dependencies govern.\n\nBoth packets prepared; no scientific/scope conflict identified during context preparation. No writer assignment, writer dispatch, revision or placement. All linked materials remain shared except the sole required exact input snapshot.\n\nValidator limitation: review.py requires a workspace-relative candidate and rejects a direct external path. The operator explicitly clarified snapshot delivery for this trial (recorded in evaluation-execution.md). This trial cannot verify direct external-candidate validation.\n',encoding='utf-8')
print('Prepared two packets; fixed snapshot digest '+dig)
