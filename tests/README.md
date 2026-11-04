# Testing workspace

Current T06/T27 setup uses [shared Workflow fixture v1](fixtures/workflow-v1/README.md) outside the working workspace, alongside external manuscript Materials. T06 selects the [focused project](fixtures/paper-project-focused-v1/README.md); T27 selects the [broader project](fixtures/paper-project-v1/README.md). Instructions, templates and utilities are reused in place. Each run pins all shared file identities; its workspace initially contains only request.md and empty work/. Setup never refreshes a fixture or copies shared files. See the [directory contract](run-templates/file-structure.md). [T06-006](runs/T06-006/README.md) and [T27-006](runs/T27-006/README.md) completed the first parallel trials of this layout using **gpt-6.1-sol / medium**. Both assessments are satisfactory; 101/97 mechanical observations and all 48 unit/setup/export tests pass. Both fixtures remain unchanged and no input copies reappeared. T06 corrected path/CWD errors; both had truncated broad reads followed by focused retrieval. No writer/evaluator ran. Historical runs remain unchanged.


Additional configuration trial: [T27-005](runs/T27-005/README.md) completed one fresh **gpt-6.1-sol / medium** session with the same supplied bytes as high-reasoning T27-004. Operator assessment is satisfactory against the same preparation criteria; all 101 mechanical observations pass and the brief is 418 words. Direct output is retained, including truncated reads and corrected path/Python-version errors. No writer/evaluator or automatic repair/rerun. One trial per setting does not establish comparative reliability or superiority.


Current result: [T27-004](runs/T27-004/README.md) is satisfactory for external-project discovery/preparation after the preserved T27-002/003 partial attempts. The loop is closed: source-administration recommendations are absent, actual selection matches preparation.md, external sources stay shared, and the recovery snapshot/request bindings pass. All 109 mechanical observations and 45 unit/setup/export tests pass. Main-agent instructions are 0.6.2 and assignment format is 0.5. Visible messages/tool calls/results were monitored and preserved; truncated read batches and one recovered Python-version error remain efficiency observations. No writer/evaluator ran; reliability and writer usability remain untested.


External-project regression: [T27-002](runs/T27-002/README.md) improved writer recommendations but failed retained-input-snapshot and exact-request checks. Its frozen inputs also contained old layout prose. Main-agent instructions 0.6.1 clarify the snapshot exception and remove that contradiction. [T27-003](runs/T27-003/README.md) was the second partial attempt; T27-004 is the satisfactory confirmation. Historical attempts remain unchanged.


Current T27 setup uses a [dedicated external paper project](fixtures/paper-project-v1/README.md), format 0.5 and instructions 0.6. Materials remains outside the working workspace; Workflow and generated Work are separate. [Layout](run-templates/file-structure.md), [case plan](cases/T27/plan.md), and [T27-002](runs/T27-002/README.md) describe the new variant. Use `python tests/external_discovery.py prepare --run-id <unused-T27-id>`, followed by verify; inventory/inspect follow an authorized live session. Setup never dispatches. The stricter assessment requires useful optional references, not merely resolvable links. Earlier runs and their commands remain historical evidence below.


Latest discovery result: [T27-001](runs/T27-001/README.md) completed one unassisted main-agent session with the full 30-unit indexed fixture and no task-specific decision list. [Operator assessment](runs/T27-001/test-records/assessment.md): satisfactory for this trial; 235 mechanical observations pass, 56 inputs are unchanged, and the brief is 445 words. A broad truncated read required focused recovery. No writer/evaluator ran; reliability and actual writer usability remain untested. Inspect with `python tests/inspect_t06.py --run-id T27-001` (legacy inspector filename, shared T06/T27 support).

Latest repair cycle: [T06-005](runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Cases define reusable scenarios; each run records a particular attempt. [T06-001](runs/T06-001/README.md) is the original baseline; [T06-002](runs/T06-002/README.md) has completed revised preparation and awaits author review. T06-003 content review is complete and implemented in assignment format 0.4; T06-004 has now run with 242 passing mechanical observations and partial semantic resolution. T27-001 subsequently completed; see the latest discovery result below. No writer/evaluator trial has run.

## One workspace per experiment

Use the [general directory layout](run-templates/file-structure.md). Every new run has workspace/ for the tested agent and test-records/ for the operator. The same workspace remains after execution; input identities and output inventories record what changed. Shared fixture versions are referenced rather than duplicated under each run's setup records.

Current external-project runs put only request.md and generated work/ inside workspace. Materials and Workflow are independent shared roots outside it. Earlier internal-materials runs retain sibling materials/, tools/ and work/ directories as tested. Tool files are pinned in the input manifest and stay outside writer reading.

For the latest discovery trial, see [T27-001](runs/T27-001/README.md). The latest T06 repair result is [T06-005](runs/T06-005/README.md). The earlier partially resolved [T06-004](runs/T06-004/README.md) retains its [operator assessment](runs/T06-004/test-records/assessment.md). For the preceding completed example, see [T06-003](runs/T06-003/README.md) and its [directory map](runs/T06-003/file-structure.md). Its 250 mechanical observations pass; 48 inputs remain unchanged. For the earlier completed example, see [T06-002 directory map](runs/T06-002/file-structure.md). Its former runtime and before/after copies were consolidated, with all 61 workspace file contents unchanged. Exact launch/agent texts still record historical paths; the relocation record explains current locations.

| Location | Purpose |
| --- | --- |
| [cases/](cases/README.md) | Scenario plans, structured cases and operator expectations |
| fixtures/ | Shared, versioned portable sources and provenance |
| runs/&lt;run-id&gt;/workspace/ | Request and generated work, preserved once; historical layouts retain supplied local files |
| runs/&lt;run-id&gt;/test-records/ | Exact request/launch trace, controls, identities, invocation and operator findings |
| [run-templates/](run-templates/file-structure.md) | General layout and mandatory [input-trace content](run-templates/input-trace.md) |
| .workspaces/ | Ignored disposable unit-test and legacy fixture workspaces; not the location for new live runs |

## Revised stage 2 setup

[Fixture v2](fixtures/manuscript-v2/README.md) provides separated statements/annotations, preceding Section 1 and a broad Discussion plan, shared Results subsections, coherent terminology and pinned provenance. [Preparation instructions v0.5](../instructions/README.md) use linked atomic guidance and guided broad writer reading.

```powershell
python tests/fixture_v2.py check --verify-archive
python -m unittest discover -s tests -p 'test_*.py' -v
python tools/assignment.py build examples/writer-assignment/writer-assignment.json --workspace .
python tools/assignment.py check examples/writer-assignment/writer-assignment.json --workspace .
```

Python 3.8+, standard library only. Omit archive verification for portable fixture checks. The [format example](../examples/writer-assignment/README.md) is demonstration data, not an agent trial.

T27-001 preparation and verification (preparation now refuses this existing ID):

```powershell
python tests/discovery.py prepare --run-id T27-001 --fixture-v2
python tests/discovery.py verify --run-id T27-001
```

Preparation refuses existing run IDs and does not launch agents. It saves launch-message.md and input-trace.md under test-records/. After a separately authorized fresh session, record the invocation/result and run inventory/verify as described in the general layout. T27-001 now exists and is complete; use an unused ID for any future preparation.

T06-003 is complete. Inspect it with:

```powershell
python tests/discovery.py verify --run-id T06-003
python tests/inspect_t06.py --run-id T06-003
```

T06-002 is also preserved. Inspect it with:

```powershell
python tests/discovery.py verify --run-id T06-002
python tests/runs/T06-002/test-records/inspect_workspace.py
```

Revised T06 uses [an explicit task-curated pool](cases/T06/revised-setup.json) and one scoped manual-edit decision. T27 uses the full general v2 workspace without a task shortlist. Preserve the distinction and every operator intervention; see [trace requirements](../docs/main-agent-test-plan.md#71-mandatory-input-trace-for-every-run).

## Legacy sources and verification limits

The original focused T01/T06 sources and discovery v1 fixture remain unchanged:

```powershell
python tests/stage1.py check --verify-archive
python tests/stage1.py materialize --output unused-legacy-review
python tests/discovery.py check --verify-archive
```

stage1.py materializes historical focused fixtures for setup checks; these ignored directories are not permanent live-run storage. Discovery commands without --fixture-v2 use v1 sources and the current single-workspace run layout.

Canonical text identity is SHA-256 of UTF-8 with CRLF/CR normalized to LF, preserving other characters and final newlines. Raw original hashes are separate. Fixture, assignment and run-layout checks establish identity/structure, not scientific adequacy, authority, actual access, writer compliance, reliability or prose quality. Full archives, PDFs and disposable workspaces remain local/ignored. The stage 3 writer pilot and substantive evaluation inventory remain future work.

The [assignment-review implementation](../docs/assignment-review-implementation.md) records mechanical enforcement and semantic probes still awaiting live preparation trials. Do not count the regenerated example or contract checks as a new T06/T27 pass. Existing run records remain unchanged.

Inspect the latest mechanical records with `python tests/discovery.py verify --run-id T06-004` and `python tests/inspect_t06.py --run-id T06-004`. The second command writes operator checks only. Semantic findings are in the separate assessment; 242 checks passing does not override its partial-resolution verdict.

Runtime capture: tests/capture_agent_output.py exports visible commentary/final messages and tool calls/results from an explicitly identified local session, with identity/hash provenance. It excludes hidden reasoning and runtime instruction context. See T27-004/test-records/direct-output.md and runtime-observations.md. Capture never dispatches or steers an agent.
