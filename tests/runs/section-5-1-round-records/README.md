# Section 5.1 evaluation with scripted round records

## Setup

- [Verbatim author request](request.md). This is the same request as the earlier fresh-session run.
- **Materials.** Live project at `materials/wm-osc-paper/project`. Both Continuous-view paragraphs of Section 5.1 in `work_notes/plan_4_4_section_5_statements.md` are the expected target. Initial source SHA-256 is `e325b83adfe3abccc67ba697e2ef9aa359c74b17c907d25e483b5824af88cfd3`.
- **Workspace.** Fresh [run workspace](workspace/). Launch setup supplies Materials, workspace, and request file separately from the request.
- **Settings.** Sol 6.2 (`gpt-6.2-sol`) with medium reasoning for the main agent and both evaluators. Launch with no prior conversation. One evaluation round with General Writing and Discussion Structure in parallel.
- **Checks.** Confirm assignment preparation, pre-dispatch check, dispatch and receipt records, combined outcome, and exact evaluator text in final chat. Use the full session logs to compare tools and token usage with the [preceding scripted-assignment test](../section-5-1-scripted-evaluation/README.md). Capture the final reply from the trace.

## Result

- **Workflow passed.** All three session traces confirm Sol 6.2 medium. The two evaluators ran in parallel on the same manuscript version. The main agent used the preparation command and pre-dispatch check, then used `dispatch`, `receive` twice, and `finish`. Both reviews and the final task passed independent validation. The round recorded `repair_needed`, with one received round and zero revisions. The source SHA-256 was unchanged. The three traces contain no web calls.
- **Receipt bookkeeping moved into scripts.** The main agent saved the completion messages and inspected review findings. The commands recorded the dispatch, validated both returns, saved receipts, generated the Markdown reviews, and closed the task. The main agent wrote no inline code to perform those updates.
- **Verbatim delivery passed.** The entire generated report occurred verbatim in the final reply. It contains six General Writing and four Discussion Structure score-1 rationales. Both reviews used scores of 1 and 2 and reported no evidence gaps. The main agent added a two-sentence introduction that restated the combined outcome and source scope. The introduction remains a departure from a reply containing only the report and target link.
- **Evaluator clarification.** The Discussion evaluator asked about the shared JSON helper and the candidate digest. Main agent clarified that it should write UTF-8 within the allowed files and that the digest binds the whole source file. The selected passage, assignment, and context remained fixed. [Execution notes](workspace/section-5-1/evaluation-execution.md)

## Token and timing comparison

Both tests used fresh sessions and the same manuscript request and settings. The main agent selected slightly different evidence and read the setup README in this run. These figures describe observed runs. Input totals below exclude cached input unless labeled otherwise.

| Measure | Previous fresh run | This run |
| --- | ---: | ---: |
| Main-agent output tokens | 14,449 | 8,176 |
| Main-agent uncached input tokens | 88,831 | 61,907 |
| Main-agent cached input tokens | 3,236,480 | 2,416,000 |
| Main-agent output from first receipt command through `RETURNED_TO_AUTHOR` | 3,777 | 809 |
| All three agents' output tokens | 25,340 | 19,815 |
| All three agents' uncached input tokens | 148,091 | 126,802 |
| Total elapsed time | 8 min 47 sec | 7 min 14 sec |

Main-agent output fell 43%. The previous test included a duplicate reply sent to the test driver. Excluding those 1,127 output tokens, main-agent output fell 39%. The receipt phase used 79% fewer output tokens. [Previous fresh run](../section-5-1-scripted-evaluation/README.md)

## Review files

- [Actual main-agent chat](main-agent-chat.md) · [Generated evaluator text for chat](workspace/section-5-1/evaluation-01/author-evaluation.md)
- General Writing. [Assignment](workspace/section-5-1/contexts/evaluation-01-general-writing/assignment.md) · [Full review](workspace/section-5-1/outputs/evaluators/general-writing/section-5-1-original-statements-e01-review.md) · [Receipt](workspace/section-5-1/evaluation-01/general-writing-receipt-49a2621769a2.json)
- Discussion Structure. [Assignment](workspace/section-5-1/contexts/evaluation-01-discussion-structure/assignment.md) · [Full review](workspace/section-5-1/outputs/evaluators/discussion-structure/section-5-1-original-statements-e01-review.md) · [Receipt](workspace/section-5-1/evaluation-01/discussion-structure-receipt-7167e51b23ee.json)
- [Round input](workspace/section-5-1/evaluation-01-input.json) · [Prepared assignments](workspace/section-5-1/evaluation-01-prepared.json) · [Dispatch](workspace/section-5-1/evaluation-01/dispatch.json) · [Final task](workspace/section-5-1/task.json)

Full local session traces include tool usage and token records. [Main agent](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T18-29-27-01a20fe4-8fa6-73d2-bff3-cfc9a0085bd6.jsonl) · [General Writing](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T18-32-32-01a20fe7-637e-77a1-883d-91ea2c973959.jsonl) · [Discussion Structure](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T18-32-37-01a20fe7-76ca-7721-92c8-96b2772f24a9.jsonl)
