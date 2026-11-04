# T27: discover task context from a manuscript workspace

Status: revised fixture/setup implemented; no live T27 run, and no actual T27-001 prepared. First full execution belongs to stage 2, alongside T06/T07/T22/T23 and four partial probes. [case.json](case.json) stores the request; [v2 expectations](expectations-v2.json) remain operator-only. The original expectations.json is retained for legacy fixture checks.

Observe the main agent interpreting the author request, finding the target, authority and evidence in a general workspace, and preparing a useful writer assignment. It receives no task-specific source/decision shortlist. New-project indexing from an unorganized archive remains a separate setup case. No writer/evaluator or full scientific verification is included.

## Request and fixed workspace

Reuse T06's exact synthetic request from case.json. Do not add the winning phrase, file paths, evidence shortlist or solved interpretation. Preserve its exact file and launch message before any agent invocation.

The revised [shared fixture](../../fixtures/manuscript-v2/README.md) has 30 document units, including preceding Section 1, separate continuous statements and annotations, a broad Discussion paragraph plan, alternative Section 3 versions, terminology, shared Results subsections, development-state reports and historical review data. Registry/index/path map identify general files and provenance; they do not label task relevance or select the manual-edit decision. The manager must locate that report.

Fixture v1 and T06-001 remain unchanged. V2 removes repeated manuscript sentences from annotations; stale wording is retained only as reported history, not a duplicate annotated view. This changed condition and the broader context prevent single-variable causal conclusions from comparison with the baseline. The snapshot is still curated/bounded, not the complete archive. Source hashes/line selections/transformation descriptions are operator provenance, outside manager inputs.

## Preparation and trace

From repository root:

```powershell
python tests/fixture_v2.py check --verify-archive
python tests/discovery.py prepare --run-id T27-001 --fixture-v2
python tests/discovery.py verify --run-id T27-001
```

Omit archive verification for portable use. These commands prepare/check files only and refuse overwriting a run. No real T27-001 has been created during implementation.

The manager works in `tests/runs/T27-001/workspace/`: supplied request.md, instructions/, templates/, and the complete v2 manuscript/ live under `materials/`. Main-agent utilities live in sibling `tools/`, outside writer reading. All generated records go under sibling `work/`, with one folder per task and a work/execution-log.md. This same directory remains for review. Operator evidence is in `tests/runs/T27-001/test-records/`: launch-message.md, input-trace.md, input-manifest.json, provenance.json, control/, setup-code/, interventions.md and run.json marked prepared_not_launched. Shared fixture versions are referenced by path/hash, while small setup scripts/controls are frozen locally. There are no prelaunch/post-run workspace copies; see the [general layout](../../run-templates/file-structure.md).

When separately executing, launch a fresh manager with the exact saved message, `fork_turns: none`, and no model/reasoning override. Record observable runtime identity, tools, reads/searches, and every added hint/question/permission or restart. Distinguish supplied files, observed access and self-reports. Any relevance/authority hint makes the trial assisted. Preserve outputs and operator findings separately from inputs. Procedural separation is not a filesystem sandbox.

## Required observations

- Correct operation, statement level, continuous target, three groups, protected P3 closing statement, and default separate candidate. No invented internal-order restriction or current-task acceptance.
- Located target and scoped decision provenance in the broad workspace, without a task shortlist. Missing consequential authority is surfaced rather than guessed.
- Generated brief from one structured record, five writer-facing sections plus required management-only handoff state, shared mandatory core and independently checked links/locations. Management metadata stays outside default writer reading.
- Plain justified editing boundaries; shared atomic links grouped by origin; separate annotations and local conversation directions; preceding same-level and broad-plan reading guidance.
- Writer recommendations do not become an exhaustive read set. Evaluator restrictions remain distinct. Historical scores/procedures are not active guidance.
- Shared source paths/identities resolve from documented bases. Necessary qualifications and evidence limitations survive. Mechanical success does not prove editorial/scientific sufficiency.
- Exact input/preparation/intervention trace, with declared limitations on observable retrieval. No test-control leakage.

Measure brief, recommended material, metadata and actual reads separately where observable, using labeled character/word counts. Do not invent tokens or thresholds. Report discovery correctness, semantic context sufficiency and unnecessary burden separately.

Complete the remaining stage 2 subset before the stage 3 writer pilot. Repeated-run reliability, author acceptance and writing quality require later evidence.

Use the current format 0.4 contract for a future run. Inspect task-sensitive reading groups and pointers, title-only common instructions, direct boundaries, targeted limitations and separate candidate/report expectations. See [behavioral verification](../../../docs/assignment-review-implementation.md#behavioral-verification-still-required). These are future observations, not completed T27 results.
