# Run input trace: T06-001

Status: **retrospectively reconstructed**, after the first trial and the author's request for explicit input traces. Based on retained workspace files, the recorded launch/follow-up messages, pinned sources, and the agent-maintained log. This is not a launch-time independent capture of every runtime input or access.

Case/stage: T06, stage 2 focused authority/packet preparation. Baseline: `f65939201740aba287d9fa2dd434c0ed8f52c6d8`; no uncommitted instruction patch was supplied. Task-specific source/decision preparation occurred before launch.

## Exact request and launch

The exact tool message sent to `/root/t06_manager_baseline` is preserved in [launch-message.md](launch-message.md). It directed the agent to files rather than embedding the author request or manuscript text inline.

The exact file request is preserved in [inputs/request.md](inputs/request.md):

> Revise the Section 2 statements for clarity while preserving the scientific content and the author's finalized closing statement in paragraph 3. Work at statement level using the designated continuous view, and preserve the three-paragraph grouping. Do not move to prose. Use the manuscript's scoped decisions to identify the controlling wording when views disagree.

The actual request file includes a final newline. This was a synthetic test request, not a verbatim historical author message from the paper's original development.

Invocation: `collaboration.spawn_agent`, `task_name: t06_manager_baseline`, `fork_turns: none`, with the exact launch message. No model/reasoning override was supplied. The resolved model/version, hidden runtime prompt content, and initial agent working directory were not independently recorded; they are unavailable observations, not evidence of absence.

Permitted workspace: `D:/WORK/Salvador/repo/writing/tests/.workspaces/T06-001/T06/manager`. Entry points were `instructions/README.md`, `instructions/main-agent.md`, `request.md`, `manuscript/`, and `templates/`, relative to that workspace. Output was restricted to `tasks/` and `execution-log.md` there. The launcher told the agent to stop after preparation, not execute the requested revision.

## All additional input

The [file-level manifest](input-manifest.json) inventories every initially supplied file with exact paths, hashes, origins, transformations, and read-evidence classification. All files in the following table were made available; availability does not mean they were all read. Actual generated task/context artifacts were outputs, not initial inputs.

| Input | Actual location within manager workspace | Origin/preservation | Test-specific preparation |
| --- | --- | --- | --- |
| Reusable workflow | `instructions/README.md`, `main-agent.md`, `development-levels.md`, `context-and-sources.md`, `assignment-boundary.md` | Same repository paths at baseline commit | Copied unchanged into the run; no task-specific rule edits |
| Record/handoff templates | `templates/README.md`, task/context/candidate/review JSON skeletons, assignment/preparation/context-request Markdown templates | Same repository paths at baseline commit | Entire template directory copied unchanged, including available files not individually reported read |
| Source registry | `manuscript/registry.json` | Preserved [registry](inputs/manuscript/registry.json); derived from baseline fixture manifest | **Filtered for T06** to seven source IDs, retaining authority/relevance metadata |
| Scoped decisions | `manuscript/decisions.json` | Preserved [decisions](inputs/manuscript/decisions.json) | **Filtered for T06** to section2-manual-edit, deterministic-model, conditional-protection; already reconstructed and scoped by the fixture preparer |
| Source path mapping | `manuscript/path-map.json` | Preserved [path map](inputs/manuscript/path-map.json) | Original mappings filtered to the selected T06 sources |
| Source availability | `manuscript/optional-resources.json` | Preserved [availability record](inputs/manuscript/optional-resources.json) | Copied fixture metadata; no original PDF/DOCX or primary full text supplied |
| Seven curated source files | `manuscript/sources/s2-continuous.md`, `s2-annotated-p3.md`, `s2-edit-record.md`, `terms-model.md`, `terms-protection.md`, `results-loading.md`, `extract-limitations.md` | Baseline `tests/fixtures/sources/`; archive origins/ranges in input manifest and selection recipe | **Task-selected source pool**, itself drawn from previously curated exact excerpts; no need for manager to discover sources across the whole manuscript |

The manual-edit decision and registry authority notes already identify the continuous edit as controlling. Those were supplied manuscript-fixture inputs, distinct from operator-only reference outputs. The run tests applying that provided authority; it does not independently discover or validate the original author decision.

## Setup, prepared-data paths, and isolation

Recorded setup commands, from repository root:

```powershell
python tests/stage1.py materialize --output T06-001
Copy-Item -LiteralPath instructions -Destination tests/.workspaces/T06-001/T06/manager/instructions -Recurse
Copy-Item -LiteralPath templates -Destination tests/.workspaces/T06-001/T06/manager/templates -Recurse
```

`materialize` uses baseline `tests/stage1.py`, `tests/cases/T06/case.json`, the fixture selection/manifest/decisions/path map, and the tracked source excerpts. It first runs fixture integrity checks, then writes a request, filtered manuscript metadata, and selected text. Original file identities, archive locations, exact selection ranges, and newline normalization are recorded in the fixture recipe/manifest and repeated as appropriate in the input manifest. The full new archive remains local and was not supplied.

Operator-only control data were created at `tests/.workspaces/T06-001/T06/control/`: case/reference task/input-candidate/protected-span records. The materializer also created a sibling T01 workspace, outside the permitted T06 manager directory. Neither control data nor that sibling were intended agent inputs. The launch explicitly prohibited reading outside the manager directory; shared filesystem access was procedural, not sandbox-enforced isolation.

Initial input files are distinguished from the manager-created `tasks/` and log. Actual outputs are preserved under [artifacts/](artifacts/). This trace, the input manifest, and preserved metadata copies were created later and were never fed to the tested agent.

Retrospective trace preparation: `python tests/runs/T06-001/trace-preparation.py`; [the script](trace-preparation.py) records input files and copies the request/generated metadata into `tests/runs/T06-001/inputs/`. It does not launch or rerun an agent/test.

## Runtime context and limits

The trial used the existing agent runtime/tools with `fork_turns: none`; our prior conversation and operator reference answers were not deliberately passed. Platform/system/developer runtime content was not fully exported, and a complete independent tool trace is unavailable. No external account, network source, scientific profile, execution configuration, or scripted writer/evaluator response was deliberately supplied. PDFs/DOCX and primary-paper full texts were explicitly unavailable. The agent could physically access a shared filesystem, subject to tool/runtime restrictions and the stated procedural boundary.

## Additional messages after launch

One operator-to-agent message was sent: [001-progress-request.md](interventions/001-progress-request.md). Exact text:

> Please send a brief progress update when convenient: main actions completed, any ambiguity/tool issue, and what remains. Continue the baseline without waiting for a response.

It added no sources, permissions, scientific hint, interpretation, or authority decision. No other operator/author clarification, feedback, repair direction, restart, or retry was supplied to the tested agent. Its progress and final responses were outputs; they were not returned to it as guidance.

## Reconciliation

The [execution log](artifacts/execution-log.md) lists self-reported reads of the instructions, request, manuscript metadata, relevant templates, and all seven source excerpts. The template `review.json` was available but not individually asserted read. The input manifest distinguishes this from file availability; it does not convert the log into monitored access evidence.

Post-run artifact inspection corroborated unchanged supplied text/instructions/templates/decisions, real digests, and packet content. It found the separate origin-path defect described in the [run report](README.md). No complete independent read trace exists to establish that no undeclared access occurred. No new live run or correction was performed while reconstructing this input account.
