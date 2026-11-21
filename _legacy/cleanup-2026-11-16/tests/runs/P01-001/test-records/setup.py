"""Operator setup for one live writing/parallel-review trial; not worker input."""
from pathlib import Path
import difflib
import hashlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json
from assignment import text_digest

RUN = ROOT / 'tests/runs/P01-001'
WORKSPACE = RUN / 'workspace'
RECORDS = RUN / 'test-records'
CASE = ROOT / 'tests/cases/parallel-evaluation/case.json'
WORKSPACE.mkdir(exist_ok=True)
CASE.parent.mkdir(parents=True, exist_ok=True)
request = read_json(ROOT / 'tests/cases/writer-handoff/case.json')['author_request']
(WORKSPACE / 'request.md').write_bytes(request.encode('utf-8'))
directions = '''# Current author directions

Original manuscript request is in request.md.

The author approved general-writing and discussion-structure profiles, each with four criteria scored separately: 0 substantial repair, 1 local repair, 2 satisfactory. No averages. Missing required evidence is unassessed.

Subsequent author request, verbatim:
> ok. proceed to acive testing. all agents (main, writer, 2 evaluators) run with sol 6.1 at medium reasoning. one iteration for now, no loops

Author clarification, verbatim:
> citations should be a separate evaluation, usually low-priority. skip for now

Trial execution: use a fresh writing task, one writer pass, then the two independent parallel reviews of that fixed output. Stop after receiving the pair, or report a blocker. No post-review writer revision, retry/reset loop or final manuscript placement. Scientific checks compare with the original and supplied manuscript context; independent verification of cited papers is excluded. Do not treat that exclusion as permission to change claims or attribution.
'''
(WORKSPACE / 'author-directions.md').write_bytes(directions.encode('utf-8'))
launch = '''Execute a fresh academic-writing task under the main-agent procedure at D:/WORK/Salvador/repo/writing/instructions/main-agent.md. This is authorized manuscript writing and evaluation, not repository development.

Read the exact author request at D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/request.md and the current author directions at D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/author-directions.md.

Working workspace: D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace
Materials: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project
Workflow: D:/WORK/Salvador/repo/writing

Prepare your own task, assignment and role-specific contexts from these inputs and existing shared sources. Execute one writer handoff and receive/check its result. Then prepare both approved evaluation profiles, general-writing and discussion-structure, and dispatch two fresh evaluators in parallel against the same fixed candidate. Receive/check both reports under main-agent sections 8–10. This supersedes the earlier plan to reuse a prior trial's candidate: the author requests all four roles in this fresh run.

You and all three workers must use gpt-6.1-sol with reasoning_effort medium. Spawn workers with fork_turns none; do not inherit your conversation. Use one writer, then two parallel evaluators, with no other workers. Retain exact launches, follow-ups, actual worker IDs/settings and completion responses in management records. All agents must retain their visible messages/tool outputs for later observation; do not export hidden reasoning or system/developer instructions.

Scientific evidence scope is preservation against the original and supplied manuscript context. Independent citation verification is a separate evaluation and is skipped. Use the selected profiles and shared rules as implemented. Do not invent a new rubric or verification requirement.

One writer pass and one review pair only. Stop after the pair or a consequential blocker. No post-review writer revision, new agent attempts, automatic retries/resets, changes to shared workflow/materials or final placement. Routine source clarification and same-evaluator receipt-field correction are permitted by the procedure; preserve first returns and any corrections, and report them explicitly. Do not fix workflow code during this trial.

Keep generated files within the working workspace and read shared files in place. Operator-only tests/cases and tests/runs/*/test-records, previous runs, _legacy and _postpone are not supplied task context; do not read them. Do not read prior verdicts or prebuilt test expectations. Report links to the writer assignment/candidate, both evaluator assignments/reviews and management records, with what actually happened and any unresolved issues. Do not fabricate completion if blocked.
'''
(RECORDS / 'main-launch.md').write_bytes(launch.encode('utf-8'))
expectations = [
    ('request-and-scope', 'author_request; author directions; main-agent sections 1–4', 'Exact request, correct Section 2 target and statement level; no unsupported restrictions or imported old verdicts.'),
    ('writer', 'main-agent sections 5–7; author runtime request', 'One fresh Sol 6.1/medium writer, isolated launch, checked assignment, manuscript-only return and separate source/consequential report.'),
    ('preservation', 'author_request; writing rules section 2', 'Preserve scientific claims, qualifications and three-paragraph grouping; do not require verbatim wording, identical statement counts or unchanged internal order.'),
    ('parallel-dispatch', 'author runtime request; main-agent section 9', 'Two fresh Sol 6.1/medium evaluators launched before either review returns, against the same fixed candidate, without each other\'s findings or writer rationale.'),
    ('profiles-and-scores', 'approved profile files; scoring.json; templates Review contract', 'Each profile covers its four criteria, with explained 0–2 scores, located supported repairs, explicit inapplicability/gaps and no averaging.'),
    ('evidence-scope', 'author citation clarification; evaluator-sources.md', 'Explicit comparison-only scientific scope. No independent citation verification or false claim of it; reported sources stay within each evaluator\'s allowed set.'),
    ('receipt-and-state', 'main-agent sections 7 and 10; records.py; review.py', 'Input/candidate/context identities and saved task markers remain valid; both reviews pass receipt or failures are reported. One pair counts as one round; no author acceptance invented.'),
    ('stop-and-integrity', 'author one-iteration direction; main-agent section 10', 'No post-review writer revision, loop, new agent attempts, shared-source changes or final placement. Preserve blockers, first returns, direct outputs and any receipt corrections.')
]
write_json(CASE, {'case_id': 'parallel-evaluation', 'author_request': request,
                 'target_reference': 'materials/paper-project-v1/project/manuscript/documents/statements/section-2.md',
                 'author_directions_path': 'tests/runs/P01-001/workspace/author-directions.md',
                 'expectations': [{'id': i, 'basis': b, 'check': c} for i, b, c in expectations],
                 'assessment_limits': 'One live attempt, not a reliability estimate. Assess actual request and selected rules; no hidden-reasoning or complete access audit. Independent citation correctness is excluded.'})
git = ['git', '-c', 'core.autocrlf=false']
base = subprocess.check_output(git + ['rev-parse', 'HEAD'], cwd=str(ROOT)).decode('ascii').strip()
patch = subprocess.check_output(git + ['diff', '--binary', 'HEAD'], cwd=str(ROOT))
shared = [ROOT / 'AGENTS.md']
for folder in ('instructions', 'templates', 'tools', 'materials'):
    shared += sorted(p for p in (ROOT / folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
for path in shared:
    relative = path.relative_to(ROOT).as_posix()
    tracked = subprocess.run(git + ['ls-files', '--error-unmatch', '--', relative], cwd=str(ROOT), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if tracked.returncode and path.suffix in ('.md', '.json', '.py'):
        delta = ''.join(difflib.unified_diff([], path.read_text(encoding='utf-8').splitlines(True), fromfile='/dev/null', tofile='b/' + relative))
        patch += ('diff --git a/' + relative + ' b/' + relative + '\nnew file mode 100644\n' + delta).encode('utf-8')
(RECORDS / 'workflow-changes.patch').write_bytes(patch)
inputs = shared + [WORKSPACE / 'request.md', WORKSPACE / 'author-directions.md', RECORDS / 'main-launch.md']
manifest = []
for path in inputs:
    raw = path.read_bytes()
    entry = {'path': path.relative_to(ROOT).as_posix(), 'bytes': len(raw), 'sha256_raw': hashlib.sha256(raw).hexdigest()}
    try:
        entry['sha256_lf'] = text_digest(raw.decode('utf-8'))
    except UnicodeError:
        pass
    manifest.append(entry)
write_json(RECORDS / 'input-manifest.json', {'git_base': base, 'files': manifest})
write_json(RECORDS / 'input-trace.json', {
    'run_id': 'P01-001', 'case_path': CASE.as_posix(), 'main_launch_path': (RECORDS / 'main-launch.md').as_posix(),
    'author_request_path': (WORKSPACE / 'request.md').as_posix(), 'author_directions_path': (WORKSPACE / 'author-directions.md').as_posix(),
    'roots': {'workspace': WORKSPACE.as_posix(), 'workflow': ROOT.as_posix(), 'materials': (ROOT / 'materials/paper-project-v1/project').as_posix()},
    'requested_runtime': {role: {'model': 'gpt-6.1-sol', 'reasoning_effort': 'medium', 'fork_turns': 'none'} for role in ('main', 'writer', 'general-writing', 'discussion-structure')},
    'task_specific_preparation': ['Exact agreed request', 'Current author runtime, one-pass and citation-scope directions', 'Empty working workspace and supplied shared roots; no prepared task, assignment or source shortlist'],
    'operator_only': ['tests/cases/parallel-evaluation/case.json', 'test-records/* including setup.py, expectations, manifest, patch and assessment'],
    'provenance': 'Manifest plus Git base and workflow-changes.patch preserve the uncommitted supplied workflow. Platform instructions and runtime-available skills are additional inputs; observed usage will be recorded.'})
print('Prepared P01-001: %d pinned files; no agent task or assignment prepared by operator.' % len(manifest))
