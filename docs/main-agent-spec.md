# Main-agent specification

Latest trial: [T06-004](../tests/runs/T06-004/README.md) completed one fresh preparation session under the current implementation. All 242 mechanical observations pass, but operator assessment is **partially resolved**: unnecessary boundary history, a repeated common scope reminder and an irrelevant Figure 8 warning remain. Core T06 scope/authority is correct. No writer/evaluator ran, and the output was not repaired.

T06-003 assignment content review is complete. Its agreed rules are implemented in instructions 0.5 and assignment format 0.4: fixed section order, origin-specific titles/pointers, two reading groups, targeted limitations, direct boundaries and separate candidate/report expectations. Mechanical enforcement and pending semantic trials are mapped in [the implementation note](assignment-review-implementation.md). Historical runs remain unchanged; no new live trial was run for this implementation.

Future-test tooling update: new setup uses `single-workspace-v3`, with supplied main-agent utilities in `workspace/tools/` beside `materials/` and `work/`. Run the generator as `python tools/assignment.py ... --workspace .` from workspace/. Writer Materials/Work references are unchanged; the subsequent content review is now implemented in assignment format 0.4. T06-003 retains its tested layout and has not been rerun.

Status: detailed design draft for author review, 2026-11-02. This document specifies the future workflow; it is not an instruction to execute that workflow while reviewing the design. Agreed decisions are identified below. Proposed mechanisms make those decisions concrete and remain reviewable.

Review update: the completed [writer-assignment review](writer-assignment-review.md) is incorporated below. Instructions 0.5 and assignment format 0.4 implement the latest reviewed corrections on top of fixture v2. T06-002 and T06-003 exercised earlier preparation versions; their mechanical observations stand unchanged, and T06-003 content review is complete. Current semantic behavior still needs fresh trials. No writer/evaluator trial has run.

Related documents: [implementation plan](main-agent-implementation-plan.md), [testing plan](main-agent-test-plan.md), [project understanding](../project-understanding.md), and [planning record](../workflow-plan.md).

## 1. Purpose and boundary

The main agent manages a bounded academic-writing request. It interprets the request, selects authoritative material, prepares limited context, delegates writing and evaluation, coordinates iteration, maintains current state, and returns a candidate or assessment to the author.

The workflow supports revision, modification, expansion, evaluation, and author-requested progression through outline, bullets, statements, and prose. Outline construction is a possible supporting task. Open-ended discussion of scientific ideas is outside scope.

Management does not include independently drafting manuscript content or replacing the delegated evaluations with the main agent's own substantive quality judgment. The main agent may inspect text and sources to prepare context, identify authority conflicts, interpret reports, and check the integrity of returned artifacts. A scientific judgment needed to complete a review goes to the appropriate evaluator or the author.

The initial implementation is instructions and role prompts followed by an existing agent. Small utilities may help with file integrity and records; they are not a programmatic orchestrator. No manager sub-agent is initially required.

## 2. Agreed requirements

| ID | Requirement |
| --- | --- |
| MA-01 | Determine the requested operation, target, and development level before delegating. Work within the author's request. |
| MA-02 | Only the author initiates progression between levels. If returning to an earlier level becomes necessary, explain why and wait for instructions. |
| MA-03 | The main agent manages execution and context; sub-agents perform writing and evaluation. |
| MA-04 | Supply minimally sufficient task context rather than the complete conversation or project history. |
| MA-05 | Guide writers to sufficient shared manuscript context without an exhaustive access list; writers may read other manuscript material and papers for clarification. Evaluators retain explicit source boundaries and request further retrieval through the main agent. Reading never expands edit authority. |
| MA-06 | Keep the same writer within a bounded task, normally using a fresh writer for a distinct task. Author feedback may continue an existing task. |
| MA-07 | Use fresh evaluators for each evaluation round, initially withholding earlier scores and verdicts. Relevant scientific constraints and author decisions remain available. |
| MA-08 | Allow independent evaluations of the same candidate to run in parallel. |
| MA-09 | Present conflicting evaluation recommendations to the author; wait before directing revisions that depend on resolving them. |
| MA-10 | Internal evaluation is not author acceptance. Only author decisions establish accepted content or structure. |
| MA-11 | Follow the requested output placement; if unspecified, write a separate candidate and preserve the designated input. |
| MA-12 | If revisions stall and a fresh writer also fails, return the best available candidate with unresolved problems and wait for direction. |
| MA-13 | Make operational parameters tunable, potentially through JSON configuration. Context limits versus targets remain undecided pending representative trials. |
| MA-14 | Accompany delivery with a brief account of substantive changes, evaluation results, and unresolved issues; keep detailed reports available separately. |

The remaining sections propose a concrete design satisfying these requirements. They do not settle evaluation criteria, scoring scales, acceptance thresholds, or numeric operational defaults.

## 3. Interpret the author's request

### 3.1 Task dimensions

Keep these dimensions separate:

| Dimension | Examples |
| --- | --- |
| Operation | Evaluate, revise, modify, expand, construct an outline, progress to the next level |
| Development level | Outline, bullets, statements, prose |
| Text unit | Sentence, paragraph, subsection, section, coordinated set of units |
| Manuscript part | Introduction, Results, Discussion, Methods, abstract, caption |
| Input and output | Designated sources, target spans, requested representation and placement |

For example, "revise Discussion 3.2 statements" requests same-level revision of a subsection. It does not authorize revising the whole Discussion, changing the bullet plan, or producing prose. A progression request records both input and output levels.

Bullets are a flexible content workspace. Statements express a grammatically explicit, ordered argument. Prose supplies publication-oriented expression. Continuous and annotated versions are views of the same content, not different development levels. Their presence in historical files does not make both views mandatory for every future task.

### 3.2 Task record

Prepare one compact record before delegation:

| Field | Required content |
| --- | --- |
| Identity | Task ID, manuscript ID, status, preceding task if any |
| Request | Author's request and a concise operational interpretation |
| Scope | Operation, input/output levels, target units and view, editable and protected spans |
| Authority | Input versions, authoritative plans, evidence, relevant author decisions and unresolved conflicts |
| Output | Expected deliverable and destination; separate candidate unless directed otherwise |
| Context | Role-specific references: writer reading guidance, evaluator allowed-source list |
| Evaluation | Selected profile references and their versions, or an explicit incomplete-profile status |
| Configuration | Effective settings and any task-specific overrides |
| Progress | Current candidate, review round, writer identity, revision/reset counters, unresolved issues |

Do not require the author to complete this form. Infer it from the request and relevant current state. Ask only when ambiguity changes the operation, scientific meaning, authority, or editable scope. Do not require approval of an unambiguous task interpretation before starting.

### 3.3 Follow-up messages

Interpret a new author message as continuation, modification, pause, acceptance, or a distinct request using its content. A new message is not automatically a new task. A correction can update the current request without expanding its scope.

If the request changes while evaluations are running, preserve the reports with their original candidate and task versions. Apply them only where their assumptions remain valid; changed assumptions require new evaluation. Do not restart unaffected work merely because a message arrived.

## 4. Source authority and project context

### 4.1 Authority depends on the question

Maintain a small source registry with artifact ID, project-relative path, version or digest, relevant unit, role, and authority limits.

- The author defines the requested operation, priorities, and accepted decisions.
- Results, figures, and verified reference passages determine what evidence supports.
- Accepted plans govern intended structure within their scope.
- Designated current text governs the target wording and content to preserve, subject to explicit corrections and evidence.
- Earlier drafts, failed attempts, and reviews are historical records, not current instructions.

An author preference cannot establish absent scientific evidence. If author intent and evidence appear incompatible, surface that conflict rather than fabricate support or silently alter intent. A newer filename, polished prose, or a high previous score does not establish authority.

Accepted decisions record their scope, source, and what they supersede. A paragraph-specific correction does not become a general writing rule. Missing or genuinely conflicting authority is a question to resolve, not a reason to load all historical files.

### 4.2 Current versus historical state

Keep these logical stores distinct; the exact file layout is an implementation choice:

1. **Reusable guidance:** workflow rules, level definitions, section guidance, role instructions, and eventually evaluation profiles. Retrieve only applicable modules.
2. **Manuscript context:** source registry, scientific constraints, terminology, accepted plans and decisions, source availability and extraction limitations.
3. **Current task:** request, context manifests, current candidate, current reports, unresolved issues, counters, and next action.
4. **History:** superseded candidates, full review reports, prior task outcomes, failed attempts, and diagnostic logs.

The main agent's working context contains a compact index and current task state. It retrieves scientific passages as needed but does not continually reload history. Detailed logs are written externally; a summary points to them without copying their full contents.

After context loss or a restart, recover from the task record, applicable current decisions, source versions, and current candidate. Never resume by replaying all failed rounds. If a live writer no longer exists, start a replacement with the current task context and record the lifecycle change.

## 5. Prepare and maintain context

### 5.1 Writer assignment and management manifest

Use one authoritative structured preparation record and generate the readable writer brief from it. Format 0.4 fixes five writer-facing sections: target text; requested work/development level; plain permitted/protected changes; expected candidate/output and separate report; then instructions/context. Common instructions use titles and references only. Manuscript references use short pointers in Start here and Consult as needed. Management issue state remains required and checked, but no default issues section is rendered. Keep IDs, technical anchors, hashes, reasoning and test status outside the writer brief.

Keep supplied `workspace/materials/`, main-agent `workspace/tools/` and generated `workspace/work/` as sibling directories. Declare Materials as `materials` and the task working folder as `work/<task-id>` once. Express target/instruction/source paths relative to Materials and output paths relative to Work, with explicit `Materials:` and `Work:` labels. Use these plain file references instead of parent-directory Markdown navigation. Management records retain workspace-relative bindings; the declared roots provide the translation.

Every writer receives links to the small mandatory writing core and applicable additions, at shared atomic file locations. The initial core covers scientific meaning, argument flow, and expression, alongside level/boundary/receipt instructions. Do not copy or recompose shared instructions. Link existing manuscript notes and highlight relevant passages; keep local conversation directions separate with their scope and provenance. Do not blend these origins into synthesized scientific rules.

A separate requirements file drives mechanical checks for required record parts, mandatory instruction links, origin-specific reference shapes, both reading groups, separate candidate/report expectations and local file/heading references; generated output must match the record. Declared blocking management issues prevent handoff even though they are not printed in the writer brief. Required failures block handoff for correction. Mechanical success cannot prove context sufficiency, scientific correctness, or authority. The main agent makes those judgments.

Management manifests retain task/input identity, precise scope, source paths/versions/digests, applicable scoped decisions and provenance, selection reasons, exclusions, and size observations. Bind linked shared files by their actual identity and reconcile changes before handoff. Preserve an immutable input snapshot for recovery without requiring the writer to read management copies.

### 5.2 Guided writer reading and evaluator boundaries

The main agent recommends existing same-level sections, especially preceding ones, and outline/bullets for the broader picture, with detailed neighboring argument, relevant terminology, annotations, and evidence. Group manuscript recommendations into Start here and Consult as needed according to the request, not a fixed file-type rule. This reading route is not an exhaustive access list or a requirement to read the whole paper. Writers may consult additional manuscript sections/development levels and papers for a concrete clarification need. Reading does not authorize additional edits.

Prefer shared coherent evidence/terminology chunks, keeping connected definitions and qualifications understandable. Link annotations separately from the target; annotations refer to statement locations rather than duplicate mutable manuscript sentences. Legacy mixed sources need clear location guidance and warnings about stale wording. A consequential explanation conflict needs resolution before recommending it. Do not silently repair shared manuscript sources.

State boundaries directly; include history only when needed to identify controlling text. Do not repeat common instructions without a task-specific reason or link a redundant original request. Put writer-relevant limitations beside the affected instruction/source, retaining origin; keep general issue inventories in management records. Do not recommend the full conversation, old scores, or failed-round histories by default. Historical text is data, not active procedure or acceptance. An available manuscript note need not become a special warning artifact. A local correction does not automatically become a global rule.

Evaluators retain supplied excerpts and individually allowed sources within specified spans. A link does not authorize further traversal. Additional retrieval goes through the main agent, which may retrieve a coherent passage, update the allowed set, or ask the author about a scientific/authority choice. The assigned profile and fixed candidate remain essential.

### 5.3 Receipt, problems, and context changes

The writer checks the assignment's usability on receipt and reports problems only, without a routine acknowledgment. The candidate file contains revised manuscript text only. The writer returns a simple consulted-file/paper list and brief consequential-source/gap notes separately to the main agent; these do not become manuscript content.

An unresolved consequential scientific conflict requires reporting both positions and sources to the main agent and pausing the entire writer assignment until further instructions. Do not continue independent passages. This does not define a duty to audit every scientific claim or settle the main agent's handling of every conflict report; those policies remain deferred.

Record consequential additions/corrections and changed premises in a new context version, retaining prior records. Flag affected candidate/review assumptions rather than silently combining materially different assessments. Routine writer reading is reported, without requiring a manager permission expansion for each source. Filesystem separation remains procedural; distinguish observed reads from self-reports and availability.

### 5.4 Context size

Measure brief, linked material, management metadata, and actual reads separately when observable. A linked file's size is not automatically the size loaded into the writer's context. Exact token counts require measurement; labeled character/word proxies and explicit unavailable values are acceptable.

Strict limits versus targets and numeric settings remain open for representative trials. Do not truncate meaning-bearing context to satisfy an invented budget.

## 6. Delegate writing and evaluation

### 6.1 Writer assignment and result

Start a writer with a fresh, role-specific context for a distinct task, without inheriting the whole main-agent conversation. Reuse that writer for revisions within the task until a reset is justified.

The assignment specifies the operation, target level, editable/protected spans, context manifest, output location, and any compatible revision instructions. The writer returns:

- Candidate reference and ID, with the requested content at the requested level.
- Concise substantive-change summary.
- Unresolved issues or an explicit context request.
- Source additions actually read and any suspected need to return to an earlier level.

Writer self-checks are useful but do not replace the delegated evaluation. Do not send a concatenation of all previous reports to the writer. The main agent gives it the actionable findings relevant to the next revision, retaining unresolved items and important author decisions.

### 6.2 Evaluation interface

The evaluation inventory is a separate development task. Each future profile must declare its criteria, applicability, required context, scoring anchors, and decision rules. This specification defines only the common management interface.

For an evaluation assignment, supply the fixed candidate ID/digest, target and view, assigned profile/version, context manifest, and expected report format. Start a fresh evaluator for every round. Independent evaluators may run in parallel against the same frozen candidate.

Each report identifies:

| Field | Content |
| --- | --- |
| Binding | Task, candidate, context, and profile versions evaluated |
| Coverage | Criteria assessed, inapplicable criteria with reasons, and criteria not assessed |
| Findings | Located text, issue, explanation and support, proposed repair or author question |
| Scoring | Criterion/group scores defined by the profile, with their reasons |
| Disposition | Satisfactory under that profile, repair needed, insufficient context, or unable to complete |
| Dependencies | Context actually used, unavailable evidence, suspected conflicts or scope problems |

These disposition labels are proposed report mechanics, not a grading scale. Missing scores or evidence cannot be interpreted as passing. N/A is not a passed criterion. A report with no applicable criteria does not establish success.

Initially withhold past scores, verdicts, and failed-round history. Supply relevant author decisions as current constraints rather than as an evaluator's prior verdict. If comparing versions is itself required, assign a separate comparison check with explicitly identified before/after versions.

### 6.3 Receive and reconcile results

Before using a result, check its task/candidate binding, required fields, coverage, declared context, and output scope. These are management checks. The main agent does not invent missing scientific scores or silently reverse an evaluator's substantive judgment.

- A stale or malformed report is returned for correction or rerun; it is not counted as a completed review.
- Compatible findings become a concise revision brief, preserving necessary explanation and support.
- Conflicting recommendations are presented together to the author, with their rationale and the choice required. Do not resolve them by averaging scores, majority vote, or choosing the higher score.
- A suspected conflict needs enough explanation to show why the recommendations cannot both be satisfied. Mechanical duplication or reports on different candidates are not, by themselves, editorial disagreement.

Revisions depending on a disagreement wait for the author. Work independent of that decision can continue only if it cannot prejudge the choice. If that independence is unclear, pause the affected task.

## 7. Manage the internal cycle

### 7.1 Proposed task states

| State | Meaning and next action |
| --- | --- |
| Scoped | Operation, level, sources, and target are identified; prepare context. |
| Preparing | Complete role-specific context and choose applicable profiles. |
| Writing | Await or continue the writer's candidate; evaluation-only tasks skip this state. |
| Evaluating | Evaluate one fixed candidate using fresh evaluators. |
| Revising | Send compatible findings to the existing writer; new candidate needs new evaluations. |
| Waiting for context | Obtain missing material, then resume affected work. |
| Waiting for author | Present a disagreement, necessary earlier-level return, or consequential ambiguity; await instructions. |
| Ready for review | Requested deliverable and required reviews are complete; return candidate or assessment. |
| Stalled | Return the best available candidate and unresolved problems; await direction. |
| Closed | The author accepted, replaced, or ended the task; record the actual disposition. |

These are record states, not required progress messages or a mandatory sequence for all requests. A clear evaluation-only request must not enter Writing or Revising unless the author changes the request. Multiple internal context requests do not require multiple author checkpoints.

### 7.2 Iteration procedure

1. Establish scope, authority, configuration, and applicable evaluation profiles.
2. For a writing operation, obtain a candidate. For evaluation-only, freeze the designated input as the candidate.
3. Run applicable evaluations, in parallel where independent.
4. Check report integrity and coverage; address context gaps without treating incomplete reports as passes.
5. Present disagreements or an earlier-level necessity to the author when required.
6. For an authorized writing operation, send compatible required repairs to the writer. Preserve the old candidate and produce a new candidate ID.
7. Reevaluate the new candidate. Do not carry a passed verdict from a different candidate into its completion record. Profile-specific rules for narrower reevaluation can be developed later; the main agent must not improvise them to reduce work.
8. Return a candidate when the requested operation and its required evaluations are complete, or use the agreed stalled-task fallback.

A missing or incomplete evaluation inventory prevents claiming full evaluation success. During main-agent testing, explicitly labeled test-only profiles may exercise this cycle. They are not production criteria.

For evaluation-only tasks, delivery is the completed assessment, even if it identifies defects. The main agent does not iterate by rewriting the text until it passes. Operational retries of an incomplete review are distinct from revision.

### 7.3 Reset and stopping mechanics

Track initial candidate construction, requested revisions, evaluation rounds, context-retrieval attempts, and writer resets separately. Specify counter meanings in the future configuration reference. A reset must not silently clear task-wide counters or manufacture additional budget.

Evidence of stalled progress can include repeated unresolved findings, repeated or unchanged candidates despite required repair, reversals between earlier candidates, or excessive accumulated writer history. A single unchanged candidate is not automatically a stall; it may be appropriate after an evaluation that finds no required repair.

Before reset, preserve the current candidate and outstanding issues. Start the replacement with a compact, current context and revision brief rather than all earlier attempts. If a fresh writer also fails, return the best available candidate and unresolved issues to the author. A configured limit reached before all intended attempts have occurred must be reported as an early stop, not as proof that every option was exhausted.

Do not choose the best candidate by score alone when required reviews disagree. Prefer a version that satisfies all required profiles over one with a blocking failure; where remaining candidates cannot be ordered without an unresolved editorial choice, explain the uncertainty and let the author decide.

### 7.4 Failure and interruption

Handle tool failure, inaccessible sources, unavailable sub-agents, invalid configuration, and context loss explicitly. Retry only within configured operational limits. Do not substitute main-agent manuscript writing for an unavailable writer or claim a review occurred when its evaluator failed.

If required evidence is unavailable, obtain it within scope or return the affected claim as unverified. If facts sufficient for the requested evaluation are unavailable, report the limitation. Do not reconstruct a paper from its title or from old review prose.

## 8. Persist results without accumulating history in context

Use unique task and candidate IDs. Bind reviews to an immutable candidate snapshot, context version, and profile version. Digest comparisons establish identity, not scientific correctness.

Write only the designated output locations and current management records. Follow explicit author requests for in-place revision; otherwise preserve the source and write a separate candidate. In-place revision still needs an identifiable pre-edit snapshot for reviews and recovery.

Update current state with the latest request, candidate, source changes, applicable author decisions, outstanding issues, counters, and next action. Link detailed reports and archived artifacts without reproducing them. Do not turn a successful evaluation into accepted manuscript state. Do not treat every author's wording suggestion as a reusable general rule.

Record a short event when it changes resumable state: task scoping, context expansion, candidate creation, report receipt/rejection, revision, writer reset, author decision, or delivery. Avoid logging every internal check or requiring ceremonial debug markers.

## 9. Configuration contract

The eventual configuration should identify its version and allow explicit project/task overrides. Record the effective configuration with each task. Validate types, ranges, and contradictory settings before using them. A missing value must not silently mean unlimited iteration.

Proposed parameter families, with no production defaults selected yet:

| Family | Parameters to define |
| --- | --- |
| Iteration | Revision-round budget, writer-reset budget, operational retry budgets |
| Stalling | Number of comparable unsuccessful rounds or repeated candidates triggering review/reset |
| Parallelism | Maximum concurrent evaluations, bounded by the execution environment |
| Context | Role-specific size settings, measurement method, and eventually hard-limit/target policy |
| Evaluation | Profile references and versions; scoring settings belong to the future profiles |
| Storage | Project-relative locations for current state, candidates, reviews, and history |

Configuration cannot override the author's control of scope and development-level transitions or convert an unresolved disagreement into automatic acceptance. Test fixtures may provide explicit small budgets to exercise termination without making them production defaults.

## 10. Worked management example

Hypothetical request using the archived manuscript: "Revise Section 3.2 statements in the third copy; preserve 3.1 and 3.3."

1. Record same-level statement revision of two paragraphs. The explicitly designated third copy controls the input even though a fourth copy exists.
2. Register the exact input, editable 3.2 spans, protected 3.1/3.3 spans, relevant bullet jobs, terminology, and selected Results/source passages. Treat historical approval labels as fixture context, not fresh author acceptance in this project.
3. Prepare a writer context excluding the 190 KB full-iteration log. Include only relevant current author constraints and scientific support.
4. Create a separate candidate unless the author asked to edit in place. Preserve statements as statements; do not advance to prose.
5. Run fresh evaluators on that fixed candidate, using test-only profiles for management trials until real profiles exist.
6. If one recommends deleting a comparison that another requires, present the disagreement to the author. Do not let the writer resolve it by convenience.
7. After an authorized revision, evaluate the new candidate. Check protected spans and source integrity independently of editorial scores.
8. Return the candidate with a brief result summary and unresolved issues. Record it as awaiting author review, not accepted prose.

This example tests management. Its expected output is not a prescribed scientific rewrite or an endorsement of the archived text.

## 11. Review and acceptance of this specification

The first implementation is ready for a controlled trial when its instructions can execute the task and handoff contracts, current state is distinct from history, configurable limits have explicit semantics, and the management tests in the testing plan can be observed. Production readiness additionally requires the separately developed evaluation inventory and academic-writing trials.

Still to be determined during development:

- Profile inventory, applicability, required context, scoring anchors, and completion thresholds.
- Actual operational defaults and whether context sizes are targets or limits.
- Exact artifact formats and context-size measurement supported by the execution environment.
- How much manuscript-specific setup is needed before a first task.

The author's decisions on guided writer retrieval, separate evaluator boundaries, output placement, and postponed context-limit policy are incorporated in MA-05, MA-11, and MA-13. New decisions that change authority or scope should be brought back to the author; routine format choices can be made during implementation.
