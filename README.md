# Academic writing workflow

The workflow will support author requests through main-agent preparation, writing, evaluation, revision and author review. Preparation and reusable writer-facing instructions exist. Main-agent instructions now cover writer dispatch and result handling. Evaluator execution and the revision loop still need implementation. One live writer trial has run; no evaluator has run.

Current files:

| Location | Purpose |
| --- | --- |
| [instructions/](instructions/README.md) | Main-agent preparation, writer execution and shared writing instructions. |
| [templates/](templates/README.md) | Task, assignment, candidate and review contracts. |
| [tools/assignment.py](tools/assignment.py) | Generate/check assignments and check returned manuscript files. |
| [tools/records.py](tools/records.py) | UTF-8 JSON read/write helpers and saved task-marker checks. |
| [materials/](materials/README.md) | Existing manuscript sources available for prototype work. |
| [tests/](tests/README.md) | Mechanical checks for assignment handling and task records. |
| [Corrected assessments](docs/stage-2-assessment-correction.md) | Current conclusion from the completed preparation trials. |

Three plans govern development:

- [Next steps](plans/next-steps.md): assessment correction and repository cleanup, now complete.
- [Minimal prototype](plans/minimal-prototype.md): implement and exercise the complete writing, evaluation and revision cycle.
- [Later work](plans/later-work.md): follow-ups that can wait.

The author approved a clarity-and-flow revision of the Section 2 statements as the [prototype task](plans/minimal-prototype.md#agreed-prototype-task). The [first live writer trial](tests/runs/W01-001/README.md) completed the handoff and exposed an encoding defect in a management record. The record-handling fix is implemented with UTF-8 helpers and saved task-marker checks; W01-001 remains unchanged as evidence. No live rerun has been performed. Evaluation scope and scoring remain for evaluator implementation.

[_postpone/](./_postpone/README.md) contains useful deferred reference material. Do not update its contents with routine project progress. [_legacy/](./_legacy/README.md) contains previous runs, historical logs and superseded records. Do not read its contents during ordinary project work.
