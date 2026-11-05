# Active checks

The active tests check assignment generation, pre-dispatch validation, returned-file validation and UTF-8 task-record updates. They do not run a main agent, writer or evaluator, and do not assess scientific content or writing quality.

From the repository root, using Python 3.8 or later and the standard library:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
```

`test_assignment.py` uses temporary files under the ignored `tests/.workspaces/` directory and removes its temporary files after each test.

Previous live runs, scenario controls, frozen workflow versions and the earlier test suite are archived under `_legacy/tests/`. They are not prerequisites for the prototype. The [corrected assessment](../docs/stage-2-assessment-correction.md) records the current conclusion; follow the [prototype plan](../plans/minimal-prototype.md) for new work.

Return checks exercise completed-file handling, canonical digests, missing/empty/invalid files, declared blockers and stale briefs, while preserving the original pre-dispatch and historical-format behavior. They do not exercise runtime dispatch or the main agent's judgment of editing scope.

## Current live trial

[W01-001](runs/W01-001/README.md) ran one fresh main agent and one fresh writer on Sol 6.1 / medium. The handoff completed; independent inspection found an encoding defect in the final task anchor. The subsequent record-handling fix uses explicit UTF-8 JSON helpers and checks saved task markers; the original run remains unchanged. Its [case](cases/writer-handoff/case.json) retains the exact request and predeclared expectations. Run records preserve inputs, direct outputs and assessment separately from the writer workspace. No repair or rerun occurred.

The current suite passes 27 checks. The record regression checks exercise Unicode through status updates and reject corrupted markers. The read-only CLI also rejects the original W01-001 task marker; all 31 retained run files remain byte-for-byte unchanged. No live trial was rerun for this fix.
