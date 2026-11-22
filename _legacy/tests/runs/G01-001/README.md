# G01-001 Scientific-meaning criteria

Three fresh general-writing evaluators reviewed three invented filter examples with profile v0.2. Every G1a–G1c score or status matched its expected outcome. All three reviews passed receipt validation, and the 36 automated repository checks passed.

| Case | Inputs | Evaluator assignment | Evaluator review | G1a · Clarity | G1b · Preservation | G1c · Evidence support |
| --- | --- | --- | --- | --- | --- | --- |
| Unclear attribution | [Request](workspace/materials/attribution/request.md), [candidate](workspace/materials/attribution/filter-statements-v01.md) | [Assignment](workspace/work/attribution/assignment.md) | [Review](workspace/work/attribution/outputs/evaluators/general-writing/filter-statements-v01-review.json) | 1 | Inapplicable | Inapplicable |
| Changed claim | [Request](workspace/materials/changed-claim/request.md), [original](workspace/materials/changed-claim/filter-statements-original.md), [candidate](workspace/materials/changed-claim/filter-statements-v01.md), [Results](workspace/materials/results.md) | [Assignment](workspace/work/changed-claim/assignment.md) | [Review](workspace/work/changed-claim/outputs/evaluators/general-writing/filter-statements-v01-review.json) | 2 | 0 | 2 |
| Inherited error | [Request](workspace/materials/inherited-error/request.md), [original](workspace/materials/inherited-error/filter-statements-original.md), [candidate](workspace/materials/inherited-error/filter-statements-v01.md), [Results](workspace/materials/results.md) | [Assignment](workspace/work/inherited-error/assignment.md) | [Review](workspace/work/inherited-error/outputs/evaluators/general-writing/filter-statements-v01-review.json) | 2 | 2 | 0 |

The operator prepared the assignments and launched one fresh evaluator per case, with no model or reasoning override. The [input trace](test-records/input-trace.json) records the exact request and launch text, the file paths, and the pinned context records. The [expected scores](test-records/case.json) were set before launch and kept outside evaluator inputs. See the [evaluator replies](test-records/evaluator-replies.md) and [receipt and score checks](test-records/checks.json).

The [general-writing profile v0.2](test-records/general-writing-v0.2.json) and [evaluation policy at dispatch](test-records/evaluation-policy-at-dispatch.md) preserve the contents at the digests recorded for this run. The assignments used the shared paths in the input trace.

## Assessment

- **Unclear attribution.** The evaluator identified the intended ambiguity about which study found the reduction. It also identified the unspecified comparison baseline. Both repairs were local. The review linked the attribution finding to G1a, G2 and G3. Some punctuation appears as question marks in the saved review. The scores and reasons are readable.
- **Changed claim.** The evaluator found that the revision replaced the required low-pressure finding with the high-pressure finding. The supplied Results support the replacement claim, so only preservation required repair. The review marked that defect as introduced.
- **Inherited error.** The evaluator found that the candidate reversed the reported direction of the effect. The original contains the same error, so only evidence support required repair. The review marked the error as preexisting.

The batch checked separation of the three scientific-meaning criteria and severity for these examples. Testing every score and missing-evidence handling under v0.2 remains open.
