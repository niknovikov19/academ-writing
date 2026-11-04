# Testing workspace

Latest repair cycle: [T06-005](runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Cases define reusable scenarios; each run records a particular attempt. [T06-001](runs/T06-001/README.md) is the original baseline; [T06-002](runs/T06-002/README.md) has completed revised preparation and awaits author review. T06-003 content review is complete and implemented in assignment format 0.4; T06-004 has now run with 242 passing mechanical observations and partial semantic resolution. No writer/evaluator trial or T27 trial has run.

## One workspace per experiment

Use the [general directory layout](run-templates/file-structure.md). Every new run has workspace/ for the tested agent and test-records/ for the operator. The same workspace remains after execution; input identities and output inventories record what changed. Shared fixture versions are referenced rather than duplicated under each run's setup records.

New runs put writing inputs under `workspace/materials/`, main-agent utilities under sibling `workspace/tools/`, and generated files under sibling `workspace/work/`. Tool files are frozen in the input manifest but are outside writer reading. A writer declares Materials as the former and Work as its task folder under the latter.

For the latest current-format trial, see [T06-004](runs/T06-004/README.md) and its [operator assessment](runs/T06-004/test-records/assessment.md). For the preceding completed example, see [T06-003](runs/T06-003/README.md) and its [directory map](runs/T06-003/file-structure.md). Its 250 mechanical observations pass; 48 inputs remain unchanged. For the earlier completed example, see [T06-002 directory map](runs/T06-002/file-structure.md). Its former runtime and before/after copies were consolidated, with all 61 workspace file contents unchanged. Exact launch/agent texts still record historical paths; the relocation record explains current locations.

| Location | Purpose |
| --- | --- |
| [cases/](cases/README.md) | Scenario plans, structured cases and operator expectations |
| fixtures/ | Shared, versioned portable sources and provenance |
| runs/&lt;run-id&gt;/workspace/ | Sibling materials/, tools/ and work/, preserved once |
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

For a future T27 preparation, when ready:

```powershell
python tests/discovery.py prepare --run-id T27-001 --fixture-v2
python tests/discovery.py verify --run-id T27-001
```

Preparation refuses existing run IDs and does not launch agents. It saves launch-message.md and input-trace.md under test-records/. After a separately authorized fresh session, record the invocation/result and run inventory/verify as described in the general layout. No T27-001 has been created by the layout changes.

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
