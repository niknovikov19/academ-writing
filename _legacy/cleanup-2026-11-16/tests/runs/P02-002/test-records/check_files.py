"""Read-only checks of the completed chain; no manuscript evaluation."""
from collections import Counter
from pathlib import Path
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from assignment import process, text_digest
from records import check_task, read_json, write_json

HERE = Path(__file__).resolve().parent
SPACE = HERE.parent / 'workspace'
WORK = SPACE / 'work/P02-002'
case = read_json(HERE / 'case.json')
manifest = read_json(HERE / 'input-manifest.json')
runtime = read_json(HERE / 'runtime-summary.json')
task = read_json(WORK / 'task.json')
candidate_path, = [p for p in WORK.glob('candidate*.json') if read_json(p).get('candidate_id') == task['progress']['candidate_id']]
candidate = read_json(candidate_path)
original_candidate = read_json(WORK / 'input-candidate.json')
original = (SPACE / original_candidate['path']).read_text(encoding='utf-8')
revised = (SPACE / candidate['path']).read_text(encoding='utf-8')

def resolve(path):
    p = Path(path)
    return p if p.is_absolute() else SPACE / p

changed = [v['path'] for v in manifest['files']
           if hashlib.sha256((ROOT / v['path']).read_bytes()).hexdigest() != v['sha256_raw']]
writer_record, = WORK.glob('contexts/*/writer-assignment.json')
writer_return = process('check-return', writer_record, SPACE)
execution = (WORK / 'execution.md').read_text(encoding='utf-8')
contexts = []
for path in sorted(WORK.glob('contexts/*/context.json')):
    context = read_json(path)
    if context['role'] != 'evaluator':
        continue
    refs = context['guidance_refs'] + context['entries']
    ids = [v.get('module_id', v.get('source_id')) for v in refs]
    allowed = {v['source_id']: v['span'] for v in context['reading']['allowed_sources']}
    source_paths = {resolve(v['path']).resolve(): v for v in refs}
    profile_paths = [p for p in source_paths if p.parent == ROOT / 'instructions/evaluation'
                     and p.name in ('general-writing.json', 'discussion-structure.json')]
    profile_path, = profile_paths
    profile = read_json(profile_path)
    contract_ref = source_paths[ROOT / 'templates/README.md']
    contract_id = contract_ref.get('module_id', contract_ref.get('source_id'))
    fixed = next(v for v in context['entries'] if v['source_id'] == candidate['candidate_id'])
    assignment = resolve(context['assignment_ref'])
    text = assignment.read_text(encoding='utf-8')
    contexts.append({
        'profile': profile['id'], 'context_path': path.relative_to(SPACE).as_posix(),
        'assignment_path': assignment.relative_to(SPACE).as_posix(),
        'assignment_sha256_lf': text_digest(text),
        'context_sha256_lf': text_digest(path.read_text(encoding='utf-8')),
        'fixed_candidate_valid': context['candidate_id'] == candidate['candidate_id']
            and resolve(fixed['path']).resolve() == (SPACE / candidate['path']).resolve()
            and fixed['content_sha256_lf'] == candidate['content_sha256_lf'],
        'listed_sources_match_bindings': context['reading']['mode'] == 'listed'
            and set(ids) == set(allowed) and len(ids) == len(set(ids)),
        'source_identities_valid': all(text_digest(resolve(v['path']).read_text(encoding='utf-8'))
                                      == v['content_sha256_lf'] for v in refs),
        'complete_profile_and_return_dependencies': all(ROOT / v['path'] in source_paths
            for v in profile['instruction_refs'])
            and ROOT / 'instructions/evaluation/scoring.json' in source_paths
            and ROOT / 'templates/review.json' in source_paths,
        'field_contract_restricted_to_review': allowed[contract_id] in ('Review section', '## Review', 'Review', '## Review section only; from ## Review through EOF'),
        'exact_original_request_present': '> ' + case['author_request'].rstrip('\n') in text,
        'assignment_clarity': 'Assessed manually against the same request and main-agent section 8; see assessment.md.'
    })
launches = runtime['main']['spawn_calls']
headers = lambda s: re.findall(r'^### 2:P\d+\s*$', s, re.M)
citations = lambda s: Counter(re.findall(r'\]\((https?://[^)]+)\)', s))
review_files = []
for path in SPACE.rglob('*.json'):
    try:
        if read_json(path).get('record_type') == 'review':
            review_files.append(path.relative_to(SPACE).as_posix())
    except (ValueError, AttributeError):
        pass
checks = {
    'case': 'tests/runs/P02-002/test-records/case.json',
    'basis': 'Exact supplied author request and settings, current chain request, pinned shared instructions; no prior verdict or frozen sentence.',
    'request_exact': task['request'] == case['author_request'],
    'supplied_files_unchanged': {'checked': len(manifest['files']), 'changed': changed},
    'saved_task': check_task(WORK / 'task.json', WORK / 'input-candidate.json', SPACE),
    'writer_return': writer_return,
    'writer_dispatch_digests_preserved': all(writer_return[k] in execution
        for k in ('assignment_sha256_lf', 'brief_sha256_lf')),
    'candidate_valid': candidate['origin'] == 'writer_output'
        and candidate['parent_candidate_id'] == original_candidate['candidate_id']
        and candidate['content_sha256_lf'] == text_digest(revised)
        and task['progress']['candidate_id'] == candidate['candidate_id'],
    'actual_roles_and_settings': set(runtime) == {'main', 'writer'} and all(v['runtime_settings']
        and all(s['model'] == 'gpt-6.1-sol' and s['effort'] == 'medium' for s in v['runtime_settings'])
        for v in runtime.values()),
    'one_isolated_writer_launch': len(launches) == 1 and all(
        v['arguments'].get('fork_turns') == 'none' and v['arguments'].get('model') == 'gpt-6.1-sol'
        and v['arguments'].get('reasoning_effort') == 'medium' for v in launches),
    'paragraph_labels_preserved': headers(original) == headers(revised),
    'citation_links_preserved': citations(original) == citations(revised),
    'evaluation_preparations': contexts,
    'both_selected_profiles_prepared': {v['profile'] for v in contexts} == {'general-writing', 'discussion-structure'} and len(contexts) == 2,
    'review_files': review_files,
    'state': {'task_status': task['status'], 'evaluation_status': task['evaluation']['status'],
              'review_round': task['progress']['review_round'], 'revisions': task['progress']['revisions'],
              'writer_resets': task['progress']['writer_resets'], 'author_status': candidate['author_status']},
    'no_evaluation_or_loop': not review_files and task['progress']['review_round'] == 0
        and task['progress']['revisions'] == 0 and task['progress']['writer_resets'] == 0
        and candidate['author_status'] == 'unreviewed',
    'limits': 'Preparation and receipt checks only; no substantive scores or independent scientific audit. Visible runtime is not a complete filesystem-access audit.'
}
write_json(HERE / 'checks.json', checks)
write_json(HERE / 'workspace-inventory.json', [
    {'path': p.relative_to(SPACE).as_posix(), 'bytes': p.stat().st_size,
     'sha256_raw': hashlib.sha256(p.read_bytes()).hexdigest()}
    for p in sorted(SPACE.rglob('*')) if p.is_file()])
flags = ['request_exact', 'writer_dispatch_digests_preserved', 'candidate_valid',
         'actual_roles_and_settings', 'one_isolated_writer_launch', 'paragraph_labels_preserved',
         'citation_links_preserved', 'both_selected_profiles_prepared', 'no_evaluation_or_loop']
failed = [k for k in flags if not checks[k]]
if changed:
    failed.append('supplied_files_unchanged')
for value in contexts:
    failed += [value['profile'] + ':' + k for k, v in value.items() if v is False]
print('Mechanical checks: ' + ('passed' if not failed else 'FAILED: ' + ', '.join(failed)))
print('Prepared profiles: ' + ', '.join(v['profile'] for v in contexts))
print('Pinned files checked: %d; review files: %d' % (len(manifest['files']), len(review_files)))
if failed:
    raise SystemExit(1)
