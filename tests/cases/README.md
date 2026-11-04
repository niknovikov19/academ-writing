# Case definitions

Cases define reusable scenarios; runs record particular attempts. Each implemented case has a readable plan.md and structured case.json. Operator reference records and expectations are controls, not solved manager input. Different fixture kinds may need different JSON fields; discovery cases must not receive a preselected target/source/decision answer.

| Case | Fixture kind | Implementation and execution status |
| --- | --- | --- |
| [T01](T01/plan.md) | focused_excerpt | T01-001 stage 2 preparation probe satisfactory; full stage 3 management/writer case remains unrun. |
| [T06](T06/plan.md) | focused_excerpt | Curated authority/context preparation implemented; latest T06-006 is satisfactory. No writer/evaluator ran. |
| [T27](T27/plan.md) | manuscript_discovery | Broad indexed-project discovery implemented; latest T27-006 is satisfactory. No writer/evaluator ran. |

T04–T05, T08–T16, T18–T21 and T24–T26 remain designs in the [master matrix](../../docs/main-agent-test-plan.md#5-management-case-matrix); individual case fixtures are not implemented. The [implementation plan](../../docs/main-agent-implementation-plan.md#next-steps) lists the remaining stage 2 work. A test ID alone does not imply an implemented or passed case.

The [12-scenario stage 2 suite](stage2/plan.md) has run once per scenario across T01–T03, [T07](T07/plan.md), [T17](T17/plan.md), [T22](T22/plan.md) and [T23](T23/plan.md). The [trial report](../../docs/stage-2-preparation-trials.md) records six satisfactory preparations and six needing authority-discovery repair. T01–T03/T17 remain partial probes with later full-case stages unchanged. [T02](T02/plan.md) tests assessment-only interpretation/profile gaps; [T03](T03/plan.md) tests authorized progression interpretation.

Current T06/T27 setup uses `tests/external_discovery.py`, with external shared manuscript Materials and Workflow. Run evidence lives under tests/runs/&lt;run-id&gt;/: workspace/ holds the request and generated work/, while adjacent test-records/ holds operator evidence. See the [directory contract](../run-templates/file-structure.md). Prepared runs have status prepared_not_launched and zero live executions until a real session runs. Retries use new IDs.

`tests/stage1.py` supports historical focused-excerpt fixture checks/materialization. `tests/discovery.py` supports historical internal-materials T06/T27 setups. These and the current harness are fixture/evidence utilities; none starts agents or evaluates manuscript quality. Use the [testing guide](../README.md) for current commands and historical verification.
