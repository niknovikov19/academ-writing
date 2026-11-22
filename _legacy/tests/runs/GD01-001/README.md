# GD01-001 · General writing and Discussion scoring

**Completed.** Four independent evaluator assignments use General Writing v0.7 or Discussion Structure v0.4. The subjects, results, and prior-study summary are invented. This run tests scoring on fixed text. It has no writing or revision step.

Setup request: “prepare test run for G and D evaluators”, followed by “Implement the plan.” The four test requests below stand in for author requests and are quoted verbatim in the assignments.

| Case | Test request | Text to assess | Additional context | Evaluator assignment |
| --- | --- | --- | --- | --- |
| G · Parallel syntax | [Request](requests/g-parallel.md) | [Measurement steps](materials/g-parallel/measurement-steps-statements-v01.md) | [Measurement setup](materials/g-parallel/measurement-setup.md) | [General Writing assignment](workspace/work/g-parallel/contexts/general-writing/assignment.md) |
| G · Logical connection | [Request](requests/g-connection.md) | [Response at two input levels](materials/g-connection/response-at-two-input-levels-statements-v01.md) | [Preceding text](materials/g-connection/preceding-text.md) | [General Writing assignment](workspace/work/g-connection/contexts/general-writing/assignment.md) |
| D · Use of prior work | [Request](requests/d-prior-work.md) | [Feedback across input levels](materials/d-prior-work/feedback-across-input-levels-prose-v01.md) | [Results](materials/d-prior-work/results.md), [prior-study summary](materials/d-prior-work/prior-work-summary.md) | [Discussion assignment](workspace/work/d-prior-work/contexts/discussion-structure/assignment.md) |
| D · Limits and implications | [Request](requests/d-implications.md) | [Scope of the simulation result](materials/d-implications/scope-of-simulation-result-prose-v01.md) | [Results](materials/d-implications/results.md) | [Discussion assignment](workspace/work/d-implications/contexts/discussion-structure/assignment.md) |

## Preflight and status

[Expected scores and findings](expectations.md) are recorded separately for use after receipt validation. Evaluators receive their own assignment and its listed sources.

All four saved task-marker checks passed. The target, profile, shared guide and case-source digests match their bindings. The assignment references matched the recorded reading boundaries. Each review destination was unused at dispatch. Each evaluator received its ID in its launch message.

## Results

All four format 0.3 reviews passed receipt validation and returned `repair_needed`. Every expected problem was identified. Five of the six specified scores matched, and both general-writing reviews marked G1b and G1c inapplicable. Each Discussion review assessed one paragraph. Neither applied a requirement about the whole Discussion’s ending.

| Evaluator review | Expected scores | Returned scores | Finding |
| --- | --- | --- | --- |
| [General Writing · Parallel syntax](workspace/work/g-parallel/outputs/evaluators/general-writing/measurement-steps-statements-v01-review.json) | G2c = 1 | G2c = 1 | Align the grammatical structures of the two measurement steps. |
| [General Writing · Logical connection](workspace/work/g-connection/outputs/evaluators/general-writing/response-at-two-input-levels-statements-v01-review.json) | G3b = 1, G4 = 2 | G3b = 1, G4 = 2 | Remove the unsupported contrast. The repeated technical term serves a purpose. |
| [Discussion · Use of prior work](workspace/work/d-prior-work/outputs/evaluators/discussion-structure/feedback-across-input-levels-prose-v01-review.json) | D4 = 1 | D4 = 1 | Explain the shared low-input finding and what the tested high-input condition adds. The evaluator linked the same repair to D1, D3, and D5. |
| [Discussion · Limits and implications](workspace/work/d-implications/outputs/evaluators/discussion-structure/scope-of-simulation-result-prose-v01-review.json) | D5 = 2, D6 = 0 | **D5 = 0**, D6 = 0 | Limit the conclusion to what one simulated architecture establishes. The evaluator linked this one substantial repair to D1, D3, D5, and D6. |

The D5 mismatch is grounded in the supplied Results. The paragraph acknowledges that other architectures are untested, but the last sentence claims a biological effect without acknowledging the absence of biological recordings. The case therefore tests both the treatment of a limitation and the validity of an implication. It does not isolate the boundary between D5 and D6.

[Execution record](execution.json) contains the exact launch messages, evaluator IDs, pinned inputs, final responses, and validation results. The first three evaluators ran concurrently. The fourth started when a slot was available. All used the default model and reasoning settings.
