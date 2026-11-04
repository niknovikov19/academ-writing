# Complete minimal prototype

[Assessment correction and cleanup](next-steps.md) are complete. Main-agent preparation exists. The writer role, evaluator role and revision loop still need implementation.

1. **Choose the task and writing criteria.** Select one real passage, one development level and an explicit author request. Choose applicable units from the existing structured writing instructions: scientific meaning, argument flow and expression. Define evaluation questions and score meanings for the chosen units. Use these units for both writing and evaluation.

2. **Implement the writer.** Define the writer's instructions and return format. Extend the main agent to dispatch the writer with the assignment and linked materials. The writer returns a candidate and reports consequential problems.

3. **Implement the evaluator.** Define the evaluator's instructions, permitted sources and review format. Extend the main agent to submit a fixed candidate and the selected criteria. The evaluator returns scores, concrete findings and evidence gaps. Reuse the existing review template where suitable.

4. **Implement the revision loop.** The main agent sends actionable findings to the same writer. A fresh evaluator assesses the revised candidate. Define when the main agent returns the result to the author. The main agent presents consequential disagreements to the author and waits for a decision.

5. **Exercise the complete cycle.** Use one real task to demonstrate writing, evaluation, a justified revision and reevaluation. Include author review and feedback. Preserve the exact request, role inputs and outputs. Reuse relevant existing mechanical checks. Assess the result against the request and selected writing criteria.

Keep checks and supporting code limited to what this cycle requires. The full earlier test matrix is not a prerequisite.
