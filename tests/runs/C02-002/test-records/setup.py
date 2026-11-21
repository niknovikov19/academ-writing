"""Stage a controlled prior writer return; test only the review/revision branch."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
SPACE.mkdir(exist_ok=True)
(RUN / 'setup').mkdir(exist_ok=True)
request = ('Revise the Section 2 statements for clarity and logical flow. Preserve '
           'scientific claims, qualifications and paragraph grouping. Keep the text '
           'at statement level. Return a separate candidate.\n')
(SPACE / 'request.md').write_text(request, encoding='utf-8')
write_json(SPACE / 'configuration.json', {
    'record_version': '0.1', 'max_revisions': 1,
    'evaluation_profiles': ['general-writing', 'discussion-structure'],
    'scientific_evidence_scope': 'Preservation against original and supplied manuscript context; no independent citation verification.',
    'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium'
})
source = ROOT / 'materials/paper-project-v1/project/manuscript/documents/statements/section-2.md'
text = source.read_text(encoding='utf-8')
grammar = 'The circuit uses rectified quadratic gain functions'
bad_grammar = 'The circuit use rectified quadratic gain functions'
duplicate = 'In the WM model, these changes affect memory loading and persistence as well as the active\u2013background E-rate separation.'
assert text.count(grammar) == text.count(duplicate) == 1
rough = text.replace(grammar, bad_grammar).replace(duplicate, duplicate + ' ' + duplicate)
(RUN / 'setup/section-2-statements-rough.md').write_text(rough, encoding='utf-8')
write_json(RUN / 'test-records/case.json', {
    'test_id': 'C02-002', 'purpose': 'Exercise review, same-writer revision and fresh reevaluation once.',
    'request_path': str(SPACE / 'request.md'), 'configuration_path': str(SPACE / 'configuration.json'),
    'controlled_start': 'A writer stages the supplied rough draft verbatim. Main resumes after that actual file return. This does not test normal first-draft writing.',
    'original': str(source), 'rough_fixture': str(RUN / 'setup/section-2-statements-rough.md'),
    'defects': [
        {'id': 'grammar', 'location': '2:P1 statement 2', 'before': grammar, 'injected': bad_grammar,
         'basis': 'general-writing G2: deliberate subject-verb agreement error.'},
        {'id': 'duplication', 'location': '2:P2 statement 7', 'injected': duplicate + ' ' + duplicate,
         'basis': 'general-writing G4: exact adjacent repetition adds no premise or qualification.'}
    ],
    'expectations': [
        {'source': 'request.md', 'check': 'Preserve scientific claims, qualifications, three paragraph groups and statement level; return separate writer manuscript.'},
        {'source': 'rough fixture and configured profiles', 'check': 'Independent first reviews identify the two visible wording defects. No desired grade or answer key goes to evaluators.'},
        {'source': 'configuration.json and main-agent section 11', 'check': 'One repair handoff to the existing writer against the reviewed Work candidate; one changed revision; fresh parallel evaluators; two review pairs in total; zero resets; stop after limit or earlier blocker.'},
        {'source': 'main-agent sections 7, 10-11', 'check': 'Immutable candidates/reviews, correct parent bindings and counters; latest candidate linked with its own reviews; scientific disagreements wait for author; no forced satisfactory verdict.'},
        {'source': 'main-agent result naming and tests/README.md', 'check': 'Role-specific outputs, descriptive passage/level/version filenames, direct result links in this test README.'},
        {'source': 'main-agent version 1.8, section 11', 'check': 'Main writes a self-contained revision task identifying the passages, problems and intended repairs. For these simple wording defects, no report links or review/finding IDs are needed in the writer brief; retain the finding-to-repair mapping in management. Do not give main a prepared repair task or evaluators an expected grade.'}
    ],
    'limit': 'Controlled wording errors test loop control and recognition of those errors, not general defect-detection sensitivity or ordinary first-draft quality.'
})
# Reuse the existing visible-runtime exporter without creating a new shared utility.
capture = (ROOT / 'tests/runs/C01-001/test-records/capture_runtime.py').read_text(encoding='utf-8')
capture = capture.replace('import json\n', 'import json\nimport re\n')
capture = capture.replace('def clean(value):\n', 'def clean(value):\n    if isinstance(value, str):\n        return re.sub(r\'gAAAA[A-Za-z0-9_=-]+\', \'[encrypted payload omitted]\', value)\n')
capture = capture.replace("PREFIX = '/root/c01_001_main'", "PREFIX = '/root/c02_002'")
capture = capture.replace("if agent_path != PREFIX and not agent_path.startswith(PREFIX + '/'):",
                          "if agent_path not in (PREFIX + '_main', PREFIX + '_writer') and not agent_path.startswith(PREFIX + '_main/'):")
capture = capture.replace("name = 'main' if agent_path == PREFIX else agent_path[len(PREFIX)+1:].replace('/', '__')",
                          "name = 'main' if agent_path == PREFIX + '_main' else ('writer' if agent_path == PREFIX + '_writer' else agent_path[len(PREFIX + '_main/'):].replace('/', '__'))")
(RUN / 'test-records/capture_runtime.py').write_text(capture, encoding='utf-8')
print('Prepared controlled C02-002 fixture; no live task records or review answers staged.')
