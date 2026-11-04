# Experiment directory layout

Current T06/T27 setup is **external-project-v2**. It has three independent roots: shared manuscript **Materials**, shared reusable **Workflow**, and a run's working **workspace**. Generated task **Work** is inside that workspace. No Materials or Workflow directory contains the working workspace.

The [remaining stage 2 suite](../cases/stage2/plan.md) uses the same layout with paper-project-stage2-v1 or paper-project-conflict-v1 as Materials. Its optional additional author turn is supplied as workspace/dialogue.md and explicitly listed in the launch/input trace. It is a pinned supplied input, not generated Work. Operator controls remain adjacent in test-records/.

## Current shared inputs and run files

```text
tests/fixtures/paper-project-v1/
  project/                         T27 shared Materials root
    manuscript/                    Manuscript documents, indexes and state
  manifest.json                    Operator-only identities/provenance
  README.md                        Operator-only fixture description

tests/fixtures/paper-project-focused-v1/
  project/                         T06 curated Materials root
    manuscript/                    Selected documents, indexes and decision
  manifest.json                    Operator-only selection/identities
  README.md                        Operator-only fixture description

tests/fixtures/workflow-v2/        Current; workflow-v1 remains historical
  workflow/
    instructions/                  Shared reusable instructions
    templates/                     Shared record contracts
    tools/                         Main-agent utilities, not writer reading
  manifest.json                    Operator-only identities/provenance
  README.md                        Operator-only fixture description

tests/runs/<run-id>/
  README.md                        Run summary and verdict
  file-structure.md                Actual run-specific directory map
  workspace/                       Tested working workspace, retained once
    request.md                     Supplied author request
    dialogue.md                    Only when explicitly supplied as additional dialogue
    work/
      execution-log.md             Generated manager self-report
      <task-id>/
        task.json
        input-candidate.json
        sources.json
        decisions.json
        preparation.md
        <target snapshot>          Exact management recovery copy
        contexts/<context-id>/
          writer-assignment.json   Authoritative structured assignment
          assignment.md            Generated writer brief
          context.json            Management source/context bindings
        outputs/                   Planned destinations; empty in preparation
  test-records/                    Operator evidence, not agent input
    run.json                       Prepared/executed lifecycle and scope
    launch-message.md              Exact message sent to fresh manager
    input-trace.md                 All supplied inputs and preparation
    input-manifest.json            All initial local and shared file identities
    provenance.json                Fixture/manifests/setup identities
    interventions.md               Later inputs or explicit none
    control/                       Case and expected observations
    setup-code/                    Small frozen setup scripts
    assessment-plan.md             Run-specific prelaunch criteria
    invocation.json                Actual runtime identity/settings
    agent-result.md                Final manager response
    direct-output.*                Visible runtime export and provenance
    runtime-observations.md         Operator assessment of visible actions
    workspace-manifest.json        Post-run file inventory; no workspace copy
    checks.json                    Mechanical observations
    measurements.json              Labeled size/source observations
    assessment.md                  Independent semantic verdict/limitations
```

Generated task names, snapshot locations and helper scripts may vary; the operator records actual paths rather than imposing the example filenames. Optional runtime records are present when the evidence is available. A prepared run has no actual agent identity or live execution until launched.

T06 uses 21 selected document units and a supplied scoped decision; T27 uses the broader 30-unit indexed project without a task-specific shortlist. T06-006 and T27-006 were the first trials using the same external Workflow. Each run pins all supplied files, including unread files, and both fixture manifests. No shared files are copied or symlinked per run, except the exact target snapshot under Work for management recovery. The writer reads the shared target.

## Path meanings

Assignments declare Materials and Workflow roots (absolute shared paths in current runs) and Work as `work/<task-id>`, relative to the workspace. Manuscript references are Materials-relative, common instructions Workflow-relative and outputs Work-relative. These bases do not depend on the location of assignment.md. Do not use parent-directory navigation or put utility paths in writer reading.

Management records bind external files by absolute path and local records by workspace-relative path. Invoke assignment.py from the declared Workflow/tools/ location with `--workspace` pointing to the actual working workspace. The [assignment contract](../../templates/README.md#structured-writer-assignment-and-generated-brief) defines format details.

Permitted read roots are workspace/, Materials and Workflow. Operator records and fixture parent manifests stay outside those roots. Separation is procedural on the shared filesystem, not an enforced sandbox; report observed access and its limits honestly.

## Preparation, execution and inspection

1. Prepare an unused T06/T27 ID with `tests/external_discovery.py prepare`. Reference frozen Materials/Workflow, supply request.md and empty work/, save exact launch/input trace, and pin all inputs. Save assessment criteria before dispatch. Setup never starts agents.
2. Verify preparation. When a live trial is authorized, launch a fresh manager with the exact saved message and no inherited conversation. Record requested/observed settings and identity; do not supply expected answers or preceding run context.
3. Preserve all later hints, answers, source additions, permissions and restarts under test-records/. Monitor visible messages/tool calls/results without coaching an unassisted run. Distinguish available files, observed reads and self-reports.
4. After completion, retain the same workspace, capture available direct output, inventory once, verify inputs and inspect artifacts. Assess semantic requirements separately from mechanical validity. Never repair completed outputs in place.

The [testing guide](../README.md) supplies current commands. Verification checks local request/launch, shared collections/manifests and operator setup identities. After inventory, it also checks the retained workspace against that inventory. Inventory refuses overwriting; inspection writes operator findings, not a scientific evaluation. No before/after workspace copies are made.

## Fixture versions and provenance

Existing fixtures are reused in place. `curate-workflow` and `curate-focused` create new collections and refuse overwriting; neither is a routine preparation step. To test changed workflow files, explicitly curate a new version with `--workflow-fixture tests/fixtures/workflow-v2`, then select it during prepare. Routine setup never refreshes Workflow from current repository files. Changed manuscript sources likewise need a new curated version; do not conceal drift by refreshing recorded hashes.

Small setup scripts and operator controls are retained because later repository versions may differ. These are evidence copies, not duplicate manuscript/workspace snapshots. Reproducing an earlier run requires its recorded code/fixtures in a suitable checkout and a new run destination.

## Historical layouts

Historical runs retain their actual files and path text. Their run-specific maps explain exact locations; the current contract does not require relocating them.

| Layout | Runs | Supplied/generated placement |
| --- | --- | --- |
| Original baseline | T06-001 | Original baseline layout and checks retained. |
| single-workspace-v1 | T06-002 | Inputs directly under workspace/; generated tasks under workspace/tasks/. Relocation preserved 61 file contents; relocation.json maps historical paths. |
| single-workspace-v2 | T06-003 | Sibling materials/ and work/; tools were inside Materials as actually tested. |
| single-workspace-v3 | T06-004, T06-005, T27-001 | Sibling materials/, tools/ and work/ inside workspace. |
| external-project-v1 | T27-002 through T27-005 | External manuscript; local workspace/workflow/ instructions/templates, sibling tools/, request.md and work/. |
| external-project-v2 | T06-006, T27-006 and current setup | External manuscript and Workflow; request.md and work/ inside workspace, plus explicitly supplied dialogue.md for the stage 2 dialogue variant. |

Assignment format 0.4 retains common references under its Materials root; formats 0.5/0.6 separate Workflow. Current Workflow v2 freezes instructions 0.8 and assignment 0.6; v1 remains unchanged. Format 0.6 removes final placement from the writer output record; all writer returns stay in Work while task.output records the main agent’s placement plan. Existing runs keep their frozen tools. Use the [historical utility mapping](../README.md#historical-fixtures-and-runs) for verification. Disposable tests/.workspaces/ is unrelated to retained live-run workspaces.

## Direct runtime output

`tests/capture_agent_output.py` accepts an explicit session path, operator-records directory and matching agent identity. It reads the source log without modification and preserves visible commentary/final messages and tool calls/results as JSONL, readable Markdown and provenance (source identity/hash/line references). It refuses overwriting and excludes hidden reasoning and system/developer context.

Assess searches/reads, truncation, command failures/retries, build/check results, actual brief read-back and agreement between reported checks and files. Record monitoring timing and unavailable output. Tool traces are not a complete filesystem audit or exact consumed-context measure. An agent-authored execution log supplements this evidence rather than replacing it. Capture does not dispatch agents, and operator observations do not go back into an unassisted session.
