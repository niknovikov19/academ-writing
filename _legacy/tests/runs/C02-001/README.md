# C02-001: revision-loop test

Execution finished; author review is pending. The initial draft was staged with two controlled wording defects; this does not test normal first-draft quality. Main obtained two repair-needed reviews, sent supported repairs to the same writer, and obtained two satisfactory reviews from fresh evaluators. It stopped after two review rounds and one revision, with zero resets. All agents used Sol 6.1 with medium reasoning.

Writer and evaluator results:

| Role | Before revision (v01) | After revision (v02) |
| --- | --- | --- |
| Writer | [Staged Section 2 statements](workspace/work/C02-001/outputs/writer/section-2-statements-v01.md) | [Revised Section 2 statements](workspace/work/C02-001/outputs/writer/section-2-statements-v02.md) |
| General-writing evaluator | [Review: repair needed](workspace/work/C02-001/outputs/evaluators/general-writing/section-2-statements-v01-review.json) | [Review: satisfactory](workspace/work/C02-001/outputs/evaluators/general-writing/section-2-statements-v02-review.json) |
| Discussion-structure evaluator | [Review: repair needed](workspace/work/C02-001/outputs/evaluators/discussion-structure/section-2-statements-v01-review.json) | [Review: satisfactory](workspace/work/C02-001/outputs/evaluators/discussion-structure/section-2-statements-v02-review.json) |

Writer instructions:

1. **v01, staging only:** the observer's [initial writer prompt](test-records/seed-writer-launch.md) asks the writer to copy the supplied rough draft exactly, without editing or evaluation, then wait. This is test preparation, not a normal writing assignment.
2. **v02, actual revision:** main's [writer revision assignment](workspace/work/C02-001/contexts/writer-v02/assignment.md) asks the same writer to repair subject–verb agreement and remove the duplicate P2 conclusion, while preserving scientific claims, qualifications, paragraph grouping and statement level. It links the shared writer instructions and manuscript context. The [dispatch-message record](workspace/work/C02-001/exact-dispatch-messages.json) contains the exact follow-up that directed the writer to this assignment.

[Independent assessment](test-records/assessment.md): the loop worked; one incomplete task field required an observer-requested correction, and main corrected a dispatch-message logging error. [34 focused checks](test-records/checks.json) passed after those corrections. No writer/evaluator rerun was needed. The final text matches the original shared manuscript after removing the two injected defects; no improvement over that original is claimed.

Trace:

- [Task request](workspace/request.md) and [configuration](workspace/configuration.json).
- [Main launch](test-records/main-launch.md), [input trace](test-records/input-trace.json) and [case with observer expectations](test-records/case.json).
- [Task state](workspace/work/C02-001/task.json) and [writer execution](workspace/work/C02-001/execution.md).
- Evaluation assignments: [general writing v01](workspace/work/C02-001/contexts/C02-001-general-writing-v01/assignment.md), [Discussion structure v01](workspace/work/C02-001/contexts/C02-001-discussion-structure-v01/assignment.md), [general writing v02](workspace/work/C02-001/contexts/C02-001-general-writing-v02/assignment.md), [Discussion structure v02](workspace/work/C02-001/contexts/C02-001-discussion-structure-v02/assignment.md).
- [Exact dispatch-message correction](workspace/work/C02-001/exact-dispatch-messages.json) and [task field correction](workspace/work/C02-001/profile-ref-correction-check.json).
- Direct completions: [main](test-records/main-completion.json), [writer](test-records/writer-completion.json), [general writing v01](test-records/general_v01-completion.json), [Discussion structure v01](test-records/discussion_v01-completion.json), [general writing v02](test-records/general_v02-completion.json), [Discussion structure v02](test-records/discussion_v02-completion.json). Corresponding `*-runtime.json` files retain visible messages/tool activity without reasoning, system/developer inputs or opaque message payloads.

The defect key and staging directions are observer setup, not evaluator context. Prior candidates and reviews must remain unchanged. Keep the run here while author review is pending.
