# T27: discover task context from a manuscript workspace

Latest shared-fixture result: [T27-006](../../runs/T27-006/README.md) completed one fresh gpt-6.1-sol / medium session in parallel with the other case. Operator assessment is satisfactory for preparation; 97 mechanical observations pass and the brief is 418 words. Shared inputs remain unchanged; direct output and execution recoveries are retained. No writer/evaluator ran.

Current setup: `external-project-v2` references both manuscript Materials and a versioned Workflow outside the working workspace. Workflow fixture v1 contains instructions 0.7, templates and utilities; assignments remain format 0.5 with an absolute Workflow root supported. Prepare uses the selected frozen Workflow, not current repository instruction files. Setup/trace pin both collections. Use `python tests/external_discovery.py prepare --run-id <unused-T27-id>`; select a different immutable version with --workflow-fixture. T27-006 completed the first trial of this layout in parallel with T06-006 under gpt-6.1-sol / medium. T27-002 through T27-005 and their local Workflow copies remain historical evidence. See the [layout contract](../../run-templates/file-structure.md).


Additional configuration trial: [T27-005](../../runs/T27-005/README.md) completed one fresh **gpt-6.1-sol / medium** session with the same supplied bytes as high-reasoning T27-004. Operator assessment is satisfactory against the same preparation criteria; all 101 mechanical observations pass and the brief is 418 words. Direct output is retained, including truncated reads and corrected path/Python-version errors. No writer/evaluator or automatic repair/rerun. One trial per setting does not establish comparative reliability or superiority.


Latest result: [T27-004](../../runs/T27-004/README.md) is satisfactory against the stricter external-project preparation criteria. All 109 mechanical observations pass; all 34 shared project files and 22 supplied local files are unchanged. T27-002 and T27-003 remain preserved partial attempts. Direct visible runtime output is monitored/preserved alongside artifacts; see the latest assessment and direct-output evidence. The repair loop is closed. No writer/evaluator ran. Current main-agent instructions are 0.6.2; assignment format 0.5.


Current variant: external paper project, assignment format 0.5 and preparation instructions 0.6. [T27-002](../../runs/T27-002/README.md) is the first external trial; its assessment records two management preservation failures despite improved recommendations. T27-003 tests corrected instructions 0.6.1; its run record gives actual lifecycle/outcome. The source collection lives at tests/fixtures/paper-project-v1/project, outside every run workspace. Reusable Workflow instructions/templates and utilities are frozen separately inside workspace; generated files go under work/. A shared-project hash manifest and all test controls stay operator-only. Current setup/verification/inspection: `python tests/external_discovery.py prepare|verify|inventory|inspect --run-id <unused-or-existing-id>` (prepare requires unused ID). No command dispatches agents.

The source-selection criterion is stricter after author review of T27-001: optional references must earn their place through a concrete need in the current task. Extraction/provenance inventories belong with management; relevant limitations accompany affected sources. Broader manuscript context remains valuable and accessible. See T27-002/test-records/assessment-plan.md for prelaunch observations. A repair creates a new immutable run, with no feedback to the already tested manager.

## Earlier internal-materials variant


Status: T27-001 completed one fresh stage 2 session; the [operator assessment](../../runs/T27-001/test-records/assessment.md) is satisfactory for this discovery/preparation trial. All 235 mechanical observations pass; no hints or live rerun. Its [run record](../../runs/T27-001/test-records/run.json) records the outcome and its [assessment plan](../../runs/T27-001/test-records/assessment-plan.md) was saved before launch. Stage 2 also includes T06/T07/T22/T23 and four partial probes. [case.json](case.json) stores the request; [v2 expectations](expectations-v2.json) remain operator-only. The original expectations.json is retained for legacy fixture checks.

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

Omit archive verification for portable use. These commands document T27-001 preparation; they refuse overwriting that existing run. Use a new unused ID for any future attempt. Preparation/checking never launches agents.

The manager works in `tests/runs/T27-001/workspace/`: supplied request.md, instructions/, templates/, and the complete v2 manuscript/ live under `materials/`. Main-agent utilities live in sibling `tools/`, outside writer reading. All generated records go under sibling `work/`, with one folder per task and a work/execution-log.md. This same directory remains for review. Operator evidence is in `tests/runs/T27-001/test-records/`: launch-message.md, input-trace.md, input-manifest.json, provenance.json, control/, setup-code/, interventions.md and run.json. Setup initially marks run.json prepared_not_launched; the operator updates its actual lifecycle state. Shared fixture versions are referenced by path/hash, while small setup scripts/controls are frozen locally. There are no prelaunch/post-run workspace copies; see the [general layout](../../run-templates/file-structure.md).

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

Use the current format 0.4 contract. Inspect task-sensitive reading groups and pointers, title-only common instructions, direct boundaries, targeted limitations and separate candidate/report expectations. See [behavioral verification](../../../docs/assignment-review-implementation.md#behavioral-verification-still-required). These define observations to assess, not an automatic pass.

After inventory, run `python tests/inspect_t06.py --run-id T27-001`. This reusable operator inspector retains its legacy filename, accepts T06/T27, checks preparation artifacts and adds T27 input-pool/authority-availability observations. Discovery quality and context sufficiency require the separate semantic assessment.
