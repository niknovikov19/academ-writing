# In-place refactor to shared writing instructions

Use one active writing ruleset for both the writer and evaluator. Start with the four groups selected for the Section 3.1 test. The evaluator reads the Markdown file directly and asks “Does the text you are evaluating follow these instructions?” for each group. The Python reader handles manuscript passages and evidence.

## Roles

| Role | Responsibility |
| --- | --- |
| **Codex in this chat** | Refactors the core workflow in place. Prepares the tests under `tests/runs/`, launches a fresh main agent for each workflow test, manages the direct evaluator test, and audits the results. |
| **Main agent** | Runs the manuscript task. Binds the target, guide version, and permitted evidence. Prepares assignments, launches the agents, checks their returns, decides whether to repair or stop, and writes the run reports. |
| **Writer agent** | Reads the shared guide and revises the assigned passage within the editing boundaries. Preserves scientific meaning and returns a separate candidate and source report to the main agent. |
| **Evaluator agents** | Each reads the shared guide, scores the assigned groups on one fixed candidate, and returns findings and evidence gaps to the main agent. |

## Refactor the core workflow

1. **Codex creates the new ruleset.** Create `instructions/writing/flow-and-expression.md` with G1a, G1b, G2a, and G2b from the draft. Keep each group’s conditions and examples. Use G1 and G2 as headings and score the four labeled groups. [Draft guide](../working/flow-and-expression.md) · [Group decisions](decisions.md)
2. **Codex archives the old instructions.** Move the existing writing guides, including `priorities.md`, and the General Writing and Discussion Structure question profiles to `_legacy/`. Update the indexes and remove their references from active assignment preparation. The new ruleset supplies the writing rules. Workflow instructions still define roles, editing boundaries, development levels, and source access.
3. **Codex updates the existing handoff and validator.** The normal assignment tools bind the ruleset version and give both roles a direct link. The validator checks the four group IDs using the current 0–2 scale and review format. Each candidate gets one evaluation against the ruleset. [Assignment preparation](../../tools/prepare_evaluation.py) · [Review validation](../../tools/review.py)

## Test the refactor

Codex gives each test its own workspace under `tests/runs/`. Fix the ruleset version and use both paragraphs of Section 3.1 from the original Continuous statement plan. A test that starts from a review or revision receives a checked copy as an input with its provenance recorded. [Original statement plan](../../tests/runs/section-3-evaluation-cleanup/workspace/discussion-section-3/original.md)

Launch every **main agent and evaluator** on **Sol 6.2 (`gpt-6.2-sol`) with medium reasoning**, including the evaluator managed directly by Codex. Record the requested settings and any effective settings the runtime reports. Use the configured writer settings. [Test setup](../../tests/README.md#test-setup) · [Subagent settings](../../instructions/workflow/main-agent/subagent-settings.json)

### Direct evaluator contract test

**Codex → Fresh evaluator → Codex.** Codex uses the normal preparation tool to create an assignment for a fixed candidate and launches the evaluator directly. Codex inspects the source reads and runs the normal review validator. Check that the evaluator opens the assigned ruleset, reads manuscript sources within the permitted bounds, reports the source IDs it used, and returns the required review file and completion message. Validate the candidate and evaluator IDs, one result per group, score and finding consistency, and any missing-evidence status. Verify that the candidate and workflow records retain their hashes. The pass criteria concern contract compliance. [Evaluator procedure](../../instructions/workflow/evaluator.md) · [Review validation](../../tools/review.py)

### Four workflow tests

Codex starts a **fresh main-agent session for each row**. The main agent manages only that test’s handoffs and returns. The tests use the normal writer and evaluator entry points and keep the passage at statement level. [Writer handoff](../../instructions/workflow/main-agent/writer.md) · [Evaluation rounds](../../tools/evaluation_round.py)

| Test | Agent chain | What to verify |
| --- | --- | --- |
| **1. Baseline evaluation** | Codex → Main agent 1 → Evaluator → Main agent 1 | The main agent assigns `v00` and validates and records its review. |
| **2. First repair** | Codex → Main agent 2 → Writer → Main agent 2 | Starting from `v00` and a validated review with an actionable finding, the main agent turns the finding into a scoped edit, checks the writer’s return, and saves `v01`. |
| **3. Re-evaluation** | Codex → Main agent 3 → Fresh evaluator → Main agent 3 | Given a checked `v01`, the main agent assigns that exact version and validates and records its new review. |
| **4. Iterative loop** | Codex → Main agent 4. Main agent 4 launches an evaluator for `v00`, sends repairs to the writer, and launches a fresh evaluator for each checked revision. | The main agent reuses its writer for later repairs within this test, tracks up to three repairs, and records the stop reason and remaining findings. |

Codex runs the automated checks and audits the four workflow tests. Verify the common ruleset link in both assignment types and trace each repair to its finding and subsequent review. For the iterative test, compare the first and last reviewed drafts for missed rules and changes to scientific meaning.

## Reports

- **Combined review.** Show the baseline, findings with quoted text, writer directions, and each revised passage and its review. Link findings to the corresponding changes. [Example](../discussion-section-3-evaluation-review/combined-review.md)
- **Statement progression.** If there are at least two checked revisions, show each statement’s wording across revisions. Group consecutive versions with identical wording. [Example](../discussion-section-3-evaluation-review/statement-progression-v01-to-v05.md)

Each main agent saves its run records in its test folder. Main agent 4 writes the applicable revision reports. Codex presents the reports and test results with the audit for author review.

## Core files affected by the refactor

| Area | Files and purpose |
| --- | --- |
| **Writing guides** | Add `instructions/writing/flow-and-expression.md`. Archive [priorities.md](../../instructions/writing/priorities.md), [flow.md](../../instructions/writing/flow.md), [expression.md](../../instructions/writing/expression.md), [meaning.md](../../instructions/writing/meaning.md), [paper-architecture.md](../../instructions/writing/paper-architecture.md), and [paper-architecture-discussion.md](../../instructions/writing/paper-architecture-discussion.md). Update the [writing guide index](../../instructions/writing/README.md). |
| **Evaluation profiles** | Archive [general-writing.json](../../instructions/evaluation/general-writing.json) and [discussion-structure.json](../../instructions/evaluation/discussion-structure.json). Update the [evaluation index](../../instructions/evaluation/README.md) to point to the new groups and scoring scale. |
| **Agent instructions** | Update [main-agent.md](../../instructions/workflow/main-agent.md), [main-agent/evaluation.md](../../instructions/workflow/main-agent/evaluation.md), and [main-agent/writer.md](../../instructions/workflow/main-agent/writer.md) for one ruleset and one evaluation per candidate. Update [evaluator.md](../../instructions/workflow/evaluator.md), [evaluator-sources.md](../../instructions/workflow/evaluator-sources.md), and [context-and-sources.md](../../instructions/workflow/context-and-sources.md) for direct ruleset reading and bounded manuscript reading. |
| **Assignment and review tools** | Replace the old priorities file in [assignment-requirements.json](../../tools/assignment-requirements.json) with the new ruleset. Update [prepare_evaluation.py](../../tools/prepare_evaluation.py) and the [evaluator assignment template](../../templates/evaluator-assignment.md) to bind that file and list its groups. Update [review.py](../../tools/review.py) and [evaluation_round.py](../../tools/evaluation_round.py) to check group coverage and render group titles. |
| **Shared contracts** | Update the [template contracts](../../templates/README.md) and the [evaluation contract](../main-evaluator-validator-contract.md). Update the [repository README](../../README.md) and the [instruction index](../../instructions/README.md) to describe the new handoff. Update [context.json](../../templates/context.json), [review.json](../../templates/review.json), or [task.json](../../templates/task.json) only if their record fields need to change. |
| **Automated checks** | Update [test_assignment.py](../../tests/test_assignment.py), [test_prepare_evaluation.py](../../tests/test_prepare_evaluation.py), and [test_review.py](../../tests/test_review.py) to check that both assignments link the active ruleset, bind its version, and validate review coverage. |
