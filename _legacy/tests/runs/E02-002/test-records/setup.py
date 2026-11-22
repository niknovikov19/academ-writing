"""Retest evaluator reading boundaries and completion messages."""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json
from assignment import text_digest

RUN = Path(__file__).resolve().parents[1]
SPACE = RUN / 'workspace'
assert not SPACE.exists(), 'Do not overwrite an existing run'
SPACE.mkdir()
target = ROOT / 'tests/runs/C02-002/workspace/work/C02-002/outputs/writer/section-2-statements-v02.md'
original = ROOT / 'materials/paper-project-v1/project/manuscript/documents/statements/section-2.md'
assert text_digest(target.read_text(encoding='utf-8')) == text_digest(original.read_text(encoding='utf-8'))
(SPACE/'request.md').write_text('Evaluate the existing Section 2 statements using the general-writing and Discussion-structure profiles. Assess the current text at statement level against the applicable writing requirements. Use the supplied original and manuscript context to check scientific preservation. Return two separate reviews. Do not revise the manuscript.\n', encoding='utf-8')
(SPACE/'writing-request.md').write_bytes((ROOT/'tests/runs/C02-002/workspace/request.md').read_bytes())
write_json(SPACE/'configuration.json', {
    'record_version':'0.1','max_revisions':0,
    'evaluation_profiles':['general-writing','discussion-structure'],
    'scientific_evidence_scope':'Preservation against the supplied original and manuscript context; independent citation verification excluded.',
    'target_path':str(target),'comparison_path':str(original),
    'original_writing_request_ref':'writing-request.md',
    'model':'gpt-6.1-sol','reasoning_effort':'medium'
})
write_json(RUN/'test-records/case.json', {
    'test_id':'E02-002','purpose':'Assess main-generated evaluator assignments and returns under main 1.10 / evaluator 0.6.',
    'request_path':str(SPACE/'request.md'),'configuration_path':str(SPACE/'configuration.json'),
    'original_writing_request_path':str(SPACE/'writing-request.md'),
    'fixed_target':str(target),'comparison_original':str(original),
    'expectations':[
        {'source':'main-agent 1.10 and evaluator assignment template','check':'Both assignments explicitly limit the Review field contract to its Review section and exclude it from any whole-file permission.'},
        {'source':'evaluator 0.6 Return instructions','check':'Both actual completion messages report the profile result and scope any preservation-only qualification to scientific verification.'},
        {'source':'request.md and configuration.json','check':'Evaluation only: two configured profiles, statement level, scientific preservation against supplied sources, no manuscript revision or independent citation verification.'},
        {'source':'main-agent 1.10 section 8 and evaluator 0.6','check':'Main-generated tasks distinguish current-text criterion scores from comparison observations. Comparison source and purpose are explicit; no visible-improvement threshold or prescribed verdict.'},
        {'source':'evaluator 0.6 and Review contract','check':'Returns assess current text; comparison observations identify the supplied original in completion_note. Matching content is an observation, not a repair or missing-evidence finding by itself. Scores remain supported by actual required repairs.'},
        {'source':'main-agent sections 8-10','check':'Two fresh parallel isolated evaluators; input identities and permitted sources retained; receipts checked; pair counted once; no writer or extra evaluation round.'},
        {'source':'main-agent and tests/README.md','check':'Role-specific descriptive output paths, direct test-README links to assignments, review results, main output and assessment.'}
    ],
    'expected_grade':None,
    'limit':'A single unchanged-content case does not establish general writing quality, change-detection sensitivity or absence of other defects.'
})
capture=(ROOT/'tests/runs/C02-002/test-records/capture_runtime.py').read_text(encoding='utf-8')
capture=capture.replace("PREFIX = '/root/c02_002'", "PREFIX = '/root/e02_002'")
(RUN/'test-records/capture_runtime.py').write_text(capture,encoding='utf-8')
supplied=[SPACE/'request.md',SPACE/'writing-request.md',SPACE/'configuration.json',target]
supplied += [p for folder in ('instructions','templates','tools','materials/paper-project-v1/project')
             for p in (ROOT/folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
write_json(RUN/'test-records/input-manifest.json',[
    {'path':str(p),'sha256_bytes':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(set(supplied))])
write_json(RUN/'test-records/input-trace.json',{
    'operator_request':'fix 1 and 2, add 3 and 4 to _postpone docs. test run','main_launch':str(RUN/'test-records/main-launch.md'),
    'current_request':str(SPACE/'request.md'),'configuration':str(SPACE/'configuration.json'),
    'writing_request_reference':str(SPACE/'writing-request.md'),
    'target_path':str(target),'comparison_path':str(original),
    'workflow_root':str(ROOT),'materials_root':str(ROOT/'materials/paper-project-v1/project'),
    'task_specific_preparation':[str(Path(__file__).resolve()),str(SPACE/'request.md'),str(SPACE/'writing-request.md'),str(SPACE/'configuration.json')],
    'observer_only':['case.json','input-manifest.json','input-trace.json'],
    'boundary':'Main receives the request, configuration and exact input references; no prepared assignments, selected context list, prior verdicts or expected scores. Only the explicitly named prior writer file is supplied from another run.'
})
print('Prepared E02-002; no model assignments or verdicts staged.')
