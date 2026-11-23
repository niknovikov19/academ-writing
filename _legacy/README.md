# Historical archive

This directory holds historical logs, previous test runs, superseded reports and versions, and the earlier test suite.

**Do not read its contents during ordinary project work.** Open an archived file only for a historical investigation explicitly requested by the author. Archived outputs and expectations are not current instructions.

Original file contents are preserved. The six corrected run verdicts have separate correction records; the [archived assessment summary](cleanup-2026-11-16/docs/stage-2-assessment-correction.md) identifies them. Recorded paths, timestamps and embedded links retain the layout in which the records were produced. Some historical links no longer resolve from the archived location. Use the table below to locate a record; do not rewrite old agent outputs to match the new layout.

## Workflow and evaluation runs

- Discussion Section 5 workflow baseline and retest. [S05-001](tests/runs/S05-001/README.md) · [S05-002](tests/runs/S05-002/README.md)

- Writer and evaluator handoffs and revision tests. [C01-001](tests/runs/C01-001/README.md) · [C02-001](tests/runs/C02-001/README.md) · [C02-002](tests/runs/C02-002/README.md)
- Evaluator scoring, reading boundaries, and completion messages. [E02-001](tests/runs/E02-001/README.md) · [E02-002](tests/runs/E02-002/README.md)
- Scientific-meaning scoring examples. [G01-001](tests/runs/G01-001/README.md)
- Focused General Writing and Discussion scoring and a missing-evidence handoff. [GD01-001](tests/runs/GD01-001/README.md) · [EH01-001](tests/runs/EH01-001/README.md)
- Discussion Section 4 revision trial. [R01-001](tests/runs/R01-001/README.md)

## Live evaluation contract trial

[live-contract-03/E01-001/](live-contract-03/E01-001/README.md) retains the completed format-0.3 evaluation-only trial, its exact inputs and follow-ups, original submissions/returns, visible runtime and assessment. It is historical evidence; do not use it as current task context or a supported runner.

[E01-002](live-contract-03/E01-002/README.md) retains the completed direct shared-target validation rerun and its checks, without a snapshot-delivery exception.

## Writing guide consolidation

[The previous writing guides](writing-guides-before-consolidation/) preserve the fuller rule file, the three short writer guides, and the coverage audit of that arrangement.

The [completed prototype plan](minimal-prototype.md) records the scope and settings used in the initial workflow trials.

## Main-agent procedure before the split

[The previous main-agent procedure](main-agent-before-split.md) preserves the file formerly at `instructions/workflow/main-agent.md`.

## Evaluation profiles before shortening

[The original JSON files](evaluation-profiles-before-shortening/) preserve general-writing v0.6, Discussion-structure v0.3, and their scoring scale as they were before the questions were shortened.

## Superseded templates

The [old writer-brief explainer](templates/assignment.md) describes generation from assignment format 0.4.

## 2026-11-16 cleanup

[cleanup-2026-11-16/ARCHIVE.md](cleanup-2026-11-16/ARCHIVE.md) indexes completed writing/evaluation trials, their cases and preparation previews, the completed cleanup plan, assessment correction and prior active documentation. Files retain their original bytes and recorded paths. They are historical records, not active examples or runnable current tests.

## Earlier relocated paths

| Earlier location | Location after cleanup |
| --- | --- |
| `tests/runs/`, `tests/cases/`, `tests/run-templates/` | Same subdirectories under `_legacy/tests/`. |
| `tests/fixtures/` | `_legacy/tests/fixtures/`, except `paper-project-v1/`, which moved unchanged to `materials/paper-project-v1/`. |
| Earlier test scripts and test README | `_legacy/tests/`; the current `tests/test_assignment.py` remains active. |
| `examples/` | `_legacy/examples/` (format 0.4 demonstration). |
| Earlier `docs/` reports and interview reviews | `_legacy/docs/`; the assessment correction was subsequently archived in the 2026-11-16 batch. |
| Three large main-agent specifications/plans in `docs/` | `_postpone/docs/`. |
| `workflow-plan.md` | `_legacy/workflow-plan.md`. |
| `project-understanding.md` | `_postpone/project-understanding.md`. |
| Reusable guides in `_old/instructions/` | `_postpone/writing-guides/instructions/`. |
| `_old/writing_tips/` | `_postpone/writing-guides/writing_tips/` (local PDFs remain ignored). |
| Remaining `_old/` files, including `paper/` and `work_notes/` | `_legacy/_old/`; full manuscript archives remain ignored. |

The old test suite is historical code, not a supported runner in this layout. It retains its original path assumptions. For reproduction, use the recorded code version in a separate checkout and a new run destination. Commit `f88615f` contains the layout before cleanup and before the separate assessment corrections.

Useful deferred designs belong in [_postpone/](../_postpone/README.md). Current files and plans are linked from the [root README](../README.md).
