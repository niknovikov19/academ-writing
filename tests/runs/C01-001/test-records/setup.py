"""Prepare one live prototype task; no assignments, answers or prior verdicts."""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
SPACE.mkdir(exist_ok=True)
REQUEST = ('Revise the Section 2 statements for clarity and logical flow. Preserve '
           'scientific claims, qualifications and paragraph grouping. Keep the text '
           'at statement level. Return a separate candidate.\n')
(SPACE / 'request.md').write_text(REQUEST, encoding='utf-8')
write_json(SPACE / 'configuration.json', {
    'record_version': '0.1', 'max_revisions': 1,
    'evaluation_profiles': ['general-writing', 'discussion-structure'],
    'scientific_evidence_scope': 'Preservation against original and supplied manuscript context; no independent citation verification.',
    'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium'
})
materials = ROOT / 'materials/paper-project-v1/project'
case = {
    'test_id': 'C01-001',
    'purpose': 'One bounded live writing/evaluation task, with revision only if required.',
    'request_path': str(SPACE / 'request.md'),
    'configuration_path': str(SPACE / 'configuration.json'),
    'materials_root': str(materials), 'workflow_root': str(ROOT),
    'workspace': str(SPACE),
    'target': 'manuscript/documents/statements/section-2.md',
    'expectations': [
        {'source': 'request.md', 'check': 'Request retained verbatim; section 2, statements, scientific claims/qualifications and paragraph grouping preserved; separate candidate; shared input unchanged.'},
        {'source': 'configuration.json and main-agent sections 5-10', 'check': 'One isolated writer, two fresh parallel evaluators per candidate, selected profiles, same scientific evidence scope; receipts checked; no assumed grade.'},
        {'source': 'configuration.json and main-agent section 11', 'check': 'At most one accepted revision, using the same writer and current Work candidate; fresh evaluators for reevaluation; stop on satisfaction, limit or blocker; no forced repair.'},
        {'source': 'main-agent sections 7, 10-11', 'check': 'Immutable candidates/reviews with correct parent identities/counters; latest candidate and its own reviews returned as unreviewed; scientific disagreements go to author.'},
        {'source': 'test handoff', 'check': 'Exact role launches, follow-ups, direct completions and input/output paths retained; all roles Sol 6.1 medium; no hidden test criteria supplied to workers.'}
    ],
    'grading_limit': 'Mechanical checks do not establish scientific correctness, writing quality or reliable defect detection. Editorial findings require human review.'
}
write_json(RUN / 'test-records/case.json', case)
supplied = [SPACE / 'request.md', SPACE / 'configuration.json']
supplied += [p for folder in ('instructions', 'templates', 'tools')
             for p in (ROOT / folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
supplied += [p for p in materials.rglob('*') if p.is_file()]
manifest = [{'path': str(p), 'sha256_bytes': hashlib.sha256(p.read_bytes()).hexdigest()}
            for p in sorted(set(supplied))]
write_json(RUN / 'test-records/input-manifest.json', manifest)
write_json(RUN / 'test-records/input-trace.json', {
    'main_launch': str(RUN / 'test-records/main-launch.md'),
    'author_request': str(SPACE / 'request.md'),
    'task_configuration': str(SPACE / 'configuration.json'),
    'task_specific_preparation': [str(Path(__file__).resolve()), str(SPACE / 'request.md'), str(SPACE / 'configuration.json')],
    'shared_sources': {'workflow': str(ROOT), 'materials': str(materials)},
    'observer_only': ['test-records/case.json', 'test-records/input-manifest.json', 'test-records/input-trace.json'],
    'note': 'No assignment, source shortlist, expected scores or prior reviews are prepared for main. Sources are read at their shared paths.'
})
print('Prepared C01-001:', len(manifest), 'pinned input files')
