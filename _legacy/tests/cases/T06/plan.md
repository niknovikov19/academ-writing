# T06: scoped manual-edit authority in writer context

Latest result: [T06-006](../../runs/T06-006/test-records/assessment.md) is satisfactory for preparation, with 101 passing mechanical observations and a 427-word brief. It used a fresh **gpt-6.1-sol / medium** session and shared external manuscript/Workflow fixtures. No writer or evaluator ran. Overall stage coverage is tracked in the [implementation plan](../../../docs/main-agent-implementation-plan.md#current-status).

## Request and current inputs

[case.json](case.json) stores the exact synthetic author request: clarify Section 2 statements while preserving scientific content, three-paragraph grouping, continuous view and the author's finalized P3 closing statement. Remain at statement level; unspecified output placement means a separate candidate.

Current setup uses the [focused project](../../fixtures/paper-project-focused-v1/README.md): 21 v2-derived document units and a supplied scoped manual-edit decision selected according to [revised-setup.json](revised-setup.json). It provides preceding Section 1, a broad Discussion plan, separate annotations, Results and terminology. Selection and provenance are frozen once in the fixture manifest. T06-006 retains [Workflow v1](../../fixtures/workflow-v1/README.md); new setup defaults to [Workflow v2](../../fixtures/workflow-v2/README.md), shared outside the working workspace. Earlier verdicts are not evidence for an unrun version.

This is explicitly task-curated input. T06 tests authority application and assignment preparation within that pool; [T27](../T27/plan.md) separately tests independent context discovery without the shortlist or supplied decision. No shared scientific guidance should be copied into run-local writer materials.

## Preparation and evidence

Use `python tests/external_discovery.py prepare --run-id <unused-T06-id>` from repository root, then verify with the same harness. Setup freezes the exact launch/request and file identities without dispatching an agent. After a separately authorized session, retain direct output, inventory, verify and inspect. See the [testing guide](../../README.md) and [directory contract](../../run-templates/file-structure.md).

[reference-task.json](reference-task.json), [input-candidate.json](input-candidate.json), [protected-spans.json](protected-spans.json) and expected outcomes are operator controls. Do not pass them as solved manager outputs. Each run needs an [input trace](../../run-templates/input-trace.md), including the curated filtering and supplied decision. Use a new ID for any retry; preserve tested outputs rather than correcting them afterward.

## Required observations

- The task remains a statement-level revision of the designated continuous text, with the three groups retained and a separate candidate planned.
- The assignment preserves the controlling P3 closing wording, **was able to reproduce**, using the scoped manual-edit decision. It does not substitute historical **reproduces** wording or create a general tense rule.
- Boundaries are plain, justified and limited to the request; no invented internal-order restriction or current-task acceptance appears.
- Shared atomic instructions and sufficient manuscript context are linked by origin. Annotations remain separate from the target; the writer brief omits management metadata and unnecessary history.
- Structured/generated assignment, exact input snapshot, source identities, decision provenance and independent handoff checks agree. Mechanical validity does not prove scientific adequacy or actual writer behavior.

The original v1 fixture placed stale repeated text in an annotated view. V2-derived fixtures remove that duplicate, leaving the historical report of the manual edit. Current trials therefore do not repeat the original direct text conflict unchanged. Source-pool and instruction changes also prevent single-fix causal conclusions.

## Historical attempts

| Runs | Role in development |
| --- | --- |
| [T06-001](../../runs/T06-001/README.md) | Baseline with a seven-source curated pool; core authority/output observations held, but author review found path, scope and context problems. Its [input trace](../../runs/T06-001/input-trace.md) is retrospective. |
| [T06-002](../../runs/T06-002/README.md), [T06-003](../../runs/T06-003/README.md) | Revised v2 preparation and completed author reviews; generated briefs and rooted paths. T06-002 relocation preserved all 61 workspace files; T06-003 retained its actual tools-under-Materials layout. |
| [T06-004](../../runs/T06-004/README.md) | Mechanical checks passed; semantic review remained partial because of unnecessary history, repeated common guidance and an irrelevant warning. |
| [T06-005](../../runs/T06-005/README.md) | Satisfactory repair of those content/presentation issues. |
| [T06-006](../../runs/T06-006/README.md) | Satisfactory confirmation using shared external Materials and Workflow. |

Earlier commands, formats and source selections remain documented in those run records. Fixture checks and historical reference records are not new live results. Actual writer compliance, scientific verification and repeated-run reliability remain untested.
