# EH01-001 · Evaluator request for missing evidence

This live handoff test uses one synthetic statement and the General Writing v0.7 profile. The [test request](request.md) assigns a check against the Results. The evaluator initially receives the [target statement](materials/high-input-statements-v01.md) and the [Results overview](materials/results.md). The overview points to the high-input analysis, which the main agent can grant after an evidence request.

- [Initial evaluator assignment](workspace/work/high-input/contexts/general-writing-v01/assignment.md)
- [Expected handoff and score](expectations.md)
- [Execution record](execution.json)

## Result

**Passed.** The evaluator asked for the High-input comparison and identified G1c as the affected criterion. The review destination was empty when the request arrived. The main agent preserved the original assignment, authorized only lines 3-5 of the supplement, and resumed the same evaluator through a follow-up message.

The resumed evaluator cited the newly supplied source and scored G1c **2**. The mean fell from 10 units with feedback off to 8 units with feedback on, which supports the stated 20% reduction. The review marked G1b inapplicable and reported no remaining evidence gap. Receipt validation passed against the new context. The candidate digest stayed the same, and the task recorded one review round.

- [Updated evaluator assignment](workspace/work/high-input/contexts/general-writing-v02/assignment.md)
- [Authorized Results passage](materials/results-supplement.md#high-input-comparison)
- [Final evaluator review](workspace/work/high-input/outputs/evaluators/general-writing/high-input-statements-v01-review.json)

The execution record preserves the exact request for evidence, follow-up message, completion response and validator result. The evaluator used default model and reasoning settings. All 37 repository checks passed.
