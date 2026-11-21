# Academic writing workflow

The workflow will support author requests through main-agent preparation, writing, evaluation, revision and author review. Main-agent instructions cover preparation, writer dispatch/receipt and two parallel evaluator reviews. The approved evaluation profiles, scoring and receipt checks are implemented; the revision loop remains unimplemented. A live writer trial and one fresh writing/parallel-review trial have run.

Current files:

| Location | Purpose |
| --- | --- |
| [instructions/](instructions/README.md) | Main-agent procedure, writer/evaluator instructions and shared writing rules. |
| [Evaluation profiles](instructions/evaluation/README.md) | General writing and Discussion structure; four criteria each, scored 0–2. |
| [templates/](templates/README.md) | Task, assignment, candidate and review contracts. |
| [tools/assignment.py](tools/assignment.py) | Generate/check assignments and check returned manuscript files. |
| [tools/records.py](tools/records.py) | UTF-8 JSON read/write helpers and saved task-marker checks. |
| [tools/review.py](tools/review.py) | Review identity, coverage and score-consistency checks. |
| [Evaluation contract](docs/main-evaluator-validator-contract.md) | Main-agent handoff, evaluator inputs/output and validation responsibilities. |
| [materials/](materials/README.md) | Existing manuscript sources available for prototype work. |
| [tests/](tests/README.md) | Mechanical checks for assignment handling and task records. |
| [Corrected assessments](docs/stage-2-assessment-correction.md) | Current conclusion from the completed preparation trials. |

New evaluator reviews use format 0.3 and report consulted source IDs only. The main agent retains file paths and reading boundaries; the validation script no longer requires the evaluator to reproduce permission labels. Historical format 0.2 reviews retain their original validation rules and saved results. Evaluation criteria and scoring are unchanged.

Three plans govern development:

- [Next steps](plans/next-steps.md): assessment correction and repository cleanup, now complete.
- [Minimal prototype](plans/minimal-prototype.md): implement and exercise the complete writing, evaluation and revision cycle.
- [Later work](plans/later-work.md): follow-ups that can wait.

The author approved a clarity-and-flow revision of the Section 2 statements as the [prototype task](plans/minimal-prototype.md#agreed-prototype-task). The [first writer trial](tests/runs/W01-001/README.md) exposed a task-record encoding defect; the subsequent UTF-8 helpers and saved-marker checks address that defect, while W01-001 remains unchanged. [P01-001](tests/runs/P01-001/README.md) completed one fresh writer pass and two parallel reviews on Sol 6.1 / medium. Both profiles scored all criteria satisfactory; independent receipt/state checks passed. The trial exposed an omitted review-template reference and punctuation loss in one review's rationale text. Evidence is preserved without repair or rerun. Evaluator assignment preparation has now passed the focused revision/testing loop. [P02-001](tests/runs/P02-001/README.md) exercised a fresh main agent and writer, then stopped after preparing both evaluator assignments. That run retained one preservation instruction that needed an assessment verb. [P02-002](tests/runs/P02-002/README.md) tested the shared-instruction fix with a fresh main agent and writer, again stopping before evaluators. Both new assignments passed manual assessment and independent checks; no further preparation round was needed. The [direct preparation examples](tests/preparations/evaluator-assignments/README.md) remain separate from this live trial. The [2026-11-16 evaluation continuation](tests/runs/P02-002/test-records/evaluation-1/README.md) then used a separate main agent to run both prepared evaluators on the existing candidate; no writer reran. Both profiles scored every criterion 2; one source-span label needed correction, and independent checks passed. Author review of this candidate and the review rationales remains pending before revision-loop work. Independent citation verification is a separate, usually low-priority evaluation and was skipped.

[_postpone/](./_postpone/README.md) contains useful deferred reference material. Do not update its contents with routine project progress. [_legacy/](./_legacy/README.md) contains previous runs, historical logs and superseded records. Do not read its contents during ordinary project work.
