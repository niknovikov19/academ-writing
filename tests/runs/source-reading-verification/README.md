# Live evaluator delivery verification

## Setup

- [Verbatim author request](request.md) from the [previous live run](../source-reading-live/README.md).
- Live Materials in `materials/wm-osc-paper/project` and a fresh [workspace](workspace/). The statement plan's raw SHA-256 is `e325b83adfe3abccc67ba697e2ef9aa359c74b17c907d25e483b5824af88cfd3`.
- Main agent enters writing mode in a separate turn. The evaluation turn receives the ordinary request alone. Expected scope is both Continuous-view subsections of Discussion Section 5 at statement level, with one parallel evaluation round.
- Launch main and both fresh evaluators on Sol 6.2 medium. Read the traces to verify round-input and review saves, Unicode where present, progress messages, and exact author delivery. Capture the final reply directly from the trace.

## Results

| Check | Result |
| --- | --- |
| Round input saved through the UTF-8 editor | **Failed.** Main agent used a PowerShell pipe again. Its tool call contained `Results 2.3–2.5`; the saved title contains `Results 2.3?2.5`. The file and passage bindings passed validation. |
| Evaluation prose stays out of progress chat | **Failed.** Main agent described the evidence gap before its local search and repeated it in `RETURNED_TO_AUTHOR`. `EVALUATION_INCOMPLETE` contained the recorded disposition alone. |
| Review JSON saved through the UTF-8 editor | **Passed.** Both evaluators used `apply_patch`. The reviews retained punctuation and both passed independent validation as format 0.4. The single score-2 entry has a null rationale. |
| Final reply contains only links and verbatim score-0/1 rationales | **Passed.** The recorded reply matched the generated file after trimming the trailing newline. It contains links and twelve score-1 rationales. |

All three traces confirm Sol 6.2 medium. Both evaluators ran concurrently, used the bounded reader, and had no truncated source output. Discussion Structure assessed all six criteria. General Writing assessed seven, with preservation inapplicable and evidence support unassessed because local sources did not establish the experiment count. The combined outcome was `incomplete`. The saved task check passed. The manuscript SHA-256 matched the original and the task recorded zero revisions.

The evaluation turn took 8 min 22 sec. The evaluators used 64,079 uncached input tokens between them, compared with 120,793 in the preceding run. This is an observed run comparison. Source selection, timing and cache use varied.

## Review files

- [Actual main-agent chat](main-agent-chat.md) · [Generated final reply](workspace/section-5-statements-evaluation/evaluation-01/author-evaluation.md).
- [Round input with affected title](workspace/section-5-statements-evaluation/evaluation-01-input.json) · [Final task](workspace/section-5-statements-evaluation/task.json).
- General Writing. [Assignment](workspace/section-5-statements-evaluation/contexts/evaluation-01-general-writing/assignment.md) · [Full review](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md).
- Discussion Structure. [Assignment](workspace/section-5-statements-evaluation/contexts/evaluation-01-discussion-structure/assignment.md) · [Full review](workspace/section-5-statements-evaluation/outputs/evaluators/discussion-structure/section-5-statements-evaluation-shared-statements-e01-review.md).

Full local traces include tool calls, status messages and token records. [Main agent](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-05-10-01a210e0-f752-7401-9e10-2766692cdd68.jsonl) · [General Writing](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl) · [Discussion Structure](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-18-01a210e3-d905-7491-862d-c3c76c1c38f2.jsonl).
