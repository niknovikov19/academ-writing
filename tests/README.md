# Active checks

The active tests check assignment generation and validation. They do not run a main agent, writer or evaluator, and do not assess scientific content or writing quality.

From the repository root, using Python 3.8 or later and the standard library:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
```

`test_assignment.py` uses temporary files under the ignored `tests/.workspaces/` directory and removes its temporary files after each test.

Previous live runs, scenario controls, frozen workflow versions and the earlier test suite are archived under `_legacy/tests/`. They are not prerequisites for the prototype. The [corrected assessment](../docs/stage-2-assessment-correction.md) records the current conclusion; follow the [prototype plan](../plans/minimal-prototype.md) for new work.
