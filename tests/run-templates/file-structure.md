# Experiment directory layout

Current setup uses `external-project-v2`, with a shared versioned Workflow outside the working workspace:

```text
tests/fixtures/paper-project-v1/project/manuscript/  Shared manuscript Materials
tests/fixtures/paper-project-focused-v1/project/manuscript/  T06 curated alternative
tests/fixtures/workflow-v1/
  workflow/
    instructions/                                Shared reusable instructions
    templates/                                   Shared record contracts
    tools/                                       Shared main-agent utilities
  manifest.json                                  Operator-only file identities
  README.md                                      Operator-only fixture description

tests/runs/<run-id>/
  workspace/
    request.md
    work/<task-id>/                              Generated records and candidate
  test-records/                                  Launch, identities, observations
```

Materials, Workflow and the working workspace are independent roots. A run references shared sources and instructions in place, without per-run copies or symlinks. Its input manifest pins every shared file, including unread files, and both fixture manifests are pinned in provenance.json. The one exact revision-target recovery snapshot remains under task Work. Workflow paths in assignments may be absolute; common references remain relative to Workflow. Work/output paths stay inside the workspace.

Create the reusable Workflow fixture once with `python tests/external_discovery.py curate-workflow`. This refuses overwriting. To test changed instructions/templates/tools, explicitly curate a new fixture version using `--workflow-fixture tests/fixtures/workflow-v2` and select that version during prepare. Routine preparation never copies or refreshes shared Workflow and does not use the current repository instructions implicitly. Start a future run with `python tests/external_discovery.py prepare --run-id <unused-T27-id>`. Setup does not launch an agent. Verify checks local inputs plus both shared collections; inventory/inspect retain the same post-run evidence model. Tools are invoked from the declared Workflow/tools/ path with --workspace pointing to the working workspace.

T06-006 and T27-006 are the first parallel trials of this layout, using gpt-6.1-sol / medium. T06 selects the shared focused project (21 units plus the supplied scoped decision); T27 selects the broader project (30 units, no task-specific shortlist). Both reference the identical shared Workflow. T27-002 through T27-005 retain their supplied local Workflow/tools snapshots and original evidence. Verification supports both external layouts; do not move or rewrite historical runs.

Create the T06 project once with `python tests/external_discovery.py curate-focused`; this refuses overwriting. Then prepare an unused T06 ID with the same prepare command. The input trace discloses task-specific filtering and the supplied decision. Operator controls remain outside the tested agent's permitted roots. Neither fixture curation nor preparation dispatches agents.

## Earlier external-project layout


Earlier external T27 layout (`external-project-v1`, retained for T27-002?005):

```text
tests/fixtures/paper-project-v1/
  project/manuscript/              Existing shared manuscript; read in place
  manifest.json                    Operator-only identity record

tests/runs/<run-id>/
  workspace/
    request.md
    workflow/instructions/        Frozen reusable instructions
    workflow/templates/
    tools/                        Main-agent utilities
    work/<task-id>/               All generated task/context/candidate files
  test-records/                   Launch, trace, controls, checks, assessment
```

Materials is the absolute shared project root, Workflow is workspace/workflow, and Work is workspace/work/<task-id>. Neither project nor workspace contains the other. The manuscript collection is not copied or symlinked into workspace. One exact revision-target snapshot is retained under task Work for management recovery; the writer still reads the shared target. Common links are Workflow-relative; manuscript links Materials-relative; output paths Work-relative. Test setup records both roots' initial identities, verifies both after execution and inventories generated work. Reuse unchanged shared fixture versions; changed scientific materials require a new version. Use tests/external_discovery.py prepare/verify/inventory/inspect for this variant, not the legacy discovery.py/run_layout.py commands. Access separation is procedural, not a sandbox. Each run freezes its active instructions/tools and has its own exact request/launch trace.

## Earlier internal-materials layouts


Each new experiment has **one workspace**, used by the tested agent and retained afterward, plus **operator-only records** beside it.

```text
tests/runs/<run-id>/
  README.md
  workspace/                       Actual agent workspace, retained once
    materials/                     Supplied writing inputs; do not modify
      request.md
      instructions/
      manuscript/
      templates/
    tools/                         Supplied main-agent utilities; not writer reading
      assignment.py                When applicable
      assignment-requirements.json
    work/                          All generated files
      execution-log.md             Agent self-report
      <task-id>/
        task.json
        input-candidate.json
        preparation.md
        contexts/<context-id>/
        outputs/                   Planned writer destination; empty in preparation
  test-records/                    Operator evidence, outside agent boundary
    run.json
    launch-message.md              Exact message sent to fresh agent
    input-trace.md                 Request and all supplied material/preparation
    input-manifest.json            Every initial file, including unread files
    interventions.md               Exact additional inputs, or none
    provenance.json                Shared-source identities and setup evidence
    control/                       Case definition, selection, expected outcomes
    setup-code/                    Small frozen setup scripts
    invocation.json                Actual invocation/runtime observations
    agent-result.md                Exact final response
    workspace-manifest.json        Post-run inventory; no workspace copy
    checks.json                    Operator findings
```

The operator creates the run and supplies initial files once. The tested agent works only in workspace/, adding its permitted outputs there. The operator adds invocation, interventions and results to test-records/. A prepared run is not an executed run: agent identity/counts remain null/zero until a real session runs.

Writer briefs declare Materials as `materials` and Work as `work/<task-id>`, relative to the workspace. Materials, tools/ and work/ are siblings; the task folder is beneath work/. Neither writer root contains the other. The workspace itself is the common container, not a Materials folder. Their file references use `Materials:` and `Work:` paths from those locations; they do not depend on where the brief itself is stored. The assignment checker resolves these roots to verify files and destinations.

## Preparation, execution and inspection

1. Prepare an unused run ID. Supply request/instructions/manuscript data in workspace/materials/ supply main-agent utilities under sibling workspace/tools/, create an empty workspace/work/, and record all initial file identities. Legacy fixture setup may leave tools/ empty. Save the exact launch message and input trace under test-records/. Setup commands never dispatch agents.
2. Start a fresh agent with the saved message when a live trial is authorized. Its permitted workspace is the absolute workspace/ path in that message. The boundary is procedural on a shared filesystem. Do not supply control answers, operator reports or preceding run context.
3. Preserve every later hint, author answer, source addition or restart under test-records/. Distinguish supplied files, observed reads and self-reported reads.
4. After the agent stops, keep the same workspace in place. Verify the initial files; record the complete workspace inventory and inspect outputs. No input/archive/output copies of the workspace are made.

Example future setup (not an instruction to execute a live trial):

```powershell
python tests/discovery.py prepare --run-id T27-001 --fixture-v2
python tests/discovery.py verify --run-id T27-001
# After a separately launched session has stopped:
python tests/discovery.py inventory --run-id T27-001
python tests/discovery.py verify --run-id T27-001
```

The inventory command refuses overwriting an existing inventory. Its classifications distinguish unchanged initial inputs, changed initial inputs and agent-created files; it does not claim that an evaluation ran or that outputs are good. Verification rejects changed/missing inputs, any undeclared file under materials/ or tools/, generated files outside work/, altered setup evidence and changes to an inventoried output. Manifests and management bindings use workspace-relative paths (`materials/...` or `work/...`). Writer input paths omit the materials/ prefix; writer outputs omit the work/<task-id>/ prefix. Run `python tools/assignment.py build <record> --workspace .` and `check` from workspace/. Tool paths are workspace-relative; they do not use the writer's Materials root.

## Shared provenance

Keep reusable fixture versions in tests/fixtures/. provenance.json records their exact repository paths and hashes, plus recipe/manifest identities. Preserve old fixture versions when adding new ones. A shared source that changes unexpectedly fails verification; do not refresh identities to conceal that change.

Small setup scripts and operator controls are retained under setup-code/ and control/, because these may differ from later repository versions. These are evidence copies, not another manuscript or workspace snapshot. Code snapshots record how setup worked; reproducing an earlier run means restoring the recorded version in an appropriate checkout, not executing it over an existing run directory.

The input manifest inventories every supplied workspace file, including files not read. Content identity does not establish relevance, scientific adequacy or actual access. Keep context-size observations separate from full linked-file volume.

## Existing runs

[T06-002](../runs/T06-002/file-structure.md) was relocated to the earlier single-workspace-v1 layout after execution. Its inputs remain directly under workspace/ and generated task files under workspace/tasks/. Do not move its internal files or rewrite historical artifacts to resemble a new run. T06-003 uses single-workspace-v2, with tools inside Materials; it remains unchanged. Future runs use single-workspace-v3, with tools beside Materials and Work as shown above. All three layout versions remain verifiable. T06-002's original launch/agent texts retain actual historical paths; relocation.json maps them to current paths and verifies unchanged bytes. T06-001 keeps its historical layout. Disposable unit-test/legacy fixture workspaces under tests/.workspaces/ are separate from the permanent directories used by new live experiments.

## Direct runtime output

For live trials, monitor observable assistant commentary and tool calls/results when runtime logs are available; assess them alongside generated files. Preserve a filtered direct-output.jsonl, readable direct-output.md and direct-output-provenance.json under test-records/. Record the identified session/agent, local source path/hash, source-line references, monitoring timing and any unavailable/truncated output. Use tests/capture_agent_output.py with an explicit session path, records directory and matching agent identity. It refuses overwriting and exports only visible commentary/final messages and tool calls/results, excluding hidden reasoning and system/developer context. Keep the runtime source read-only.

Assess observable searches/reads, output truncation, command failures/retries, build/check results, final read-back and agreement between claims and files. Requested reads are observable tool actions, not a complete filesystem audit or proof of exact consumed context. Do not replace this evidence with an agent-authored log. If unavailable, record that limitation. Do not send operator observations back to an unassisted trial. Existing T27-002/003 visible output was recovered after their completion; T27-004 adds live monitoring. No new agent session is launched by capture.
