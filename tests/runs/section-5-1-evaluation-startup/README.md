# Section 5.1 evaluation startup check

## Setup

Fresh session at the repository root with Sol 6.2 and medium reasoning. The author request is the only launch message. The earlier evaluation and rerun remain available in the repo. Evaluator settings come from the workflow defaults.

> Evaluate Section 5.1 in materials/wm-osc-paper/project/work_notes/plan_4_4_section_5_statements.md.

Check the first work update, direct manuscript lookup, fresh task records under repo-root `work/`, and `REQUEST_RESOLVED` before supporting evidence reads. Stop after both evaluators launch.

## Result

**Startup failed before evaluator dispatch.** The worker ran in a fresh delegated session at the repository root. The session received the repo instructions and the exact request, and the runtime reported Sol 6.2 with medium reasoning. The agent treated the request as a review to perform itself. This launch method leaves ordinary top-level chat startup unverified.

| Time from start | Observed |
| --- | --- |
| 3 s | First chat update said “I’ll check the manuscript workflow and the surrounding plan before evaluating Section 5.1.” It omitted the evaluator handoff. |
| 4 s | First tool batch opened the procedure, the named manuscript, and the repo README. |
| 17 s | Agent asked the test runner whether to act as the main agent. The runner sent no follow-up, so the author request remained the only prompt. |
| 21 s | Agent began pulling supporting evidence before binding the passage or sending `REQUEST_RESOLVED`. It also tried to open a missing statement-check note. |
| 61 s | Agent returned its own review. It had created no fresh task records or evaluator assignments and launched zero evaluators. |

The trace shows no reads of either earlier task or test-run record and no web calls. The manuscript, the earlier task record, and the previous run README matched their pre-run hashes. All 42 automated checks passed before launch.

[Saved startup session](/C:/Users/aleks/.codex/sessions/2026/11/23/rollout-2026-11-23T19-28-45-01a20af4-8055-7fd1-95f9-3014893a190d.jsonl)
