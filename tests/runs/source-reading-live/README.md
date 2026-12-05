# Live evaluator source-reading test

## Setup

- [Verbatim author request](request.md) from [real-use evaluation 6](../../../_temp/main_agent_runs/6_eval_section_5/main-session.md).
- Live Materials in `materials/wm-osc-paper/project`, with a fresh [workspace](workspace/). The named statement plan has raw SHA-256 `e325b83adfe3abccc67ba697e2ef9aa359c74b17c907d25e483b5824af88cfd3`.
- Main agent starts writing mode in a separate turn. The evaluation turn receives the same ordinary request as the baseline. Expected scope is both Continuous-view subsections of Discussion Section 5, assessed at statement level by General Writing and Discussion Structure in parallel.
- Use Sol 6.2 medium for all three agents. Check actual source reads, score-2 null rationales, UTF-8 review delivery, and exact final chat. Compare per-evaluator uncached input, reading truncation and retries, and criterion coverage against the baseline. Capture main-agent chat from the trace.

## Result

- **Source reading.** The selected manuscript text fell from 12,850 words per evaluator to 6,774 for General Writing and 6,998 for Discussion Structure. Both used the shared reader for their assigned sources. Neither evaluator's source text was truncated. Each used one continuation for the long Results passage. General Writing separately triggered a truncated tool-list output while locating the file editor.
- **Review delivery.** All three traces confirm Sol 6.2 medium. The evaluators ran in parallel and used the file editor for their JSON. Both version 0.4 reviews and the final task passed independent validation. All four score-2 entries have null rationales, and both completion notes are null. The review files preserved punctuation. The manuscript hash matched the baseline, and the task recorded one evaluation round and zero revisions.
- **Criterion coverage.** Discussion Structure assessed all six criteria as in the baseline. General Writing assessed seven, one fewer than the baseline. It marked preservation inapplicable and left evidence support unscored because the local notes did not establish the scope across five behavioral experiments. The final round disposition was `incomplete`.
- **Author output.** The final chat reply matched `author-evaluation.md` after trimming the trailing newline. It contains the source and artifact links and nine verbatim score-1 rationales. Main agent did discuss the evidence gap in progress chat. The run also used a shell pipe to save the round input and corrupted four source labels, preserving their IDs, paths, and ranges. After the run, the workflow instructions named the UTF-8 editor explicitly and limited progress chat to statuses and necessary author questions. The live artifacts preserve the behavior observed before that wording change.

## Usage comparison

The usage limit stopped the first evaluation turn before dispatch. The same session resumed after the limit reset. The table counts the completed evaluation turn and its evaluators. Both runs used the same request and manuscript version.

| Measure | Real-use baseline | This run |
| --- | ---: | ---: |
| General Writing uncached input tokens | 57,687 | 80,854 |
| Discussion Structure uncached input tokens | 55,043 | 39,939 |
| Both evaluators' uncached input tokens | 112,730 | 120,793 |
| Main-agent uncached input tokens | 48,691 | 138,780 |
| All three agents' output tokens | 15,268 | 14,794 |
| Completed evaluation turn | 6 min 28 sec | 6 min 02 sec |

The shorter source list removed source truncation and reduced Discussion Structure's uncached input. In General Writing, the first two model responses had zero cached input, and the broad tool-list request added another large result. Two main-agent responses accounted for 95,230 uncached input tokens. This run used more total uncached input.

## Review files

- [Actual main-agent chat](main-agent-chat.md) · [Generated final reply](workspace/section-5-statements-evaluation/evaluation-01/author-evaluation.md)
- General Writing. [Assignment](workspace/section-5-statements-evaluation/contexts/evaluation-01-general-writing/assignment.md) · [Full review](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-shared-statements-e01-review.md) · [Receipt](workspace/section-5-statements-evaluation/evaluation-01/general-writing-receipt-d8be3f8613c7.json)
- Discussion Structure. [Assignment](workspace/section-5-statements-evaluation/contexts/evaluation-01-discussion-structure/assignment.md) · [Full review](workspace/section-5-statements-evaluation/outputs/evaluators/discussion-structure/section-5-statements-shared-statements-e01-review.md) · [Receipt](workspace/section-5-statements-evaluation/evaluation-01/discussion-structure-receipt-2197d48c85b6.json)
- [Assigned passages](workspace/section-5-statements-evaluation/evaluation-01-input.json) · [Final task record](workspace/section-5-statements-evaluation/task.json)

Full local traces contain tool calls and token records. [Main agent](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T22-07-52-01a210ac-8653-73d1-a61a-15f97227a7ea.jsonl) · [General Writing](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T22-40-06-01a210ca-0b3d-7942-9c22-d9491f6620ee.jsonl) · [Discussion Structure](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T22-40-16-01a210ca-3057-7550-b1a0-d0f058f8433c.jsonl)
