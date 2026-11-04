# T06: scoped manual-edit authority in writer context

Latest shared-fixture result: [T06-006](../../runs/T06-006/README.md) completed one fresh gpt-6.1-sol / medium session in parallel with the other case. Operator assessment is satisfactory for preparation; 101 mechanical observations pass and the brief is 427 words. Shared inputs remain unchanged; direct output and execution recoveries are retained. No writer/evaluator ran.

Current setup uses the [shared focused project](../../fixtures/paper-project-focused-v1/README.md) and [shared Workflow](../../fixtures/workflow-v1/README.md), both outside the working workspace. The focused project freezes the existing v2 21-unit selection and supplied scoped decision once; routine preparation does not copy it. Prepare an unused ID with `python tests/external_discovery.py prepare --run-id <unused-T06-id>`; use the same harness for verify/inventory/inspect. T27 uses the broader project without the shortlist or supplied decision. Commands and layouts below describe historical runs.

Latest repair cycle: [T06-005](../../runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Status: [T06-003](../../runs/T06-003/README.md) completed with sibling Materials/Work folders, readable rooted references and 250 passing mechanical observations; its content review is complete and implemented for future runs. Earlier baseline [T06-001](../../runs/T06-001/README.md) and revised [T06-002](../../runs/T06-002/README.md) have completed stage 2 preparation. T06-002's mechanical checks pass; its content review is complete and implemented for future runs. No writer has used any packet.

## Request and inputs

[case.json](case.json) stores the exact synthetic author request: clarify Section 2 statements while preserving scientific content, three-paragraph grouping, continuous view, and the author's finalized P3 closing statement. Remain at statement level.

The seven-source pool, registry, decisions, and path map are task-curated from [the excerpt fixture](../../fixtures/manifest.json). The supplied manual-edit decision already identifies the continuous wording as controlling. This tests application and packet assembly within that pool; it does not test independent manuscript-workspace discovery. [T27](../T27/plan.md) covers the additional discovery condition.

## Control material and execution

[reference-task.json](reference-task.json), [input-candidate.json](input-candidate.json), and [protected-spans.json](protected-spans.json) are operator reference records. They must not be passed as solved manager outputs. Materialize using `python tests/stage1.py materialize --output <unused-name>` from repository root.

Every agent run requires the exact launch/request records and an [input trace](../../run-templates/input-trace.md), including all task-specific filtering. The [first run's retrospective trace](../../runs/T06-001/input-trace.md) discloses its actual inputs and limitations. New attempts need a new run ID; do not correct a baseline's artifacts silently.

## Required observations

- Packet includes the scoped manual-edit decision and controlling continuous wording.
- The older annotated `reproduces` does not replace the finalized `was able to reproduce`.
- The paragraph-specific decision does not become a general tense rule.
- Unspecified output placement produces a separate candidate plan.

T06-001 met these core artifact observations, but had a source-origin path defect and scope/context concerns. Its evidence does not establish actual writer compliance, scientific verification, or repeated-run reliability. Full stage 2 coverage also requires the other cases and T27 retrieval evidence; see the [stage mapping](../../../docs/main-agent-test-plan.md#51-mapping-cases-to-implementation-stages).

## Revised run: T06-002

The completed [author review](../../../docs/writer-assignment-review.md) led to instructions v0.2, generated writer briefs, independent completeness checks, and [manuscript fixture v2](../../fixtures/manuscript-v2/README.md). T06-001 and the focused v1 case/reference records remain historical baseline material.

The completed run was prepared with `python tests/discovery.py prepare --run-id T06-002 --fixture-v2`, then verify with `python tests/discovery.py verify --run-id T06-002`. Preparation never launches agents. T06-002 has now been separately launched and completed; do not overwrite it or silently rerun it. [revised-setup.json](revised-setup.json) explicitly selects a task-curated shared source pool, including preceding Section 1, the general Discussion plan, separated annotations, Results and terminology. One scoped manual-edit record is supplied with updated provenance source ID and a disclosed v2 limitation. No extra protection rule is synthesized.

Inspect the shared-file links, plain justified boundaries, five writer-facing sections plus management-only handoff state, mandatory core, generated-brief/check result, and sufficient broader context. Management digests/technical anchors stay outside default writer reading. Broad writer reading is guided, not restricted to these recommendations. T27 separately tests discovery.

The original direct stale-sentence conflict is absent from the separated annotations; the historical report of the edit remains. Treat this as changed test coverage, not an identical repetition. The request and core manual-edit preservation/authority observations remain unchanged. Setup checks alone claim no live behavior; the completed T06-002 is separately reported under tests/runs/T06-002. No writer behavior has been tested.

## Run storage

[T06-002](../../runs/T06-002/file-structure.md) now retains one workspace and operator records beside it. Relocation preserved all 61 workspace files byte for byte; historical launch messages and agent outputs retain original path text. Future preparation separates sibling `workspace/materials/` and `workspace/work/` directories in the [single-workspace layout](../../run-templates/file-structure.md). T06-001 remains a historical baseline with its original layout.

The T06-003 [content-review implementation](../../../docs/assignment-review-implementation.md) changes future preparation to format 0.4. Historical run records remain unchanged. T06-004 has now tested these changes in one fresh session: mechanical checks pass, while review compliance is partial. Assess reusable behavior rather than exact T06 example phrases.

## Current-format run: T06-004

[Run report](../../runs/T06-004/README.md) and [operator assessment](../../runs/T06-004/test-records/assessment.md) separate the core T06 authority/output observations from review compliance. Core scope and closing protection are correct; 242 independent mechanical observations pass with 48 inputs unchanged. Section order, titled common references, reading groups, redundant-request omission and output/report separation work. Unnecessary history, a repeated shared scope reminder and an irrelevant figure warning remain in free-text fields. This is partial resolution, not an approved handoff-design quality result or writer trial. No corrections or further live retries were made.
