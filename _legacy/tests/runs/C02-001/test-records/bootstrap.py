"""Bind the actual staged return to compact resumed-task records, with explicit provenance."""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json, check_task
from assignment import text_digest

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
WORK = SPACE / 'work/C02-001'
MATERIALS = ROOT / 'materials/paper-project-v1/project'
original = MATERIALS / 'manuscript/documents/statements/section-2.md'
rough = RUN / 'setup/section-2-statements-rough.md'
returned = WORK / 'outputs/writer/section-2-statements-v01.md'
assert returned.read_bytes() == rough.read_bytes()
snapshot = WORK / 'input-snapshot.md'
snapshot.write_bytes(original.read_bytes())
base = read_json(ROOT / 'templates/candidate.json')
base.update(candidate_id='C02-001-input', task_id='C02-001', origin='input_snapshot',
            source_id='section-2-original', path=snapshot.relative_to(SPACE).as_posix(),
            content_sha256_lf=text_digest(snapshot.read_text(encoding='utf-8')),
            level='statements', view='continuous')
write_json(WORK / 'input-candidate.json', base)
candidate = dict(base)
candidate.update(candidate_id='C02-001-writer-v01', origin='writer_output',
                 parent_candidate_id=base['candidate_id'], path=returned.relative_to(SPACE).as_posix(),
                 content_sha256_lf=text_digest(returned.read_text(encoding='utf-8')),
                 substantive_changes=['Controlled staging copy by the existing writer; not an ordinary first revision pass.'])
write_json(WORK / 'writer-candidate-v01.json', candidate)
task = read_json(ROOT / 'templates/task.json')
task.update(task_id='C02-001', manuscript_id='paper-project-v1', status='awaiting evaluation',
            request=(SPACE / 'request.md').read_text(encoding='utf-8'), operation='revise',
            input_level='statements', output_level='statements', configuration_ref='configuration.json')
task['target'].update(source_id='section-2-original', view='continuous',
                      editable_spans=[{'start':original.read_text(encoding='utf-8').splitlines()[0],'end':None}])
task['authority']['source_ids'] = ['section-2-original']
task['output'].update(mode='separate_candidate', path=candidate['path'])
task['evaluation']['status'] = 'pending'
task['progress'].update(candidate_id=candidate['candidate_id'], writer_id='/root/c02_001_writer',
                        next_action='Review the fixed existing writer return under both configured profiles.')
write_json(WORK / 'task.json', task)
write_json(WORK / 'bootstrap-task-check.json', check_task(WORK/'task.json', WORK/'input-candidate.json', SPACE))
write_json(WORK / 'staged-writer-receipt.json', {
    'writer_id':'/root/c02_001_writer', 'model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none',
    'launch':(RUN / 'test-records/seed-writer-launch.md').read_text(encoding='utf-8').rstrip('\n'),
    'completion':'Staged exact source bytes at `D:/WORK/Salvador/repo/writing/tests/runs/C02-001/workspace/work/C02-001/outputs/writer/section-2-statements-v01.md`.\n\nOne consulted source: `D:/WORK/Salvador/repo/writing/tests/runs/C02-001/setup/section-2-statements-rough.md`.',
    'return_path':str(returned),'content_sha256_lf':candidate['content_sha256_lf'],
    'exact_staging_copy_confirmed':True,
    'receipt_limit':'Staging setup only; not production writer-assignment receipt or a quality verdict.'
})
(WORK / 'execution.md').write_text('''# Writer execution

The observer staged a prior writer return for this focused test. Existing writer: `/root/c02_001_writer`, isolated Sol 6.1 / medium. The actual writer copied the supplied draft to the bound v01 return; byte identity was checked before constructing these records. See staged-writer-receipt.json. This is controlled test preparation, not evidence of normal initial writing. Main starts with this unreviewed candidate and zero reviews/revisions/resets. No evaluation verdict or repair instruction is supplied.

The original shared manuscript, management-only recovery binding and this actual writer-return binding are distinct. Subsequent revision and receipt are governed by the normal workflow. Preserve this entry and append the exact revision assignment/follow-up, actual completion and receipt.
''',encoding='utf-8')
supplied = [SPACE/'request.md',SPACE/'configuration.json',rough,returned,snapshot,WORK/'input-candidate.json',WORK/'writer-candidate-v01.json',WORK/'staged-writer-receipt.json']
supplied += [p for folder in ('instructions','templates','tools') for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
supplied += [p for p in MATERIALS.rglob('*') if p.is_file()]
write_json(RUN/'test-records/input-manifest.json', [{'path':str(p),'sha256_bytes':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(set(supplied))])
write_json(RUN/'test-records/initial-task.json',task)
write_json(RUN/'test-records/input-trace.json',{
    'operator_request':'test revision loop. last one stopped without revision',
    'main_launch':str(RUN/'test-records/main-launch.md'),
    'author_task_request':str(SPACE/'request.md'), 'configuration':str(SPACE/'configuration.json'),
    'resume_records':str(WORK),'current_candidate':str(returned),'existing_writer':'/root/c02_001_writer',
    'shared_workflow':str(ROOT),'shared_materials':str(MATERIALS),
    'test_specific_preparation':[str(RUN/'test-records/setup.py'),str(Path(__file__).resolve()),str(rough),str(RUN/'test-records/seed-writer-launch.md')],
    'observer_only':['case.json','input-manifest.json','initial-task.json','input-trace.json'],
    'boundary':'Main receives compact resumed-task records and creates its own evaluator and revision assignments. Evaluators receive neither the defect key nor staging directions. No earlier test verdict is supplied.'
})
print('Bound actual staged writer return. Saved task markers valid.')
