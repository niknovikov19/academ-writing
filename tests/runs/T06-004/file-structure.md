# T06-004 directory map

There is one actual workspace, retained after execution. Its three sibling directories separate writing inputs, main-agent tools, and generated work. The operator created Materials and Tools; the tested main agent creates Work. Operator records are outside the tested agent's permitted workspace.

```text
T06-004/
  README.md                       Operator outcome and assessment
  file-structure.md               This operator-written map
  workspace/
    materials/                    Frozen supplied writing inputs
      request.md                  Exact synthetic T06 author request
      instructions/               Active preparation and shared writer guidance
      templates/                  Record contracts
      manuscript/                 Same 26 shared files as T06-003
        README.md, registry.json, decisions.json, path-map.json
        optional-resources.json
        documents/                Statements, annotations, plan, terminology,
                                  Results and historical state
    tools/                        Frozen main-agent utilities, not writer reading
      assignment.py
      assignment-requirements.json
    work/                         All tested-manager outputs
      execution-log.md            Self-report, not independent access monitoring
      section2-clarity/                  Task/input/preparation records
        contexts/writer-v1/    JSON assignment, generated brief and manifests
        outputs/                  Planned candidate destination; not a writer result
  test-records/                   Operator-only evidence
    launch-message.md             Exact text sent to fresh manager
    input-trace.md                Request, all inputs, preparation and additions
    input-manifest.json           Initial file identities
    run.json, invocation.json     Status and actual invocation
    interventions.md              Exact later inputs or explicit none
    provenance.json               Shared identities and small frozen controls/code
    setup-code/, control/         Operator-only snapshots
    assessment-plan.md            Assessment criteria recorded before launch
    comparison.json               Request/manuscript identities against T06-003
    operator-inspector.json       Frozen operator-checker identity
    agent-result.md               Exact final agent response, after completion
    workspace-manifest.json       Metadata inventory, not a workspace copy
    checks.json                   Independent mechanical artifact checks
    assessment.md                 Operator semantic findings, after inspection
    measurements.json             Labeled full-file/brief counts, not model context
```

Inputs and outputs are not copied into before/after directories. The input and final workspace manifests record their identities. The concrete task/context paths will be linked in README.md at completion.

Writer references use Materials: paths from workspace/materials/ and Work: paths from the task's workspace/work/section2-clarity/. Management bindings instead use paths from the whole workspace. The assignment tool runs from workspace/ with --workspace set to that whole directory. Utility code is not included in writer reading. Shared instructions/sources stay in Materials; they are not copied by the manager into task-local guidance.

See the [general contract](../../run-templates/file-structure.md). Earlier T06 runs retain their tested layouts and content.

Actual generated records are under work/section2-clarity/: task.json, input-candidate.json, preparation.md, preparation-checks.json, handoff-verification.json, prepare_records.py, verify_handoff.py, snapshots/section-2-input.md and the five context files (assignment JSON/Markdown, context, sources, decisions). The work-level execution-log.md is separate. These are the 14 generated files; the planned candidate directory contains no revised output.
