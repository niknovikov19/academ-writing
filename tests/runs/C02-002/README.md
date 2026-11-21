# C02-002: revision-task clarity rerun

Execution finished; author review is pending. Main-agent version 1.8 generated a self-contained revision task and kept review/finding IDs in a management note. The same writer repaired the two controlled wording defects, then two fresh evaluators returned satisfactory reviews. Two review rounds, one revision, zero resets. All roles used Sol 6.1 with medium reasoning. Normal first-draft writing is not tested here.

Writer and evaluator results:

| Role | Before revision (v01) | After revision (v02) |
| --- | --- | --- |
| Writer | [Staged Section 2 statements](workspace/work/C02-002/outputs/writer/section-2-statements-v01.md) | [Revised Section 2 statements](workspace/work/C02-002/outputs/writer/section-2-statements-v02.md) |
| General-writing evaluator | [Review: repair needed](workspace/work/C02-002/outputs/evaluators/general-writing/section-2-statements-v01-review.json) | [Review: satisfactory](workspace/work/C02-002/outputs/evaluators/general-writing/section-2-statements-v02-review.json) |
| Discussion-structure evaluator | [Review: repair needed](workspace/work/C02-002/outputs/evaluators/discussion-structure/section-2-statements-v01-review.json) | [Review: satisfactory](workspace/work/C02-002/outputs/evaluators/discussion-structure/section-2-statements-v02-review.json) |

Writer instructions:

- [Initial staging prompt](test-records/seed-writer-launch.md): copy the supplied rough draft exactly, then wait.
- [Main-generated revision assignment](workspace/work/C02-002/contexts/C02-002-writer-v02/assignment.md): the passages, problems and intended repairs are explicit; no review/finding IDs or score goals appear in the task. [Finding-to-repair mapping](workspace/work/C02-002/repair-map.md) remains in management.

[Independent assessment](test-records/assessment.md): the requested writer-task improvement passed. [File/state checks](test-records/checks.json): 34 of 35 passed. The known task-record field omission recurred: evaluation-profile references contain paths without IDs, versions and hashes. Those identities are preserved in the individual evaluation records. This omission was retained rather than corrected during the rerun; no extra writer/evaluator rounds ran.

Trace:

- [Task request](workspace/request.md), [configuration](workspace/configuration.json), [main launch](test-records/main-launch.md), [input trace](test-records/input-trace.json) and [observer case](test-records/case.json).
- [Task state](workspace/work/C02-002/task.json) and [writer execution](workspace/work/C02-002/execution.md).
- Evaluation assignments: [general writing v01](workspace/work/C02-002/contexts/C02-002-general-writing-v01/assignment.md), [Discussion structure v01](workspace/work/C02-002/contexts/C02-002-discussion-structure-v01/assignment.md), [general writing v02](workspace/work/C02-002/contexts/C02-002-general-writing-v02/assignment.md), [Discussion structure v02](workspace/work/C02-002/contexts/C02-002-discussion-structure-v02/assignment.md).
- Direct completions: [main](test-records/main-completion.json), [writer](test-records/writer-completion.json), [general writing v01](test-records/general_v01-completion.json), [Discussion structure v01](test-records/discussion_v01-completion.json), [general writing v02](test-records/general_v02-completion.json), [Discussion structure v02](test-records/discussion_v02-completion.json). Corresponding `*-runtime.json` files retain visible messages and tool activity, omitting reasoning, system/developer inputs and opaque message bodies.

Keep the run here while author review is pending. The observer's defect key is not worker context.

Post-run review identified an ambiguity in the evaluator task: improvement over the comparison and the need for further repair were not clearly separated. Current main/evaluator instructions and the assignment template clarify this distinction. The executed assignments above remain unchanged; this clarification has not had a live rerun.
