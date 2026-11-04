# T06-002 input trace

Status: completed, awaiting author review; storage relocated afterward. The run used one fresh agent session and no interventions. It was not repeated during relocation.

## Exact request and launch

The exact [launch message](launch-message.md) was passed to /root/t06_002_manager with fork_turns:none and no selected model/reasoning override. It directs the manager to read request.md rather than pasting the author request inline. See [invocation.json](invocation.json).

The exact [request file](../workspace/request.md) retains its supplied final newline:

> Revise the Section 2 statements for clarity while preserving the scientific content and the author's finalized closing statement in paragraph 3. Work at statement level using the designated continuous view, and preserve the three-paragraph grouping. Do not move to prose. Use the manuscript's scoped decisions to identify the controlling wording when views disagree.

The launch message and agent-authored texts retain the actual original runtime path, tests/.workspaces/T06-002/manager/. The same files now reside at tests/runs/T06-002/workspace/. See [relocation.json](relocation.json) and [directory map](../file-structure.md). No historical launch or agent output was rewritten.

## All supplied information

The [input manifest](input-manifest.json) records all 48 initial files, including unread files: request.md, reusable instructions/templates/tools, and the curated manuscript pool. supplied_path records their actual original locations; current_repo_path identifies the same bytes now. Origin, preparation, raw and canonical hashes and exposure are recorded per file.

During relocation review, the original operator manifest's request-origin label was found to use the T27 case constant even though setup actually read the T06 case. Both cases contain the same request text. The current manifest corrects that label and retains the prior value; the original manifest is preserved in history/. This metadata correction did not change the supplied request or any workspace file.

The manuscript pool was selected from shared fixture v2 using the preserved control/revised-setup.json. It includes Section 2 target/annotations/planning notes, preceding Section 1, a broader Discussion plan, terminology, Results, extraction records and one preselected manual-edit decision. Registry/path-map are filtered; a neutral index is generated. The selected decision's provenance source ID is changed to development-state and its v2 limitation appended. This is task-curated T06, not unassisted discovery. Historical grades/procedures are data.

Original Results PDF, Discussion DOCX and primary-paper full texts are not supplied. The snapshot is bounded and not a full manuscript archive. Hidden runtime context, resolved model, initial agent CWD and independently complete access monitoring are unavailable to the operator, not absent.

## Preparation and current provenance

Original command: python tests/discovery.py prepare --run-id T06-002 --fixture-v2. The exact historical setup scripts and controls are under setup-code/ and control/. [provenance.json](provenance.json) records their hashes and shared fixture identities. Actual instruction/template/tool bytes are retained once in workspace/; these take precedence over Git HEAD f659392 because the working tree contained uncommitted changes.

Operator setup/control/report material was outside the tested agent's permitted workspace. The source pool and compact decision were supplied; no reference task, solved expected result, format example, preceding review conversation or relevance hint was supplied. The boundary was procedural on a shared filesystem.

The original prelaunch/post-run trace, with its original preservation paths, is retained as [history/input-trace-before-relocation.md](history/input-trace-before-relocation.md). Current setup uses the [single-workspace layout](../../../run-templates/file-structure.md).

## Execution and additions

No post-launch message, file, author answer, permission change, restart or operator feedback was passed to the tested agent. Parent progress messages to the author were not inputs to it. See [interventions.md](interventions.md) and exact [final response](agent-result.md).

The manager's [execution log](../workspace/execution-log.md) reports searches, reads, truncated output and targeted rereads, source choices and checking commands. It is self-report, not independently complete tool-access monitoring. No writer/evaluator or manuscript revision ran.

## Checks and relocation

Initial and post-run checks found all 48 input files unchanged. The first operator checker falsely stripped the request's final newline; that checker/result is under history/. It was corrected without feedback to the tested agent or changes to its outputs. The original final 245 checks and checker are also retained in history/.

The author then approved reorganizing the storage. The actual completed workspace was moved to workspace/. Duplicate before/after copies were removed only after byte-identity checks; setup-source copies were replaced by references to matching shared versioned files. Small setup code and controls remain locally preserved. [relocation.json](relocation.json) records the mapping and identity proof for all 61 workspace files.

Current [workspace inventory](workspace-manifest.json) distinguishes 48 supplied inputs and 13 agent-created outputs. The adapted [operator checker](inspect_workspace.py) still reports [245 passing mechanical checks](checks.json). This relocation is not a new test session or a scientific pass. The reading route's sufficiency and burden await author review in the [run report](../README.md).
