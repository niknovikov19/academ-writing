# Direct evaluator contract test

**Passed.** Codex prepared and dispatched one fixed Section 3.1 candidate and verified the fresh evaluator's return through the standard review validator. The four main-agent workflow tests are pending.

## Setup

- **Chain** · Codex → fresh evaluator → Codex. Sol 6.2 (`gpt-6.2-sol`) with medium reasoning was requested and confirmed in the runtime trace. [Dispatch](verified-workspace/discussion-section-3-1/evaluation-01/dispatch.json) · [Source-read audit](source-read-audit.json)
- **Candidate** · Both paragraphs of Section 3.1 in the Continuous statement view. The saved original is byte-identical to the [prior Section 3 fixture](../section-3-evaluation-cleanup/workspace/discussion-section-3/original.md). The permitted target is lines 17–33, covering the subsection heading and both paragraphs. [Round input](verified-workspace/discussion-section-3-1/evaluation-01-input.json) · [Candidate](verified-workspace/discussion-section-3-1/candidate.json)
- **Ruleset** · [Flow and expression v1.0](../../../instructions/writing/flow-and-expression.md). The normal preparation command generated the [assignment](verified-workspace/discussion-section-3-1/contexts/evaluation-01-flow-and-expression/assignment.md) and the [pinned ruleset and source bindings](verified-workspace/discussion-section-3-1/contexts/evaluation-01-flow-and-expression/context.json). The pre-dispatch check passed.

## Contract checks

| Check | Result |
| --- | --- |
| Ruleset and guidance | The trace confirms the evaluator opened the assigned Markdown guide and workflow guidance directly. |
| Manuscript reading | All four manuscript source IDs went through the bounded reader. The evaluator read the full target. It read lines 22–124 of the optional Section 3.1 support source, within the permitted 22–137. All cited lines came from returned excerpts. |
| Source reporting | The review reported exactly the 12 IDs observed in the trace. |
| Output and bindings | The evaluator wrote only the assigned UTF-8 JSON file and sent the required completion message. The validator accepted the task, candidate, evaluator, context, ruleset, group coverage, and score/finding bindings. |
| File integrity | All 19 pre-review candidate, workflow, and evidence files matched their saved SHA-256 hashes before Codex recorded the receipt. |
| Review disposition | `repair_needed`. G1a, G2a, and G2b each scored 1. G1b scored 2. The review records three findings and no evidence gaps. Automated tests separately cover missing-evidence handling. |

[Trace audit](source-read-audit.json) · [Pre-review hashes](verified-before-review-sha256.json) · [Completion message](verified-workspace/discussion-section-3-1/evaluation-01/flow-and-expression-completion.md) · [Validated receipt](verified-workspace/discussion-section-3-1/evaluation-01/flow-and-expression-receipt-323366c58415.json) · [Review Markdown](verified-workspace/discussion-section-3-1/outputs/evaluators/flow-and-expression/discussion-section-3-1-v00-statements-e01-review.md) · [Review JSON](verified-workspace/discussion-section-3-1/outputs/evaluators/flow-and-expression/discussion-section-3-1-v00-statements-e01-review.json) · [Recorded round outcome](verified-workspace/discussion-section-3-1/evaluation-01/author-evaluation.md)

The disposition describes the manuscript review. The pass above concerns the evaluator's contract. All 57 repository unit tests passed. The [initial run](workspace/discussion-section-3-1/evaluation-01/author-evaluation.md) also passed validation before the procedure and contract wording were finalized.
