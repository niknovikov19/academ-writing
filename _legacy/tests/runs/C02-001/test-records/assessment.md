# C02-001 assessment

The revision loop worked in this controlled test. Main received two repair-needed reviews, assigned supported repairs to the same writer, accepted one changed revision, and obtained two satisfactory reviews from fresh evaluators. It then stopped for author review. Two review rounds, one revision and zero resets were recorded.

## Inputs and observed behavior

The [task request](../workspace/request.md) and [configuration](../workspace/configuration.json) authorize statement-level revision, preservation of scientific claims/qualifications/paragraph grouping, the two existing profiles and at most one revision. The [case](case.json) derives its expectations from those inputs and the operative instructions.

The observer created a controlled draft from the shared original by changing “The circuit uses” to “The circuit use” and duplicating the P2 concluding sentence. The existing writer first staged those bytes unchanged. Main resumed from that actual return; ordinary first-draft writing was not tested here. Evaluators received neither the defect key nor staging directions.

- General writing identified both defects: G1/G2/G3/G4 = 2/1/2/1. Discussion structure identified the duplicated conclusion: D1/D2/D3/D4 = 1/2/2/2. Both reviews passed receipt on their first return.
- Main retained both reviews, grouped the overlapping duplication findings and gave the same writer a normal format-0.7 assignment against the existing Work candidate. The repair request cited the findings and did not prescribe scores.
- Writer v02 fixes exactly those two defects and otherwise matches the original shared text. This demonstrates repair of the controlled draft, not an improvement over the original. The v01 file and candidate binding remain unchanged.
- Two fresh evaluators reviewed v02 without prior reviews, scores or writer rationale. Both returned satisfactory, with all eight criteria scored 2. Both passed receipt on their first return. Main returned v02 with its own reviews and kept author status unreviewed.
- The result paths identify writer/evaluator role, passage, development level and version. The run README links directly to each result.

All [34 focused checks](checks.json) passed after record corrections. They cover 77 unchanged pinned inputs, candidate/parent identities, dispatch hashes and allowed-source sets, writer return and four review receipts, role-specific paths, counters, actual same-writer follow-up and fresh parallel evaluator launches. Runtime settings confirm Sol 6.1 / medium for main, writer and all four evaluators. No worker was restarted and no extra writing/evaluation round ran.

## Corrections and limits

Main initially stored only evaluation-profile paths in the task record. The profile IDs, versions and hashes were present in evaluation contexts/dispatches, but the task field was incomplete. At the observer's request, main preserved the earlier task and corrected that field. Main also corrected a logging error: generated dispatch-text records had relative paths where its actual launch messages used absolute paths. The original logs and separate exact-message correction remain available. Neither correction changed an assignment, candidate, review or verdict. These record guarantees still need an automatic guardrail; a passing task-marker check does not cover them.

Because the staged writer was originally launched by the observer, its revision completion arrived there. The observer forwarded the actual completion unchanged to main, which waited for it before receipt. This routing step is specific to this resumed-test setup. Exact operator launch text, source paths and visible direct outputs are retained; opaque runtime message bodies are omitted, so the native trace cannot independently establish plaintext launch equality. See [launch-text-provenance.json](launch-text-provenance.json) and main's `exact-dispatch-messages.json`.

This provides live evidence for repair handoff, same-writer revision, fresh reevaluation and stopping after the revised candidate becomes satisfactory. It does not establish normal first-draft quality, general defect-detection sensitivity, handling of scientific disputes or the branch that returns unresolved repairs after exhausting the limit. Cited papers and figures were not independently verified.

For author review: inspect the repair assignment, the v01/v02 results and whether the final evaluations are convincing. All are linked from the [run README](../README.md).
