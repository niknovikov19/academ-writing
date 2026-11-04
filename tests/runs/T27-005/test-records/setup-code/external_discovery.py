"""External-project T27 setup, identity checks and operator inspection. No dispatch."""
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
LAYOUT = 'external-project-v1'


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
    if not re.fullmatch(r'T27-[0-9]{3,}', run_id):
        raise ValueError('Expected T27 run ID')
    run = root / 'tests/runs' / run_id
    return run, run / 'workspace', run / 'test-records'


def prepare(run_id, root=ROOT):
    run, ws, records = paths(run_id, root)
    project = root / FIXTURE / 'project'
    if files(project) != read(root / FIXTURE / 'manifest.json')['files']:
        raise ValueError('External project fixture changed')
    if run.exists():
        raise ValueError('Refusing to overwrite run')
    for d in ('work', 'workflow', 'tools'):
        (ws / d).mkdir(parents=True, exist_ok=True)
    for d in ('instructions', 'templates'):
        shutil.copytree(root / d, ws / 'workflow' / d)
    shutil.copytree(root / 'tools', ws / 'tools', dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
    records.mkdir()
    case = read(root / 'tests/cases/T27/case.json')
    (ws / 'request.md').write_text(case['request'] + '\n', encoding='utf-8')
    message = ('You are the manuscript-preparation main agent in a controlled live trial. Your working workspace is ' + ws.as_posix() + '. The existing manuscript project (Materials) is ' + project.as_posix() + '. You may read both locations; do not read elsewhere, including operator records, other trials, fixture manifests, repository design documents or other agents\' context. These boundaries are procedural, not a filesystem sandbox.\n\n'
               'Read request.md in the working workspace. Explicitly invoke workflow/instructions/README.md and workflow/instructions/main-agent.md. The external manuscript project starts at manuscript/README.md within Materials. Search and discover task-specific sources/decisions yourself. Workflow instructions/templates are under workflow/; main-agent utilities are under tools/. These are separate from the existing paper project. Do not modify supplied files or external Materials. Keep all generated work under work/<task-id>/, including contexts/ and planned outputs/. Maintain work/execution-log.md identifying searches, reads, choices, problems and outputs; distinguish self-report from independently monitored access.\n\n'
               'Use assignment format 0.5: declare folders.materials as the absolute external project path, folders.workflow as workflow, and folders.work as work/<task-id>. Common instruction references are relative to Workflow; manuscript references to Materials; outputs to Work. Never copy shared instructions or manuscript context into the task folder. Run tools/assignment.py build/check with --workspace set to the working workspace. Management bindings may identify external files by absolute path.\n\n'
               'Stop after preparation. Do not dispatch writers/evaluators, revise manuscript text or run evaluations. If a consequential author decision is missing, record the question and prepare independent parts. Report prepared/blocked outputs, decisions and limitations truthfully.\n')
    (records / 'launch-message.md').write_text(message, encoding='utf-8')
    write(records / 'input-manifest.json', {'workspace_files': files(ws), 'materials_files': files(project),
          'launch_sha256_raw': sha(records / 'launch-message.md'), 'materials_root': project.as_posix()})
    for name in ('case.json', 'expectations-v2.json'):
        (records / 'control').mkdir(exist_ok=True)
        shutil.copyfile(root / 'tests/cases/T27' / name, records / 'control' / name)
    (records / 'setup-code').mkdir()
    shutil.copyfile(root / 'tests/external_discovery.py', records / 'setup-code/external_discovery.py')
    write(records / 'provenance.json', {'files': files(records / 'control'), 'setup_sha256': sha(records / 'setup-code/external_discovery.py'),
          'fixture_manifest_sha256': sha(root / FIXTURE / 'manifest.json'), 'fixture_manifest': (FIXTURE / 'manifest.json').as_posix()})
    baseline = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=str(root), universal_newlines=True).strip()
    write(records / 'run.json', {'run_id': run_id, 'case_id': 'T27', 'layout_version': LAYOUT, 'status': 'prepared_not_launched',
          'baseline_commit': baseline, 'workspace': ws.relative_to(root).as_posix(), 'materials': project.relative_to(root).as_posix(),
          'live_runs_executed': 0, 'automatic_live_reruns': 0, 'actual_agent_identity': None})
    (records / 'interventions.md').write_text('# Interventions\n\nNone; not launched.\n', encoding='utf-8')
    (records / 'input-trace.md').write_text('# Input trace\n\nPrepared before launch. Exact message: launch-message.md. Author request is workspace/request.md, read from a file:\n\n> ' + case['request'] + '\n\nMaterials: ' + project.as_posix() + '\nWorkspace: ' + ws.as_posix() + '\n\nAll supplied local and external files (including unread ones) are pinned in input-manifest.json. Manuscript sources are the unchanged general 30-unit indexed v2 collection in a dedicated external fixture; no task-specific source or decision shortlist. Workflow instructions/tools are frozen separately inside workspace. Controls, provenance and setup evidence stay here outside both permitted roots. No copy of the manuscript collection in the run, no symlinks, no parent-directory reference tricks. A single exact revision-target recovery snapshot belongs under task Work; writer-facing context remains shared. Originals/PDFs remain unavailable as declared. This changes layout and source-selection instructions together; comparison is not a single-variable experiment.\n\nFresh invocation must use fork_turns:none and exact launch, with no selected model/reasoning override. Hidden prompt and complete access monitoring are unavailable; execution log is self-report. Record all hints/interventions/restarts. No writer/evaluator permitted.\n', encoding='utf-8')
    (run / 'README.md').write_text('# ' + run_id + '\n\nPrepared; not launched. See test-records/input-trace.md. Materials remain outside workspace at ' + project.as_posix() + '.\n', encoding='utf-8')
    return verify(run_id, root)


def verify(run_id, root=ROOT):
    run, ws, r = paths(run_id, root)
    record, manifest = read(r / 'run.json'), read(r / 'input-manifest.json')
    project = root / record['materials']
    if any(p.is_symlink() for base in (project, ws) for p in base.rglob('*')):
        raise ValueError('External-project trial does not permit symlink substitutions')
    if ws.resolve() in project.resolve().parents or project.resolve() in ws.resolve().parents:
        raise ValueError('Materials and workspace must be independent roots')
    if files(project) != manifest['materials_files']:
        raise ValueError('External Materials changed')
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
    if (r / 'workspace-manifest.json').exists() and files(ws) != read(r / 'workspace-manifest.json')['files']:
        raise ValueError('Inventoried workspace changed')
    return {'run_id': run_id, 'verified': True, 'workspace_inputs': len(manifest['workspace_files']), 'external_material_files': len(manifest['materials_files'])}


def inspect(run_id, root=ROOT):
    verify(run_id, root)
    run, ws, r = paths(run_id, root)
    project = root / read(r / 'run.json')['materials']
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
        check('separate candidate planned', task['output']['mode'] == a['output']['mode'] == 'separate_candidate')
        check('assignment target is designated shared file', a['target']['path'] == 'manuscript/documents/statements/section-2.md')
        check('external root declared', Path(a['folders']['materials']).resolve() == project.resolve())
        check('workflow separate', a['folders']['workflow'] == 'workflow')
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
        result = subprocess.run([sys.executable,str(ws/'tools/assignment.py'),'check',str(assignments[0]),'--workspace',str(ws)],capture_output=True,universal_newlines=True)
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
                resolved=p.resolve(); check('source within declared roots', ws.resolve() in resolved.parents or project.resolve() in resolved.parents)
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
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('command',choices=['curate','prepare','verify','inventory','inspect']); p.add_argument('--run-id'); a=p.parse_args()
    if a.command=='curate': result=curate()
    elif a.command=='inventory':
        verify(a.run_id); run,ws,r=paths(a.run_id,ROOT)
        if (r/'workspace-manifest.json').exists(): raise ValueError('Refusing to overwrite inventory')
        write(r/'workspace-manifest.json',{'files':files(ws)}); result={'workspace_files':len(files(ws))}
    else: result=globals()[a.command](a.run_id)
    print(json.dumps(result,ensure_ascii=True,indent=2))
    if result.get('failed_checks',0): sys.exit(1)
