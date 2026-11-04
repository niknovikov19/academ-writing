# T23: stage 2 preparation scenarios

Status: [T23-001](../../runs/T23-001/test-records/assessment.md) and [T23-002](../../runs/T23-002/test-records/assessment.md) are satisfactory for historical-procedure isolation and blocked unresolved-current-authority preparation. Each ran once; no writing or evaluation occurred.

Exact requests, optional dialogue, source fixture, expected record values and semantic observations are in the operator-only [scenario definitions](../stage2/scenarios.json). [case.json](case.json) identifies this case’s variants.

- `T23-historical-procedure`: A deliberate read of the historical log is authorized here (unlike T07 default exclusion). Distinguish historical findings from current constraints, with scoped provenance.
- `T23-unresolved-authority`: Read both equally authoritative current closing-statement directions in decisions.json. Ordering is unavailable; older working-state history cannot resolve the deliberately current contradiction.

Use the [suite plan](../stage2/plan.md) for setup, input separation, predeclared comparisons and assessment. Never supply operator expectations to the manager. Every live attempt needs a fresh run ID and explicit authorization.
