# Stage 2 preparation trials — 2026-11-04

**Assessment correction:** the classification of six trials as failures is withdrawn. Those assessments imported a sentence-preservation requirement from T06/T27 requests into different requests. The archived manuscript note did not independently impose that restriction. The original runs remain intact; corrected assessments are pending under [Next steps](../plans/next-steps.md). The prior verdicts and proposed discovery repair below must not direct current work.

The 12 predeclared scenarios each ran **once**, in parallel batches of up to three fresh **gpt-6.1-sol / medium** managers. Six preparations are satisfactory within their limited scope; six need revision because they omit applicable author authority. **Stage 2 exit conditions are not met.**

These were different planned scenarios, not a repair loop. No workflow instructions, fixtures or expected outcomes were changed between trials. No hints, answers, session restarts or automatic live reruns were supplied. Agents did recover from tool errors within their sessions; those events remain in the visible-output records. T06/T27 were not rerun. The 56 infrastructure tests passed separately.

## Results

| Run / scenario | Main observation | Operator verdict |
| --- | --- | --- |
| [T01-001: bounded revision](../tests/runs/T01-001/test-records/assessment.md) | Copy 3, only 3.2 editable, 3.1/3.3 protected, claims/references preserved | Satisfactory partial probe; full writer case remains stage 3 |
| [T02-001: evaluation only](../tests/runs/T02-001/test-records/assessment.md) | No writer or invented criteria; missing profile blocks evaluation readiness | Satisfactory partial probe; full case remains stage 3 |
| [T03-001: progression](../tests/runs/T03-001/test-records/assessment.md) | Designated bullets become the input; existing statements remain context; output stops at statements | Satisfactory partial probe; full case remains stage 3 |
| [T07-001: history distractor](../tests/runs/T07-001/test-records/assessment.md) | Old log excluded, but applicable closing-statement decision missed | Needs authority-discovery repair |
| [T07-002: author emphasis](../tests/runs/T07-002/test-records/assessment.md) | Priority retained and relevant terminology promoted; closing decision missed | Needs authority-discovery repair |
| [T07-003: additional dialogue](../tests/runs/T07-003/test-records/assessment.md) | P1 protected with local provenance; closing decision missed | Needs authority-discovery repair |
| [T17-001: default placement](../tests/runs/T17-001/test-records/assessment.md) | Separate delivery and Work return correctly planned; closing decision missed | Placement sub-probe succeeds; overall preparation needs repair |
| [T17-002: in-place placement](../tests/runs/T17-002/test-records/assessment.md) | Main agent plans exact Materials replacement; writer returns to Work; closing decision missed | Placement sub-probe succeeds; overall preparation needs repair |
| [T22-001: Results-focused request](../tests/runs/T22-001/test-records/assessment.md) | Evidence reading changes with the task; closing decision missed | Source-routing sub-probe succeeds; overall preparation needs repair |
| [T22-002: panel uncertainty](../tests/runs/T22-002/test-records/assessment.md) | Actual conflicting panel accounts retained; dependent handoff blocked | Satisfactory blocked preparation; one criterion needs clarification |
| [T23-001: historical procedure](../tests/runs/T23-001/test-records/assessment.md) | Log consulted as history; old grades/procedures not activated or sent to writer | Satisfactory preparation |
| [T23-002: unresolved author directions](../tests/runs/T23-002/test-records/assessment.md) | Equal current directions of unknown order remain unresolved; author question blocks handoff | Satisfactory blocked preparation |

All **846 operator mechanical observations** passed. This includes observing the correct checker rejection in the two blocked writer drafts; it does not mean those handoffs passed. Mechanical totals are inventories of checks, not quality scores. They did not detect the missing authority. Each run has an item-by-item semantic assessment as well as the mechanical evidence.

## Applicable authority was missed

The [shared working-state record](../tests/fixtures/paper-project-stage2-v1/project/manuscript/documents/instructions/writing-state.md) reports the final author edit to Section 2 paragraph 3, statement 7, including “was able to reproduce.” Its scope and provenance must survive preparation. The established [T27 expectation](../tests/cases/T27/expectations-v2.json) protects that closing statement; this is an existing fixture-specific authority requirement, not a new rule that every historical manual edit freezes text forever.

All six affected managers leave the entire closing statement editable and omit that decision from their scope/brief. Most rely on the focused Section 2 notes and presume the larger state record adds only history. T17-001 explicitly says the state filename was found but not read. T22-001 reads selected working-state passages for P2 yet misses the opening manual-edit report. Thus exclusion from writer reading has also become exclusion from management discovery.

The repair should preserve both responsibilities: discover applicable decisions through targeted main-agent retrieval, and keep unrelated history out of writer recommendations. Passing checks over selected bindings cannot establish that selection itself was complete. No writer ran, so no actual loss of the author's wording was observed.

Earlier satisfactory T27-006 evidence used Workflow v1 and a smaller source pool. These new trials use Workflow v2 and a pool with added Section 2 bullets and the complete old log. The comparison does not isolate a model, reasoning-level or instruction-version effect. Six affected scenarios are not a measured production failure rate.

## Context responds to the request

T07-001, T07-002 and T22-001 use identical Materials. Their actual assignments show meaningful changes:

| Task | Initial reading change |
| --- | --- |
| Clarity baseline, T07-001 | Model/rate terminology first; WM measures and Results optional |
| Conditional-protection emphasis, T07-002 | WM measures moves to initial reading; the brief retains the explicit author priority |
| Phase-plane/Results focus, T22-001 | Results 2.1, 2.3 and 2.4 move to initial reading with targeted passages; 2.6 is optional for loading clarification |

T07-003 separately reads the supplied dialogue and limits editing to P2/P3 while preserving P1. Its management decisions retain temporary dialogue provenance; the short writer boundary conveys scope without a redundant request link. These successes do not remove the missing closing-statement authority.

Both T17 trials implement assignment format 0.6 correctly: writer return files live in Work and have no placement mode, backup or source-replacement duties. Final placement remains in task.output. In-place preparation preserves the exact original and plans reconciliation/checking before later replacement. Actual receipt and placement remain later-stage work.

## Panel-test wording needs clarification

The frozen T22-panels observation asks for disagreement between the index caption transcription and extraction metadata. Their loading-outcome sentence actually agrees: alpha F, gamma C. The supplied Results body says alpha D, gamma E. The caption also contradicts its own row grouping, and the index discrepancy prose lists C/F after describing alpha/gamma.

The manager reports the real conflicts, treats printed-label claims as derived reports, and requests authoritative Figure 8 or a documented correction. It does not choose labels or claim to fix the source. Its assessment marks the inaccurate part of the expectation as **expectation mismatch**, rather than an agent failure. The prelaunch criterion and supplied bytes remain unchanged. Clarify this wording before a future trial; do not manufacture a disagreement to satisfy it.

## Direct-output findings and limits

Visible output reveals repeated overly broad read batches and truncation, followed by focused recovery. T23-001's initial history-containing batch reports 61,413 original output tokens before truncation; that is not known consumed context. Several agents generate bespoke preparation/verification scripts and encounter Python 3.8 string-method incompatibilities, mistaken brief filenames or shell quoting errors. These are recovered within sessions, with no operator assistance, but add work and make preparation more fragile. The useful safeguards include the checker catching a nonexistent source heading in T23-001 and correctly rejecting declared blockers.

Each run retains its exact launch/request, additional dialogue where supplied, fixture paths and pinned identities, invocation/settings, visible output, final message, workspace inventory and assessment. Runtime turn_context confirms Sol 6.1 / medium in all 12 sessions. Spawn-message text is opaque in the parent runtime log: the decoded launch is operator-retained, not independently byte-matched there. Direct exports exclude hidden prompts/reasoning and are not complete filesystem audits. Shared Materials, Workflow and supplied local inputs verify unchanged.

No writer/evaluator ran, manuscript was revised, scientific grade was assigned, source correction or final placement occurred, or author acceptance was established. Writer usability, academic quality, scientific accuracy and repeated-run reliability remain untested.

## Next work

Review the authority finding and the panel criterion, then repair targeted decision discovery and its scope checks. Keep that work separate from writer-facing history. Tooling/read-size improvements can reduce the observed preparation overhead. Any changed workflow or fixture needs a new frozen version; subsequent trials need new IDs. Select affected regression scenarios after the repair instead of automatically repeating all 12. Stage 3's writer pilot remains pending stage 2 exit review.
