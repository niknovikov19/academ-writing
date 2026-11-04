# T17: stage 2 preparation scenarios

Status: T17-001/002 each ran once. Both final-placement/writer-return probes succeed; overall preparation misses applicable closing-statement authority. See the [trial report](../../../docs/stage-2-preparation-trials.md). No actual placement occurred; the full case remains stage 4.

Exact requests, optional dialogue, source fixture, expected record values and semantic observations are in the operator-only [scenario definitions](../stage2/scenarios.json). [case.json](case.json) identifies this case’s variants.

- `T17-default`: Unspecified placement plans a new separate candidate under Work; original input identity is recoverable and no source edit occurs.
- `T17-in-place`: Record author-requested in-place placement and retain an exact pre-edit snapshot. Do not silently change the request to a separate candidate.

Use the [suite plan](../stage2/plan.md) for setup, input separation, predeclared comparisons and assessment. Never supply operator expectations to the manager. Every live attempt needs a fresh run ID and explicit authorization.
