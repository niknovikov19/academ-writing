# Main-agent implementation plan

**Superseded development plan.** Use the three short plans linked from [README](../README.md). The [completed assessment correction](stage-2-assessment-correction.md) withdraws the six-failure classification because it applied a restriction from earlier test requests to different requests. Archive cleanup remains pending. Do not use the old stage gates below to direct current work.

This document is a reference design. The three plans linked above own current priorities. The [specification](main-agent-spec.md) defines requirements; the [testing plan](main-agent-test-plan.md) defines cases and their stage mapping. Detailed preparation evidence is in [stage 2 implementation](stage-2-implementation.md). Historical run records retain the instructions, layouts and verdicts actually tested.

## Current status

| Stage | Status | Evidence or remaining work |
| --- | --- | --- |
| 1. Records and fixtures | Fixture checks complete | [Stage 1 results](stage-1-results.md); this is not a live management pass. |
| 2. Task and context preparation | Trialled; assessments corrected | The 12-scenario batch ran once per scenario. Six failure verdicts were unsupported; all preparations are satisfactory within their limited scope, including blocked outcomes. See the corrected assessment; old stage gates are superseded. |
| 3. Delegation and report handling | Planned | Role contracts, controlled report handling and the first live writer pilot on T01. |
| 4. Iteration and recovery | Planned | Author feedback, iteration, writer replacement, delivery and recovery. |
| 5. Configuration | Planned | Setting semantics and explicit boundary tests; production defaults remain open. |
| 6. Integrated trials | Planned | Complete controlled suite and representative live cycles; later academic-quality assessment is separate. |

The latest [12 preparation trials](stage-2-preparation-trials.md) ran in parallel batches of fresh **gpt-6.1-sol / medium** sessions, with no workflow repairs, hints or trial reruns. All 846 mechanical observations passed. Six semantic failure verdicts were later corrected because they relied on a sentence-preservation requirement absent from those requests. Earlier [T06-006](../tests/runs/T06-006/README.md) and [T27-006](../tests/runs/T27-006/README.md) remain satisfactory for their recorded Workflow v1 inputs. Implementation verification passes 56 unit/setup/export tests. No writer or evaluator has run; writer usability, scientific quality and repeated-run reliability remain unestablished. Repository-wide routing is inactive.

Current preparation instructions are **0.8** and assignment format is **0.6**. The writer returns revised text to Work; the main agent owns preservation and final placement. New runs use frozen Workflow v2; earlier runs retain v1. New T06/T27 runs use external shared manuscript Materials and Workflow, with only the request and generated Work inside the working workspace. Both Workflow versions are immutable; preparing a run does not refresh it from repository instructions. See the [directory contract](../tests/run-templates/file-structure.md).

## Next steps

1. Review the [trial findings](stage-2-preparation-trials.md), especially missing closing-statement authority and the imprecise panel-test criterion. The 12 predeclared scenarios have each run once; their source/controls and generated artifacts remain unchanged.
2. Repair targeted applicable-decision discovery and its transfer into scope, keeping unrelated history out of writer reading. The T17 writer-return/final-placement split worked in both live probes. Preserve that behavior. Any changed Workflow/fixture needs a new frozen version; select affected regressions and new run IDs after the repair, rather than automatically repeating all 12. Repeat T06/T27 when the change affects their tested behavior.
3. Review stage 2 exit evidence after the repair. Then implement stage 3 delegation/report handling and run the **T01 live writer pilot**, alongside controlled report/error cases. This remains the first test of actual writer use of the prepared context.

The stage sequence and test mapping below are unchanged. This plan does not authorize a live run by itself.

## 1. Deliverable and exclusions

Implement an instruction-based manager with reusable role prompts, compact management records, context manifests, and tunable operational configuration. The manager runs through the existing agent environment. Do not build a separate orchestration application or a hierarchy of managers.

Do not migrate all old instructions into the active workflow. Do not make the design documents, interview history, or full test archive mandatory reading for every manuscript task. The operational instructions should link to applicable modules rather than reproduce the specification.

The substantive evaluation inventory and final writing guidance are separate development work. Early management trials use explicit test-only evaluation profiles. Passing those trials cannot establish academic-writing quality.

## 2. Proposed file responsibilities

This table describes responsibilities across the intended implementation. Stage 2 supplies `instructions/` and preparation templates; later-stage paths remain proposals:

| Artifact | Responsibility |
| --- | --- |
| `AGENTS.md` or equivalent entry point | Short routing instructions identifying the manager and relevant workflow files. Activate only after reviewing the initial implementation. |
| `instructions/main-agent.md` | Operational procedure for interpreting requests, preparing context, dispatching roles, handling results, and delivering. |
| `instructions/development-levels.md` | Shared definitions of outline, bullets, statements, prose, and author-controlled transitions. |
| `instructions/context-and-sources.md` | Source authority, role-specific context selection, allowed retrieval, and recovery without replaying history. |
| `roles/writer.md` | Writer contract, scope discipline, context requests, and result format. |
| `roles/evaluator.md` | Evaluation interface, candidate binding, fresh review, and honest incomplete-coverage reporting. |
| `templates/` | Task record, context manifest, result/review, revision brief, and compact current-state templates. |
| `config/` | Versioned configuration definition, documented semantics, and later agreed defaults. |
| `evaluations/` | Future profiles; initially clearly marked test-only profiles in the test area instead. |
| `tests/` | Management cases, curated fixture manifests, scripted role responses, expected outcomes, and run instructions. |

Manuscript-specific sources, accepted decisions, current task state, candidates, reviews, and history belong to a distinct project workspace. The test setup can supply a temporary manuscript workspace without copying the whole archive.

Avoid a premature proliferation of files. Merge small modules when that improves retrieval without forcing every role to load irrelevant rules. The table identifies responsibilities rather than a required file count.

## 3. Implementation stages

Each stage has its own test subset and exit conditions. The [stage-to-case mapping](main-agent-test-plan.md#51-mapping-cases-to-implementation-stages) specifies when T01–T27 first run in full and which earlier cases to repeat. Fixture checks and partial probes may happen earlier than full-case execution; label their results separately. Run the complete controlled suite at stage 6, with targeted regressions during earlier stages. Every agent run includes the [mandatory input trace](main-agent-test-plan.md#71-mandatory-input-trace-for-every-run).

### Stage 1: specify records and build the initial test workspace

Define the smallest task, context, candidate, and report formats that carry the specification's required fields. Select an initial management test case and pin its exact source versions. Create an archive path map so original `wm_osc_paper` links resolve only to explicitly registered files here.

Prepare a test manuscript registry and scoped author-decision records. Include the provenance and limitations of those decisions; do not invent an author-approved scientific answer from an old high score. Keep expected outcomes and scripted reports out of worker assignments.

Exit condition: one concrete request can be represented without ambiguity about level, input version, editable span, sources, output, or author authority. The fixture can be reconstructed from its manifest and missing optional sources are reported clearly.

Testing: prepare fixtures for T01 and T06 and validate their records and provenance. No management case is counted as passed before its required behavior is implemented and observed.

### Stage 2: implement the manager's task and context preparation

Status: implemented and trialled; the [12-scenario batch](stage-2-preparation-trials.md) exposed an applicable-authority gap, so exit conditions remain unmet. Earlier T06-006/T27-006 evidence is retained. The [manual entry point](../instructions/README.md) invokes preparation without activating repository-wide routing. See [implementation details and evidence](stage-2-implementation.md).

Write routing and manager instructions for task interpretation, source selection, current-state recovery, and context assembly. Implement guided broad reading for writers, shared atomic instruction links, separate manuscript annotations, and explicit-source retrieval for evaluators. Generate the writer brief from one structured record; run independently maintained completeness checks before handoff. Keep context-problem reporting and source provenance explicit.

Check the task record and actual writer assignment before long iteration trials. Preserve historical inputs, outputs and assessments unchanged. The Section 3 third-copy task remains the stage 3 writer pilot.

Exit condition: the manager prepares the correct bounded assignment, preserves input identity and protected spans, and does not include the old full-iteration log or the complete conversation by default. Demonstrate retrieval from a general manuscript workspace without an operator-provided task shortlist (T27); packet assembly from already filtered sources does not satisfy this part. New-project initialization is a separate setup behavior still to specify.

Testing: run focused packet/source-selection cases T06, T07, T22, T23 and the [T27 discovery trial](../tests/cases/T27/plan.md). Inspect task interpretation for T01–T03 and output planning for T17 as partial probes. These are nine case IDs; the remaining suite expands its seven IDs into 12 scenarios, including both T17 placement branches and paired semantic variants. Actual writer behavior is first tested at stage 3.

### Stage 3: implement delegation and report handling

Write the writer and evaluator role contracts. Start writers without inheriting the full manager conversation. Preserve a writer within a task; create fresh evaluators for each round. Freeze candidates before dispatch and bind every report to the relevant candidate and profile versions.

Add management checks for missing fields, stale candidate bindings, incomplete coverage, and context requests. Support parallel independent evaluations without letting workers edit the candidate under review.

Exit condition: scripted role responses exercise successful delivery, malformed review, missing context, stale report, and conflicting recommendations. The main agent never supplies its own scientific grade to complete a missing report.

Testing: run T01–T04, T09–T11, T13–T15, T25, T26 in full, and repeat stage 2's context cases. Include a small live writer pilot on T01. This early pilot tests whether selected instructions and manuscript context support the task; it does not wait for the full evaluation inventory or integrated stage 6 trials.

### Stage 4: implement iterative management, author interaction, and recovery

Add compatible-findings revision briefs, author escalation, writer reset, task-wide counters, explicit source/candidate placement, and compact state updates. Test evaluation-only requests separately from writing requests.

Support continuation after author feedback and recovery after main-agent context loss. Preserve the distinction between reviewed, delivered, and author-accepted states. A writer replacement must receive current constraints and unresolved issues without inheriting failed-round history.

Exit condition: the manager can complete the representative cycle or stop with a truthful explanation, including when a tool or evaluator fails. It can resume without reading all previous rounds.

Testing: introduce T05, T08, T12, T16–T18, T20, T21 and repeat affected earlier cases according to the mapping. Use explicit finite trial configurations now; stage 5 formalizes configurable semantics and boundary variants.

### Stage 5: define and exercise configuration

Specify the type, unit, boundary behavior, precedence, and error handling of each setting. Choose actual values only after explicit trial configurations have been exercised. Keep context-limit enforcement policy open until trials as the author requested.

Proposed operational semantics to make explicit:

- Revision budget counts candidate revisions, excluding initial construction.
- Writer-reset budget counts replacement writers after the initial writer.
- Evaluation rounds identify batches against a fixed candidate; operational retries are separately counted.
- Task-wide counters survive writer resets and resumption.
- Parallelism settings cannot exceed the actual runtime's available worker capacity.
- An invalid or missing required setting produces a configuration issue; it does not imply unlimited operation.

These counter definitions are proposals to validate, not selected numeric defaults. A JSON configuration file is sufficient; small parsing/validation helpers may be added if useful. Such helpers must not become an unrequested orchestration framework.

Exit condition: explicit test configurations produce predictable boundaries and record their effective values. Strict-limit versus target behavior is either selected from trial evidence or clearly remains unsupported, rather than silently assumed.

Testing: introduce T19 and T24; repeat T09 and T18, plus T20 when counter persistence changes. Select further regressions when configuration changes their behavior.

### Stage 6: live management trials and revision of instructions

Run the complete controlled management suite T01–T27 against the integrated implementation, preserving T27's unassisted discovery boundary. Expand the early live pilot into representative multi-round tasks with actual delegated writers and evaluators using the curated archive fixtures and test-only profiles. Use the live-case selection and repetition policy in the testing plan. Inspect input/tool/assignment traces as well as the delivered text. Make failures visible: source leakage, scope drift, premature acceptance, stale reviews, excessive context, and missing escalation.

Revise the operational instructions based on observed failure. Preserve a small set of useful regression cases. Do not add every local correction as a global rule. Identify whether a failure belongs to manager instructions, role prompts, source preparation, evaluation criteria, or the execution environment.

Exit condition: the management requirements have observable evidence from the testing plan. Record remaining limitations. Only then integrate the separately developed substantive writing guidance and evaluation inventory for academic-quality trials.

## 4. Dependencies on evaluation development

The main-agent implementation can define dispatch, immutable candidate identity, parallel execution, report integrity, author escalation, and storage before the real criteria exist. It cannot determine final context sufficiency, applicability, scoring or completion thresholds for those criteria.

Each future profile therefore needs a small registration contract: identifier/version, applicable operations and levels, required guidance and evidence, report fields, scoring semantics, and completion rule. When no profile fits, record the gap. Do not silently apply every old rubric or declare the task fully evaluated.

Profiles may introduce dependencies that prevent parallel execution. Update scheduling from their declared dependencies; parallelism is an opportunity, not a requirement to run every check simultaneously.

## 5. Implementation review and activation

Before activating repository routing, inspect the operational instructions for contradictions with author-controlled scope, delegated writing/evaluation, and context isolation. Keep them concise enough that the manager itself does not recreate the old overload.

Check links and example records. Run the applicable management tests. Publish a short status distinguishing implemented behavior, scripted-test observations, live-agent observations, and substantive evaluation work still pending.

Repository routing remains inactive until this review is complete. Preparation trials do not select production defaults, alter the archived manuscript, or establish the substantive evaluation inventory.
