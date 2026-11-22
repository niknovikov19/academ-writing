# C02-002 assessment

The revised writer-task rule worked in this run. Main formulated the repair task from real evaluator returns, without a prepared task from the observer. The writer received a self-contained description of both problems and intended repairs, with no review/finding IDs, report-reading dependency or score target. The existing writer made the two repairs, fresh evaluators assessed the result, and main stopped after one revision.

## Requested improvement

The [case](case.json) derives the added expectation from main-agent version 1.8, section 11. The [generated assignment](../workspace/work/C02-002/contexts/C02-002-writer-v02/assignment.md) identifies subject–verb disagreement in paragraph 1 statement 2 and explains that paragraph 2 statement 7 repeats its complete conclusion. It asks for the intended repairs while retaining the claim, attribution and complete WM-relevance conclusion. Applicable author constraints remain under editing boundaries.

The task can be understood without opening a review. It contains no vague “reported issues” reference or review bookkeeping. [repair-map.md](../workspace/work/C02-002/repair-map.md) retains the origins and duplicate-finding mapping separately. Shared writing instructions remain linked in place. The writer's actual source report lists the assignment, candidate, shared instructions/manuscript context and the available academic-writing skill; it does not list evaluation reports.

## Run and verification

The test uses the same controlled draft as C02-001, with a deliberate agreement error and one duplicated sentence. The existing writer first staged those exact bytes; ordinary first-draft quality was not tested. Main resumed after that return, using the [task request](../workspace/request.md), [configuration](../workspace/configuration.json) and compact task state. Evaluators received neither the defect key nor previous test judgments.

General writing scored G1/G2/G3/G4 = 2/1/2/1 and identified both defects. Discussion structure scored D1/D2/D3/D4 = 1/1/2/2 and identified the same duplication under two criteria. This supported overlap is not an expectation mismatch. Both first returns passed receipt. Main grouped the overlapping findings and resumed the same writer. V02 repairs exactly the two injected defects and equals the original shared text; no improvement over that original is claimed.

Two fresh evaluators independently reviewed v02 without prior scores, reports or writer rationale. Both returned satisfactory, with all eight criteria 2 and no required repairs or evidence gaps. Both passed receipt. Final state: awaiting author review, author status unreviewed, two review rounds, one revision, zero resets. All six roles used Sol 6.1 with medium reasoning.

[34 of 35 file/state checks](checks.json) passed. Shared inputs, v01 and its binding stayed unchanged. Candidate parents, role-specific output paths, dispatch/source/context identities, reading boundaries, same-writer follow-up, fresh parallel evaluators and saved task markers checked correctly. One existing contract failure remains: `task.evaluation.profile_refs` lists paths rather than the required ID/version/path/hash objects. The individual evaluation contexts and dispatches retain the actual profile identities, so this omission did not prevent checking the four review returns. No observer correction was requested in this rerun; do not interpret the run as a clean pass of every record requirement. The automatic guardrail remains in the deferred-work plan.

The writer was originally spawned by the observer for staging, so its actual revision completion arrived there and was forwarded unchanged to main. Main waited for that completion before receipt. This routing step is specific to the resumed-test setup and changed no manuscript or evaluator judgment.

## Evidence limits

The [input trace](input-trace.json), operator-authored launch texts, worker dispatch records, actual completions and visible runtime are retained. Opaque native message bodies are omitted; runtime verifies settings, identities, timings and call targets, not independent plaintext equality of those bodies. Additional writer-selected skill files have post-read hashes in [additional-runtime-inputs.json](additional-runtime-inputs.json).

This supports the new writer-handoff wording and the bounded repair loop on the controlled defects. It does not establish ordinary first-draft quality, general defect-detection sensitivity, scientific-disagreement handling or stopping with unresolved repairs at the limit. Independent citation/figure verification was excluded. Review the assignment and results through the [test README](../README.md).
