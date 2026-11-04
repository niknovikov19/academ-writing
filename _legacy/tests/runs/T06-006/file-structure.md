# T06-006 directory map

Three independent roots:

- Materials: `tests/fixtures/paper-project-focused-v1/project/` (shared manuscript, read in place).
- Workflow: `tests/fixtures/workflow-v1/workflow/` (shared instructions, templates and tools, read in place).
- Working workspace: `tests/runs/T06-006/workspace/`.

Inside workspace, `request.md` is supplied and `work/` contains all generated records. The task folder is `work/section2-clarity/`; its `contexts/writer-v1/assignment.md` is the generated writer brief and `writer-assignment.json` its structured source. `input-candidate.json` binds the single management recovery snapshot; `outputs/` is empty. Generated helper scripts are run artifacts, not copied shared utilities. `work/execution-log.md` is the manager's self-report.

Outside workspace, `test-records/` contains the exact launch/input trace, manifests and provenance, frozen controls/setup code, actual invocation/model identity, visible direct output, final response, independent checks, measurements and assessment. Those are operator evidence, not supplied writer context. See the [general layout](../../run-templates/file-structure.md).
