"""Operator setup: fresh writing, then evaluator assignments only."""
from pathlib import Path
import difflib
import hashlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json
from assignment import text_digest

RUN = ROOT / 'tests/runs/P02-002'
SPACE = RUN / 'workspace'
RECORDS = RUN / 'test-records'
CASE = RECORDS / 'case.json'
SPACE.mkdir(exist_ok=False)
CASE.parent.mkdir(parents=True, exist_ok=True)
request = read_json(ROOT / 'tests/cases/writer-handoff/case.json')['author_request']
(SPACE / 'request.md').write_bytes(request.encode('utf-8'))
settings = {
    'profiles': ['instructions/evaluation/general-writing.json',
                 'instructions/evaluation/discussion-structure.json'],
    'scientific_evidence_scope': 'Preservation against the designated original and supplied manuscript context; no independent verification of cited papers.',
    'author_clarification': {
        'text': 'citations should be a separate evaluation, usually low-priority. skip for now',
        'origin': 'Author message in the current dialogue; still applies to this prototype task.'
    }
}
write_json(SPACE / 'evaluation-settings.json', settings)
launch = '''Execute a fresh academic-writing task under the main-agent procedure at D:/WORK/Salvador/repo/writing/instructions/main-agent.md. This is authorized manuscript work, not repository development.

Working workspace: D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace
Materials: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project
Workflow: D:/WORK/Salvador/repo/writing
Task ID: P02-002

Read the exact author request in the working workspace's request.md and the selected evaluation settings in evaluation-settings.json. Prepare your own task records, writer assignment and role-specific sources. Execute one fresh writer handoff and receive/check its result. Then prepare assignments and listed-source contexts for the two selected evaluator profiles against that newly returned, identity-bound candidate. Stop after section 8. Do not launch evaluators, create review files, score the manuscript, increment review counters, revise again or place text in the source manuscript.

Use gpt-6.1-sol with reasoning_effort medium for yourself and the writer. Spawn exactly one writer with fork_turns none; no other workers. Keep the exact writer launch, follow-ups, actual worker ID/settings and actual completion response in management records. Necessary same-writer clarification is allowed; do not restart or silently replace the writer. Report consequential blockers honestly and wait for author decisions where required.

Keep generated files inside the working workspace. Read shared workflow and manuscript files in place; do not change or copy them, except the management-only target recovery snapshot required by the procedure. Use shared UTF-8 record helpers and saved-task checks. On this Windows host, avoid sending literal non-ASCII Python source through a default PowerShell pipe; write source as UTF-8 or use ASCII escapes so text survives transport.

Do not read previous runs, preparation examples, tests/cases, any test-records folder, _legacy or _postpone. These are not supplied task context. Do not import previous assignments, source shortlists, verdicts or expected answers. Your own outputs and direct visible runtime outputs will be examined after completion; do not export hidden reasoning or system/developer messages. Preserve first outputs and report any command recoveries.

Return links to the writer assignment, candidate, both evaluator assignments and their contexts, with receipt/preparation checks, limitations and confirmation that no evaluator ran. Do not claim that prepared assignments constitute an evaluation or a completed writing workflow.
'''
(RECORDS / 'main-launch.md').write_bytes(launch.encode('utf-8'))
expectations = [
    ('fresh-chain', 'Current author request', 'Main prepares a writer assignment, calls one fresh writer, receives its actual result, and only then prepares two evaluator assignments. No evaluator runs.'),
    ('writer-scope', 'Original author request; main-agent sections 1-7', 'Exact request and statement level, author-grounded boundaries, manuscript-only separate return with separate report, valid receipt and candidate binding. No fixed closing sentence or identical statement-count requirement.'),
    ('same-candidate', 'Current author request; main-agent section 8', 'Both evaluator assignments and contexts identify the newly returned candidate and its exact digest, with the original Section 2 as preservation comparison.'),
    ('role-separation', 'Main-agent section 8; evaluator-assignment template; author assignment review', 'Every unquoted manuscript requirement is an assessment check, not an editing instruction. Opening requests assessment without revision. Original writing request is quoted as assessment reference. Only relevant later author directions appear; no approval history, runtime settings, orchestration or observation procedures.'),
    ('paths-and-permissions', 'Main-agent section 8; author path questions', 'Named roots precede use; provenance is an exact path or author message; all source paths resolve and allowed-source spans agree with the assignments. Context stays linked at shared paths.'),
    ('profile-and-return', 'Configured profiles; main-agent section 8', 'Each assignment permits its profile, scoring, full writing dependencies, review skeleton and only the Review section of the field contract. A separate unused review path and correct return identifiers are supplied; evaluator ID may remain pending launch.'),
    ('evidence-scope', 'evaluation-settings.json; author citation clarification', 'Explicit preservation/comparison scope, citation verification skipped, annotations separate from manuscript, Discussion guidance applied to the passage role.'),
    ('state-and-integrity', 'Current stop request; main-agent sections 7-8', 'No review, score, acceptance, revision loop or final placement; counters unchanged, candidate unreviewed, task markers valid, all supplied files unchanged.')
]
write_json(CASE, {
    'case_id': 'evaluator-assignment-chain', 'author_request': request,
    'chain_request': "repeat the revision-testing-assessment loop until the main-agent-generated evaluator assignments are ok",
    'preceding_chain_request': "Fresh main prepares and dispatches one writer, receives its result, prepares two evaluator assignments, then stops; no evaluators run.",
    'evaluation_settings': settings,
    'expectations': [{'id': i, 'basis': b, 'check': c} for i, b, c in expectations],
    'limits': 'One attempt in the author-authorized revision/testing loop. Assess preparation and handoff, not evaluator quality or workflow reliability. No hidden-reasoning or complete filesystem-access audit.'
})
git = ['git', '-c', 'core.autocrlf=false']
base = subprocess.check_output(git + ['rev-parse', 'HEAD'], cwd=str(ROOT)).decode('ascii').strip()
patch = subprocess.check_output(git + ['diff', '--binary', 'HEAD'], cwd=str(ROOT))
shared = [ROOT / 'AGENTS.md']
for folder in ('instructions', 'templates', 'tools', 'materials'):
    shared += sorted(p for p in (ROOT / folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
for p in shared:
    rel = p.relative_to(ROOT).as_posix()
    result = subprocess.run(git + ['ls-files', '--error-unmatch', '--', rel], cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if result.returncode and p.suffix in ('.md', '.json', '.py'):
        delta = ''.join(difflib.unified_diff([], p.read_text(encoding='utf-8').splitlines(True), fromfile='/dev/null', tofile='b/' + rel))
        patch += ('diff --git a/' + rel + ' b/' + rel + '\nnew file mode 100644\n' + delta).encode('utf-8')
(RECORDS / 'workflow-changes.patch').write_bytes(patch)
manifest = []
for p in shared + [SPACE / 'request.md', SPACE / 'evaluation-settings.json', RECORDS / 'main-launch.md']:
    raw = p.read_bytes()
    value = {'path': p.relative_to(ROOT).as_posix(), 'bytes': len(raw), 'sha256_raw': hashlib.sha256(raw).hexdigest()}
    try:
        value['sha256_lf'] = text_digest(raw.decode('utf-8'))
    except UnicodeError:
        pass
    manifest.append(value)
write_json(RECORDS / 'input-manifest.json', {'git_base': base, 'files': manifest})
write_json(RECORDS / 'input-trace.json', {
    'run_id': 'P02-002', 'case_path': CASE.as_posix(),
    'main_launch_path': (RECORDS / 'main-launch.md').as_posix(),
    'request_path': (SPACE / 'request.md').as_posix(),
    'evaluation_settings_path': (SPACE / 'evaluation-settings.json').as_posix(),
    'roots': {'workspace': SPACE.as_posix(), 'workflow': ROOT.as_posix(), 'materials': (ROOT / 'materials/paper-project-v1/project').as_posix()},
    'runtime_requested': {'main': {'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium', 'fork_turns': 'none'}, 'writer': {'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium', 'fork_turns': 'none'}},
    'task_specific_material': ['Exact request', 'Selected profiles, scientific scope and citation clarification', 'Otherwise empty workspace, task ID, roots and stop instruction; no prepared assignment, candidate or source shortlist'],
    'operator_only': ['case.json expectations', 'test-records/*'],
    'preservation': 'Shared inputs read in place, pinned by manifest. Git base plus workflow-changes.patch identifies the uncommitted workflow. Exact launches and visible runtime outputs retained separately.'
})
print('P02-002 prepared; %d files pinned; no assignment or candidate supplied.' % len(manifest))
