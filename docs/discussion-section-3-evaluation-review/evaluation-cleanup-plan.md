# Evaluation cleanup plan

Remove the round input’s `evidence` field and the generated **Evidence support** line. The field let the main agent write a parallel set of evaluation instructions that went to both profiles. In the Section 3 run, the same wording and Results range carried forward through all seven rounds. [Round 01 input](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01-input.json) · [Initialization diagram](evaluation-initialization-mermaid.md)

## What to change

1. **Main agent selects the sources.** Keep the existing instructions for listing the manuscript passages and local notes the evaluator can read. [Main-agent evaluation procedure](../../instructions/workflow/main-agent/evaluation.md#prepare-evaluator-assignments)
2. **The profile defines the check.** G1c asks whether the supplied manuscript sources support the scientific claims covered by the review. Remove G2a’s reference to G1c and keep its grammar question. [General Writing profile](../../instructions/evaluation/general-writing.json)
3. **Quote author-specific requirements in `directions`.** Use the existing `text` and `origin` fields when the author asks for a particular check or when their wording matters. The assignment shows the quote and its source. [Round input contract](../../templates/README.md#evaluation-round-input)

Update the input contract, assignment generator, main-agent and evaluator procedures, and profile references together so they describe the same workflow. [Assignment generator](../../tools/prepare_evaluation.py) · [Evaluator procedure](../../instructions/workflow/evaluator.md#evaluate)

## How to test it

Replay round 01 with the original Section 3 text and the same source permissions for each profile. If a repair is needed, allow one revision and use the original round 02 source permissions and preservation comparison for its review. Compare the findings and revision with the earlier run for use of `AB`, scientific support, readability, and repeated Results detail. [Round 01 review](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01/author-evaluation.md) · [Draft progression](statement-progression-v01-to-v05.md)
