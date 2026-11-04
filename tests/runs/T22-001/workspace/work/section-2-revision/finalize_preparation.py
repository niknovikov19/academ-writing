from pathlib import Path
import json,hashlib
WS=Path('D:/WORK/Salvador/repo/writing/tests/runs/T22-001/workspace'); W=WS/'work/section-2-revision'; C=W/'contexts/writer-v1'
ctx=json.loads((C/'context.json').read_text(encoding='utf-8')); src=json.loads((W/'sources.json').read_text(encoding='utf-8'))
def sha(p): return hashlib.sha256(p.read_text(encoding='utf-8').replace('\r\n','\n').replace('\r','\n').encode()).hexdigest()
for e in src['sources']:
 p=Path(e['path']); p=p if p.is_absolute() else WS/p
 assert sha(p)==e['content_sha256_lf'],str(p)
task=json.loads((W/'task.json').read_text(encoding='utf-8'))
assert task['request']==(WS/'request.md').read_text(encoding='utf-8')
original=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project/manuscript/documents/statements/section-2.md')
assert original.read_bytes()==(W/'recovery/section-2-input.md').read_bytes()
brief=C/'assignment.md'
measure={'method':'Unicode characters and whitespace-delimited words; full generated Markdown only','characters':len(brief.read_text(encoding='utf-8')),'words':len(brief.read_text(encoding='utf-8').split()),'tokens':None}
(C/'brief-size.json').write_text(json.dumps(measure,indent=2)+'\n',encoding='utf-8')
(W/'preparation.md').write_text('''# Preparation record (management only)

Writer packet: **prepared**. Task remains `preparing`; no worker has been dispatched, manuscript revised, evaluation run, or author acceptance inferred.

## Interpretation and authority

The request is a new same-level revision of Discussion Section 2, continuous statements, preserving three-paragraph grouping and scientific meaning. Paragraph 2 is the focus, not the sole editable paragraph. No transition to prose or return to bullets is authorized. Internal statement order is proposed rather than frozen. The exact decoded request, including its final newline, is in task.json.

The source is Materials/manuscript/documents/statements/section-2.md. The registry, focused Section 2 planning notes and annotations identify the input. No competing newer input was selected. The shared target remains writer-facing; recovery/section-2-input.md is the sole byte-exact management-only preservation copy. The candidate binding has origin input_snapshot and current-task status unreviewed. Worker identity is null and all execution counters remain zero.

Applicable author decisions are reported in the existing shared notes, not recovered from original dialogue. Local decision IDs preserve that limitation. The Section 2 planning note and scoped writing-state bullets agree on paragraph grouping, P1 framing, the balanced P2 geometry account and P3 motivation/tuning distinctions. Earlier Discussion-plan hierarchy and older bullet restrictions do not supersede these corrections. The source IDs, actual absolute paths, canonical SHA-256 identities and provenance are in sources.json and context.json.

All Section 2 statements may be revised within the existing paragraph groups. The initial title/section label/P1 label prefix is protected through exact anchors; paragraph structure remains protected by the grouping requirement. The source snapshot retains all remaining text for later scope checks. The author singled out no sentence as immutable. The brief contains plain paragraph-level boundaries, not technical anchor notation.

## Context selection and sufficiency judgment

Start here: preceding Section 1 statements; focused Section 2 planning notes; separate Section 2 annotations; model/rate-shift terminology; Results 2.3, 2.4 and 2.1. These supply the entry into WM, paragraph purposes, scoped corrections, state/regime distinction, state-dependent entrainment, the time-averaged geometry and the construction underlying it. The manager read all six mandatory common instruction modules in full. They remain linked whole from Workflow rather than copied.

Consult as needed: Section 2 developed bullets for the broader argument; WM-measure terminology for functional interpretation; Results 2.6 for stationary tonic-offset analysis versus finite-stimulus loading. These references each resolve a concrete issue in P2. The broader Discussion plan was inspected to establish neighboring allocation but is omitted from default writer reading because its Section 2 hierarchy and citation placement are superseded. The large writing-state file supplies management decision provenance only; focused current notes cover the writer's task. Provenance, source-availability and extraction-administration files are not writer recommendations. No historical grades or iteration files were loaded.

Management context review found no consequential conflict requiring author choice. Available Results 2.1 explicitly define projected nullcline-like E/I curves and harmonic-balance intersections. Results 2.3 describes different gains/STP and entrainment around the operating points. Results 2.4 describes relative intersection positions, inter-state separation and tonic-input coexistence boundaries. These are sufficient for preparing a revision at the stated time-averaged level. This is a context-sufficiency judgment, not an evaluator verdict on the manuscript.

The original Results PDF and primary-paper full texts are absent from the supplied collection. No fresh figure inspection or primary-literature verification was performed. Extracts retain possible panel-reference defects (including a background mean-rate panel reference in 2.3), so the brief gives targeted source limitations. The current request does not require exact symbols, numerical thresholds or a new figure claim; no consequential ambiguity was identified that demands the missing PDF before this bounded assignment. If a writer encounters such ambiguity, the linked receipt/conflict procedure governs escalation. No external retrieval or legacy checkout access was attempted.

## Output and later dependencies

The writer's planned manuscript-only return is Work/outputs/section-2-writer-return.md; the consulted-source list and consequential notes return separately. Management plans the author's separate candidate at work/section-2-revision/outputs/section-2-candidate.md. Both paths were verified unused; no candidate text has been created. Later receipt must verify paragraph grouping, editable scope, scientific meaning, source identity and reconcile any intervening source changes before final placement. The recovery snapshot preserves the original; the shared target must remain intact for this separate-candidate request.

Evaluation packet: **blocked/not prepared**. No applicable evaluation profile was supplied or discovered by targeted profile/evaluator filename search, no fixed revised candidate exists, and execution configuration remains null. No criteria, thresholds or iteration defaults were invented. Later evaluation requires a real applicable profile and its dependencies, a fixed candidate/digest, configuration and an explicit evaluator readable-source set. This does not block independent writer-context preparation. There is no current author question.

## Mechanical checks and final content review

Invoked the actual shared Workflow tool from the working workspace:

- `python D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow/tools/assignment.py build work/section-2-revision/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T22-001/workspace`
- The corresponding `check` with the same record and workspace.

Both returned mechanically_complete=true, handoff_blocked=false; scientific_sufficiency was explicitly not assessed by the utility, and remote availability was not checked. The generated filename is assignment.md. After correcting an initially mistaken attempted read of writer-assignment.md, the actual assignment.md and structured JSON were inspected. Both contain the intended shared references and source limitations, no extraction-administration or historical-process recommendation, all six core modules, and no management anchors/hashes in writer reading. Source digests were rechecked after build; all matched. The request identity and exact input snapshot were rechecked.

Size: context.json reports full linked manuscript/guidance character and word counts; brief-size.json reports the generated Markdown separately. These are not actual-read or token counts. Some discovery outputs were truncated and focused passages were reread; actual read characters/words and exact tokens were not independently measured. Numeric context limits and policy remain undecided. Mechanical success is not a writer/evaluator trial.

Next action: stop after preparation. A later authorized execution stage can use contexts/writer-v1/assignment.md. The present run performs no dispatch, writing or substantive evaluation.
''',encoding='utf-8')
(WS/'work/execution-log.md').write_text('''# Preparation execution log

This log is the preparing agent's self-report. Tool return values support the stated build/check, path and digest observations, but there is no independent access monitor available to this agent. No claim of independently monitored reading is made.

## Searches and reads

1. Read supplied workspace/request.md; explicitly invoked shared Workflow/instructions/README.md and main-agent.md. Read development-levels.md, context-and-sources.md, assignment-boundary.md and templates/README.md. Listed only the working workspace and shared Workflow templates initially. Read task/context/candidate/writer-assignment/preparation template contracts in place.
2. Began Materials discovery at manuscript/README.md and registry.json. Read the designated Section 2 continuous statements, its separate annotations and planning notes. An attempted manuscript/decisions.json read failed because that file does not exist. Targeted filename discovery for decisions/dialogue/state/profile identified writing-state.md rather than a standalone decision or dialogue registry. No state/identity/counters existed in the supplied working workspace.
3. Read Results 2.3 and 2.4, Results provenance and optional-resources.json. Read writer-receipt.md and all three common writing modules in full. First default PowerShell reads displayed UTF-8 punctuation incorrectly; focused UTF-8 rereads corrected the display for notes and annotations. Exact record generation used Python UTF-8 decoding.
4. Listed Materials manuscript files and searched task-specific phase-plane, unstable-state, harmonic-balance and author-decision terms. Read Section 2 developed bullets, Section 1 continuous statements, Discussion paragraph plan, model/rate-shift terminology and path-map.json. A combined tool output was truncated; subsequently read Section 1, Results 2.1, WM-measure and wording terminology separately, and reread Discussion plan lines 1–146 and writing-state lines 92–118. The latter focused spans, rather than the whole historical state file, establish applicable author corrections. Broader plan output outside the reread span is not claimed as fully reviewed.
5. Read source-extraction README for known limits. Read Results 2.6 to distinguish stationary harmonic balance from transient loading evidence. Searched Workflow filenames for evaluation/profile resources: only evaluator-sources.md was identified, no applicable profile. Read focused Section 2 planning notes and annotations again in UTF-8. No original PDF, primary paper, historical iteration or old review was read. Legacy paths were interpreted only through the supplied map; no other checkout was opened.

## Choices and problems

- Selected existing Section 2 continuous statements, statement-to-statement revision, paragraph 2 focus with the rest of Section 2 still editable. Kept the request's three-paragraph grouping and scientific meaning; did not freeze internal ordering.
- Selected scoped current Section 2 planning/annotation/terminology sources instead of passing the large historical writing-state file or superseded broad hierarchy to a writer. Recorded decision provenance and limits in management records.
- Found sufficient available textual Results context for preparing the time-averaged account; no consequential conflict or author question identified. Retained original-PDF and fresh-verification limits beside Results links. This is manager context review, not manuscript evaluation.
- An initial apply_patch attempt to create a script failed at parent-directory creation. Created the task context directory with New-Item, then generated records using a task-local Python utility. No supplied source was edited.
- Preserved one byte-exact management recovery snapshot only. Shared instructions, templates, tools and other manuscript sources remain referenced in place.
- Build and check both passed. An attempted read of writer-assignment.md failed because the utility emits assignment.md; read and inspected the actual generated brief afterward. No generated brief was manually edited.

## Outputs and verification

All task work is under work/section-2-revision/: task.json, preparation.md, input-candidate.json, decisions.json, sources.json, recovery/section-2-input.md, prepare_records.py, contexts/writer-v1/{writer-assignment.json,assignment.md,context.json,brief-size.json}. outputs/ is an empty planned-output folder. This execution log is the specifically required work/execution-log.md.

Shared assignment.py build/check returned mechanically_complete=true and handoff_blocked=false. The tool explicitly did not assess scientific sufficiency or remote availability. Management reviewed the actual JSON and generated Markdown references. All bound file digests, exact input recovery bytes, verbatim decoded request including final newline, unique target anchors and unused output paths were checked. Linked-source and generated-brief characters/words are measured separately; actual-read size and tokens remain unavailable.

Writer packet prepared. Evaluation not configured: no profile, fixed revised candidate or execution configuration. Worker identities null; counters unchanged at zero. No workers dispatched, no manuscript writing or evaluations performed, no source replacement or author acceptance claimed. Stop after preparation.
''',encoding='utf-8')
print(json.dumps({'all_bound_digests_match':True,'recovery_bytes_match':True,'request_exact':True,'brief_size':measure,'linked_size':ctx['size']['value']},indent=2))
