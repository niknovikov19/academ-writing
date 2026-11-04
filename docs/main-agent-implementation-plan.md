# Main-agent implementation plan

Shared-fixture validation: [T06-006](../tests/runs/T06-006/README.md) and [T27-006](../tests/runs/T27-006/README.md) completed concurrently in fresh **gpt-6.1-sol / medium** sessions. Both are satisfactory for preparation: 101 and 97 mechanical observations pass respectively, alongside 48 unit/setup/export tests. Both reference the same immutable external Workflow v1; T06 uses the external curated project and T27 discovers context in the broader external project. Shared inputs remain unchanged, with no per-run copies except the management target snapshot. Direct output records T06 path/CWD recovery and truncated reads in both runs. No writer/evaluator ran; stage 2 coverage and writer usability remain incomplete. Instructions are 0.7, assignment format 0.5. See the [directory contract](../tests/run-templates/file-structure.md). The earlier results below retain their historical inputs and layouts.


Current result: [T27-004](../tests/runs/T27-004/README.md) is satisfactory for external-project discovery/preparation after the preserved T27-002/003 partial attempts. The loop is closed: source-administration recommendations are absent, actual selection matches preparation.md, external sources stay shared, and the recovery snapshot/request bindings pass. All 109 mechanical observations and 45 unit/setup/export tests pass. Main-agent instructions are 0.6.2 and assignment format is 0.5. Visible messages/tool calls/results were monitored and preserved; truncated read batches and one recovered Python-version error remain efficiency observations. No writer/evaluator ran; reliability and writer usability remain untested.


External-project regression: [T27-002](../tests/runs/T27-002/README.md) improved writer recommendations but failed retained-input-snapshot and exact-request checks. Its frozen inputs also contained old layout prose. Main-agent instructions 0.6.1 clarify the snapshot exception and remove that contradiction. [T27-003](../tests/runs/T27-003/README.md) was the second partial attempt; T27-004 is the satisfactory confirmation. Historical attempts remain unchanged.


External-project update: instructions 0.6 and assignment format 0.5 separate external manuscript Materials, reusable Workflow and generated Work. A dedicated unchanged scientific fixture is read in place outside run workspaces. Historical format 0.4 remains supported. T27 now explicitly assesses whether every optional recommendation serves the task; provenance/extraction administration stays with the main agent. Author review found the earlier T27-001 operator assessment too permissive on this point; its recorded artifacts/verdict remain unchanged as historical evidence. See [current T27 plan](../tests/cases/T27/plan.md) and [T27-002](../tests/runs/T27-002/README.md) for the new trial and actual status. No writer trial is implied.


Latest discovery evidence: [T27-001](../tests/runs/T27-001/README.md) completed one fresh, unassisted session against the general 30-unit indexed fixture. The [operator assessment](../tests/runs/T27-001/test-records/assessment.md) is satisfactory for this discovery/preparation trial; all 235 mechanical observations pass. Correct target and scoped authority were found without a preselected decision list. No writer/evaluator ran. The remaining stage 2 cases/partial probes, repeated-run reliability and stage 3 writer usability remain open.

Earlier trial: [T06-004](../tests/runs/T06-004/README.md) completed one fresh preparation session under the current implementation. All 242 mechanical observations pass, but operator assessment is **partially resolved**: unnecessary boundary history, a repeated common scope reminder and an irrelevant Figure 8 warning remain. Core T06 scope/authority is correct. No writer/evaluator ran, and the output was not repaired.

T06-003 assignment content review is complete. Its agreed rules are implemented in instructions 0.5 and assignment format 0.4: fixed section order, origin-specific titles/pointers, two reading groups, targeted limitations, direct boundaries and separate candidate/report expectations. Mechanical enforcement and pending semantic trials are mapped in [the implementation note](assignment-review-implementation.md). Historical runs remain unchanged; no new live trial was run for this implementation.

Future-test tooling update: new setup uses `single-workspace-v3`, with supplied main-agent utilities in `workspace/tools/` beside `materials/` and `work/`. Run the generator as `python tools/assignment.py ... --workspace .` from workspace/. Writer Materials/Work references are unchanged; the subsequent content review is now implemented in assignment format 0.4. T06-003 retains its tested layout and has not been rerun.

Status: stage 1 fixture-checked. Stage 2 has one live baseline, T06-001, and its completed author review. Agreed corrections are now implemented in preparation instructions v0.2, structured/generated writer assignments with independent checks, and manuscript fixture v2. T06-002 and the sibling-folder rerun T06-003 completed preparation with mechanical checks passing; the latest content review is complete. Current instructions are v0.5; T06-003 passed 250 artifact observations, and all 42 unit/setup tests pass. T27-001 has now completed one satisfactory discovery/preparation trial; the remaining stage 2 cases have not run; stage 2 exit conditions remain unverified. Stages 3–6 remain planned and repository routing is inactive. See [stage 2 details](stage-2-implementation.md).

## 1. Deliverable and exclusions

Current storage/format update: experiments use the [single retained workspace layout](../tests/run-templates/file-structure.md), and writer assignment format 0.4 declares Materials and Work folders for relative file references. New runs use sibling `workspace/materials/` and `workspace/work/` directories, with task folders under Work; T06-002 retains its actual earlier internal layout. T06-002 has been relocated without changing any of its 61 workspace file contents. Relocation itself did not rerun the agent. The later [T06-003](../tests/runs/T06-003/README.md) is a separately traced fresh manager session using the new layout.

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

The T06 baseline and latest assignment content review are complete. Instructions 0.5, assignment contract/checks 0.4 and fixture v2 are implemented; fresh behavioral evidence for the current revision is pending. The [manual entry point](../instructions/README.md) invokes preparation without activating repository-wide routing. See [implementation details and limitations](stage-2-implementation.md).

Write routing and manager instructions for task interpretation, source selection, current-state recovery, and context assembly. Implement guided broad reading for writers, shared atomic instruction links, separate manuscript annotations, and explicit-source retrieval for evaluators. Generate the writer brief from one structured record; run independently maintained completeness checks before handoff. Keep context-problem reporting and source provenance explicit.

T06-002 through T06-005 completed preparation/review rounds, and T27-001 completed one general-workspace discovery trial. Continue with the remaining stage 2 cases and partial probes. Preserve T06-001 unchanged. Check the task record and actual writer assignment before long iteration trials. The Section 3 third-copy task remains the stage 3 writer pilot.

Exit condition: the manager prepares the correct bounded assignment, preserves input identity and protected spans, and does not include the old full-iteration log or the complete conversation by default. Demonstrate retrieval from a general manuscript workspace without an operator-provided task shortlist (T27); packet assembly from already filtered sources does not satisfy this part. New-project initialization is a separate setup behavior still to specify.

Testing: run focused packet/source-selection cases T06, T07, T22, T23 and the [T27 discovery trial](../tests/cases/T27/plan.md). Inspect task interpretation for T01–T03 and output planning for T17 as partial probes. Stage 2 now has nine initial scenarios before reruns. Actual writer behavior is first tested at stage 3.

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

Stage 1 implements records and the fixture workspace without activating a new `AGENTS.md`, choosing production defaults, altering the archived manuscript, or creating the substantive evaluation inventory.
