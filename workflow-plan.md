# Workflow planning

Status: stage 1 record contracts and fixture workspace implemented and checked, 2026-11-02; see [stage 1 results](docs/stage-1-results.md). The architectural choices below come from the author. Main-agent runtime instructions and management-case execution remain future work.

Current deliverables: [main-agent specification](docs/main-agent-spec.md), [implementation plan](docs/main-agent-implementation-plan.md), and [testing plan](docs/main-agent-test-plan.md).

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
