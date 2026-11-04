# T06-002: revised preparation trial

Outcome: the main agent produced a mechanically valid writer assignment using the revised shared-context design. The four core T06 authority/output observations are supported by the artifacts. **Author review is pending**, especially brevity and the breadth of recommended reading. This is one preparation run, not a writing-quality or reliability result.

The run now uses a single [workspace](workspace/) and operator-only test-records/. It was relocated after execution with all 61 workspace files byte-identical; see [relocation record](test-records/relocation.json). Historical launch/agent texts retain the original paths.

## Review these first

See the [file and directory map](file-structure.md) for each location's purpose, creator, and input/output role, including why `workspace/` contains shared instructions.

1. [Actual generated writer brief](workspace/tasks/section-2-clarity/contexts/writer-context-v1/assignment.md): review wording, justified editing boundaries and how much reading it requests. It is 782 whitespace-split words; the earlier brief was 794. Technical details moved out, but the brief has not become substantially shorter in word count.
2. [Structured assignment](workspace/tasks/section-2-clarity/contexts/writer-context-v1/writer-assignment.json): the authoritative record from which the brief was generated. No separately hand-written brief was maintained.
3. Linked [annotations](workspace/manuscript/documents/annotations/section-2.md), [preceding Section 1](workspace/manuscript/documents/statements/section-1.md), [Discussion plan](workspace/manuscript/documents/plans/discussion.md) and shared Results/terminology: assess whether the guidance gives enough context and whether some items should merely remain available.
4. [Manager's preparation reasoning](workspace/tasks/section-2-clarity/preparation.md): authority, choices, missing originals, dependencies and sufficiency judgment. This is outside default writer reading.

My recommendation is to start with the brief and distinguish necessary initial reading from material available for a specific need. The manager repeatedly uses “Read” for several Results subsections and all three terminology units. Shared links avoid copied packets but do not themselves prevent excessive reading. Review whether the remaining technical navigation/source-limit explanations belong in the writer brief. No changes have been made in response to these observations.

## Request and execution

The exact [author request](workspace/request.md) is unchanged from T06-001: clarify Section 2 statements, preserve scientific content, continuous view, three paragraph groups and the finalized P3 closing statement, and remain at statement level. The [launch message](test-records/launch-message.md) directs the manager to that request file; it does not paste the request inline.

The operator froze 48 initial files using `python tests/discovery.py prepare --run-id T06-002 --fixture-v2`, then verified them before launch. Inputs include reusable v0.2 instructions/templates/tools and an explicitly task-curated pool from fixture v2, with preceding Section 1, the broader Discussion plan, separate annotations, shared evidence/terminology and one preselected manual-edit decision. See [input trace](test-records/input-trace.md), [input manifest](test-records/input-manifest.json) and [invocation](test-records/invocation.json). The Git HEAD remains f659392; actual frozen working-tree bytes define this run's implementation.

One fresh agent, /root/t06_002_manager, ran with fork_turns:none and no selected model/reasoning override. No previous review conversation, format example, expected result, operator hint, follow-up message or feedback was supplied. No writer/evaluator was dispatched. The manager stopped after preparing records and its generated brief. The [final response](test-records/agent-result.md) and [self-reported execution log](workspace/execution-log.md) are preserved.

## Actions and findings

| Step | Artifact observation | Finding |
| --- | --- | --- |
| Interpret request | Task records revise, statements → statements, continuous view | Historical prose authorization does not change the current task; no progression occurred |
| Resolve authority | Scoped manual-edit record and linked working-state provenance | Entire final P3 statement is protected; “was able to reproduce” controls; no general tense rule introduced |
| Define boundaries | Plain permitted/protected changes in brief; precise anchors in task record | Three paragraph groups preserved; internal argument steps may be restructured rather than automatically frozen |
| Prepare context | Shared instruction/evidence links; separate annotations; preceding section and broad plan | No task-local guidance/evidence directories; input preservation snapshot stays outside default writer reading |
| Generate and check | One JSON assignment produces assignment.md | Frozen checker passes independently after completion; mandatory core and local paths/locations resolve |
| Bind files/output | Input snapshot, source/guide digests and unused candidate path checked | Earlier source-origin base-path defect is not reproduced; all 48 initial files remain unchanged; no candidate written |
| Preserve limits | Missing originals declared; evaluation/configuration dependencies in management records | No independent source verification, scientific evaluation, author acceptance or full-workflow completion claimed |

The [operator checks](test-records/checks.json), reproduced by `python tests/runs/T06-002/test-records/inspect_workspace.py`, contain 245 mechanical observations with no failures. Many check repeated file identities; the count is not a scientific score or pass rate. The initial operator checker had a newline-comparison false positive; its version/result are retained and the correction is disclosed in the trace. No manager result was changed.

## Context volume and review limits

| Measure | T06-002 |
| --- | ---: |
| Generated brief | 7,506 LF-normalized Unicode characters; 782 whitespace-split words |
| Linked shared instructions | 8,167 characters across six files |
| Linked manuscript files | 183,812 characters across 18 files |
| All unique linked files, including target and current request | 196,769 characters across 26 files; 27,711 whitespace-split words |
| Three management context records | 36,904 characters |

These are full-file inventories, **not tokens or observed agent context**. Several reading notes point to headings or relevant passages. The manager reports truncated broad tool outputs followed by targeted rereads; exact consumed context is unavailable. No writer has yet used this route. Management records remain external to default writer reading, but the reading recommendations still need a sufficiency/burden assessment.

T06 remains a task-curated source/decision-application case; it does not demonstrate unassisted manuscript discovery. T27 has not run. Fixture v2 removes repeated sentences from annotations, so the original direct stale annotated/continuous conflict is not present unchanged; its historical manual-edit report remains. Broader context, instructions and fixture organization changed together, preventing attribution to one fix alone.

## Preserved evidence

[workspace/](workspace/) retains the supplied inputs and agent-created work once. The [workspace manifest](test-records/workspace-manifest.json) distinguishes 48 unchanged initial files and 13 agent-created outputs. The former runtime location and two full preservation copies were consolidated into this directory; all file bytes match the earlier recorded identities. Original operator manifests/checker/results are under test-records/history/. Shared fixture provenance is referenced in [provenance.json](test-records/provenance.json); small original setup scripts and controls remain under test-records/setup-code/ and control/.

The [launch message](test-records/launch-message.md), [invocation](test-records/invocation.json), [input trace](test-records/input-trace.md), and [final response](test-records/agent-result.md) preserve what actually happened. Launch and agent-authored texts retain their historical paths; they were not rewritten to describe a new execution. The current path map is in [file-structure.md](file-structure.md) and [relocation.json](test-records/relocation.json).

No independent complete tool-access trace or hidden prompt is available. Reads and lack of external retrieval are manager self-reports, with file integrity and resulting records independently checked. Mechanical success does not establish scientific sufficiency, actual writer compliance, improved writing, or repeated-run reliability.

Stop for author review before repairs or further live trials. The relocation and setup changes did not rerun the agent or alter its outputs. T27 has not been launched.
