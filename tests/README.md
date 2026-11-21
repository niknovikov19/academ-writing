# Automated checks

From the repository root, using Python 3.8 or later and the standard library:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
```

The 36 tests cover:

- Assignment generation, source paths, pre-dispatch checks and returned-file handling, including a revision target in Work without overwriting it.
- Explicit UTF-8 task-record updates and saved editing markers.
- Review identity, criterion coverage, source IDs, missing evidence and score/finding consistency. A shared absolute target path is accepted with the same identity checks; review outputs must remain inside the working workspace.

New review format 0.3 reports consulted source IDs without repeating permission descriptions. Reading boundaries remain in the main agent's assignment/context. Tests use temporary files under the ignored `tests/.workspaces/` directory and clean up their temporary files.

These tests do not launch agents or establish writing quality, scientific correctness, actual source access or defect-detection sensitivity. Follow the [prototype plan](../plans/minimal-prototype.md) for live work.

The [Section 4 revision trial](runs/R01-001/README.md) completed one repair round and awaits author review. [E02-002](runs/E02-002/README.md) checked evaluator reading boundaries and completion messages. [E02-001](runs/E02-001/README.md) covered current-text scoring and comparison observations. [C02-002](runs/C02-002/README.md), [C02-001](runs/C02-001/README.md) and [C01-001](runs/C01-001/README.md) also remain available for review. Each run keeps its setup, workspace, results and assessment together under `tests/runs/`. Keep a run here until author review is finished and the run is no longer needed for current work; then move it and its setup to [_legacy/](../_legacy/README.md). Superseded preparation examples also belong in the archive.

New live tests use the [worker-result naming rule](../instructions/main-agent.md#name-worker-results): paths identify the writer or evaluator profile, and filenames identify the manuscript passage, development level and version. The run's own README must link directly to the writer result and each evaluator result, with explicit role labels. Check these paths and links during assessment. C01-001 retains its recorded filenames.
