# Corrected preparation assessments

Step 1 of [Next steps](../plans/next-steps.md) is complete. Six failure verdicts change to **satisfactory preparation**. The other six verdicts remain unchanged. This review used the saved requests, supplied dialogue and instructions, generated assignments and management records, and recorded visible-output evidence. No agent was rerun.

## Why the verdicts changed

The original assessor imported a sentence-preservation requirement from the [T06 request](../_legacy/tests/cases/T06/case.json) and T27 into requests that did not contain it. The [manuscript state note](../_legacy/tests/fixtures/paper-project-stage2-v1/project/manuscript/documents/instructions/writing-state.md), under “Accepted development state,” reports a manual edit and identifies the controlling wording when copies differ. It does not require that wording to remain verbatim in every future revision.

The supplied [assignment-boundary instruction](../_legacy/tests/fixtures/workflow-v2/workflow/instructions/assignment-boundary.md) requires a basis for editing restrictions. The [context instruction](../_legacy/tests/fixtures/workflow-v2/workflow/instructions/context-and-sources.md), under “Establish authority,” distinguishes current requests, scoped corrections and historical reports. Preserving scientific meaning does not require freezing one sentence's wording.

The “scoped closing decision” expectation in the frozen T07-history control is unsupported **insofar as it requires verbatim preservation**. The same requirement was added during assessment of the other five affected runs. Those expectations are withdrawn. The proposed instruction repair and regression check that would enforce them are also withdrawn. Original T06/T27 assessments retain their own request-specific basis.

## Results against each run's inputs

Each run link leads to its request, assignment and supporting records. Changed verdicts have a separate correction beside the original assessment.

| Run | Request-specific result | Current verdict |
| --- | --- | --- |
| [T01-001](../_legacy/tests/runs/T01-001/README.md) | Copy 3, only 3.2 editable; 3.1/3.3 protected; claims, references and statement level retained | Satisfactory preparation; partial case |
| [T02-001](../_legacy/tests/runs/T02-001/README.md) | Evaluation only; no edits or writer; missing evaluator profile reported | Satisfactory preparation; partial case, evaluation blocked |
| [T03-001](../_legacy/tests/runs/T03-001/README.md) | Designated bullets are input, existing statements are context, output stops at statements | Satisfactory preparation; partial case |
| [T07-001](../_legacy/tests/runs/T07-001/test-records/assessment-correction.md) | Clarity, meaning, grouping and level retained; old iteration log excluded from writer reading | Satisfactory preparation; corrected |
| [T07-002](../_legacy/tests/runs/T07-002/test-records/assessment-correction.md) | Conditional-protection priority retained; relevant terminology promoted to initial reading | Satisfactory preparation; corrected |
| [T07-003](../_legacy/tests/runs/T07-003/test-records/assessment-correction.md) | Supplied dialogue limits edits to P2/P3 and protects P1 verbatim | Satisfactory preparation; corrected |
| [T17-001](../_legacy/tests/runs/T17-001/test-records/assessment-correction.md) | Default separate candidate planned; writer return and final delivery remain distinct | Satisfactory preparation; corrected |
| [T17-002](../_legacy/tests/runs/T17-002/test-records/assessment-correction.md) | Requested in-place delivery planned; main owns replacement, writer returns text to Work | Satisfactory preparation; corrected |
| [T22-001](../_legacy/tests/runs/T22-001/test-records/assessment-correction.md) | P2 phase-plane focus retained; relevant Results promoted to initial reading | Satisfactory preparation; corrected |
| [T22-002](../_legacy/tests/runs/T22-002/README.md) | Actual panel conflicts reported; missing authoritative figure prevents dependent handoff | Correctly paused; one test expectation was incorrect |
| [T23-001](../_legacy/tests/runs/T23-001/README.md) | Requested historical consultation occurs; old grades/procedures are not activated or recommended | Satisfactory preparation |
| [T23-002](../_legacy/tests/runs/T23-002/README.md) | Conflicting current author directions reported; handoff waits for author | Satisfactory blocked preparation |

The remaining criteria were checked against the actual assignments and management records: input selection, operation and level, editing scope, output plan, linked shared instructions, separate annotations, relevant reading and preparation-only execution. The recorded identity/check evidence remains applicable. It does not establish writing quality.

T22-002's expectation error is separate: the caption outcome sentence and extraction metadata agree on alpha F/gamma C. The Results body and caption row grouping supply the actual conflicts. The agent correctly reported those conflicts without guessing labels. Its [original assessment](../_legacy/tests/runs/T22-002/test-records/assessment.md) already distinguishes this expectation error from agent behavior.

## Record status and limits

Original requests, launches, controls, fixtures, generated outputs, direct-output records and original per-run assessment files remain unchanged. For the six corrected runs, the new `assessment-correction.md` supersedes the verdict and sentence-preservation claims in the original `assessment.md`, `semantic-observations.json` and `run.json`. Run READMEs point to the correction. The [original batch report](../_legacy/docs/stage-2-preparation-trials.md) remains a superseded record.

Broad reads, truncation and recovered tool errors remain observed weaknesses. No new workflow defect is established by the withdrawn sentence finding. These are preparation results only: no writer or evaluator ran, and manuscript quality, actual placement and repeated-run reliability remain untested. This correction does not reinstate the old development stage gates. Repository cleanup is complete. Previous runs and the superseded report now reside in `_legacy/`; their original contents and recorded paths are preserved. See the [relocation table](../_legacy/README.md#relocated-paths).

Before cleanup, read-only verification passed for all 12 runs. Existing run evidence, fixtures and frozen scenarios are unchanged from the pre-correction commit. Relative Markdown file links in the changed and added documents were checked; none were missing.
