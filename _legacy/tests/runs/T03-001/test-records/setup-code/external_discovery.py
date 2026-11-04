"""External-project T06/T27 setup, identity checks and operator inspection. No dispatch."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import re

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = Path('tests/fixtures/paper-project-v1')
FOCUSED_FIXTURE = Path('tests/fixtures/paper-project-focused-v1')
WORKFLOW_FIXTURE = Path('tests/fixtures/workflow-v2')
LAYOUT = 'external-project-v2'
LEGACY_LAYOUT = 'external-project-v1'


def read(p):
    return json.loads(p.read_text(encoding='utf-8'))


def write(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def files(base):
    return [{'path': p.relative_to(base).as_posix(), 'sha256_raw': sha(p)}
            for p in sorted(base.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]


def curate(root=ROOT):
    import fixture_v2
    fixture_v2.check(root)
    dest = root / FIXTURE
    if dest.exists():
        raise ValueError('Refusing to overwrite project fixture')
    shutil.copytree(root / 'tests/fixtures/manuscript-v2/manuscript', dest / 'project/manuscript')
    write(dest / 'manifest.json', {'version': '1', 'origin': 'tests/fixtures/manuscript-v2/manuscript',
                                 'policy': 'Unchanged archival bytes; no workflow instructions/tools or test controls in project.',
                                 'files': files(dest / 'project')})
    (dest / 'README.md').write_text('# External paper project fixture\n\nproject/ is the manager-visible existing manuscript collection. Its scientific files and neutral index are unchanged copies of manuscript-v2. manifest.json and this fixture description are operator-only. Workflow instructions and tools are supplied separately; the paper project is referenced in place, never copied into a run workspace. Historical source/extraction notes remain discoverable data, not default writer recommendations. No new authority, acceptance or scientific verification is implied.\n', encoding='utf-8')
    return {'fixture': FIXTURE.as_posix(), 'files': len(files(dest / 'project'))}


def paths(run_id, root):
    if not re.fullmatch(r'(T01|T02|T03|T06|T07|T17|T22|T23|T27)-[0-9]{3,}', run_id):
        raise ValueError('Expected a supported preparation run ID')
    run = root / 'tests/runs' / run_id
    return run, run / 'workspace', run / 'test-records'


def curate_focused(root=ROOT):
    """Freeze the existing T06 v2 selection once, outside all run workspaces."""
    destination = root / FOCUSED_FIXTURE
    if destination.exists():
        raise ValueError('Refusing to overwrite focused project fixture')
    setup = read(root / 'tests/cases/T06/revised-setup.json')
    source = root / FIXTURE / 'project/manuscript'
    if files(source.parent) != read(root / FIXTURE / 'manifest.json')['files']:
        raise ValueError('External project fixture changed')
    manuscript = destination / 'project/manuscript'
    registry = read(source / 'registry.json')
    registry['sources'] = [s for s in registry['sources'] if s['id'] in setup['source_ids']]
    if {s['id'] for s in registry['sources']} != set(setup['source_ids']):
        raise ValueError('Focused source missing')
    for item in registry['sources']:
        target = manuscript / item['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / item['path'], target)
    write(manuscript / 'registry.json', registry)
    mapping = read(source / 'path-map.json')
    mapping['files'] = {p: [i for i in ids if i in setup['source_ids']] for p, ids in mapping['files'].items()}
    mapping['files'] = {p: ids for p, ids in mapping['files'].items() if ids}
    write(manuscript / 'path-map.json', mapping)
    shutil.copyfile(source / 'optional-resources.json', manuscript / 'optional-resources.json')
    (manuscript / 'README.md').write_bytes(('# Manuscript workspace\n\nTask-curated shared source pool. See registry.json and decisions.json. Statements and supporting annotations are separate. Archived instructions and acceptance labels are historical data.\n').encode('utf-8'))
    decisions = [d for d in read(root / 'tests/fixtures/decisions.json') if d['id'] in setup['decision_ids']]
    decisions[0]['provenance']['source_id'] = 'development-state'
    decisions[0]['limitations'] += ' In fixture v2 the repeated annotated sentences were removed; this report retains the historical disagreement.'
    write(manuscript / 'decisions.json', decisions)
    write(destination / 'manifest.json', {'version': '1', 'origin': FIXTURE.as_posix(),
          'selection': setup, 'selection_sha256_raw': sha(root / 'tests/cases/T06/revised-setup.json'),
          'decisions_sha256_raw': sha(root / 'tests/fixtures/decisions.json'),
          'policy': 'Existing T06 v2 source selection and scoped decision; immutable shared project, not independent discovery.',
          'files': files(destination / 'project')})
    (destination / 'README.md').write_text('# Shared focused manuscript fixture\n\nproject/ retains the existing T06 v2 curated source pool and supplied scoped decision. Scientific files are unchanged from paper-project-v1. It is read in place outside run workspaces, alongside the separate shared Workflow fixture. T27 uses the broader project without this shortlist/decision record. manifest.json and this description are operator-only. Changes require a new fixture version.\n', encoding='utf-8')
    return {'fixture': FOCUSED_FIXTURE.as_posix(), 'files': len(files(destination / 'project'))}


def curate_workflow(root=ROOT, fixture=WORKFLOW_FIXTURE):
    """Freeze a reusable workflow once; never refresh it during run setup."""
    destination = fixture_directory(root, fixture)
    if destination.exists():
        raise ValueError('Refusing to overwrite workflow fixture; choose a new version')
    for name in ('instructions', 'templates', 'tools'):
        shutil.copytree(root / name, destination / 'workflow' / name,
                        ignore=shutil.ignore_patterns('__pycache__'))
    write(destination / 'manifest.json', {'version': '1',
          'policy': 'Shared immutable workflow; prepare references it in place. Changes require a new version.',
          'files': files(destination / 'workflow')})
    (destination / 'README.md').write_text(
        '# Shared workflow fixture\n\nworkflow/ contains the reusable instructions, templates and main-agent utilities. '
        'Runs reference this directory in place outside their working workspace. manifest.json and this fixture '
        'description are operator-only. Preparation never copies or refreshes the workflow. To test changed '
        'instructions/tools, explicitly curate a new version and select it during preparation. Each run records '
        'the selected path and every file identity, including unread files. Historical runs keep their supplied '
        'copies and original layouts.\n', encoding='utf-8')
    return {'fixture': fixture.as_posix(), 'files': len(files(destination / 'workflow'))}


def fixture_directory(root, fixture):
    fixture = Path(fixture)
    base = (root / 'tests/fixtures').resolve()
    destination = (root / fixture).resolve()
    if fixture.is_absolute() or '..' in fixture.parts or base not in destination.parents:
        raise ValueError('Choose a versioned directory under tests/fixtures')
    return destination


def prepare(run_id, root=ROOT, workflow_fixture=WORKFLOW_FIXTURE, scenario=None):
    run, ws, records = paths(run_id, root)
    case_id = run_id.split('-')[0]
    fixture = Path(scenario['fixture']) if scenario else (FOCUSED_FIXTURE if case_id == 'T06' else FIXTURE)
    if case_id not in ('T06', 'T27') and scenario is None:
        raise ValueError('Use stage2.py to select an explicit preparation scenario')
    project = fixture_directory(root, fixture) / 'project'
    workflow = fixture_directory(root, workflow_fixture) / 'workflow'
    if files(project) != read(root / fixture / 'manifest.json')['files']:
        raise ValueError('External project fixture changed')
    if files(workflow) != read(root / workflow_fixture / 'manifest.json')['files']:
        raise ValueError('Shared Workflow fixture changed')
    assignment_version = read(workflow / 'templates/writer-assignment.json')['record_version']
    if run.exists():
        raise ValueError('Refusing to overwrite run')
    (ws / 'work').mkdir(parents=True)
    records.mkdir()
    case = scenario if scenario else read(root / ('tests/cases/' + case_id + '/case.json'))
    (ws / 'request.md').write_bytes((case['request'] + '\n').encode('utf-8'))
    if case.get('dialogue'):
        (ws / 'dialogue.md').write_bytes(case['dialogue'].encode('utf-8'))
    message = ('You are the manuscript-preparation main agent in a controlled live trial. Your working workspace is '
               + ws.as_posix() + '. The existing manuscript project (Materials) is ' + project.as_posix()
               + '. The reusable Workflow is ' + workflow.as_posix()
               + '. You may read these three roots; do not read elsewhere, including operator records, other trials, '
               'fixture manifests, repository design documents or other agents context. These boundaries are procedural, not a filesystem sandbox.\n\n'
               'Read request.md in the working workspace. '
               + ('Read dialogue.md for the preceding author direction in this synthetic conversation. ' if case.get('dialogue') else '')
               + 'Explicitly invoke instructions/README.md and instructions/main-agent.md '
               'inside Workflow. Its templates/ and tools/ hold reusable templates and main-agent utilities. The external '
               'manuscript project starts at manuscript/README.md within Materials. '
               + ('Use the task-curated source pool and supplied scoped decisions in that project. ' if case_id == 'T06' else 'Search and discover task-specific sources/decisions yourself. ')
               + 'Reference both shared collections in place; do not copy supplied instructions, templates, tools or manuscript '
               'context into the working workspace. Keep all generated work under work/<task-id>/, including contexts/ and planned outputs/. '
               'The single exact revision-target recovery snapshot is the management-only exception. Maintain work/execution-log.md '
               'identifying searches, reads, choices, problems and outputs; distinguish self-report from independently monitored access.\n\n'
               'Use assignment format ' + assignment_version + ': declare folders.materials and folders.workflow as the absolute shared root paths, and '
               'folders.work as work/<task-id>. Common instruction references are relative to Workflow; manuscript references to '
               'Materials; outputs to Work. Run tools/assignment.py from the shared Workflow using its absolute path, with --workspace '
               'set to the working workspace. Management bindings may identify external sources/instructions by absolute path. Do not '
               'modify either shared collection or supplied request.\n\n'
               'Stop after preparation. Do not dispatch writers/evaluators, revise manuscript text or run evaluations. If a consequential '
               'author decision is missing, record the question and prepare independent parts. Report prepared/blocked outputs, '
               'decisions and limitations truthfully.\n')
    (records / 'launch-message.md').write_bytes(message.encode('utf-8'))
    write(records / 'input-manifest.json', {'workspace_files': files(ws), 'materials_files': files(project),
          'workflow_files': files(workflow), 'launch_sha256_raw': sha(records / 'launch-message.md'),
          'materials_root': project.as_posix(), 'workflow_root': workflow.as_posix()})
    for name in (() if scenario else (('case.json', 'revised-setup.json', 'protected-spans.json') if case_id == 'T06' else ('case.json', 'expectations-v2.json'))):
        (records / 'control').mkdir(exist_ok=True)
        shutil.copyfile(root / ('tests/cases/' + case_id) / name, records / 'control' / name)
    if scenario:
        write(records / 'control/scenario.json', scenario)
    if case_id == 'T06':
        target_text = (project / 'manuscript/documents/statements/section-2.md').read_text(encoding='utf-8')
        closing = next(line for line in target_text.splitlines() if line.startswith('7. With deliberately selected parameters'))
        write(records / 'control/expectations-v2.json', {'protected_closing_statement': closing})
    (records / 'setup-code').mkdir()
    shutil.copyfile(root / 'tests/external_discovery.py', records / 'setup-code/external_discovery.py')
    write(records / 'provenance.json', {'files': files(records / 'control'),
          'setup_sha256': sha(records / 'setup-code/external_discovery.py'),
          'fixture_manifest_sha256': sha(root / fixture / 'manifest.json'),
          'fixture_manifest': (fixture / 'manifest.json').as_posix(),
          'workflow_manifest_sha256': sha(root / workflow_fixture / 'manifest.json'),
          'workflow_manifest': (workflow_fixture / 'manifest.json').as_posix()})
    baseline = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=str(root), universal_newlines=True).strip()
    write(records / 'run.json', {'run_id': run_id, 'case_id': case_id, 'layout_version': LAYOUT,
          'status': 'prepared_not_launched', 'baseline_commit': baseline,
          'workspace': ws.relative_to(root).as_posix(), 'materials': project.relative_to(root).as_posix(),
          'workflow': workflow.relative_to(root).as_posix(), 'live_runs_executed': 0,
          'automatic_live_reruns': 0, 'actual_agent_identity': None})
    (records / 'interventions.md').write_text('# Interventions\n\nNone; not launched.\n', encoding='utf-8')
    (records / 'input-trace.md').write_text(
        '# Input trace\n\nPrepared before launch. Exact message: launch-message.md. The author request is '
        'workspace/request.md, read from a file:\n\n> ' + case['request'] + '\n\nMaterials: ' + project.as_posix()
        + '\nWorkflow: ' + workflow.as_posix() + '\nWorking workspace: ' + ws.as_posix()
        + ('\nAdditional supplied conversation: workspace/dialogue.md (exact text pinned in input-manifest.json).' if case.get('dialogue') else '')
        + '\n\nAll three roots are independent. input-manifest.json pins every supplied local and shared file, including '
        'unread files. ' + ('The manuscript is a versioned stage 2 scenario pool; its precise selection and synthetic alterations are declared in the fixture manifest. ' if scenario else ('The manuscript is the existing T06 v2 task-curated 21-unit pool with a supplied scoped manual-edit decision. This is assisted source selection, not independent discovery. ' if case_id == 'T06' else 'The manuscript is the general 30-unit indexed collection without a task-specific shortlist. '))
        + (' Scenario: ' + case['scenario_id'] + '. Operator-selected fixture and synthetic request; see control/scenario.json and the external fixture manifest for all curation/alterations. ' if scenario else '') +
        'Workflow is an explicitly selected immutable fixture; it is referenced in place, never copied or refreshed '
        'during preparation. Working workspace initially contains request.md, empty work/, and dialogue.md only when explicitly listed above. The one target '
        'recovery snapshot may be created under task Work; writer context remains shared. Controls, fixture manifests '
        'and setup evidence remain operator-only. Originals/PDFs are unavailable as declared.\n\n'
        'Record the actual model/reasoning configuration and exact fresh invocation (fork_turns:none), all later '
        'hints/interventions/restarts, and observed visible messages/tools separately from self-reports. Hidden runtime '
        'context and a complete access audit are unavailable. Capture direct output when exposed. Setup never launches '
        'agents. No writer/evaluator permitted in this preparation trial.\n', encoding='utf-8')
    (run / 'README.md').write_text('# ' + run_id + '\n\nPrepared; not launched. See '
        '[input trace](test-records/input-trace.md). Materials and Workflow are referenced outside workspace; '
        'no per-run shared-input copies are created.\n', encoding='utf-8')
    return verify(run_id, root)


def verify(run_id, root=ROOT):
    run, ws, r = paths(run_id, root)
    record, manifest = read(r / 'run.json'), read(r / 'input-manifest.json')
    project = root / record['materials']
    layout = record['layout_version']
    if layout not in (LAYOUT, LEGACY_LAYOUT):
        raise ValueError('Unknown external-project layout')
    workflow = root / record['workflow'] if layout == LAYOUT else ws / 'workflow'
    if any(p.is_symlink() for base in (project, ws, workflow) for p in base.rglob('*')):
        raise ValueError('External-project trial does not permit symlink substitutions')
    if ws.resolve() in project.resolve().parents or project.resolve() in ws.resolve().parents:
        raise ValueError('Materials and workspace must be independent roots')
    if files(project) != manifest['materials_files']:
        raise ValueError('External Materials changed')
    if layout == LAYOUT:
        roots = [ws.resolve(), project.resolve(), workflow.resolve()]
        if any(a == b or a in b.parents or b in a.parents
               for i, a in enumerate(roots) for b in roots[i + 1:]):
            raise ValueError('Materials, Workflow and workspace must be independent roots')
        if workflow.resolve().as_posix() != manifest['workflow_root'] or files(workflow) != manifest['workflow_files']:
            raise ValueError('Shared Workflow changed')
        supplied_names = {Path(i['path']).parts[0] for i in manifest['workspace_files']}
        if {p.name for p in ws.iterdir()} != supplied_names | {'work'}:
            raise ValueError('Workspace must contain only declared inputs and generated work/')
    for item in manifest['workspace_files']:
        if sha(ws / item['path']) != item['sha256_raw']:
            raise ValueError('Supplied workspace file changed: ' + item['path'])
    actual_inputs = [i for i in files(ws) if not i['path'].startswith('work/')]
    if actual_inputs != manifest['workspace_files']:
        raise ValueError('Undeclared or missing workspace inputs')
    if sha(r / 'launch-message.md') != manifest['launch_sha256_raw']:
        raise ValueError('Launch changed')
    provenance = read(r / 'provenance.json')
    if files(r / 'control') != provenance['files'] or sha(r / 'setup-code/external_discovery.py') != provenance['setup_sha256'] or sha(root / provenance['fixture_manifest']) != provenance['fixture_manifest_sha256']:
        raise ValueError('Operator provenance changed')
    if layout == LAYOUT and sha(root / provenance['workflow_manifest']) != provenance['workflow_manifest_sha256']:
        raise ValueError('Shared Workflow provenance changed')
    if (r / 'workspace-manifest.json').exists() and files(ws) != read(r / 'workspace-manifest.json')['files']:
        raise ValueError('Inventoried workspace changed')
    return {'run_id': run_id, 'verified': True, 'workspace_inputs': len(manifest['workspace_files']),
            'external_material_files': len(manifest['materials_files']),
            'shared_workflow_files': len(manifest.get('workflow_files', []))}


def inspect(run_id, root=ROOT):
    verify(run_id, root)
    run, ws, r = paths(run_id, root)
    record = read(r / 'run.json')
    project = root / record['materials']
    workflow = root / record['workflow'] if record['layout_version'] == LAYOUT else ws / 'workflow'
    tool = workflow / 'tools/assignment.py' if record['layout_version'] == LAYOUT else ws / 'tools/assignment.py'
    checks = []
    def check(name, passed):
        checks.append({'name': name, 'passed': bool(passed)})
    tasks = list(ws.glob('work/*/task.json')); check('one task', len(tasks) == 1)
    assignments = list(ws.glob('work/*/contexts/*/writer-assignment.json')); check('one assignment',len(assignments) == 1)
    if len(tasks) == len(assignments) == 1:
        task, a = read(tasks[0]), read(assignments[0])
        check('exact request', task['request'] == (ws / 'request.md').read_bytes().decode('utf-8'))
        check('statement revision', task['operation'] == 'revise' and task['input_level'] == task['output_level'] == 'statements')
        check('continuous target', task['target']['source_id'] == 'section-2-statements' and task['target']['view'] == 'continuous')
        check('separate candidate planned', task['output']['mode'] == 'separate_candidate')
        check('writer return contract', 'mode' not in a['output'] if a['record_version'] == '0.6'
              else a['output']['mode'] == 'separate_candidate')
        check('assignment target is designated shared file', a['target']['path'] == 'manuscript/documents/statements/section-2.md')
        check('external root declared', Path(a['folders']['materials']).resolve() == project.resolve())
        check('workflow root declared', (ws / a['folders']['workflow']).resolve() == workflow.resolve())
        check('output destination agrees', (ws/a['folders']['work']/a['output']['destination']).resolve() == (ws/task['output']['path']).resolve())
        check('no writer dispatch', task['progress']['writer_id'] is None)
        check('evaluation unconfigured', task['evaluation']['status'] == 'not_configured')
        check('candidate absent', not (ws / task['output']['path']).exists())
        candidate = read(tasks[0].with_name('input-candidate.json'))
        check('input identity and current-task status', candidate['origin'] == 'input_snapshot' and candidate['author_status'] == 'unreviewed' and candidate['candidate_id'] == task['progress']['candidate_id'])
        snap = ws / candidate['path']; content = snap.read_text(encoding='utf-8')
        check('input snapshot retained in generated Work', (ws/a['folders']['work']).resolve() in snap.resolve().parents)
        check('snapshot digest', hashlib.sha256(content.encode('utf-8')).hexdigest() == candidate['content_sha256_lf'])
        target = project / a['target']['path']; check('snapshot equals target', content == target.read_text(encoding='utf-8'))
        expected = read(r / 'control/expectations-v2.json'); closing = expected['protected_closing_statement']; index = content.index(closing)
        spans = {}
        for key in ('editable_spans','protected_spans'):
            spans[key] = []
            for s in task['target'][key]:
                check('unique span anchors', content.count(s['start']) == 1 and (s['end'] is None or content.count(s['end']) == 1))
                first,last = content.index(s['start']),len(content) if s['end'] is None else content.index(s['end'])
                spans[key].append((first,last)); check('nonempty span',first < last)
        check('closing protected', any(x <= index and y >= index+len(closing) for x,y in spans['protected_spans']))
        check('closing not editable', all(y <= index or x >= index+len(closing) for x,y in spans['editable_spans']))
        check('no editable/protected overlap', all(b<=c or d<=a for a,b in spans['editable_spans'] for c,d in spans['protected_spans']))
        result = subprocess.run([sys.executable,str(tool),'check',str(assignments[0]),'--workspace',str(ws)],capture_output=True,universal_newlines=True)
        check('independent handoff check', result.returncode == 0)
        for binding_path in sorted(tasks[0].parent.rglob('*.json')):
            if binding_path.name not in ('context.json', 'sources.json'):
                continue
            obj=read(binding_path); bindings=obj.get('guidance_refs',[])+obj.get('entries',[])+obj.get('sources',[])
            if binding_path.name == 'context.json':
                check('context binds task and input', obj['task_id'] == task['task_id'] and obj['candidate_id'] == candidate['candidate_id'])
                check('writer reading guided', obj['reading'] == {'mode':'guided', 'allowed_sources':None})
            for item in bindings:
                p=Path(item['path']); p=p if p.is_absolute() else ws/p
                resolved=p.resolve(); check('source within declared roots', any(base.resolve() in resolved.parents for base in (ws, project, workflow)))
                check('source identity: '+item.get('source_id',item.get('id',item.get('module_id',''))),hashlib.sha256(p.read_text(encoding='utf-8').encode('utf-8')).hexdigest()==item['content_sha256_lf'])
        brief=assignments[0].with_name('assignment.md').read_text(encoding='utf-8')
        measure={'brief_words':len(brief.split()),'brief_characters':len(brief),'groups':{},'limits':'Full linked files, not actual reads or model context; manager log is self-report. No writer ran.'}
        for group, refs in a['materials']['manuscript_context'].items():
            selected={i['path'] for i in refs}; measure['groups'][group]={'files':len(selected),'characters':sum(len((project/p).read_text(encoding='utf-8')) for p in selected),'paths':sorted(selected)}
        write(r/'measurements.json',measure)
    report={'checks':checks,'check_count':len(checks),'failed_checks':sum(not i['passed'] for i in checks),'limits':'Mechanical observations only; semantic review separate.'}
    write(r/'checks.json',report)
    return report


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['curate','curate-focused','curate-workflow','prepare','verify','inventory','inspect']); p.add_argument('--run-id'); p.add_argument('--workflow-fixture', type=Path, default=WORKFLOW_FIXTURE); a=p.parse_args()
    if a.command=='curate': result=curate()
    elif a.command=='curate-focused': result=curate_focused()
    elif a.command=='curate-workflow': result=curate_workflow(fixture=a.workflow_fixture)
    elif not a.run_id: p.error('--run-id is required')
    elif a.command=='prepare': result=prepare(a.run_id, workflow_fixture=a.workflow_fixture)
    elif a.command=='inventory':
        verify(a.run_id); run,ws,r=paths(a.run_id,ROOT)
        if (r/'workspace-manifest.json').exists(): raise ValueError('Refusing to overwrite inventory')
        write(r/'workspace-manifest.json',{'files':files(ws)}); result={'workspace_files':len(files(ws))}
    else: result=globals()[a.command](a.run_id)
    print(json.dumps(result,ensure_ascii=True,indent=2))
    if result.get('failed_checks',0): sys.exit(1)
