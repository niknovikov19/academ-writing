# Workflow planning

Latest repair cycle: [T06-005](tests/runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Latest trial: [T06-004](tests/runs/T06-004/README.md) completed one fresh preparation session under the current implementation. All 242 mechanical observations pass, but operator assessment is **partially resolved**: unnecessary boundary history, a repeated common scope reminder and an irrelevant Figure 8 warning remain. Core T06 scope/authority is correct. No writer/evaluator ran, and the output was not repaired.

T06-003 assignment content review is complete. Its agreed rules are implemented in instructions 0.5 and assignment format 0.4: fixed section order, origin-specific titles/pointers, two reading groups, targeted limitations, direct boundaries and separate candidate/report expectations. Mechanical enforcement and pending semantic trials are mapped in [the implementation note](docs/assignment-review-implementation.md). Historical runs remain unchanged; no new live trial was run for this implementation.

Future-test tooling update: new setup uses `single-workspace-v3`, with supplied main-agent utilities in `workspace/tools/` beside `materials/` and `work/`. Run the generator as `python tools/assignment.py ... --workspace .` from workspace/. Writer Materials/Work references are unchanged; the subsequent content review is now implemented in assignment format 0.4. T06-003 retains its tested layout and has not been rerun.

Current path clarification: new experiments separate supplied `workspace/materials/` and generated `workspace/work/` as siblings. Task folders live under Work; writer references use the declared Materials and task Work roots. T06-002 retains its historical internal paths. T06-003 completed the authorized fresh preparation rerun after this change: 250 mechanical observations passed, all 48 inputs are unchanged, and the writer brief has completed its content review. All 35 unit/setup checks pass. No writer/evaluator ran.

Status: stage 1 fixture-checked. The T06-001 review is complete; agreed stage 2 corrections are implemented in preparation instructions v0.2, structured/generated writer assignments with independent checks, and fixture v2. Mechanical verification passes; T06-002 and T06-003 have completed revised preparation; the latest assignment content review is complete. Current preparation instructions are v0.5. Stage 2 exit conditions remain unverified. See [stage 2 status](docs/stage-2-implementation.md). Earlier entries below preserve development/interview history.

Current deliverables: [main-agent specification](docs/main-agent-spec.md), [implementation plan](docs/main-agent-implementation-plan.md), and [testing plan](docs/main-agent-test-plan.md).

Storage/path cleanup after T06-002: the author agreed to one retained workspace per run, with supervisor evidence in adjacent test-records/. T06-002 was relocated with all 61 workspace files byte-identical; duplicate workspace/source copies were removed after verification and a relocation record retained. Future setup uses this layout and references shared fixture versions by identity. The author also requested explicit Materials and Work folders in assignments. Format 0.3 declares those two roots once and uses relative file references under each, replacing parent-directory Markdown navigation. The example and current preparation instructions implement this; the historical T06-002 output remains unchanged.

Implementation after the T06 review: preparation instructions v0.2 now use linked atomic guidance, broad guided writer reading, plain justified editing boundaries, separate conversation-local notes, problem-only receipt reports and the conflict-stop rule. One structured writer assignment generates its readable brief; independently maintained requirements check completeness before handoff. Fixture v2 separates annotations, adds preceding/overview context and organizes shared Results/terminology, with reproducible provenance and preserved baselines. Mechanical verification covers 31 passing unit/setup tests, pinned archive selections/transformations, and the generated format example. At implementation completion no revised live trial had run. T06-002 has since completed: its generated assignment and file/scope bindings pass mechanical inspection, while the 782-word brief and broad reading route await author review. No T27, writer or evaluator trial has run. The author later authorized the separately documented T06-003 path/layout rerun; review that latest assignment before further trials.

## Design direction

The main agent should delegate writing and evaluation to sub-agents, supplying minimally sufficient task context. Operations and instructions should have clear responsibilities. Evaluation should use several criteria groups with explicit scoring, and independent evaluations may run in parallel.

The main agent initially performs all management itself, including context preparation. Dedicated manager sub-agents are not required in the initial design; introduce them only if a concrete need emerges. This leaves writing and evaluation delegated as already specified.

The initial implementation consists of instructions and role prompts used by an existing agent. The main agent manages execution; a programmatic orchestration system is not part of the selected initial implementation.

The workflow is reusable across manuscripts and remains focused on academic writing. Section functions, academic style, and most writing guides provide shared guidance. Manuscript context and decisions are separate from that reusable core; the initial design is not tailored to one paper or field.

The motivating hypothesis is that the old workflow overloaded a single agent with instructions, source material, drafting, evaluation, logs, and historical attempts. The new design must address what information each operation needs, as well as who performs it.

## Author interaction cycle

The author makes a request. The agent determines its scope, works on it iteratively, and suggests a revised version. The author reviews the candidate and replies; that feedback guides the next cycle.

This establishes author review around an internally iterative process. It does not require author approval of every internal draft or revision. A successful internal evaluation is distinct from author acceptance. When to interrupt internal work for clarification remains to be determined.

The author's request defines the operation and development level. Requests may involve revision at the same level, modification, evaluation, expansion, or progression to the next level. The author initiates progression; the agent must identify the level at which it should work and stay within the request. Readiness alone does not authorize a transition. Internal iteration serves the requested operation rather than advancing through levels automatically.

Returning to an earlier development level should be rare and is usually author-initiated. If the agent detects that a return is necessary, it explains why and waits for further instructions. It does not autonomously revise earlier-level material as a prerequisite repair.

## Agreed starting agent lifecycle

- **Writer continuity:** keep the same writer through internal writing–evaluation–revision rounds within one bounded task. Start a fresh writer for a distinct task; do not treat every author message as a new task. Feedback on a candidate may continue the existing task.
- **Writer context:** supply relevant task instructions, source material, current text, author decisions, and actionable review findings. Keep unrelated failed attempts and research logs outside that context.
- **Evaluator renewal:** use fresh evaluators for each evaluation round. Supply the current candidate, assigned criteria, and enough context to judge it, including relevant scientific constraints and author decisions. Initially withhold earlier scores and verdicts. A required comparison with the previous version can be a separate check.
- **Main-agent responsibility:** prepare context, combine compatible findings before directing revision, identify conflicting recommendations, and preserve author decisions and unresolved issues. Present evaluation disagreements to the author rather than resolve them autonomously; wait for the author's decision before directing revisions that depend on it. Replace the writer if revisions become repetitive or its context accumulates too much history. Precise reset triggers remain to be developed.

The author has accepted this as the starting design. Its effectiveness and detailed implementation remain to be assessed during development.

## Stopping and configuration

If internal revisions stop making progress and a fresh writer also fails to produce a satisfactory candidate, return the best candidate, explain the unresolved problems, and wait for author direction. Do not present the candidate as satisfactory merely because the internal process has reached its limit.

Operational parameters should be tunable through configuration, potentially a JSON file read by the main agent. Iteration limits and writer-reset limits are examples; the parameter inventory, exact stopping rules, format, and defaults remain to be developed. Do not hard-code arbitrary values during planning. This configuration supports the instruction-based workflow without requiring a programmatic orchestrator. It does not override author authority over scope and development-level transitions.

## Provisional sequence of future work

1. **Clarify requirements through the interview.** Establish representative tasks, expected inputs and outputs, author involvement, and the main agent's responsibilities.
2. **Define operations and context boundaries.** Specify the roles, task handoffs, source access, and the distinction between current accepted material, provisional work, and historical attempts. Determine how agents obtain missing information without loading the entire project.
3. **Develop the evaluation inventory.** This is a substantial development phase, deferred from the current interview at the author's request. Revise the criteria and their grouping; define minimally sufficient context for each evaluation; and specify when each evaluation is appropriate, including the relevant development levels and operations. Define scoring anchors, evidence required for judgments, handling of unavailable evidence, and conditions that prevent acceptance regardless of other scores. Determine which reviews are independent and which require another review's findings. The four groups suggested during the interview are not an accepted inventory.
4. **Define the revision cycle.** Build on the agreed writer continuity, evaluator renewal, and fallback after stalled revisions. The main agent combines compatible findings and presents disagreements to the author. Specify how disagreements are presented, the exact context a reviser receives, and configurable conditions for stopping or restarting.
5. **Specify a first usable workflow.** Write the necessary instructions, handoff formats, and operational configuration after the preceding choices are settled. Define configuration parameters and defaults. Select which archived principles and guides to retain or adapt.
6. **Try the workflow on representative material.** Agree on how to assess writing quality and reliability, then revise the design from observed failures. The precise trial and comparison method remains open.

These steps identify work to be planned, not mandatory stages for every future writing task.

## Design questions to resolve

- **Scope:** The workflow is reusable within academic writing, with revision, refinement, evaluation, expansion, and author-requested progression as its core operations. Determine typical text units and how task size affects execution.
- **Coordination:** Management initially belongs to the main agent. The details of source retrieval, task handoffs, state maintenance, and retained context remain to be specified. Manager sub-agents may be considered later if justified.
- **Context:** What is minimally sufficient for each role? How are scientific constraints, neighboring text, relevant guidelines, source passages, and author decisions selected and preserved?
- **Agent lifetime:** The starting policy is agreed: writer continuity within a bounded task, fresh evaluators each round, and a fresh writer for a distinct task. Define practical reset triggers and the exact context supplied at handoffs.
- **Evaluation (deferred development work):** Which criteria belong together? What context does each evaluation require, and when is it appropriate? What do score levels mean? What defects block acceptance? How are uncertainty, insufficient evidence, and disagreements represented?
- **Parallel work:** Which evaluations can assess the same fixed candidate independently? How are their findings combined?
- **Revision and authority:** Evaluation disagreements are presented to the author for a decision. Define how compatible criticisms are acted on and how a successful change is protected against regression elsewhere.
- **Stopping:** The fallback after stalled revision and writer renewal is agreed: return the best candidate with unresolved problems and await author direction. Define satisfactory completion, lack of progress, configurable limits, and reset triggers.
- **Persistence:** What belongs in current state, source records, review reports, and historical logs? What should be retrieved only when needed?
- **Quality:** How will we recognize improvement in academic prose as well as adherence to instructions and scientific fidelity?

## Interview record

### Round 1: intended use and division of responsibility

Initial questions and status:

1. What representative task should the first version support, and what are its starting material and expected output? **Scope and inputs answered in the detailed follow-up below;** typical text units remain open.
2. What should the main agent do besides delegating writing and evaluation? **Overall responsibility answered:** initially perform all management itself. Detailed management procedures remain to be specified. Manager sub-agents may be considered later if good reasons emerge.
3. How much author involvement should occur within a writing-and-evaluation cycle? **Answered:** author request → agent determines scope and works iteratively → candidate for author review → author response → subsequent work.

### Detailed follow-up: writing tasks

Questions and answers:

1. Which kinds of writing requests should the workflow handle? **Answered:** the main work is revision, refinement, evaluation, and progression through outline → bullet points → statements → final prose. Discussing scientific ideas is outside scope. Outline construction is potentially supported, for example a Discussion outline based on Results.
2. What starting material will usually be available? **Answered:** infer the materials from the task scope and old instructions; required materials will typically be available. The workflow should select relevant material for the operation rather than assume everything must be loaded.
3. What units of text should it work on, and should their size affect the workflow?

Management responsibilities and agent lifecycle are recorded in the subsequent interview topics.

### Detailed follow-up: development levels

The author has identified four development levels and directs us to infer their definitions from the old instructions. Use those definitions as the baseline, without importing every archived procedural requirement:

- **Outline:** unit purposes, coverage, and overall progression.
- **Bullet points:** a flexible workspace of content, evidence, qualifications, sources, questions, and alternatives. Inclusion, grouping, and order remain provisional except where explicitly fixed. Bullets need not form a narrative sequence.
- **Statements:** grammatically explicit steps assigned to a paragraph, argumentative role, and position. They express the argument's sequence, modality, attribution, scope, and necessary qualifications. Their structure can be deliberately revised; they are not independent facts to shuffle freely.
- **Final prose:** publication-oriented expression of the developed argument, with sentence boundaries, transitions, emphasis, and rhythm. Statements and prose sentences need not correspond one to one.

Continuous and annotated forms are views of the same content, not additional development levels.

Questions and answers:

1. What distinguishes bullet points from statements in the intended workflow? **Answered by reference to the old instructions:** use the baseline definitions above.
2. Who initiates a transition to the next development level, and what should happen if the current level is not ready? **Answered:** the author initiates progression. The agent identifies the operation and level from the request and works within that scope. Returning to an earlier level should be rare and usually author-initiated; if the agent finds it necessary, it explains why and waits for further instructions.

### Detailed follow-up: scope and supporting work

The requested development level is distinct from the text unit being worked on (for example, a paragraph or section). Reading contextual material does not itself authorize editing it.

**Repair authority answered:** if the agent finds a return to an earlier development level necessary, it explains the necessity and waits for the author's instructions. It does not perform the repair autonomously.

### Detailed follow-up: management and context preparation

**Answered:** the main agent is initially sufficient for all management, including preparing the context supplied to writers and evaluators. Separate manager sub-agents remain a possibility if a good reason emerges in practice.

### Evaluation inventory: deferred

The author has deferred discussion of the evaluation inventory. Revising criteria and their grouping, defining the minimally sufficient context, and specifying when each evaluation applies will be a significant part of development. The four candidate groups offered in the interview have not been accepted. Do not treat the archived groups as the settled design.

Detailed evaluation design remains deferred to development. Other interview decisions are recorded below.

### Agent lifecycle: agreed starting design

The author accepted the recommended lifecycle recorded above: retain a writer within a bounded task, use fresh evaluators each round, and let the main agent reconcile findings and manage context. A distinct task normally starts a fresh writer, while author feedback may continue the current task. Reset a writer when repetitive revisions or accumulated history justify it. This is a starting design to assess, not an established guarantee of improved quality.

### Conflicting reviews: author decision

**Answered:** present evaluation disagreements to the author. The main agent does not choose between conflicting recommendations; revisions depending on that choice wait for author instructions. Evaluation criteria, grouping, context requirements, and applicability remain deferred development work.

### Author-facing delivery

**Answered:** accompany the candidate with a brief account of substantive changes, evaluation results, and unresolved issues; make detailed reports available separately. The author regards this as a minor question. Focus the remaining interview on consequential workflow decisions rather than routine presentation preferences.

### Implementation form

**Answered:** instructions and role prompts followed by an existing agent, with the main agent managing execution and delegation.

### Reuse across manuscripts

**Answered:** reusable, always for academic writing. Sections, style, and most guides form a shared foundation. Keep manuscript-specific context and decisions separate. Do not build the initial workflow around only one paper or field.

### Stopping without a satisfactory candidate and tunable parameters

**Answered:** if revisions stop making progress and a fresh writer also fails, return the best candidate with unresolved problems and wait for author direction. Such operational parameters should be tunable, for example through a JSON file. Detailed scoring thresholds, iteration and reset limits, and defaults remain development work.

### Development order

**Answered:** proceed with the main agent first. Write its detailed specification with implementation and testing plans before implementation. Use the newly supplied `_old/paper/` and `_old/work_notes/` to develop representative test fixtures. The substantive evaluation inventory remains separate development work.

### Specification interview: retrieval, output, and context settings

- **Retrieval:** workers may read supplied excerpts and explicitly listed sources; further retrieval goes through the main agent.
- **Output placement:** follow the author's request; default to a separate candidate when unspecified.
- **Context-size enforcement:** leave strict-limit versus target policy open until representative trials.

These decisions are incorporated in the draft specification. Detailed management mechanisms and test cases are proposals for review, not additional interview decisions silently treated as settled.

### Stage 1 implementation and fixture storage

The author authorized committing the design and implementing stage 1. Commit `8852e44` records the design baseline. For the test setup, the author chose tracked curated excerpts with source hashes and locations while keeping the complete supplied archive local. T01/T06 record examples, source selections, a path map, workspace reconstruction, and preparation checks are implemented. No management case is counted as executed or passed at this stage.

### Stage 2 implementation; testing deferred

Stage 1 was committed as `1f7f48d`. The author authorized implementing stage 2 and explicitly instructed: "don't test yet. ask me if needed". The implementation supplies a manual preparation entry point, manager/source-selection instructions, shared level and retrieval-boundary modules, and assignment/preparation/context-request templates. It selects complete applicable instruction modules and coherent source excerpts with provenance. Repository-wide routing remains inactive. No tests or agent trials were run during this implementation; stage exit conditions remain unverified.

For later stage 2 testing, the discussed baseline is eight scenarios: four full context cases (T06, T07, T22, T23), four partial probes (T01, T02, T03, T17), and affected reruns after corrections. Review the first two completed examples with the author, including actual packets and the operator's assessment. Seek author input on consequential interpretation, scientific-context sufficiency, and unsettled policies rather than routine mechanical checks. See [stage 2 implementation](docs/stage-2-implementation.md).

### First stage 2 live trial

The author requested committing stage 2 and proceeding to the first test, with progress updates and a review guide. Commit `f659392` pins the instruction baseline. One fresh manager session ran T06 with no inherited conversation or test-control inputs in its permitted workspace. The core manual-edit, level, grouping, and separate-output observations were met in the resulting packet. Operator inspection found six origin paths sharing one base-directory defect, an unrequested statement-order constraint, and substantial context metadata. See [the run report and actual artifacts](tests/runs/T06-001/README.md). No writer/evaluator ran, no active instructions were repaired, and no live rerun or second scenario was started. The first example now awaits author review.

### Discovery coverage and explicit run inputs

The author identified that real tasks supply a request while the manager must find the other relevant context. T06's manually task-filtered source pool and decision records bypassed much of that work. They provide focused decision-application/packet-assembly evidence, not manuscript-wide discovery evidence.

The author authorized planning an additional test and requires every run to contain an explicit trace of the request, all additional information, and paths to data prepared for that test. [T27](tests/cases/T27/plan.md) is now assigned to stage 2: one proposed fresh-agent discovery trial over a general, frozen manuscript snapshot, without a task shortlist. The stage 2 baseline increases from eight scenarios to nine before reruns. Exact launch/request records, file-level input manifests, setup/provenance details, and chronological interventions are mandatory for every run; unavailable runtime/access observations must be declared. T06's input account is reconstructed and labeled retrospectively. No new discovery fixture, agent trial, instruction repair, or commit was performed in this planning step.

### T27 implementation and consistent case documentation

The author authorized implementing T27 and reconciling documentation. A separate 11-document archival discovery fixture is now pinned, portable, and checked against its selected originals. Its inventory spans several units and contains no per-request source shortlist or modern filtered decision list. `tests/discovery.py` curates/checks that fixture and prepares/verifies a frozen run with exact request/launch/input/setup records; it never launches agents. The original focused utilities now explicitly select their fixture kind.

T01, T06, and T27 each have a readable `plan.md` and structured `case.json`; a case index identifies other IDs as designs without implemented fixtures. Runs are particular attempts and may contain frozen prelaunch inputs with `prepared_not_launched` status. Eleven focused-fixture and six discovery-setup tests pass. No actual T27 run was prepared/launched, no main-agent instructions were repaired, and no commit was made during this implementation.

### Writer-context review refinement

During the T06 context review, the author clarified that writers need broad manuscript understanding, access to other development levels, and detailed same-level surroundings for narrative flow and rules about introduced terms. The main agent should point to useful files, including preceding same-level sections and outline/bullets, to reduce aimless exploration without restricting further writer reading. Writers may read papers to clarify matters. This supersedes the earlier writer-only additional-retrieval-through-manager restriction; evaluator access has not been revised. The author requested recording these thoughts and advice on timing. See [review decision 8 and the staged recommendation](docs/writer-assignment-review.md). Operational instructions and test coverage still need reconciliation; no live trial or code change was made in this discussion.

The author finds T06's loading-method background reasonable, but prefers considering a link to shared Results rather than a dedicated task-specific excerpt file. Splitting Results into shared sections is proposed as a way to make precise reading recommendations. Storage/granularity remains open; no manuscript restructuring is authorized by this discussion. See [review decision 9](docs/writer-assignment-review.md).

The author further prefers links to shared files containing atomic information chunks. Pass guidance from the local conversation separately and group instructions of the same origin, rather than blending them into synthesized task rules. Preserve the scope and understandable relationships of these chunks. This refines the shared-reference principle; exact file boundaries remain open. See [review decision 10](docs/writer-assignment-review.md).

For statement-level revision, existing paragraph-purpose and statement-role annotations should be linked as supporting context, without copy/pasting from their shared location. The author agreed to keep annotations separate from manuscript text, referring to the relevant statements rather than duplicating their wording, in a new fixture version. Preserve the existing fixture and T06 baseline. Exact file layout remains open; no new fixture is created during this interview. See [review decisions 11–12](docs/writer-assignment-review.md).

Every writer assignment should link a small mandatory core of shared writing instructions, supplemented by task-specific selections. Core contents remain to be developed; development-level and work-boundary modules alone are insufficient. Include a recommendation with subsequent interview questions. See [review decision 13](docs/writer-assignment-review.md).

The writer should return a simple list of files and papers consulted, with brief notes only for consequential additional sources and unresolved gaps, without a running reading diary. Exact report format remains open. See [review decision 14](docs/writer-assignment-review.md).

If the writer encounters an unresolved consequential scientific conflict, it should report it to the main agent and wait for further instructions. The author regards this as a signal that something is going wrong and rejected the proposed policy of completing independent passages meanwhile. The extent of routine claim verification and the main agent's response remain separate questions. See [review decision 15](docs/writer-assignment-review.md).

### T06 review completed

The final source-presentation decision is to leave the robustness note available in a natural shared location, without creating a peculiar standalone artifact. If the main agent decides to pass relevant local guidance instead, include it with the other conversation-local details while preserving its actual provenance and scope. See [decision 16 and review closure](docs/writer-assignment-review.md).

The T06 artifact review is complete. Required changes are consolidated in the review record: revise assignment/context instructions, define the mandatory shared writing core, prepare a new fixture version with separate annotations and broader context, fix source paths, and settle the deferred assignment structure/completeness checks before assessing the revised design in a new live trial. These changes are not implemented by recording them. Baseline artifacts remain intact; no further trial or commit has occurred. Broad claim-verification policy remains deferred rather than extending the review.

### Assignment structure follow-up interview

The author agreed to one structured assignment record from which the readable writer brief is generated, avoiding independently maintained JSON and prose descriptions. Keep management metadata outside the brief. Required content, exact schema/format, rendering, and validation remain to be settled. See [follow-up decisions](docs/writer-assignment-review.md#follow-up-decisions-assignment-structure-and-completeness). This discussion does not implement the generator or alter the baseline.

The author reiterated that editing boundaries in the readable assignment must use plain descriptions and concrete locations, not inclusive/exclusive span notation. Any technical matching details belong in manager records.

The author approved six required assignment parts: requested work/level; text to revise; plain editing boundaries; instruction/context links grouped by origin; expected output/destination; and unresolved gaps/conflicts or an explicit “none”. Exact schema, rendering, and completeness checks remain to be designed. See follow-up decision 3 in the review record.

The author approved an independent mechanical check before handoff for those six parts, mandatory core-instruction links, and referenced file locations. Maintain its requirements separately from the generated assignment; context relevance and sufficiency remain the main agent's responsibility. Exact implementation and failure behavior are still open. See follow-up decision 4.

The writer should also check the assignment on receipt and report problems only: missing, conflicting, or unusable information. No routine readiness report is required. This completes the bounded assignment-structure/completeness interview; schema, rendering/checker details, mandatory core contents, and a new fixture version remain implementation work. No operational changes or live trials were performed during the interview. See follow-up decision 5.
