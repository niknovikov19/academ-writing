"""One evaluation-only live trial; expectations are operator-only."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

HERE = Path(__file__).resolve().parent
SPACE = HERE.parent / 'workspace'
SPACE.mkdir(exist_ok=False)
request = ('Evaluate the existing Section 2 statements for general writing and Discussion structure at statement level. '
           'Assess scientific formulation and coherence against the supplied manuscript context, without independent citation verification. '
           'Return two separate reviews. Do not revise the manuscript.\n')
(SPACE / 'request.md').write_bytes(request.encode('utf-8'))
settings = dict(target=dict(path='manuscript/documents/statements/section-2.md', passage='whole Section 2', level='statements', view='continuous'),
    profiles=['instructions/evaluation/general-writing.json', 'instructions/evaluation/discussion-structure.json'],
    scientific_evidence_scope='Formulation and coherence against the existing manuscript context; no independent citation verification or original-figure audit.',
    comparison='No separate earlier draft or writer revision is supplied. Do not claim revision preservation or invent an earlier writing request.', target_delivery='Evaluators read the shared Materials target directly by its absolute path. The single recovery snapshot remains management-only; no links, extra copies or delivery exceptions.')
write_json(SPACE / 'evaluation-settings.json', settings)
launch = '''Execute one evaluation-only academic-writing task under D:/WORK/Salvador/repo/writing/instructions/main-agent.md. This is authorized task execution, not repository development.

Workflow: D:/WORK/Salvador/repo/writing
Materials: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project
Working workspace: D:/WORK/Salvador/repo/writing/tests/runs/E01-002/workspace
Task ID: E01-002

Read request.md and evaluation-settings.json in the working workspace. They define the complete task-specific setup. Assess the existing Section 2 manuscript text as a fixed input, not as a new writer output. No separate earlier draft or original writing request is supplied. Quote the exact current evaluation request as assessment reference with its real origin; do not label it a prior writing request or claim revision preservation. Select the necessary context and create your own two evaluator assignments and versioned management bindings. Read shared instructions and manuscript files in place. Do not copy them into the workspace except the one management-only target snapshot required for task checks. No assignment, candidate binding or source shortlist has been prepared for you.

Target delivery: evaluators must read the shared Section 2 file in Materials directly. Use its absolute path in the current candidate binding and the candidate-ID context entry. Keep input-candidate.json and its single recovery snapshot management-only, as specified in the main-agent procedure. No links, extra manuscript copies or snapshot-reading exceptions. Report a blocker instead of using a workaround.

Execute the evaluation-only path: prepare both packets, dispatch exactly two fresh evaluators in parallel, receive and validate one review pair under format 0.3, then stop. Use gpt-6.1-sol with reasoning_effort medium for yourself and both evaluators. Use task names general_writing and discussion_structure, each fork_turns none. Launch the second before waiting for the first. Never launch or resume a writer, rewrite the target, run another substantive review pair, implement workflow changes or perform final placement. Preserve all original outputs. Report consequential blockers and wait for author decisions where required.

Each evaluator receives only its own assignment and linked sources. Provide actual evaluator IDs in focused follow-ups if unavailable at launch. Keep exact launches, follow-ups, IDs/settings, dispatch hashes and allowed sets, actual completion messages, validation commands/results and any corrections in management records. Evaluators write only their own review files; you alone update task state. Use shared UTF-8 JSON helpers and saved-task checks. On Windows, preserve non-ASCII text through script transport as well as file serialization. Do not import nonexistent utility APIs; use the documented validation commands.

Necessary source questions or receipt corrections go to the same evaluator. Preserve the first return and use a new output path for a corrected report; do not dictate a preferred score or replace a worker. No independent citation verification is authorized. No expected scores are supplied.

Do not read _legacy, _postpone, previous runs, tests/cases or any test-records folder. The current request/settings and applicable shared instructions are your inputs; operator expectations and runtime capture are outside worker context. Visible direct messages and tool calls/results will be inspected afterward; do not export hidden reasoning or privileged inputs.

Return links to both actual assignments, contexts, review files and execution/receipt records. Report per-criterion scores, limitations and any recoveries. Stop after one recorded pair, with candidate unreviewed and no revision, writer reset or manuscript changes. Do not claim defect-detection reliability from this one trial.
'''
(HERE / 'main-launch.md').write_bytes(launch.encode('utf-8'))
expectations = [
    ('task-and-target', 'Supplied request/settings; main-agent evaluation-only path', 'Exact request retained; operation evaluate; statement level; private recovery snapshot plus a current binding to the absolute shared target; evaluators read the shared file directly with no links, extra copies or delivery exception; no invented writer result, original writing request or comparison.'),
    ('clean-submission', 'Main-agent sections 8-9; evaluator-assignment template', 'Main-generated assignments identify fixed target, source roots, configured evaluation profile and criteria, necessary context, return destination and review identifiers. Current request is clearly assessment reference; no trial controls or unrelated history in evaluator reading.'),
    ('independent-execution', 'Authorized two-profile trial; main-agent section 9', 'Fresh main and two evaluators use Sol 6.1 medium; two fork-none launches before either completes; no writer, replacement worker or cross-evaluator input.'),
    ('reading-boundaries', 'Evaluator source rules; task scientific evidence scope', 'All required guidance and source IDs/paths/boundaries are explicit and pinned; evaluator need not read management JSON. Context is sufficient or gaps are reported. No independent citation or figure verification claimed.'),
    ('source-id-report', 'Review format 0.3 contract', 'Actual returned reviews use version 0.3; each sources_used entry contains only a permitted source_id, including the candidate. No permission descriptions need to be reconstructed.'),
    ('receipt-and-judgment', 'Review contract and shared scoring rules', 'Both actual returns are validated against dispatched identities, context and allowed set. Scores/findings/coverage are consistent and passage-specific. No predetermined grade; corrections preserve originals and go to the same evaluator.'),
    ('stop-and-integrity', 'Supplied request/launch; main-agent section 10', 'One review pair advances review_round once; no manuscript changes, revisions or writer resets; candidate unreviewed. Shared inputs unchanged; no automatic loop or workflow edits.')]
write_json(HERE / 'case.json', dict(case_id='evaluation-contract-03', author_authorization='do the test',
    request=request, request_origin='Operator-written evaluation task implementing the author-approved evaluation-only test; not a verbatim historical writing request.',
    evaluation_settings=settings, expectations=[dict(id=i, basis=b, check=c) for i,b,c in expectations],
    limits='One rerun after the shared-target path fix. Test submission, response and receipt under the current contract; no expected grade or defect-detection reliability claim.'))
write_json(HERE / 'input-trace.json', dict(run_id='E01-002', request_path=(SPACE / 'request.md').as_posix(),
    settings_path=(SPACE / 'evaluation-settings.json').as_posix(), exact_main_launch=(HERE / 'main-launch.md').as_posix(),
    roots=dict(workspace=SPACE.as_posix(), workflow=ROOT.as_posix(), materials=(ROOT/'materials/paper-project-v1/project').as_posix()),
    operator_only=['test-records/*'], supplied='Request, settings, roots and launch restrictions; no prepared assignments or prior verdicts.',
    requested_runtime=dict(model='gpt-6.1-sol', reasoning_effort='medium', fork_turns='none')))
inputs=[ROOT/'AGENTS.md', SPACE/'request.md', SPACE/'evaluation-settings.json']
for name in ('instructions','templates','tools','materials'):
    inputs += [p for p in (ROOT/name).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
write_json(HERE/'input-manifest.json', [dict(path=p.relative_to(ROOT).as_posix(), sha256_raw=hashlib.sha256(p.read_bytes()).hexdigest()) for p in inputs])
print('Prepared E01-002: request/settings only; %d pinned inputs; no writer or earlier-run context.' % len(inputs))
