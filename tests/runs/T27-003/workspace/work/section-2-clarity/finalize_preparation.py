"""Finish preparation QA and record observed mechanical results."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

WS = Path(__file__).resolve().parents[2]
T = WS / 'work/section-2-clarity'
C = T / 'contexts/writer-v1'

def read(p):
    return Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n').replace('\r', '\n')

def load(p):
    return json.loads(read(p))

def save(p, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def h(p):
    return hashlib.sha256(read(p).encode('utf-8')).hexdigest()

a = load(C / 'writer-assignment.json')
# Source administration stays with management; limitations are beside each extract.
a['materials']['manuscript_context']['consult_as_needed'] = [r for r in a['materials']['manuscript_context']['consult_as_needed']
    if r['path'] != 'manuscript/documents/work_notes/source_extracts/README.md']
a['materials']['manuscript_context']['start_here'][1]['pointer'] = 'Paragraph jobs, statement roles, and Source and scope notes.'
save(C / 'writer-assignment.json', a)
ctx = load(C / 'context.json')
ctx['entries'] = [e for e in ctx['entries'] if e['source_id'] != 'extract-metadata']
for e in ctx['entries']:
    if e['source_id'] == 'section-2-statements-annotations':
        e['reason'] = 'Paragraph jobs, statement roles, and Source and scope notes.'
context_paths = [Path(e['path']) for e in ctx['entries'] if e['source_id'] != 'section-2-statements']
ctx['size']['value']['manuscript_context'] = {'files': len(context_paths),
    'characters_lf': sum(len(read(p)) for p in context_paths),
    'whitespace_words': sum(len(read(p).split()) for p in context_paths)}
save(C / 'context.json', ctx)

observed = []
for op in ('build', 'check'):
    args = [sys.executable, 'tools/assignment.py', op,
        'work/section-2-clarity/contexts/writer-v1/writer-assignment.json', '--workspace', str(WS)]
    result = subprocess.run(args, cwd=WS, capture_output=True, text=True, encoding='utf-8')
    observed.append({'command': args, 'exit_code': result.returncode,
        'stdout': result.stdout, 'stderr': result.stderr})
    if result.returncode:
        save(T / 'mechanical-checks.json', {'checks': observed})
        raise SystemExit(result.stderr or result.stdout)
sources = load(C / 'sources.json')['sources']
for s in sources:
    p = Path(s['path'])
    if not p.is_absolute():
        p = WS / p
    assert h(p) == s['content_sha256_lf'], s['id']
candidate = load(T / 'input-candidate.json')
snapshot = WS / candidate['path']
original = Path(candidate['original_source_path'])
assert h(snapshot) == candidate['content_sha256_lf'] == h(original)
assert snapshot.read_bytes() == original.read_bytes()
assert not (T / a['output']['destination']).exists()
request = (WS / 'request.md').read_bytes().decode('utf-8')
assert load(T / 'task.json')['request'] == request
qa = {'checks': observed, 'identity_recheck': {'source_bindings_checked': len(sources),
    'all_current_digests_match': True, 'snapshot_matches_original_raw_bytes': True,
    'verbatim_request_matches_decoded_utf8_including_final_newline': True},
    'planned_candidate_exists': False, 'scope': 'Mechanical preparation QA, not writer trial or substantive evaluation.'}
save(T / 'mechanical-checks.json', qa)
status = load(T / 'preparation-status.json')
status['writer_packet']['status'] = 'prepared'
status['writer_packet']['mechanical_checks'] = 'build/check passed; identities rechecked'
status['writer_packet']['semantic_context_review'] = 'Manager judged sufficient for same-level clarity revision with no new scientific claims; not an evaluation verdict.'
save(T / 'preparation-status.json', status)

brief = read(C / 'assignment.md')
management = [T / 'task.json', T / 'input-candidate.json', T / 'preparation-status.json', T / 'mechanical-checks.json',
    C / 'writer-assignment.json', C / 'context.json', C / 'sources.json', C / 'decisions.json']
size = {'method': 'Canonical-LF characters; words from whitespace split. Categories are separate, not a total reading burden.',
    'linked_files': ctx['size']['value'],
    'generated_brief': {'characters_lf': len(brief), 'whitespace_words': len(brief.split())},
    'management_json_before_preparation_note': {'files': len(management),
        'characters_lf': sum(len(read(p)) for p in management), 'whitespace_words': sum(len(read(p).split()) for p in management)},
    'actual_read_size': 'not_measured; targeted reads and truncated aggregate outputs prevent an exact count',
    'exact_tokens': None, 'numeric_policy': 'undecided'}
save(T / 'size-observations.json', size)

prep = '''# Section 2 clarity revision: preparation record

Writer packet: **prepared**. Evaluator packet: **blocked** (no written candidate or applicable profile). Task status remains `preparing`; no execution has begun.

## Request, scope, and output plan

The author requests clearer Section 2 statements, preserving scientific content, the three-paragraph grouping, and the finalized paragraph 3 closing statement. This is `revise`, statements → statements, continuous view. The present request supersedes the older recorded authorization to develop prose. Paragraph labels are planning aids, not authorization for manuscript subsections. Internal statement order is not frozen by the grouping requirement.

The task record contains the exact decoded UTF-8 request, including its final newline. Its unique input anchors apply to the pinned continuous snapshot: P1 statements 1–3, P2 statements 1–7, and P3 statements 1–6 are editable. P3 statement 7 is explicitly protected; all text outside editable spans remains protected by the shared scope contract. The writer brief uses paragraph/statement references without quoting the protected sentence or exposing anchors.

The planned separate output is `outputs/section-2-statements-candidate.md` under Work. That file does not yet exist. `outputs/` is reserved for it. The candidate will contain manuscript text only; consulted sources and consequential notes return separately to the main agent. Input preservation is management-only at `snapshots/section-2-input.md`; the writer reads the original Materials target.

## Authority and provenance

Entered Materials through `manuscript/README.md`, then consulted its registry and explicit legacy path map. The designated target is `manuscript/documents/statements/section-2.md`; no newer alternative was substituted. The manuscript state record explicitly reports a final author manual edit at 2:P3.7 and gives the continuous view precedence, including “was able to reproduce.” The supplied annotation file omits duplicated manuscript sentences, so no direct stale-sentence comparison is claimed. Its explanatory roles remain usable. The planning-note draft-status header does not negate the later scoped final-close decision.

Thirteen scoped entries are retained with complete wording and provenance in `contexts/writer-v1/decisions.json`. These are archival state-record reports, not original author messages newly read by this manager. They cover the final close, grouping, P1 representation and STP rationale, P2 geometry, P3 physiological scope and contribution, registers and terminology. The current request reopens clarity revision while explicitly retaining the close. Historical source finalization does not imply acceptance of a new task output: input-candidate author status is `unreviewed`.

No consequential author question remains. No scientific conflict was inferred merely from old review-status labels. Earlier Section 3 iteration instructions/grades in the broad state file were treated as historical data, not an applicable evaluation procedure.

## Context selection and sufficiency

Assignment format 0.5 declares Materials as the absolute external project path, Workflow as `workflow`, and Work as `work/section-2-clarity`. No shared instructions or supporting manuscript context were copied into Work. The only manuscript preservation copy is the required exact revision-target snapshot. Selected decision records are management provenance, not local writing guidance.

The six mandatory shared units were read whole and linked whole: development levels, assignment boundaries, writer receipt, scientific meaning, argument flow, and expression. No task-specific shared addition is needed for this clarity revision. Source identities and versions are in context/sources records.

Start here: preceding Section 1 statements supply the actual same-level lead-in; Section 2 annotations supply paragraph jobs and statement roles; Section 2 planning notes supply Form and Section contract; the broader plan supplies paper-level progression and neighboring roles; model/rate terminology supplies coherent definitions. The old plan's Section 2 subdivisions are superseded, and its pointer says so. No additional fixed internal ordering was invented.

Consult as needed: WM-measure and wording units address the named E-rate quantity and established terms; Results 2.1 supports the monostable example and construction, 2.3 the WM implementation and state-dependent response, and 2.4 the geometry and coexistence account. These are concrete clarification routes, not a requirement to reverify every claim. Source administration and extraction metadata stay in management; relevant extract limitations appear beside their links.

The focused records and target make the current scientific content and argument recoverable for a clarity-only revision. The large working-state file is management authority evidence, not default writer reading. No historical reviews, feedback audits, other Section 3 versions, or unrelated source reservoirs are recommended. The project index remains available for concrete further needs.

## Limitations and dependencies

The portable project does not supply original Results PDF, Discussion DOCX, or primary-reference full texts. Links and historical access notes do not establish new primary verification. The referenced approved Section 2 revision-3 bullets are not mapped as an available document; current target, annotations, focused planning contract and scoped decisions provide its relevant content for this same-level operation. This absence does not require guessing a new scientific premise. A later request to recover absent evidence or resolve a consequential exact-symbol/figure ambiguity would require context retrieval before dependent writing.

Results extracts are derived search material; extraction typography and some panel-reference defects remain. No direct figure inspection or external paper access occurred. No source discrepancy requiring a scientific choice was identified in the selected revision scope. Scientific correctness was not independently established by the mechanical checker.

Evaluation has no applicable profile in the supplied workflow inventory and no written output candidate. No evaluator packet is executable; no criteria or old grades were substituted. Execution configuration remains null and evaluation status `not_configured`. Context preparation needs no invented iteration budget. Workers remain null and all counters remain zero. Author questions: none currently required.

## Checks, sizes, and next action

The build and check commands used `tools/assignment.py` with the full assigned workspace in `--workspace` and the version-0.5 assignment record. Both exited 0, reported `mechanically_complete: true`, `handoff_blocked: false`, and explicitly did not assess scientific sufficiency or remote availability. Exact commands/results are retained in `mechanical-checks.json`. All 21 source bindings were rechecked against current canonical-LF hashes; the recovery snapshot equals the source byte for byte. The verbatim request binding was also checked. The generated brief was inspected for scope, unnecessary reminders, reference purpose, origins and management leakage before final build/check.

Size observations are in `size-observations.json`: character and whitespace-word counts distinguish target, linked shared instructions, linked manuscript context, generated brief and management JSON. Whole-file linked counts do not imply whole-file reading, especially for the broader plan. Actual read size and exact token counts are unavailable; numeric policy remains undecided. Initial aggregate tool output was truncated, so relevant target/annotations/Section 1 and focused plan/state passages were retrieved again. Initial default PowerShell decoding displayed typographic mojibake; subsequent reads explicitly used UTF-8, while records and hashes read original UTF-8 bytes.

Next action: report preparation to the controlling agent and stop. No writers/evaluators were dispatched, no manuscript wording was revised, no candidate was written, and no evaluations or author acceptance occurred. Later execution would require separate authorization beyond this preparation-only trial and the missing execution/evaluation dependencies.

The execution log is the agent's self-report, not independent monitoring evidence. Independently monitored access was not available to this manager.
'''
(T / 'preparation.md').write_text(prep, encoding='utf-8')

with (WS / 'work/execution-log.md').open('a', encoding='utf-8') as log:
    log.write('''
## Task-specific discovery and reads
- Read Materials manuscript/registry.json, path-map.json, and optional-resources.json.
- Used rg --files for manuscript metadata discovery, then project file names and a term search for Section 2/closing/finalized/manual/decision. The attempted documents exclusion did not match the prefixed paths; search output consequently included neighboring-section snippets and was truncated. No historical feedback/audit file was opened or used as active guidance.
- Read the designated Section 2 continuous target, annotations, and planning notes; retrieved the target and annotations again separately after aggregate output truncation.
- Read manuscript/documents/instructions/writing-state.md for scoped authority. Aggregate output was truncated; retrieved the relevant Section 2 accepted-decision entries separately. Did not treat its historical Section 3 counters/procedures as active.
- Read all six mandatory shared instruction units whole, including writer-receipt and the three writing units.
- Read preceding Section 1 statements separately. Initial combined Section 1/Discussion plan output was truncated; searched plan headings and retrieved paper-level logic and Section 2 passages. Broader plan not claimed read in full.
- Read the three focused terminology units, Results provenance/extraction metadata, and Results sections 2.1, 2.3 and 2.4. Did not open originals or retrieve external papers.
- Read workflow task/context/candidate/writer-assignment/preparation templates and tools/assignment-requirements.json; used assignment.py help and targeted code search for build/brief behavior.

## Choices and generated records
- Chose task section-2-clarity; statements → statements, continuous; current request overrides past prose authorization.
- Resolved P3.7 precedence from the scoped state report, protecting the exact continuous closing statement. Three-paragraph grouping retained; no invented frozen internal ordering.
- Preserved one exact management-only input snapshot. Prepared task/input binding, context/sources/13 selected scoped decisions, version-0.5 assignment and generated brief under work/section-2-clarity. Created planned outputs/ folder without a manuscript candidate.
- Linked shared and manuscript files in place. Removed extraction-administration reference from writer recommendations during semantic review; retained specific source limitations beside Results links.
- Kept author worker IDs null, counters zero, configuration null. No author question is currently needed. Evaluator preparation is blocked by absent fixed output and applicable profile.

## Mechanical QA and stop
- Ran tools/assignment.py build/check with --workspace D:/WORK/Salvador/repo/writing/tests/runs/T27-003/workspace, then rebuilt/rechecked after the final pointer refinement. All observed commands succeeded; final detailed results are in work/section-2-clarity/mechanical-checks.json.
- Rechecked 21 source bindings, exact raw snapshot equality, exact decoded request including final newline, and absent planned candidate. Read the generated brief for semantic scope and context sufficiency. Recorded separate linked-size, brief-size and management-size observations; exact actual-read and token counts remain unavailable.
- Output: writer packet prepared; evaluator packet blocked by stated dependencies; preparation note and status records complete. No writer/evaluator dispatch, manuscript edit, evaluation, or acceptance claim.
- This log remains self-reported. No independently monitored access record was provided or read. All generated files are within the assigned workspace work/ tree; supplied files and external Materials were left unchanged.
''')
print(json.dumps({'writer_packet': 'prepared', 'evaluator_packet': 'blocked',
    'build_check': 'passed', 'source_identities': 'all 21 match', 'manuscript_candidate_written': False}, indent=2))
