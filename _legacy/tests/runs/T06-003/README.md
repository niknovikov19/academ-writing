# T06-003: sibling folders and readable writer paths

The main agent completed one fresh preparation run. Independent inspection passed all 250 mechanical observations; all 48 supplied files are unchanged. The resulting writer brief uses separate Materials and Work roots without parent-directory navigation. **Author review is pending.** No writer or evaluator ran.

## Review these first

1. [Generated writer assignment](workspace/work/section2-clarity/contexts/writer-v1/assignment.md): assess path clarity, editing boundaries, and whether its reading recommendations are necessary. It is 732 whitespace-split words, compared with 782 in T06-002; it is still substantial.
2. [Structured assignment](workspace/work/section2-clarity/contexts/writer-v1/writer-assignment.json): the manager supplies this content; the assignment tool generates the Markdown from it.
3. [Preparation note](workspace/work/section2-clarity/preparation.md): source selection, authority, sufficiency judgment and dependencies. This is management context, outside default writer reading.
4. [Directory map](file-structure.md): which files are supplied inputs, manager outputs and operator evidence.

## What ran

The [exact author request](workspace/materials/request.md) and all 26 manuscript files are byte-identical to T06-002; [comparison.json](test-records/comparison.json) records their identities. T06 still uses a task-curated source pool and one preselected historical manual-edit decision, not an independent discovery setup. Fixture v2 removes the stale duplicated annotation sentence; the historical disagreement remains reported rather than reproduced directly.

The operator prepared and verified 48 inputs using `python tests/discovery.py prepare --run-id T06-003 --fixture-v2`, then launched /root/t06_003_manager with the exact saved [launch message](test-records/launch-message.md), fork_turns:none and no selected model/reasoning override. The request was read from materials/request.md. No prior conversation, example answer, control expectation, hint, follow-up or restart was supplied. See [input trace](test-records/input-trace.md), [input manifest](test-records/input-manifest.json) and [invocation](test-records/invocation.json).

The manager read instructions and manuscript context, resolved scope/authority, created task/input/context records, filled writer-assignment.json, generated assignment.md, and ran its mechanical check. Its [execution log](workspace/work/execution-log.md) reports a generated helper's Python compatibility failure, corrected within the same session. No supplied input was edited. The [exact final response](test-records/agent-result.md) is retained.

## Findings

- Materials is workspace/materials/; task Work is workspace/work/section2-clarity/. Neither contains the other. Writer references use `Materials:` for inputs and `Work:` for the planned output; management records use paths from the whole workspace. These bindings and the generated brief independently check.
- Same-level statement revision, continuous view and three-paragraph grouping are retained. The entire finalized P3 closing statement is protected, including ?was able to reproduce.? Internal ordering is not frozen wholesale, and the local decision is not turned into a general tense rule.
- Shared rules/evidence remain linked, with separate annotations, preceding Section 1 and a broader Discussion plan. There are no task-local guidance/source directories. The exact input snapshot is retained for management recovery.
- The separate candidate destination is planned but unwritten. Worker identities and execution counters remain unset/zero. Evaluation remains unconfigured; no profile or fixed revised candidate exists.
- The brief still gives an extensive reading route and source-availability explanations. Clearer paths alone do not establish a sufficient or economical writer context. This needs author review and a later writer trial.

The author subsequently questioned tools/ being inside Materials. This run used Materials to mean all supplied inputs, including the main agent's helper tool. A separate sibling tools/ directory has been suggested for future setup; it has not been implemented or retested. This completed workspace remains as actually tested.

## Measurements and limits

| Measure | T06-003 |
| --- | ---: |
| Brief | 6,437 LF-normalized characters; 732 whitespace-split words |
| Linked common instruction files | 8,167 characters across six files |
| Linked manuscript-context files | 142,391 characters across 19 files |
| All unique linked files, including target and request | 155,348 characters across 27 files; 21,986 whitespace-split words |
| Three management context records | 30,472 characters |
| Preserved workspace files | 48 unchanged inputs; 15 manager-created files |

These are full-file counts, not tokens or observed model context. Some reading was targeted and an initial batch was truncated. Access reports are the manager's own account; no complete independent read trace or hidden runtime prompt is available. Primary originals remain unavailable. Changes to instructions, paths and manager source selection occur together; this single run cannot establish causal improvement, reliability or academic quality.

Reproduce operator inspection from repository root:

```powershell
python tests/discovery.py verify --run-id T06-003
python tests/inspect_t06.py --run-id T06-003
```

[checks.json](test-records/checks.json) contains the 250 passing mechanical observations; many are file-identity checks, not scientific scores. [workspace-manifest.json](test-records/workspace-manifest.json) inventories the same retained workspace. No before/after workspace copies were made. Shared fixture identities and frozen small setup/control files are recorded in [provenance.json](test-records/provenance.json). T06-002 and T06-001 remain historical evidence.
