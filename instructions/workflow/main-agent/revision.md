# Revision handoff

After reading this file, send `REVISION.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Prepare a repair from the completed evaluation

**Input.** Use the exact draft and validated review from the completed evaluation. The entry point checks the repair limit before selecting this operation.

1. Check every finding against the author's editing scope and available evidence. If a finding needs clarification, use [the evaluation procedure](evaluation.md#receive-evaluator-results). If a finding falls outside scope, requires an author decision, or depends on missing evidence, pause the handoff. Record the round, finding ID, reason, and next action in the task's unresolved issues and use the appropriate waiting status. Check the saved task. Resume from a completed review once the blocker is resolved.
2. Carry forward the author's editing boundaries. Identify the passages covered by the findings and select the manuscript sources the writer needs. Keep the rest of the draft protected. In the assignment, use boundaries to identify text the writer may edit and source pointers to locate material.
3. Record the exact draft and review in `execution.md`. Use **evaluation found issues** as the writing reason and prepare the [writer assignment](writer.md#prepare-writer-assignment). Leave `work.request` and `work.review` null in the new record. The builder reads the completed review from the task and copies every finding into **Requested work**. It records the round and receipt on the assignment.
