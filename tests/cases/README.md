# Case definitions

Each implemented case directory has a readable `plan.md` plus `case.json` for structured setup. Fixture kinds may need different JSON fields; do not force discovery cases into a pre-solved target/source-list schema. Reference records and `expectations.json` are operator control material, not actual manager output or automatic agent input.

| Case | Fixture kind | Implementation and execution status |
| --- | --- | --- |
| [T01](T01/plan.md) | `focused_excerpt` | Fixture implemented; stage 2 partial probe/stage 3 full writer case not yet run |
| [T06](T06/plan.md) | `focused_excerpt` | T06-001 baseline/review complete; T06-002 preparation complete; T06-003 fresh rerun complete with sibling Materials/Work; T06-003 review implemented; T06-004 has 242 passing mechanical observations but partial semantic resolution |
| [T27](T27/plan.md) | `manuscript_discovery` | V2 broad shared fixture and traced run preparation implemented; no live manager run |

T02–T05 and T07–T26 remain case designs in the [master matrix](../../docs/main-agent-test-plan.md#5-management-case-matrix); individual fixtures are not yet implemented. Do not infer implementation or a passing result from a test ID alone.

Actual execution evidence belongs under `tests/runs/<run-id>/`: the agent reads workspace/materials/ and writes sibling workspace/work/, while test-records/ holds operator evidence. The same workspace remains after execution; see the [layout](../run-templates/file-structure.md). A run directory may be created before launch to freeze inputs: its status must then be `prepared_not_launched`, with zero live executions. Completed runs preserve exact inputs, interventions, outputs, and findings. Repetitions use new IDs. The distinction is case definition versus a particular attempt, including its prelaunch state.

`tests/stage1.py` explicitly selects focused-excerpt cases. `tests/discovery.py` handles legacy T27 setup and, with `--fixture-v2`, revised task-curated T06 or general-workspace T27 setup. Both are fixture/evidence utilities; neither starts agents or evaluates manuscript quality.
