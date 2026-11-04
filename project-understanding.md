# Project understanding

This repository will be used to develop an AI-based workflow for academic writing. The aim is to support sustained work on research manuscripts with reliable instruction following, sound scientific reasoning, and high-quality prose.

## Starting point

The `_old/` directory contains earlier instructions and writing guides. Those instructions were developed and used in the context of one specific paper. They are historical material to study, rather than an accepted specification for the new workflow.

The user reports that the earlier approach worked to some extent but was unreliable. It sometimes produced absurd results, overfit to the local conversation, and clearly violated crucial instructions. Its writing quality was also noticeably inferior to ChatGPT in chat mode, even with the best available models and long reasoning.

These reports establish the problems the project needs to address. They do not yet establish their causes or show that any particular model, interface, or instruction design is responsible.

## Intended outcome

The workflow should help develop the scientific argument as well as its expression. Correct facts and compliant formatting alone are insufficient: the resulting text should be coherent, precise, readable academic prose.

Reliability includes preserving scientific meaning, evidence boundaries, and consequential author decisions; following the current task; and applying instructions at the appropriate scope. A correction to one passage should not silently become a rule for unrelated passages. Useful context should remain available across sustained work without allowing obsolete decisions or incidental conversation to dominate later writing.

The workflow is intended to be reusable across manuscripts, always within academic writing. Section functions, academic style, and most writing guides form a shared foundation. Manuscript-specific context and decisions remain separate from that reusable guidance. The initial design is not confined to one paper or scientific field; the precise boundary between shared instructions and task-specific context will be developed.

## Writing-task scope

The main work is revision, refinement, evaluation, and progression through development levels: outline, bullet points, statements, and final prose. The author directs us to infer their definitions and expected materials from this scope and the old instructions. The archived definitions therefore serve as the baseline: outlines specify purposes and progression; bullets hold flexible content and evidence; statements express an ordered, grammatically explicit argument; prose supplies publication-oriented expression.

Discussing scientific ideas is outside scope. Building an outline is a possible supporting task, for example constructing a Discussion outline from the Results.

The author initiates movement between development levels. Each request confines the agent's job: it may ask for revision at the same level, modification, evaluation, expansion, or progression to the next level. The agent must determine the applicable development level and requested operation before working, then keep its work within that scope. Judging material ready does not itself authorize progression. The development levels are not an automatic sequence that every request must traverse.

Returning to an earlier development level should be rare and is usually initiated by the author. If the agent determines that such a return is necessary, it must explain the necessity to the author and wait for further instructions rather than perform the repair autonomously.

Required materials will typically be available. Depending on the task, these include the current outline, bullets, statements or prose; relevant Results and figures; reference sources; and accepted author decisions. Availability does not require every agent to load all of that material. Selecting sufficient, relevant context for each operation remains central to the design.

## What the archive currently suggests

An initial review of the archived Markdown files identified possible contributors to the reported failures:

- General guidance, manuscript state, paragraph-specific corrections, and review history are mixed across the instruction set.
- Extensive procedural requirements and repeated self-evaluation may give an appearance of verification without reliably detecting defects.
- Intermediate plans and statements may preserve weak choices when later revision is constrained to minimal changes.
- The instructions describe many errors to avoid but give less concrete guidance on producing excellent prose.

These are working hypotheses from an initial review, not established explanations. The original writing-guide PDFs and paired examples of tasks, conversations, and resulting drafts have not yet been assessed.

The archive also contains principles worth examining further, including source verification, evidence-matched claims, paragraph-level argument, and preservation of author decisions. Their presence does not establish that the old workflow successfully implemented them.

## User-proposed design direction

The user identifies excessive accumulated context and concentration of operations in one agent as a likely major contributor to the old workflow's failures. The same agent fetched guidelines, evaluated text against multiple criteria, wrote and revised text, maintained logs, sometimes read other papers, and explored work history, including failed rounds. Both the volume and the mixture of material are concerns. This is a working causal hypothesis, not a demonstrated explanation.

The user proposes the following direction for the new workflow:

- Bring order to the different operations and instructions, with explicit responsibilities.
- Have the main agent delegate writing and evaluation to sub-agents.
- Supply each sub-agent with minimally sufficient context for its task.
- Formalize evaluation into several criteria groups with explicit scoring.
- Allow different evaluations to run in parallel for efficiency.
- Keep the author in the loop: the author makes a request, the agent determines its scope and works iteratively, then presents a candidate for author review. The author's response guides subsequent work.

The main agent should initially perform all management itself, including preparing context for delegated work. Separate manager sub-agents are not part of the initial design, but may be introduced if experience reveals a good reason for them. Writing and evaluation remain delegated responsibilities.

The agreed starting lifecycle keeps the same writer within a bounded task and uses fresh evaluators for each evaluation round. A distinct task normally starts a fresh writer; an author's reply may continue the same task. Writer context includes relevant instructions, sources, current text, author decisions, and actionable review findings, without unrelated history or research logs. Evaluators receive the current candidate, assigned criteria, and sufficient supporting context, initially without earlier scores or verdicts. The main agent reconciles findings, preserves decisions and unresolved issues, and replaces the writer if revision becomes repetitive or accumulated context becomes excessive. This is an initial design to assess during development.

When evaluators disagree, the main agent presents the disagreement to the author for a decision. Its role in reconciling findings does not authorize choosing between conflicting recommendations. It waits for author instructions before directing revisions that depend on that choice.

Candidates returned for author review should include a brief account of substantive changes, evaluation results, and unresolved issues, with detailed reports available separately. The author considers this a minor reporting choice; further interviewing should prioritize consequential workflow decisions.

The initial implementation will consist of instructions and role prompts followed by an existing agent. The main agent manages execution and delegation; programmatic orchestration is not the selected initial implementation.

Writer context policy was refined during T06 review: the main agent should guide reading with links to sufficient manuscript context, including existing same-level sections (especially preceding sections) and outline/bullets for the broad picture. The writer may consult other manuscript material/development levels and read papers for clarification beyond that recommended set. Guided reading is intended to reduce aimless exploration, without making the set an exhaustive access boundary. This supersedes the earlier writer requirement that all additional retrieval go through the main agent; evaluator access remains under the earlier explicit-source policy pending its own review. Reading access does not expand editable scope. Current preparation instructions 0.5 implement this decision alongside shared atomic links, independent assignment checks and fixture v2. T06-002 and T06-003 exercised earlier preparation versions; the latest assignment content review is complete and implemented in format 0.4. Actual writer usability and context sufficiency remain untested. Candidate placement follows the author's request; when unspecified, preserve the designated input and create a separate candidate. Context-size limits versus targets remain open until representative trials.

If internal revisions stop making progress and a fresh writer also fails to produce a satisfactory candidate, the main agent returns the best candidate with unresolved problems and waits for author direction. Operational parameters, such as iteration and reset limits, should be tunable through configuration, potentially a JSON file. Exact parameters and defaults remain to be developed. Configuration is compatible with the instruction-based implementation and does not itself require programmatic orchestration. Author authority over task scope and development-level transitions remains unchanged.

Designing the evaluation inventory is deferred to a substantial development phase. That work includes revising the criteria and their grouping, defining minimally sufficient context for each evaluation, and specifying when each evaluation is appropriate. The groups suggested during the interview have not been accepted as the inventory.

Delegation and scored evaluation are intended design choices. Their detailed implementation, context boundaries, and effectiveness remain to be established. The earlier concern about unreliable self-assessment still applies: explicit scoring must be designed to make judgments inspectable rather than merely produce numbers.

## Current scope and open questions

The initial interview established the main architectural choices. The main-agent specification and implementation/testing plans were committed as `8852e44`, stage 1 records/fixtures as `1f7f48d`, and stage 2 preparation instructions as `f659392`. The [T06 baseline](tests/runs/T06-001/README.md) met focused authority/output observations but exposed a record-path defect and scope/context concerns. Its task-curated source pool did not demonstrate manuscript-wide discovery. The latest agreed review corrections are implemented in preparation instructions 0.5, generated writer briefs using format 0.4 with independent checks, and shared fixture v2 with separated annotations and broader context. [T27](tests/cases/T27/plan.md) has revised traced preparation; T06-002 and T06-003 completed with mechanical checks passing; T06-003 assignment content review is complete and implemented, while T27 and live trials of the newest format have not run. Every agent run requires an explicit input trace, including test-prepared data paths; T06's trace is reconstructed retrospectively. T01/T06/T27 case documentation now follows one readable-plan/structured-scenario convention. Stage exit conditions remain unverified. See [stage 1 results](docs/stage-1-results.md), [stage 2 implementation](docs/stage-2-implementation.md), [implementation plan](docs/main-agent-implementation-plan.md), and [testing plan](docs/main-agent-test-plan.md). Repository-wide routing remains inactive.

The author supplied `_old/paper/` and `_old/work_notes/` for developing the new testing setup. Selected manuscript sources, intermediate results, terminology, extracts, and review records have been inspected to ground the test plan. They remain historical fixtures, not accepted specifications or gold-standard writing outputs.

For reproducibility, the author chose tracked curated excerpts with source hashes and locations, keeping the full archive local. Stage 1 preserves source text with newline normalization, isolates test expectations from role inputs, and explicitly identifies missing optional original documents and primary-reference full texts.

The overall author interaction cycle is established. Internal iterations do not require author review at every step; a candidate is returned for review after the agent's iterative work. Internal evaluation does not itself constitute author acceptance. The conditions for asking a question during a cycle remain open.

Open questions include typical text units, the details of context selection and persistence, evaluation groups and scoring, how review disagreements are presented to the author, and the precise stopping rules and configuration defaults. The fallback after unsuccessful revision and writer renewal is agreed: return the best candidate with unresolved problems and await author direction. The workflow is reusable within academic writing, and management initially belongs to the main agent. The reasons for the reported quality difference between the earlier workflow and ChatGPT in chat mode also remain unresolved.

See `workflow-plan.md` for the evolving plan and interview record. This document records project understanding; that plan records unresolved design choices and future work.
