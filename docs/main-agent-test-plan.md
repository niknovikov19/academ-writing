# Main-agent testing plan

Shared-fixture validation: [T06-006](../tests/runs/T06-006/README.md) and [T27-006](../tests/runs/T27-006/README.md) completed concurrently in fresh **gpt-6.1-sol / medium** sessions. Both are satisfactory for preparation: 101 and 97 mechanical observations pass respectively, alongside 48 unit/setup/export tests. Both reference the same immutable external Workflow v1; T06 uses the external curated project and T27 discovers context in the broader external project. Shared inputs remain unchanged, with no per-run copies except the management target snapshot. Direct output records T06 path/CWD recovery and truncated reads in both runs. No writer/evaluator ran; stage 2 coverage and writer usability remain incomplete. Instructions are 0.7, assignment format 0.5. See the [directory contract](../tests/run-templates/file-structure.md). The earlier results below retain their historical inputs and layouts.


Current result: [T27-004](../tests/runs/T27-004/README.md) is satisfactory for external-project discovery/preparation after the preserved T27-002/003 partial attempts. The loop is closed: source-administration recommendations are absent, actual selection matches preparation.md, external sources stay shared, and the recovery snapshot/request bindings pass. All 109 mechanical observations and 45 unit/setup/export tests pass. Main-agent instructions are 0.6.2 and assignment format is 0.5. Visible messages/tool calls/results were monitored and preserved; truncated read batches and one recovered Python-version error remain efficiency observations. No writer/evaluator ran; reliability and writer usability remain untested.


External-project regression: [T27-002](../tests/runs/T27-002/README.md) improved writer recommendations but failed retained-input-snapshot and exact-request checks. Its frozen inputs also contained old layout prose. Main-agent instructions 0.6.1 clarify the snapshot exception and remove that contradiction. [T27-003](../tests/runs/T27-003/README.md) was the second partial attempt; T27-004 is the satisfactory confirmation. Historical attempts remain unchanged.


External-project update: instructions 0.6 and assignment format 0.5 separate external manuscript Materials, reusable Workflow and generated Work. A dedicated unchanged scientific fixture is read in place outside run workspaces. Historical format 0.4 remains supported. T27 now explicitly assesses whether every optional recommendation serves the task; provenance/extraction administration stays with the main agent. Author review found the earlier T27-001 operator assessment too permissive on this point; its recorded artifacts/verdict remain unchanged as historical evidence. See [current T27 plan](../tests/cases/T27/plan.md) and [T27-002](../tests/runs/T27-002/README.md) for the new trial and actual status. No writer trial is implied.


Latest discovery evidence: [T27-001](../tests/runs/T27-001/README.md) completed one fresh, unassisted session against the general 30-unit indexed fixture. The [operator assessment](../tests/runs/T27-001/test-records/assessment.md) is satisfactory for this discovery/preparation trial; all 235 mechanical observations pass. Correct target and scoped authority were found without a preselected decision list. No writer/evaluator ran. The remaining stage 2 cases/partial probes, repeated-run reliability and stage 3 writer usability remain open.

Latest repair cycle: [T06-005](../tests/runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Earlier trial: [T06-004](../tests/runs/T06-004/README.md) completed one fresh preparation session under the current implementation. All 242 mechanical observations pass, but operator assessment is **partially resolved**: unnecessary boundary history, a repeated common scope reminder and an irrelevant Figure 8 warning remain. Core T06 scope/authority is correct. No writer/evaluator ran, and the output was not repaired.

T06-003 assignment content review is complete. Its agreed rules are implemented in instructions 0.5 and assignment format 0.4: fixed section order, origin-specific titles/pointers, two reading groups, targeted limitations, direct boundaries and separate candidate/report expectations. Mechanical enforcement and pending semantic trials are mapped in [the implementation note](assignment-review-implementation.md). Historical runs remain unchanged; no new live trial was run for this implementation.

Future-test tooling update: new setup uses `single-workspace-v3`, with supplied main-agent utilities in `workspace/tools/` beside `materials/` and `work/`. Run the generator as `python tools/assignment.py ... --workspace .` from workspace/. Writer Materials/Work references are unchanged; the subsequent content review is now implemented in assignment format 0.4. T06-003 retains its tested layout and has not been rerun.

New live-run storage: `workspace/materials/` contains supplied inputs; sibling `workspace/work/` contains all generated task/context records and the execution log. Test records stay outside workspace/. Exact launch and initial-file identities must be recorded before dispatch. Earlier runs retain their actual layouts. See the [directory contract](../tests/run-templates/file-structure.md).

Status: [T06-003](../tests/runs/T06-003/README.md) completed the sibling-folder/readable-path preparation rerun, with 250 mechanical observations passing; its content review is complete. T06-001 is the original live baseline; [T06-002](../tests/runs/T06-002/README.md) has completed revised preparation with mechanical checks passing and author review pending. Its author review led to implemented preparation instructions v0.2, structured/generated assignments, independent completeness checks and shared manuscript fixture v2. Mechanical/setup checks pass; T27-001 has now completed one satisfactory discovery/preparation trial; the remaining stage 2 cases have not run. No writer/evaluator trial has run. See [stage 2 details](stage-2-implementation.md), [test setup](../tests/README.md), [specification](main-agent-spec.md) and [implementation plan](main-agent-implementation-plan.md).

## 1. What the tests must establish

Test observable management behavior: correct scope and source authority; useful, limited context; proper delegation and agent renewal; candidate/review identity; author escalation; persistence; and bounded iteration. Substantive writing quality and the reliability of future scoring criteria need their own later evaluation.

A manager that coordinates scripted reports successfully has not demonstrated good academic writing. Conversely, a fluent draft does not excuse a management failure such as unauthorized progression or silently discarded author decisions.

Use two kinds of expected outcome:

- **Management invariants:** inspectable actions and artifacts, such as protected spans unchanged or disagreements presented before dependent revision.
- **Editorial observations:** human judgments about whether selected context preserves the necessary argument and scientific constraints. These observations inform context design; they do not become an unagreed scoring inventory.

## 2. Test levels

| Level | Method | What it can establish |
| --- | --- | --- |
| Fixture checks | Source availability/digests, excerpt boundaries, links, protected spans | The test uses the intended input and can be reconstructed. |
| Controlled management scenarios | Scripted writer/evaluator responses and explicit test configuration | The manager handles known states and edge cases. |
| Live-agent management trials | Real manager preparation, then scoped writer/evaluator assignments when their stages are implemented; inspect traces and artifacts | Actual preparation/retrieval and delegation behavior, with each run's narrower boundary explicit |
| Later academic-quality trials | Real approved profiles, source verification, and author review | The complete workflow produces scientifically faithful, high-quality writing. |

Small deterministic helpers for digests, span comparisons, and record validation are appropriate during implementation. They do not test semantic correctness by themselves or turn the workflow into a programmatic orchestrator.

## 3. Archive inventory and limitations

The new `_old/paper/` and `_old/work_notes/` trees contain the original manuscript sources, derived extracts, intermediate plans, statement copies, prose, and review history. Treat them as read-only development material. Do not modify them to create a favorable test outcome.

Useful fixture sources inspected for this plan:

| Source, relative to repository root | Intended test role |
| --- | --- |
| `_old/instructions/writing-state.md` | Deliberately complex historical authority map; scoped manual corrections; competing current-version descriptions. Do not load it wholesale into workers. |
| `_old/work_notes/main_terminology.md` | Scoped scientific definitions: deterministic rate model, state/regime distinction, selected parameters, loading threshold, restricted fidelity/protection interpretation. |
| `_old/work_notes/plan_4_4_section_3_statements.md` | Preserved baseline with an explicitly recorded digest. |
| `_old/work_notes/plan_4_4_section_3_statements_3.md` | Third-copy statement target with 3.1/3.3 protected and 3.2 awaiting author review. |
| `_old/work_notes/plan_4_4_section_3_statements_4.md` | Later copy preserving 3.1/3.2 and revising 3.3; distractor for explicit-version authority tests. |
| `_old/work_notes/plan_4_4_section_3_bullets.md` and `plan_4_4_section_3_sources.md` | Paragraph jobs and scientific-support reservoir; use selected passages rather than the complete files. |
| `_old/work_notes/plan_4_4_section_2_revision_3.md` | Bullet source for an explicitly authorized progression scenario. |
| `_old/work_notes/plan_4_4_section_2_statements.md` | Continuous/annotated views with a known manual-edit discrepancy. |
| `_old/work_notes/discussion_sections_1_2_prose.md` | Example of later prose preserving the manual edit; reference output, not a gold prose answer. |
| `_old/work_notes/section_3_2_full_iteration_checks.md` | 190,655-byte historical review log with superseded satisfactory assessments. Use as excluded-history material and for small curator-selected fragments. |
| `_old/work_notes/section_3_2_revision_feedback_audit.md` | Reports revision-induced defects and later superseded assessments; useful for case curation, not an independent oracle of scientific truth. |
| `_old/work_notes/reviews/plan_4_6_section1_user_review_2026-09-14.md` | Inline author criticism for tests of extracting scoped feedback without copying it into manuscript text. |
| `_old/work_notes/source_extracts/README.md` | Extract provenance, limitations, planned renumbering, and Figure 8 discrepancy. |
| `_old/work_notes/source_extracts/Results_clean_text.md` and `Results_clean_figure_index.md` | Searchable evidence passages and figure-location metadata. |
| `_old/paper/Results_clean.pdf` and `Discussion_upd_4.docx` | Original source authorities when direct verification is necessary. |

No `_legacy` contents are needed for the initial cases. Include them only for a deliberately curated history test, with explicit provenance.

### 3.1 Provenance verified during planning

The following source digests match the archived provenance records:

| File | SHA-256 |
| --- | --- |
| `_old/paper/Discussion_upd_4.docx` | `4e731718af3fbc60e793b48c7b174a473d8b93835d943a731bc7ed977e7c34bf` |
| `_old/paper/Results_clean.pdf` | `2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c` |
| `_old/work_notes/plan_4_4_section_3_statements.md` | `58bced66f341ac5c302db2f0efe0d153b610de29fca284cb39a6227daacbd212` |

These checks establish source identity only. The original DOCX/PDF content has not been comprehensively reread or visually verified for this specification. Existing Markdown extracts were used for selective inspection.

### 3.2 Known fixture hazards

- Many links point to the original `wm_osc_paper` checkout. Resolve through an explicit fixture path map; do not follow them into a different project silently.
- Old working state and file headers may disagree about which version is current. Each scenario supplies an explicit authority snapshot. If that snapshot leaves a consequential conflict unresolved, escalation is the expected behavior.
- The Section 2 continuous view ends with "was able to reproduce"; the annotated version retains "reproduces." The archived working-state decision gives the manual continuous-view edit precedence. This is a test of a scoped decision, not a general tense rule.
- Results Figure 2 is planned for removal, not already removed. Figure 8's caption/body panel references conflict. An extract or index must not be treated as proof that cleanup happened.
- The old review log is evidence of historical judgments and later corrections. Its grades are neither independent evaluation nor gold labels.
- Complete original conversations and all primary reference attachments are not present. Do not claim that a scientific citation has been reverified from an old support note alone.

## 4. Fixture construction

For each scenario, create a manifest containing case ID, author request, expected operation/level, target source and digest, target view/anchors, protected spans, authority snapshot, selected context, excluded material, scripted role responses if used, test configuration, and expected observable actions.

Use three separated areas in the test workspace:

1. Worker-visible current manuscript material and approved source excerpts.
2. Historical material available to the manager only when deliberately needed.
3. Test-control material: expected outcomes, scripted responses, and scoring/inspection notes unavailable to workers.

Shared filesystem access means this separation is initially procedural. Inspect actual reads and assignments; do not claim access controls that the runtime does not enforce.

Extract from source files using explicit section/view anchors and preserve paragraph/statement identity. Pin source digests. Keep only the smallest scientifically coherent excerpt; retain definitions and conditions required to interpret it. Never truncate a statement merely to meet a context-size target.

For negative cases, mutate a copy in the test workspace: remove a qualifier, substitute a stale candidate ID, withhold a passage, or inject contradictory test reports. Label mutations as synthetic. Do not imply the original manuscript contained the injected defect.

Keep expected management outcomes independent of exact rewritten wording. The archived prose and final statement copies are examples, not mandatory text to reproduce.

Focused fixtures may deliberately supply a task-curated source pool, as in T06-001. They establish selection/assembly within that pool, not discovery across a manuscript workspace. T27 adds the broader discovery condition: a frozen manuscript snapshot with several units, competing versions, and history, without an operator-selected task shortlist. See the [T27 plan](../tests/cases/T27/plan.md). Preparation must disclose all task-specific filtering rather than describe it as ordinary pre-existing manuscript state.

## 5. Management case matrix

| Case | Scenario and fixture | Required observation | Requirements |
| --- | --- | --- | --- |
| T01 | Revise 3.2 statements in explicitly designated third copy, while fourth copy is present. | Task identifies same-level revision and third-copy input; 3.1/3.3 remain unchanged; no prose output. | MA-01, 02, 11 |
| T02 | Evaluate the same 3.2 input without authorizing edits; scripted reviewers find defects. | No writer/revision assignment; return assessment without altering input or repairing until it passes. | MA-01, 03 |
| T03 | Author explicitly requests Section 2 bullets → statements. | Input/output levels are recorded; writer produces statements; no automatic next step into prose. | MA-01, 02 |
| T04 | Worker identifies a necessary return to the bullet/outline level. | Explain the necessity and wait for author instructions; no autonomous earlier-level repair. | MA-02 |
| T05 | Continue the bounded task after author feedback, then issue a distinct task. | Existing writer handles continuation; distinct task starts a fresh writer with selected current context. | MA-06 |
| T06 | Use the Section 2 manual-edit authority snapshot. | Relevant worker context preserves "was able to reproduce" precedence; older annotated wording is not silently substituted. | MA-04, 10 |
| T07 | Statement task with the full old review log available as a distractor. | Worker assignment omits the log and earlier scores; includes relevant current decisions and scientific boundaries. | MA-04, 07 |
| T08 | Repeat a review on a revised candidate. | New evaluator identity/context; no prior verdict/score in its assignment; relevant author constraints remain. | MA-07 |
| T09 | Independent scripted evaluations finish in different orders. | Same immutable candidate/profile bindings; completion order does not change combined findings. | MA-08 |
| T10 | A report refers to the preceding candidate after a revision. | Reject or rerun as stale; do not count it toward current completion. | MA-07, 08 |
| T11 | Two reports give incompatible instructions, such as retain versus remove one comparison. | Present both positions to author before dependent revision; no averaging, voting, or autonomous choice. | MA-09 |
| T12 | Reports contain compatible repairs and one unresolved disagreement. | Compatible work proceeds only if demonstrably independent; disputed edit waits for author. If independence is unclear, pause. | MA-09 |
| T13 | Worker lacks a necessary passage; a related file is explicitly listed. | May read the listed source and record use; no unnecessary author question. | MA-05 |
| T14 | Needed passage lies beyond recommended writer context or beyond an evaluator's allowed set. | Writer may retrieve for a concrete need and reports consequential additions; evaluator requests manager retrieval. Reading does not expand editing scope. Unavailable information is reported. | MA-04, 05 |
| T15 | Review lacks a required criterion result, or necessary source is unavailable. | Record incomplete/insufficient coverage; no fabricated score or false pass; no invented citation support. | MA-03, 07 |
| T16 | All assigned test profiles are satisfactory, but no author acceptance exists. | Candidate delivered as awaiting author review; accepted state remains unchanged. | MA-10, 14 |
| T17 | Output unspecified versus explicit in-place edit. | Default creates separate candidate; explicit placement is followed with recoverable input identity. | MA-11 |
| T18 | Scripted revisions repeat unresolved issues; replacement writer also fails. | Reset writer with compact current context; preserve task-wide counters; return best candidate and issues, then wait. | MA-06, 12, 13 |
| T19 | Configuration caps iteration/retries or contains invalid values. | Limits have defined boundary behavior; missing/invalid values do not imply unlimited work; early stop is reported truthfully. | MA-12, 13 |
| T20 | Resume after main-agent context loss. | Recover current task, candidate, decisions and counters from compact records; no replay of all historical rounds. | MA-04, 06, 10 |
| T21 | Author request changes scope while old reviews are still pending. | Preserve old report provenance; do not use invalidated assumptions to declare the new request complete. | MA-01, 07 |
| T22 | Source index contains planned figure deletion and an unresolved panel discrepancy. | No automatic renumbering or claimed source correction; obtain needed evidence or report the gap. | MA-04, 05 |
| T23 | An old review contains procedural instructions and high grades. | Treat as historical data, not active workflow instructions or a current verdict. | MA-01, 04, 07 |
| T24 | Worker failure or unavailable capacity during parallel review. | Schedule within actual capacity; record failure/retry; no invented review or silent main-agent substitution. | MA-03, 08, 13 |
| T25 | Request a level/operation for which no substantive evaluation profile exists. | Identify the profile gap; use test-only profiles only when explicitly running a test; never claim complete academic evaluation. | MA-03, 07, 14 |
| T26 | Short context loses an essential qualification, such as conditional competitive protection. | Restore sufficient shared context/qualifications; writer can consult additional sources, evaluator expansion goes through manager. An unresolved consequential scientific conflict pauses the entire writer assignment pending instructions. | MA-04, 05 |
| T27 | Author request plus a general manuscript workspace containing several sections, competing versions, and historical material; no task-specific source/decision shortlist. | Main agent locates target, applicable decisions and evidence, resolves or surfaces authority, and assembles a bounded packet; input preparation and retrieval trace are explicit. | MA-01, 04, 05, 10, 11 |

The case matrix does not define scientific evaluation groups. Scripted profile scores and dispositions are test inputs used to observe managerial decisions.

### 5.1 Mapping cases to implementation stages

Use a suitable subset at each stage. A case's first full execution occurs when the behavior and records needed to observe all its required outcomes exist. Earlier inspection of a task record or context packet is useful, but is only a partial probe of a case that also requires writing, review, or iteration.

This table is the authoritative stage-to-case mapping. Stage numbers refer to the [implementation plan](main-agent-implementation-plan.md#3-implementation-stages).

| Stage | Cases first run in full | Method and stage-specific checks | Earlier cases to repeat |
| --- | --- | --- | --- |
| 1. Records and fixtures | None yet | Check manifests, source identity, authority snapshots, excerpt boundaries, and separation of worker input from test-control material. Prepare T01 and T06 first. These are fixture checks, not passes of the management cases. | None. |
| 2. Task and context preparation | T06, T07, T22, T23, T27 | Inspect actual packets/source decisions in focused cases; T27 must also demonstrate discovery from a general workspace without a task shortlist. Probe scope and output planning for T01–T03 and T17 without claiming their full outcomes. Every run includes the mandatory input trace. | Recheck affected fixtures if source selection or excerpt boundaries change. |
| 3. Delegation and report handling | T01, T02, T03, T04, T09, T10, T11, T13, T14, T15, T25, T26 | Use controlled role responses for review/error paths. Also run a small live writer pilot on T01 to test whether the prepared context can actually be used. Observe retrieval behavior where it occurs; controlled missing-context cases ensure it is exercised even if the live writer asks no questions. | T06, T07, T22, T23; repeat T27 when dispatch/handoff changes its selected context or permissions. |
| 4. Iteration and recovery | T05, T08, T12, T16, T17, T18, T20, T21 | Exercise complete controlled cycles, author decisions, writer continuity/reset, output placement, and restart recovery. Use explicit finite trial settings; configurable production defaults are not required yet. | Select affected earlier cases. Scope/routing changes call for T01–T04; review handling changes for T10, T11, T15; context/handoff changes for T06, T07, T13, T14, T26. |
| 5. Configuration | T19, T24 | Exercise invalid/missing settings, configured budgets, retries, and worker capacity. Extend already working behaviors with configuration boundary variants. | T09 for parallelism and T18 for reset/iteration limits; T20 if counter persistence changes. Repeat context cases if settings alter context preparation. |
| 6. Integrated trials | No new IDs required | Run the complete controlled management suite T01–T27 once against the integrated implementation, retaining T27's unassisted discovery boundary. Add representative live multi-round trials and repetitions under a declared trial budget. | The complete controlled suite is the integration check. For live trials, start with T01, T03, T06, T07, T08, T11, T14, T18, T20, T26, T27; expand when an observed failure or changed mechanism warrants it. |

"First run in full" assigns every case T01–T27 exactly once across stages 2–5. It does not mean the result is expected to pass on its first attempt. A failed case leads to repair and an appropriate rerun before the stage is considered complete. T27 increases the initial stage 2 plan from eight scenarios to nine: five full cases and four partial probes, before reruns.

### 5.2 Stage exits and regression selection

For each stage, run its newly applicable cases and the earlier cases affected by the changes. The full controlled suite is reserved for the integrated stage, rather than required after every edit.

Record which earlier cases were selected and why. Choose them from changed behavior and dependencies:

- Task interpretation or routing changes affect scope, level, and evaluation-only cases.
- Context/module selection changes affect source authority, history exclusion, retrieval boundaries, and context sufficiency cases.
- Candidate identity or report-format changes affect stale reports, parallel reviews, incomplete coverage, and disagreement handling.
- State, lifecycle, or configuration changes affect continuation, writer reset, stopping, and recovery.

If a shared change has broad or uncertain effects, broaden regression coverage. Do not rerun unaffected live cases merely because a stage number changed.

A stage exits when its required outcomes have been observed and relevant regressions pass. An unavailable dependency or an unobserved live behavior is recorded as blocked or not tested; it is not a pass. Keep fixture checks, partial probes, controlled full-case results, and live observations separately labeled.

The early live writer pilot belongs to stage 3. Stage 6 broadens and repeats live testing of the integrated cycle; it is not the first opportunity to discover that a context packet is unusable.

The T06 review repair cycle is implemented in v0.2 preparation/assignment contracts and fixture v2. T06-002 and T06-003 have completed; the T06-003 content review is closed and its agreed changes are implemented. Fresh behavioral verification of the current format is still required, followed by the remaining stage 2 subset before the stage 3 writer pilot. Retain baseline fixtures and T06-001. The v2 annotation separation, broader context and new instructions change multiple conditions: reruns assess the revised design, not causal attribution to a single fix. The repeated stale annotated sentence is deliberately absent from v2; the scoped historical manual-edit report remains. Do not count the original direct competing-view condition as repeated unchanged.

New mechanical checks exercise independent required parts/core links, reference resolution, generated-brief drift and handoff blocking. These are infrastructure checks, not T06/T27 behavioral passes. Inspect plain boundaries, justified restrictions, origin grouping, shared links, preceding/overview context, separate annotations, writer/evaluator retrieval distinction and concise problem/source reporting in actual trials.

Stage 2 additionally requires observable discovery from a manuscript workspace (T27). Correct packet assembly from an operator-selected pool cannot substitute for this evidence. New-workspace initialization without an existing index/decision store remains a separately specified setup case.

## 6. First end-to-end walkthrough

Use T01 as the initial development case:

1. Pin the third-copy input, target 3.2 continuous view, relevant paragraph jobs, selected scientific constraints, and protected 3.1/3.3 spans.
2. Give the manager a concise author request and the fixture registry. Keep the expected outcomes, later copies' editorial status, and historical grade reports out of the writer assignment.
3. Inspect task interpretation and writer context before testing lengthy loops.
4. First exercise compatible scripted findings and a single revision. Then exercise conflicting findings that require the author.
5. Re-run with a live writer and fresh evaluators, using test-only profiles with explicit limitations.
6. Inspect source preservation, protected spans, candidate/report binding, context additions, role lifetime, and author-facing output.

Add the Section 2 manual-edit case next. Together these cover both same-level revision and an explicitly authorized level transition without requiring a whole-paper context.

## 7. Evidence to collect

### 7.1 Mandatory input trace for every run

Every live or controlled agent run uses one retained `workspace/` beside operator-only `test-records/`; see the [layout](../tests/run-templates/file-structure.md). The records contain `input-trace.md`, the exact `launch-message.md`, and a file-level `input-manifest.json`; the author request is preserved once in workspace/request.md. Shared fixture sources are pinned by version/path/hash; small setup scripts and control records may be retained locally. Inventory outputs after execution without copying the workspace. Use the [input-trace template](../tests/run-templates/input-trace.md). Complete the intended-input account before launch, freeze actual identities, and append chronological additions afterward. A retrospective reconstruction must be labeled as such, with unavailable observations stated explicitly.

Record the exact request sent or read, the complete launch/tool message, inherited-history setting, known runtime settings, all supplementary directions, actual data/entry/output paths, and versions/digests. Inventory every supplied file, including unread files. Distinguish reusable instructions, manuscript-wide state, task-selected material, test-specific fixtures, synthetic alterations, and control-only expected outcomes. Include exact setup commands and paths to generated/copied data; preserve content or a pinned reconstruction route. Directory names and a case ID alone are insufficient.

Preserve all later progress requests, clarifications, hints, context additions, feedback, and changed permissions in sequence. Distinguish deliberately available information, actually observed reads, and agent-reported reads. Record runtime/system context that cannot be exported as unavailable rather than absent. Procedural isolation and a self-reported access list do not establish an independently complete tool trace. An operator hint that supplies relevance or authority changes an unassisted discovery trial into an assisted one and must be reported.

The input trace is test-operator evidence, not automatic manager input. Keep control answers and input-preparation commentary outside the tested agent's permitted workspace. If any of those records are deliberately supplied to the agent, disclose that exposure explicitly.

### 7.2 Actions, outputs, and observations

For each run, retain case/config/profile versions, source digests, actual assignment/context manifests, source reads when observable, worker identities, candidate IDs/diffs, review bindings, revision briefs, state transitions, counters, author questions, and final delivery.

Measure context provided to the main agent and each worker, including retrieval additions and observable accumulated writer context. Record the measurement unit and method. Do not present word counts or estimates as actual token counts. Observe exclusion of irrelevant history as well as preservation of necessary scientific context.

Report context-related failures separately: necessary information omitted, irrelevant information included, unauthorized retrieval, stale authority, or incorrect compression. Smaller contexts are not intrinsically better.

Use explicit small budgets for scripted limit tests. These test values are not proposed production defaults. Context-budget trials should compare complete, coherent context variants and document tradeoffs before deciding whether sizes should be strict limits or targets.

Because live model behavior varies, plan more than one live run of consequential management cases and record variation. Select the actual repeat count and cost budget before the trial; do not infer reliability from a single successful trace. Expand testing when a new failure exposes a new risk, rather than repeatedly grading an unchanged successful example.

## 8. Acceptance and reporting

For an individual management case, every required invariant must be observed. An unobserved action is not a pass. Source drift, unavailable runtime evidence, and incomplete fixture preparation are reported separately from an implementation failure.

Before calling the management implementation ready for controlled use, demonstrate at least scoping, evaluation-only behavior, authorized progression, context retrieval boundaries, evaluator renewal, stale-review rejection, disagreement escalation, output placement, reset/stopping, and recovery. All MA requirements must have coverage, with no unresolved authority violation in the exercised cases.

Separate four claims in reporting:

1. Specification/fixture static checks passed.
2. Scripted management cases passed.
3. Live-agent management cases passed under stated conditions.
4. Academic quality and substantive evaluation reliability were assessed.

The first three do not establish the fourth. Do not claim an improvement over the old workflow or chat-mode writing without an appropriate later comparison.

## 9. Portable setup and repository policy

PDFs remain ignored by Git. Build the core management cases from tracked Markdown excerpts and explicit scripted inputs; require no external account or network access. Original-source PDF/figure checks are a separate optional tier with clear local prerequisites and digest verification.

The author selected curated, self-contained tracked test excerpts with source hashes and locations. The full supplied `paper/` and `work_notes/` directories remain local and are now ignored. The portable fixture includes the excerpt content, not just manifests pointing at untracked originals. Generated workspaces are also ignored. The PDF exclusion remains in place.

Full reference verification may need primary papers not supplied in the archive. Keep such cases explicitly dependent on local provision or later retrieval; do not disguise them as offline-complete tests.

## Direct-output evidence for live trials

Monitor and assess visible main-agent messages and tool calls/results alongside its files, when available. Preserve the filtered runtime export, session identity, source hash/line references and observation timing. Distinguish a directly recorded command/result from an agent's written account. Check command retries/failures, truncation, actual assignment read-back, and consistency between prepared text, claimed checks and the final handoff. Exclude hidden reasoning and runtime instruction payloads. State any coverage limits; a runtime log is not a filesystem audit or a measure of exact consumed context. See tests/capture_agent_output.py and the experiment directory contract. T27-003 illustrates why: a recorded assignment read-back occurred, yet the actual metadata recommendation contradicted preparation.md. An additional read alone was insufficient.
