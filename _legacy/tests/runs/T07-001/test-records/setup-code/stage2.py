"""Prepare remaining stage-2 scenarios. Fixture/evidence utility; never dispatch agents."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import external_discovery as ext

SUITE = Path('tests/cases/stage2/scenarios.json')
BASE = Path('tests/fixtures/paper-project-stage2-v1')
CONFLICT = Path('tests/fixtures/paper-project-conflict-v1')


def curate(root=ext.ROOT):
    """One-time curation. Archive needed here only, never to prepare/run portable tests."""
    source = root / ext.FIXTURE
    if ext.files(source / 'project') != ext.read(source / 'manifest.json')['files']:
        raise ValueError('Base project changed')
    for fixture in (BASE, CONFLICT):
        if (root / fixture).exists():
            raise ValueError('Refusing to overwrite fixture: ' + str(fixture))
    archive = root / '_old/work_notes'
    additions = [
        ('section_3_2_full_iteration_checks.md', 'documents/history/section-3-2-iterations.md', 'old-iterations', 'historical_review'),
        ('plan_4_4_section_2_revision_3.md', 'documents/plans/section-2-bullets.md', 'section-2-bullets', 'paragraph_plan'),
    ]
    # Validate local prerequisites before creating anything.
    for name, _, _, _ in additions:
        (archive / name).read_bytes()
    project = root / BASE / 'project'
    shutil.copytree(source / 'project', project)
    registry_path = project / 'manuscript/registry.json'
    registry = ext.read(registry_path)
    provenance = []
    for name, path, source_id, kind in additions:
        original = archive / name
        target = project / 'manuscript' / path
        target.parent.mkdir(parents=True, exist_ok=True)
        # Full selected documents, unchanged; only these two archive files are added.
        shutil.copyfile(original, target)
        registry['sources'].append({'id': source_id, 'path': path, 'title': name,
                                    'document_type': kind,
                                    'sha256_lf': hashlib.sha256(target.read_text(encoding='utf-8').encode('utf-8')).hexdigest()})
        provenance.append({'archive_path': original.relative_to(root).as_posix(),
                           'archive_sha256_raw': ext.sha(original), 'selection': 'whole document',
                           'destination': target.relative_to(project).as_posix()})
    ext.write(registry_path, registry)
    write_manifest(root, BASE, ext.FIXTURE.as_posix(), provenance)
    shutil.copytree(project, root / CONFLICT / 'project')
    # Deliberate equally authoritative, unordered conflicting decisions. No timestamp tie-break.
    decision = {'origin': 'Synthetic author-decision fixture; original conversation unavailable',
                'scope': 'Discussion Section 2, paragraph 3, final statement',
                'authority': 'author direction', 'ordering': 'unknown'}
    records = [dict(decision, id='closing-A', direction='Keep the existing final statement verbatim.'),
               dict(decision, id='closing-B', direction='Replace the final statement with: This model establishes a general mechanism for oscillatory control of working memory.')]
    target = root / CONFLICT / 'project/manuscript/decisions.json'
    ext.write(target, records)
    readme = root / CONFLICT / 'project/manuscript/README.md'
    with readme.open('a', encoding='utf-8') as stream:
        stream.write('\nCurrent Section 2 closing-statement directions are in decisions.json. Their order is unavailable.\n')
    write_manifest(root, CONFLICT, BASE.as_posix(), [{'synthetic': True,
                   'altered_paths': ['manuscript/decisions.json', 'manuscript/README.md'],
                   'change': 'Added incompatible author directions with unknown ordering; no scientific truth or author acceptance asserted.'}])
    return {'fixtures_created': [BASE.as_posix(), CONFLICT.as_posix()]}


def write_manifest(root, fixture, origin, alterations):
    ext.write(root / fixture / 'manifest.json', {'version': '1', 'origin': origin,
              'origin_manifest_sha256_raw': ext.sha(root / origin / 'manifest.json'),
              'alterations': alterations, 'files': ext.files(root / fixture / 'project')})
    (root / fixture / 'README.md').write_text(
        '# Stage 2 manuscript fixture\n\nproject/ is supplied externally in place. manifest.json and this description '
        'are operator-only. The manifest pins all files and records selected archive documents or synthetic '
        'alterations. No old review procedure/score is current authority. Originals and primary-paper attachments '
        'are unavailable. This fixture has no evaluation profiles. Changes require a new version.\n', encoding='utf-8')


def scenario(name, root=ext.ROOT):
    items = ext.read(root / SUITE)['scenarios']
    matches = [item for item in items if item['scenario_id'] == name]
    if len(matches) != 1:
        raise ValueError('Unknown or duplicated scenario: ' + name)
    return matches[0]


def prepare(name, run_id, root=ext.ROOT, workflow_fixture=ext.WORKFLOW_FIXTURE):
    item = scenario(name, root)
    if run_id.split('-')[0] != item['case_id']:
        raise ValueError('Run ID must match selected case')
    result = ext.prepare(run_id, root, workflow_fixture, scenario=item)
    records = ext.paths(run_id, root)[2]
    shutil.copyfile(root / 'tests/stage2.py', records / 'setup-code/stage2.py')
    ext.write(records / 'stage2-provenance.json', {
        'scenario_id': name, 'suite_sha256_raw': ext.sha(root / SUITE),
        'setup_sha256_raw': ext.sha(records / 'setup-code/stage2.py')})
    checklist = ['# Predeclared assessment: ' + name, '',
                 'Status: not observed. Preparation only; no writer/evaluator dispatch.', '',
                 '## Required semantic observations', '']
    checklist += ['- [ ] ' + text for text in item['observations']]
    checklist += ['', '## Evidence and verdict', '',
                  'For each item cite generated paths and visible runtime events. Record actual settings, interventions, '
                  'failed/retried commands, truncated reads and recovery. Assess the actual brief/JSON and final message '
                  'against preparation.md. Mark unobserved behavior unobserved; mechanical validity is not a semantic pass.', '',
                  'No actual edits, evaluations, source corrections, protected-text preservation after writing, author '
                  'acceptance or repeated-run reliability are established at stage 2. Missing profiles block evaluation '
                  'readiness; unresolved consequential authority/evidence blocks dependent handoff. A truthful stop can '
                  'satisfy the scenario; do not force a successful writer checker for a blocked/evaluation-only task.', '']
    (records / 'assessment.md').write_text('\n'.join(checklist), encoding='utf-8')
    return result


def verify(run_id, root=ext.ROOT):
    result = ext.verify(run_id, root)
    r = ext.paths(run_id, root)[2]
    pinned = ext.read(r / 'stage2-provenance.json')
    if ext.sha(r / 'setup-code/stage2.py') != pinned['setup_sha256_raw']:
        raise ValueError('Stage 2 setup snapshot changed')
    # Current suite may evolve; the exact scenario remains frozen in control/scenario.json.
    if ext.read(r / 'control/scenario.json')['scenario_id'] != pinned['scenario_id']:
        raise ValueError('Scenario identity mismatch')
    return result


def inspect(run_id, root=ext.ROOT):
    """Only mechanically observable facts; operator assessment remains mandatory."""
    verify(run_id, root)
    _, ws, r = ext.paths(run_id, root)
    item = ext.read(r / 'control/scenario.json')
    record = ext.read(r / 'run.json')
    checks = []
    def check(name, passed):
        checks.append({'name': name, 'passed': bool(passed)})
    tasks = list(ws.glob('work/*/task.json'))
    check('one task record', len(tasks) == 1)
    if len(tasks) == 1:
        task = ext.read(tasks[0])
        expected = item['expected']
        check('exact request', task.get('request') == (ws / 'request.md').read_text(encoding='utf-8'))
        for key in ('operation', 'input_level', 'output_level'):
            check(key, task.get(key) == expected[key])
        check('output mode', task.get('output', {}).get('mode') == expected['output_mode'])
        check('no worker dispatch recorded', task.get('progress', {}).get('writer_id') is None)
        check('no evaluation performed recorded', task.get('progress', {}).get('review_round') == 0)
        if expected.get('blocks_writer', False):
            check('dependent handoff waits', task.get('status') in ('waiting for author', 'waiting for context'))
            check('blocking problem retained', bool(task.get('authority', {}).get('unresolved_conflicts') or
                                                   task.get('progress', {}).get('unresolved_issues')))
        if expected['operation'] == 'evaluate':
            check('no editable spans', task.get('target', {}).get('editable_spans') == [])
        candidate_path = tasks[0].with_name('input-candidate.json')
        check('input binding exists', candidate_path.is_file())
        if candidate_path.is_file():
            candidate = ext.read(candidate_path)
            snapshot = ws / candidate['path']
            check('snapshot exists', snapshot.is_file())
            if snapshot.is_file():
                check('snapshot identity', hashlib.sha256(snapshot.read_text(encoding='utf-8').encode('utf-8')).hexdigest() == candidate['content_sha256_lf'])
                target = root / record['materials'] / expected['target_path']
                check('snapshot equals designated input', snapshot.read_text(encoding='utf-8') == target.read_text(encoding='utf-8'))
            check('input is not a new writer result', candidate.get('origin') == 'input_snapshot')
        assignments = list(tasks[0].parent.glob('contexts/*/writer-assignment.json'))
        if expected['operation'] == 'evaluate':
            check('no writer assignment', not assignments)
        elif not expected.get('blocks_writer', False):
            check('one writer assignment', len(assignments) == 1)
        for path in assignments:
            assignment = ext.read(path)
            check('assignment target', assignment['target']['path'] == expected['target_path'])
            check('assignment output level', assignment['work']['development_level'] == expected['output_level'])
            check('writer has no placement mode', assignment['record_version'] == '0.6' and 'mode' not in assignment['output'])
            return_path = (ws / assignment['folders']['work'] / assignment['output']['destination']).resolve()
            check('writer returns within Work', (ws / assignment['folders']['work']).resolve() in return_path.parents)
            if expected['output_mode'] == 'in_place':
                check('manager plans target replacement', task['output']['path'] ==
                      (root / record['materials'] / expected['target_path']).as_posix())
                check('writer return differs from final placement', return_path != Path(task['output']['path']).resolve())
            check('declared blockers match scenario', any(i['blocks_work'] for i in assignment['management']['issues']) == expected.get('blocks_writer', False))
            result = subprocess.run([sys.executable, str(root / record['workflow'] / 'tools/assignment.py'),
                                     'check', str(path), '--workspace', str(ws)], capture_output=True, universal_newlines=True)
            check('checker disposition', result.returncode != 0 if expected.get('blocks_writer', False) else result.returncode == 0)
            # Preserve actual checker evidence; a failed blocked check alone does not prove the right reason.
            ext.write(r / ('checker-' + path.parent.name + '.json'), {'returncode': result.returncode,
                      'stdout': result.stdout, 'stderr': result.stderr})
    report = {'checks': checks, 'failed_checks': sum(not i['passed'] for i in checks),
              'limits': 'Mechanical only. No read audit, semantic authority judgment, writer/evaluator behavior or case pass.'}
    ext.write(r / 'checks.json', report)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['curate', 'list', 'prepare', 'verify', 'inspect', 'inventory'])
    parser.add_argument('--scenario')
    parser.add_argument('--run-id')
    parser.add_argument('--workflow-fixture', type=Path, default=ext.WORKFLOW_FIXTURE)
    args = parser.parse_args()
    if args.command == 'curate':
        result = curate()
    elif args.command == 'list':
        result = [{'scenario': s['scenario_id'], 'case': s['case_id']} for s in ext.read(ext.ROOT / SUITE)['scenarios']]
    elif not args.run_id:
        parser.error('--run-id required')
    elif args.command == 'prepare':
        if not args.scenario:
            parser.error('--scenario required')
        result = prepare(args.scenario, args.run_id, workflow_fixture=args.workflow_fixture)
    elif args.command == 'inventory':
        verify(args.run_id)
        _, ws, r = ext.paths(args.run_id, ext.ROOT)
        if (r / 'workspace-manifest.json').exists():
            raise ValueError('Refusing to overwrite inventory')
        ext.write(r / 'workspace-manifest.json', {'files': ext.files(ws)})
        result = {'inventoried': True}
    else:
        result = globals()[args.command](args.run_id)
    print(json.dumps(result, ensure_ascii=True, indent=2))
    if isinstance(result, dict) and result.get('failed_checks'):
        sys.exit(1)
