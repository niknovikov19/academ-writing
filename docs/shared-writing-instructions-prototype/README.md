# In-place refactor to shared writing instructions

Use one active writing ruleset for both the writer and evaluator. Start with the four groups selected for the Section 3.1 test. The evaluator reads the Markdown file directly and asks “Does the text you are evaluating follow these instructions?” for each group. The Python reader handles manuscript passages and evidence.

## Roles

| Role | Responsibility |
| --- | --- |
| **Codex in this chat** | Refactors the core workflow in place. Prepares the tests under `tests/runs/`, launches a fresh main agent for each workflow test, manages the direct evaluator test, and audits the results. |
| **Main agent** | Runs the manuscript task. Binds the target, guide version, and permitted evidence. Prepares assignments, launches the agents, checks their returns, decides whether to repair or stop, and writes the run reports. |
| **Writer agent** | Reads the shared guide and revises the assigned passage within the editing boundaries. Preserves scientific meaning and returns a separate candidate and source report to the main agent. |
| **Evaluator agents** | Each reads the shared guide, scores the assigned groups on one fixed candidate, and returns findings and evidence gaps to the main agent. |

## Core workflow

The writer and evaluator use [Flow and expression v1.0](../../instructions/writing/flow-and-expression.md), with G1a, G1b, G2a, and G2b copied from the draft. The workflow pins the guide path, version, and digest on the task. Each assignment links the pinned guide directly. One evaluator assesses each candidate using the existing review format and 0–2 scale. The [archive](../../_legacy/shared-writing-instructions-refactor/README.md) holds the former guides and question profiles.

## Test the refactor

Codex gives each test its own workspace under `tests/runs/`. Fix the ruleset version and use both paragraphs of Section 3.1 from the original Continuous statement plan. A test that starts from a review or revision receives a checked copy as an input with its provenance recorded. [Original statement plan](../../tests/runs/section-3-evaluation-cleanup/workspace/discussion-section-3/original.md)

Launch every **main agent and evaluator** on **Sol 6.2 (`gpt-6.2-sol`) with medium reasoning**, including the evaluator managed directly by Codex. Record the requested settings and any effective settings the runtime reports. Use the configured writer settings. [Test setup](../../tests/README.md#test-setup) · [Subagent settings](../../instructions/workflow/main-agent/subagent-settings.json)

### Direct evaluator contract test

**Passed on Section 3.1.** [Live test report](../../tests/runs/direct-evaluator-contract/README.md)

**Codex → Fresh evaluator → Codex.** Codex uses the normal preparation tool to create an assignment for a fixed candidate and launches the evaluator directly. Codex inspects the source reads and runs the normal review validator. Check that the evaluator opens the assigned ruleset, reads manuscript sources within the permitted bounds, reports the source IDs it used, and returns the required review file and completion message. Validate the candidate and evaluator IDs, one result per group, score and finding consistency, and any missing-evidence status. Verify that the candidate and workflow records retain their hashes. The pass criteria concern contract compliance. [Evaluator procedure](../../instructions/workflow/evaluator.md) · [Review validation](../../tools/review.py)

### Four workflow tests

Each row uses a **fresh main-agent session**. The main agent manages that test’s handoffs and returns. The tests use the normal writer and evaluator entry points and keep the passage at statement level. [Writer handoff](../../instructions/workflow/main-agent/writer.md) · [Evaluation rounds](../../tools/evaluation_round.py)

| Test | Agent chain | What to verify |
| --- | --- | --- |
| **1. Baseline evaluation** | Codex → Main agent 1 → Evaluator → Main agent 1 | **Passed.** The main agent assigned the original text and validated and recorded its review. [Live test report](../../tests/runs/shared-ruleset-baseline-evaluation/README.md) |
| **2. First repair** | Codex → Main agent 2 → Writer → Main agent 2 | **Passed.** The main agent scoped baseline finding F3 to one statement and checked the writer’s `v01`. [Live test report](../../tests/runs/shared-ruleset-first-repair/README.md) |
| **3. Re-evaluation** | Codex → Main agent 3 → Fresh evaluator → Main agent 3 | **Passed.** The main agent assigned the checked `v01` and validated and recorded its new review. [Live test report](../../tests/runs/shared-ruleset-re-evaluation/README.md) |
| **4. Iterative loop** | Author → fresh Main agent 4. Main agent 4 launches an evaluator for `v00`, sends repairs to the writer, and launches a fresh evaluator for each checked revision. | **Ready for the author to launch.** The main agent reuses its writer for later repairs, tracks up to three repairs, and records the stop reason and remaining findings. [Setup and launch prompt](../../tests/runs/shared-ruleset-iterative-loop/README.md) |

Codex runs the automated checks and audits the four workflow tests. Verify the common ruleset link in both assignment types and trace each repair to its finding and subsequent review. For the iterative test, compare the first and last reviewed drafts for missed rules and changes to scientific meaning.

## Reports

- **Combined review.** Show the baseline, findings with quoted text, writer directions, and each revised passage and its review. Link findings to the corresponding changes. [Example](../discussion-section-3-evaluation-review/combined-review.md)
- **Statement progression.** If there are at least two checked revisions, show each statement’s wording across revisions. Group consecutive versions with identical wording. [Example](../discussion-section-3-evaluation-review/statement-progression-v01-to-v05.md)

Each main agent saves its run records in its test folder. Main agent 4 writes the applicable revision reports. Codex presents the reports and test results with the audit for author review.

## Core files affected by the refactor

| Area | Files and purpose |
| --- | --- |
| **Writing guides** | [Active ruleset](../../instructions/writing/flow-and-expression.md), [writing index](../../instructions/writing/README.md), and [archived writing guides](../../_legacy/shared-writing-instructions-refactor/writing/). |
| **Evaluation profiles** | [Evaluation index](../../instructions/evaluation/README.md) and [archived question profiles](../../_legacy/shared-writing-instructions-refactor/evaluation/). |
| **Agent instructions** | Update [main-agent.md](../../instructions/workflow/main-agent.md), [main-agent/evaluation.md](../../instructions/workflow/main-agent/evaluation.md), and [main-agent/writer.md](../../instructions/workflow/main-agent/writer.md) for one ruleset and one evaluation per candidate. Update [evaluator.md](../../instructions/workflow/evaluator.md), [evaluator-sources.md](../../instructions/workflow/evaluator-sources.md), and [context-and-sources.md](../../instructions/workflow/context-and-sources.md) for direct ruleset reading and bounded manuscript reading. |
| **Assignment and review tools** | [assignment.py](../../tools/assignment.py), [assignment-requirements.json](../../tools/assignment-requirements.json), and [prepare_evaluation.py](../../tools/prepare_evaluation.py) bind the shared guide. The [writer template](../../templates/writer-assignment.json) and [evaluator template](../../templates/evaluator-assignment.md) carry the binding. Update [review.py](../../tools/review.py) and [evaluation_round.py](../../tools/evaluation_round.py) to check group coverage and render group titles. |
| **Shared contracts** | Update the [template contracts](../../templates/README.md) and the [evaluation contract](../main-evaluator-validator-contract.md). Update the [repository README](../../README.md) and the [instruction index](../../instructions/README.md) to describe the new handoff. The [task record](../../templates/task.json) stores the ruleset binding. Evaluator contexts record direct guidance IDs and bounded manuscript IDs. |
| **Automated checks** | Update [test_assignment.py](../../tests/test_assignment.py), [test_prepare_evaluation.py](../../tests/test_prepare_evaluation.py), and [test_review.py](../../tests/test_review.py) to check that both assignments link the active ruleset, bind its version, and validate review coverage. |
