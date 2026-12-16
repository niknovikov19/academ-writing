# Automated checks

From the repository root, using Python 3.8 or later and the standard library:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
```

The automated tests cover the following behavior.

- Assignment generation, source paths, pre-dispatch checks and returned-file handling, including a revision target in Work without overwriting it.
- Evaluator assignment preparation for selected headings, numbered lines and whole files, including direct guidance and bounded manuscript permissions.
- Scripted evaluator dispatch, receipt and round closure, including an invalid return, a correction, a missing-evidence report, and verbatim chat output.
- Explicit UTF-8 task-record updates, saved editing markers, and evaluation views that insert one paragraph while preserving surrounding bytes.
- Review identity, criterion coverage, source IDs, missing evidence and score/finding consistency. A shared absolute target path is accepted with the same identity checks; review outputs must remain inside the working workspace.
- Markdown rendering from validated reviews, including a chat excerpt with verbatim rationales for scores of 0 or 1, preservation of UTF-8, and handling of an existing report.

Review format 0.4 keeps numeric scores and saves rationales for scores of 0 and 1. The source reader tests cover permissions, source integrity and bounded UTF-8 output. Tests use temporary files under the ignored `tests/.workspaces/` directory and clean up their temporary files.

These tests do not launch agents or establish writing quality, scientific correctness, actual source access or defect-detection sensitivity. Live workflow tests are listed in the [shared ruleset plan](../docs/shared-writing-instructions-prototype/README.md#test-the-refactor).

Keep each active run's setup, workspace, results, and assessment together under `tests/runs/`. When review is finished and the run is no longer needed for current work, move the whole folder to [the run archive](../_legacy/README.md#workflow-and-evaluation-runs).

New live tests use the [assignment and result naming rules](../instructions/workflow/main-agent/task-setup.md#name-assignments-and-results). Paths identify the writer or evaluator ruleset, and filenames identify the passage, development level, and version. The run's README links directly to each result and identifies its role. Check these links during assessment.

## Test setup

Before a live run, record the intended model and reasoning effort for the main agent, writer, and evaluators. The main agent uses the starting session's settings and takes writer and evaluator launch options from its [subagent settings](../instructions/workflow/main-agent/subagent-settings.json). Record any override in the run setup. Keep launch options out of manuscript requests and assignments. Record any effective settings the runtime reports, along with any unknowns or differences. If the runtime cannot apply a setting required for the test, report it before dispatch. A continued session keeps its existing settings.

Record the source, workspace, request route, ruleset version and digest, and repair limit when they apply. Keep these run settings in the test record, separate from the author's manuscript request.

Keep reusable test inputs in `fixtures/` and run-specific inputs with their run. The [one-revision fixture](fixtures/iteration-policy-one-revision.json) supplies a revision limit for a test that authorizes one repair round. Use the task's own configuration for manuscript work.

When a test needs a frozen workspace or guidance snapshot, record its source and digest with the test inputs. For context-size observations, distinguish brief size, linked material, actual reads, and management records. Report the unit counted.

Past runs retain the paths and versions used at dispatch. To replay them, use those versions of the Workflow and a new work destination.
