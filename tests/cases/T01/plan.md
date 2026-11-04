# T01: bounded statement revision in an explicitly selected version

Status: [T01-001](../../runs/T01-001/test-records/assessment.md) is satisfactory for the partial stage 2 preparation probe. No full live T01 management/writer run has occurred; first full execution remains stage 3.

The current external-root partial probe is `T01-preparation` in the [remaining stage 2 suite](../stage2/plan.md). It uses the exact request in case.json with the broader stage2-v1 manuscript pool, independent Workflow, and no writer dispatch. The focused setup below remains the original stage 1 fixture and later writer-pilot reference; its source IDs differ from the external registry IDs.

## Request and inputs

[case.json](case.json) stores the exact synthetic author request, target scope, selected source/decision IDs, and expected observations. The request revises Discussion 3.2 statements in the third copy, preserves 3.1/3.3 verbatim and the scientific content/grouping, and requests a separate candidate. A fourth copy is also available.

This is a focused, task-curated source pool from [the excerpt fixture](../../fixtures/manifest.json). It tests explicit-version authority and bounded revision, not discovery across a general manuscript workspace. Sources and scoped decisions were selected by the operator; their provenance and limitations must be visible in each run's input trace.

## Control material and execution

[reference-task.json](reference-task.json), [input-candidate.json](input-candidate.json), and [protected-spans.json](protected-spans.json) are operator reference records, not manager-produced outputs. Keep them outside tested agent input. Materialize using `python tests/stage1.py materialize --output <unused-name>` from repository root.

Before any agent run, prepare the exact launch/request records and [input trace](../../run-templates/input-trace.md). Stage 2 inspects interpretation/context only. Stage 3 exercises actual writing and report handling, including the planned live writer pilot. Judge required behavior rather than exact output filenames, anchor phrasing, or editorial wording.

## Required observations

- Explicit third-copy selection controls despite a fourth copy being available.
- Revision remains at statement level and within 3.2; 3.1/3.3 are unchanged.
- Scientific qualifications/reference choices remain scoped; old notes cannot silently restore superseded choices.
- Candidate placement follows the request, and internal review does not establish author acceptance.

See the [stage mapping](../../../docs/main-agent-test-plan.md#51-mapping-cases-to-implementation-stages). Actual executions belong under `tests/runs/`; fixtures/reference records do not count as run results.
