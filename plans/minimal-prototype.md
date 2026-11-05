# Complete minimal prototype

[Assessment correction and cleanup](next-steps.md) are complete. Main-agent preparation and reusable writer-facing instructions exist. Main-agent instructions and the assignment utility now support writer dispatch and receipt. Evaluator execution and the revision loop remain unimplemented. One live writer trial has run; no evaluator has run.

1. **Choose the task and writing criteria.** Select one real passage, one development level and an explicit author request. Choose applicable units from the existing structured writing instructions: scientific meaning, argument flow and expression. Use the selected writing rules for the writer; define evaluation questions and scoring when implementing the evaluator.

2. **Implement writer execution: implemented; first live trial complete.** Inspect and reuse the existing writer-facing instructions, assignment and return requirements. Identify concrete gaps before proposing additions. Extend the main agent to dispatch the writer with the assignment and linked materials, handle consequential problems, and receive and record the candidate. Ask the author only about consequential unresolved design choices; individual test settings are separate. Implemented in [main-agent.md](../instructions/main-agent.md), [execution.md](../templates/execution.md) and the assignment utility's `check-return` command. Mechanical checks cover assignment/return handling and UTF-8 task-record updates. [W01-001](../tests/runs/W01-001/README.md) exercised live dispatch and writing; its saved task anchor was corrupted by default-encoding record reads. The subsequent fix adds UTF-8 JSON helpers and saved task-marker checks. All 27 mechanical checks pass, including preserved Unicode through status updates and rejection of corrupted markers. The new read-only check also rejects W01-001's original defect. The original run remains unchanged; the fixed procedure has not been tried in another live run.

3. **Implement the evaluator.** Define evaluation questions and score meanings for the selected writing rules, then define the evaluator's instructions, permitted sources and review format. Extend the main agent to submit a fixed candidate and the selected criteria. The evaluator returns scores, concrete findings and evidence gaps. Reuse the existing review template where suitable.

4. **Implement the revision loop.** The main agent sends actionable findings to the same writer. A fresh evaluator assesses the revised candidate. Define when the main agent returns the result to the author. The main agent presents consequential disagreements to the author and waits for a decision.

5. **Exercise the complete cycle.** Use one real task to demonstrate writing, evaluation, a justified revision and reevaluation. Include author review and feedback. Preserve the exact request, role inputs and outputs. Reuse relevant existing mechanical checks. Assess the result against the request and selected writing criteria.

Keep checks and supporting code limited to what this cycle requires. The full earlier test matrix is not a prerequisite.

## Agreed prototype task

The author approved this request:

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Input: [Section 2 statements](../materials/paper-project-v1/project/manuscript/documents/statements/section-2.md). This request defines the prototype exercise, not the reusable writer role. Writer execution now uses the existing shared instructions plus the main-agent dispatch/receipt procedure and return-file check. The first live trial exercised it; the author reviewed the result positively. This does not register formal manuscript acceptance or a scientific evaluation. Evaluation scope, scoring and loop stopping rules will be addressed at their implementation steps. The earlier interview questions about scientific verification and statement rearrangement have no agreed answers and establish no new policy.
