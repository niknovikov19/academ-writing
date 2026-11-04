# T27: discover task context from a manuscript workspace

Latest result: [T27-006](../../runs/T27-006/test-records/assessment.md) is satisfactory for independent discovery/preparation, with 97 passing mechanical observations and a 418-word brief. It used a fresh **gpt-6.1-sol / medium** session in parallel with T06-006. Shared inputs remained unchanged; no writer or evaluator ran. Overall stage coverage is tracked in the [implementation plan](../../../docs/main-agent-implementation-plan.md#current-status).

## Request and current inputs

[case.json](case.json) reuses T06's exact synthetic author request. Do not add the controlling phrase, target path, evidence shortlist or solved interpretation to the launch. The manager must find the relevant text, authority and sources.

Current setup uses the [broader paper project](../../fixtures/paper-project-v1/README.md): 30 v2-derived document units plus general index/registry/state files, with several sections, alternative versions, terminology, Results, development state and historical reviews. No task-specific source shortlist or selected decision list is supplied. The project remains a curated indexed snapshot, not an unorganized full archive; new-project initialization is separate work.

T27-006 retains [Workflow v1](../../fixtures/workflow-v1/README.md); new setup defaults to [Workflow v2](../../fixtures/workflow-v2/README.md). Manuscript Materials and Workflow are shared independent roots outside the working workspace. The workspace starts with request.md and empty work/; the manifest pins every supplied file, including unread files. Preparation uses the selected frozen Workflow rather than current repository instructions; earlier verdicts are not evidence for an unrun version.

## Preparation and trace

Use `python tests/external_discovery.py prepare --run-id <unused-T27-id>` from repository root, then verify with the same harness. Select a different immutable Workflow version with `--workflow-fixture` when needed. Setup never refreshes shared inputs or dispatches agents. See the [testing guide](../../README.md) and [directory contract](../../run-templates/file-structure.md) for execution, inventory and inspection.

Before any session, save the exact request/launch, input identities and operator assessment plan. [expectations-v2.json](expectations-v2.json), manifests, source-selection expectations and other operator controls stay outside supplied roots. The original expectations.json is retained for legacy fixture checks.

Launch a fresh manager with the exact saved message and no inherited history when a live trial is authorized. Record the requested and observed model/reasoning settings. Preserve every later hint, question, answer, permission change or restart; a hint supplying relevance or authority makes the discovery trial assisted. Retain visible messages/tool calls/results as well as files, distinguishing observed reads from self-reports. Do not feed operator monitoring findings back into an unassisted session.

## Required observations

- Correct operation, statement level, continuous target, three groups, protected P3 closing and default separate candidate; no invented internal-order restriction or current-task acceptance.
- Target, applicable authority and evidence discovered in the broad source pool without a supplied task shortlist. Consequential unresolved authority is surfaced rather than guessed.
- One structured assignment generates the readable brief in the required order. Mandatory common links, management issue state, source identities and plain boundaries are independently checked.
- Shared atomic links are grouped by origin; annotations are separate from the target; recommendations include suitable preceding/broad context. Writer guidance is not an access whitelist; evaluator restrictions remain distinct.
- Every optional recommendation serves a concrete need in the current task. Source-administration/extraction inventories and historical review procedures/scores stay out of default writer reading. Useful limitations accompany the affected source. Broader manuscript context remains accessible.
- Source paths resolve from declared Materials/Workflow/Work roots. The exact request and recovery snapshot are preserved, while preparation.md accurately describes the actual brief and selected sources.
- Exact preparation/intervention trace and direct-output coverage limits are recorded. No test-control leakage, unreported assistance or invented scientific verification.

Measure brief length, linked-file volume and observed reads separately using labeled units. Do not infer consumed tokens or editorial sufficiency from file totals. A successful preparation is not evidence of writer usability, scientific truth, author acceptance or repeated-run reliability. The [semantic probes](../../../docs/assignment-review-implementation.md#behavioral-verification-still-required) identify further variants to select before execution.

## Historical attempts

| Runs | Role in development |
| --- | --- |
| [T27-001](../../runs/T27-001/README.md) | Initial discovery from internal v2 materials. The recorded operator verdict was satisfactory; later author review found optional-reading assessment too permissive. |
| [T27-002](../../runs/T27-002/README.md) | First external manuscript trial; snapshot/request preservation failed despite improved recommendations. |
| [T27-003](../../runs/T27-003/README.md) | Partial repair: irrelevant source-administration reading and preparation/brief mismatch remained. |
| [T27-004](../../runs/T27-004/README.md) | Satisfactory external manuscript repair, with direct output monitored and retained. |
| [T27-005](../../runs/T27-005/README.md) | Satisfactory Sol 6.1 / medium trial using the same supplied bytes as high-reasoning 004; no comparative reliability claim. |
| [T27-006](../../runs/T27-006/README.md) | Satisfactory trial with both manuscript and Workflow shared outside the working workspace. |

Each earlier run retains its actual layout, commands, frozen tools and assessment. V2-derived fixtures remove the original duplicate stale annotated sentence while retaining the reported scoped manual edit; this differs from the original direct text conflict. Repairs use new immutable runs, never edited historical outputs.
