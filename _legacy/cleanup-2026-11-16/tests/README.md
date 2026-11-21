# Active checks

The active tests check assignment generation, pre-dispatch validation, returned-file validation, UTF-8 task-record updates and review receipt consistency. They do not run a main agent, writer or evaluator, and do not assess scientific content or writing quality.

Current result: [P02-002 evaluation continuation](runs/P02-002/test-records/evaluation-1/README.md). A separate main agent ran both prepared evaluators against the existing candidate; all eight criteria scored 2. The earlier [direct preparation examples](preparations/evaluator-assignments/README.md) are separate from live-run evidence.

From the repository root, using Python 3.8 or later and the standard library:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
```

`test_assignment.py` uses temporary files under the ignored `tests/.workspaces/` directory and removes its temporary files after each test.

Previous live runs, scenario controls, frozen workflow versions and the earlier test suite are archived under `_legacy/tests/`. They are not prerequisites for the prototype. The [corrected assessment](../docs/stage-2-assessment-correction.md) records the current conclusion; follow the [prototype plan](../plans/minimal-prototype.md) for new work.

Return checks exercise completed-file handling, canonical digests, missing/empty/invalid files, declared blockers and stale briefs, while preserving the original pre-dispatch and historical-format behavior. They do not exercise runtime dispatch or the main agent's judgment of editing scope.

## Current live trial

[W01-001](runs/W01-001/README.md) ran one fresh main agent and one fresh writer on Sol 6.1 / medium. The handoff completed; independent inspection found an encoding defect in the final task anchor. The subsequent record-handling fix uses explicit UTF-8 JSON helpers and checks saved task markers; the original run remains unchanged. Its [case](cases/writer-handoff/case.json) retains the exact request and predeclared expectations. Run records preserve inputs, direct outputs and assessment separately from the writer workspace. No repair or rerun occurred.

The record regression checks exercise Unicode through status updates and reject corrupted markers. The read-only CLI also rejects the original W01-001 task marker. No live trial was rerun for that fix.

## Review receipt checks

`test_review.py` contains seven focused checks using synthetic reviews and the actual evaluation profile files. They exercise both profiles, preservation of checked files, rejection of inconsistent passing verdicts, repair-size scoring, missing evidence, wrong bindings, incomplete coverage and unlisted or duplicate source IDs. Format 0.3 reports restricted-section sources by ID without reproducing section labels; reading boundaries remain required in the main agent's context. Historical format 0.2 retains its original exact-label validation. Together with the previous 27 checks, the suite contains 34 tests. These checks do not establish that an evaluator can apply the rules well, that a reported source was actually read or that two runtime workers execute in parallel. P01-001 supplies the first separate live evidence below. W01-001 remains unchanged.

## First live parallel review

[P01-001](runs/P01-001/README.md) subsequently ran one fresh main agent, writer and two parallel evaluators, all Sol 6.1 / medium. One writer pass and one review pair completed; both profiles scored all criteria 2 and passed independent receipt checks. No loop, worker restart or final placement occurred. Both evaluators requested a missing review-template reference, and one review rationale lost punctuation through a default PowerShell pipe. Original outputs, direct runtime records and assessment are retained without repair or rerun. The live trial does not test defect-detection sensitivity or the revision loop.

## Writing through evaluator preparation

[P02-001](runs/P02-001/README.md) ran a fresh main agent and one writer, both Sol 6.1 / medium, then stopped after preparing two evaluator assignments against the new candidate. No evaluator ran. Independent preparation/receipt checks passed; assignment review found one remaining use of a writer verb where an assessment verb belongs. Exact inputs, visible direct outputs, original artifacts and assessment are retained. No repair or rerun occurred.

[P02-002](runs/P02-002/README.md) tested the shared-instruction fix with another fresh main agent and writer, both Sol 6.1 / medium. The generated assignments now use assessment verbs throughout their scope directions. Manual assessment and independent receipt, identity, source, path and state checks found no remaining assignment defect requiring another round. All 75 pinned inputs and both earlier run workspaces are unchanged. No evaluator ran. The main agent recovered one receipt-script import error; outputs and visible runtime records are retained without operator repair. This completes the current assignment-preparation loop, not evaluator or manuscript assessment.

## Evaluation of the prepared candidate

The [2026-11-16 continuation](runs/P02-002/test-records/evaluation-1/README.md) resumed P02-002 after writer receipt. A separate fresh main agent launched two isolated evaluators in parallel, all Sol 6.1 / medium. No writer reran, and assignments/contexts/candidate stayed fixed. Both reviews scored all four selected criteria 2; no required repairs were found. The Discussion reviewer corrected only a source-span label in a separate return, retaining its first review. Independent checks passed; one received pair advanced review_round to 1, with revisions/resets still 0 and candidate author status unreviewed. This supports execution and receipt for this task; it does not establish defect-detection sensitivity or exercise revision and reevaluation.
