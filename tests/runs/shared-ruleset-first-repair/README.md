# First repair

**Passed.** A fresh main agent translated baseline finding F3 into a one-statement repair, dispatched a fresh writer, and checked and saved `v01`. Both agents ran on Sol 6.2 with medium reasoning. All 57 automated checks passed.

## Setup

- **Chain** · Codex → fresh main agent → fresh writer → main agent. Both launches request Sol 6.2 (`gpt-6.2-sol`) with medium reasoning.
- **Target** · Both paragraphs of Section 3.1 in the Continuous view at statement level. The writer returns both paragraphs as `v01`.
- **Inputs** · The frozen [v00](inputs/v00.md#L17), [candidate binding](inputs/v00-candidate.json), [baseline review](inputs/review.json), and [validated receipt](inputs/receipt.json) are byte-for-byte copies. The [provenance record](inputs/provenance.json) identifies their sources and digests. Codex revalidated the original review in its own workspace and checked the copies against it.
- **Scope** · The fresh main agent selects one actionable finding from the validated review, checks its supporting evidence, and turns it into a scoped assignment. The rest of the passage stays fixed. This test ends after one checked repair.
- **Workspace** · `tests/runs/shared-ruleset-first-repair/workspace`. The fresh main agent creates its own session and task records. The original evaluation remains in the [baseline run](../shared-ruleset-baseline-evaluation/README.md).
- **Ruleset** · [Flow and expression v1.0](../../../instructions/writing/flow-and-expression.md), LF-normalized SHA-256 `9fb550076cc4c131d4b1992d822ea0155265756b151252c2b44aab76f2c5b74e`.

## Outcome

F3 identified a missing premise in the rationale for the tonic-offset proxy. The writer revised Section 3.1, paragraph 1, statement 3 to explain how a sufficiently long pulse lets activity settle into the active regime and how activity can persist after the pulse ends. The rest of the 18-line return matches `v00` byte for byte. The original manuscript also retains its pre-run hash. [Before and after with finding and writer directions](workspace/section-3-1-first-repair/combined-review.md) · [Revised statement](workspace/section-3-1-first-repair/outputs/writer/section-3-1-statements-v01.md#L7)

The task records one checked repair and zero local evaluation rounds. `v01` is an unreviewed writer output with `v00` as its parent. [Candidate binding](workspace/section-3-1-first-repair/v01-candidate.json) · [Task record](workspace/section-3-1-first-repair/task.json)

## Workflow checks

- **Assignment.** The writer brief carried the same ruleset version and digest as the baseline review. It stated the intended repair, evidence, and editing boundary. The main agent kept scores and history in the management records. [Writer brief](workspace/section-3-1-first-repair/contexts/writing-01/assignment.md) · [Execution record](workspace/section-3-1-first-repair/execution.md)
- **Dispatch and reading.** The runtime trace confirms one isolated writer launch and no follow-up directions. The writer opened the shared guide directly once, with the three other guidance files. The writer revisited the manuscript and Results, and read beyond the passage needed for the repair under the guided-reading policy. The trace obscures the launch message body. The main agent saved the reported wording in the dispatch record. [Dispatch record](workspace/section-3-1-first-repair/dispatch.json) · [Trace audit](audit.json)
- **Receipt.** The normal return check confirmed an unchanged assignment and brief. The main agent also checked the source identities, full manuscript-unit delivery, and separate source report. Codex independently reran the task and return checks and compared every line of the returned passage against the frozen input. [Writer receipt](workspace/section-3-1-first-repair/writer-receipt.json) · [Writer source report](workspace/section-3-1-first-repair/writer-completion.txt)
- **Setup corrections.** The original marker check flagged duplicate statement wording across the Continuous and Annotated views. The main agent kept the full original and checked the markers against a separate, exact Continuous excerpt. The assignment builder also required an exact heading as the locator. The main agent corrected both before dispatch. A punctuation typo in a management-only line range remains in the dispatch record. The writer brief points to the correct Results heading. [Failed marker record](workspace/section-3-1-first-repair/task-marker-check-failed.json) · [Execution record](workspace/section-3-1-first-repair/execution.md)
