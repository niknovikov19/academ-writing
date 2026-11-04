# Testing workspace

Use this guide for test setup and verification. The [implementation plan](../docs/main-agent-implementation-plan.md#current-status) owns current progress and next steps; the [test plan](../docs/main-agent-test-plan.md) defines cases and stage mapping. Cases are reusable scenarios; runs are preserved attempts. Latest preparation evidence is [T06-006](runs/T06-006/README.md) and [T27-006](runs/T27-006/README.md); no writer/evaluator has run.

## Current shared setup

Current T06/T27 runs use external-project-v2:

| Root or location | Purpose |
| --- | --- |
| [Focused project](fixtures/paper-project-focused-v1/README.md) | T06 Materials: 21 selected document units plus the scoped decision and general setup files. |
| [Broader project](fixtures/paper-project-v1/README.md) | T27 Materials: 30 document units plus general indexes; no task shortlist or supplied selected decision. |
| [Workflow v2](fixtures/workflow-v2/README.md) | Current shared instructions 0.8 and assignment format 0.6; writer returns text, main agent manages placement. Historical [v1](fixtures/workflow-v1/README.md) remains unchanged. |
| [Stage 2 project](fixtures/paper-project-stage2-v1/README.md) | Remaining suite Materials: broader project plus selected Section 2 bullets and complete historical iteration log. |
| [Authority-conflict project](fixtures/paper-project-conflict-v1/README.md) | Separate version with explicitly synthetic conflicting current author directions. |
| runs/&lt;run-id&gt;/workspace/ | Request and generated work/, retained once. |
| runs/&lt;run-id&gt;/test-records/ | Operator-only launch/input trace, controls, identities, runtime output and assessment. |
| [cases/](cases/README.md) | Scenario plans and structured case/control records. |
| [run-templates/](run-templates/file-structure.md) | Directory contract and mandatory [input trace](run-templates/input-trace.md). |
| .workspaces/ | Ignored disposable unit-test and legacy fixture workspaces. |

Materials, Workflow and the working workspace are independent roots. Shared files are read in place, without per-run copies or symlinks; the sole target-copy exception is a management recovery snapshot under Work. The manifest pins all supplied local/external files, including unread files. Tools belong under shared Workflow/tools/ and are not default writer reading. See the [complete layout](run-templates/file-structure.md).

Fixtures are immutable. Routine preparation neither refreshes Workflow from repository instructions nor recurs to the original archive. To test changed instructions/templates/tools, explicitly curate a new version:

```powershell
python tests/external_discovery.py curate-workflow --workflow-fixture tests/fixtures/workflow-v3
```

This is an example for an unused version path; curation refuses overwriting. Existing manuscript projects and Workflow v2 require no curation for another trial. Workflow v1 remains available for historical reproduction.

## Prepare, run and assess

From repository root, with an unused T06 or T27 run ID:

```powershell
python tests/external_discovery.py prepare --run-id <unused-run-id>
python tests/external_discovery.py verify --run-id <unused-run-id>
```

Replace placeholders before running. Select a different frozen Workflow during prepare with `--workflow-fixture tests/fixtures/workflow-v3`. Preparation freezes launch-message.md, input-trace.md, input identities and operator controls; it **does not dispatch an agent**. Save a run-specific assessment plan before launch.

For a separately authorized live session, submit the exact saved launch to a fresh manager with no inherited conversation. Record requested/observed model and reasoning settings, runtime identity, all additions/interventions and visible messages/tool calls/results. Keep control answers and monitoring observations outside supplied roots; do not coach an unassisted discovery run.

After the session stops, capture its direct output and final response, then retain the same workspace and run:

```powershell
python tests/external_discovery.py inventory --run-id <existing-run-id>
python tests/external_discovery.py verify --run-id <existing-run-id>
python tests/external_discovery.py inspect --run-id <existing-run-id>
```

Inventory refuses overwriting an existing inventory. Inspection writes operator checks/measurements, not a scientific verdict; assess the actual assignment, source selection, preparation explanation and direct output separately. Preserve failures; a repair requires a new run ID.

`tests/capture_agent_output.py` exports visible commentary/final messages and tool calls/results from an explicitly identified local session:

```powershell
python tests/capture_agent_output.py --session-file <session-jsonl> --records <run-test-records> --agent /root/<agent-name>
```

It verifies identity, refuses overwriting, records source hash/line provenance and excludes hidden reasoning/runtime instructions. Requested reads and recorded results are not a complete filesystem audit or exact consumed-context measure. Report unavailable/truncated output. Capture never dispatches or steers agents.

## Stage 2 preparation suite

The [suite plan](cases/stage2/plan.md) defines 12 implemented scenarios, each now run once using Sol 6.1 / medium in parallel batches. The [corrected assessment](../docs/stage-2-assessment-correction.md) replaces six unsupported failure verdicts with satisfactory preparation verdicts; the other six verdicts are unchanged. One panel expectation remains inaccurate. Original assessments and evidence are preserved. No workflow repair or live rerun occurred. Use the operation-specific commands with an unused run ID for any future authorized attempt:

```powershell
python tests/stage2.py list
python tests/stage2.py prepare --scenario T07-history --run-id <unused-T07-id>
python tests/stage2.py verify --run-id <existing-run-id>
python tests/stage2.py inspect --run-id <existing-run-id>
python tests/stage2.py inventory --run-id <existing-run-id>
```

Replace placeholders. Setup records exact requests, optional dialogue.md, external identities and operator-only expectations; it never dispatches agents. Use stage2.py inspection for this suite; the Section 2-specific external_discovery.py inspector remains for T06/T27. Tracked fixtures are portable without `_old/`, which was needed only for the completed one-time curation. Do not rerun curation against frozen versions.

## Mechanical verification

Python 3.8+, standard library only:

```powershell
python -m unittest discover -s tests -p 'test_*.py' -v
python tools/assignment.py check examples/writer-assignment/writer-assignment.json --workspace .
```

The [format example](../examples/writer-assignment/README.md) is hand-prepared format 0.4 demonstration data, not a live result. The current checker supports 0.4, 0.5 and 0.6 without changing historical reference/output semantics. Build the example only when intentionally regenerating it; check is read-only.

Implementation verification passes 56 unit/setup/export tests, including portable setup of all 12 remaining stage 2 scenarios. These establish infrastructure behavior, not semantic context sufficiency, scientific truth or writer compliance. See [stage 2 evidence](../docs/stage-2-implementation.md) for run-specific observations and limits.

## Historical fixtures and runs

Historical runs keep their actual paths, frozen tools and verdicts. Do not reorganize or rebuild their workspaces to match current setup.

| Runs | Verification/inspection utility |
| --- | --- |
| T06-001 | Baseline-specific records and checks in its run directory. |
| T06-002 | `tests/discovery.py verify`; its run-local test-records/inspect_workspace.py. |
| T06-003 through T06-005; T27-001 | `tests/discovery.py verify`; `tests/inspect_t06.py --run-id ...` (supports both case prefixes). |
| T27-002 onward; T06-006 onward | `tests/external_discovery.py verify` and `inspect`; supports both external layout versions. |

Inspection may rewrite operator checks; verification is read-only. Follow an earlier run's report when reproducing its particular setup. Replay requires the recorded code/fixture version in an appropriate checkout and a new destination, never an existing run directory.

Legacy fixture checks remain available:

```powershell
python tests/stage1.py check
python tests/discovery.py check
python tests/fixture_v2.py check
```

Add `--verify-archive` only when the local originals are available. The original focused fixture and [manuscript v2](fixtures/manuscript-v2/README.md) remain preserved; external projects derive from these selections with pinned provenance.

Canonical text identity is SHA-256 of UTF-8 with CRLF/CR normalized to LF, preserving other characters and final newlines. Raw file hashes are recorded separately. Full archives/PDFs and disposable workspaces remain ignored; retained live run evidence is tracked. Original PDFs/DOCX and primary-paper full texts are not required for the portable core and may be unavailable for scientific verification.
