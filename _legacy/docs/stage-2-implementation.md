# Stage 2: task and context preparation

Preparation is implemented and trialled. The [corrected assessment of the 12-scenario batch](stage-2-assessment-correction.md) withdraws six unsupported failure verdicts. All runs are satisfactory within their preparation-only scope, including truthful blocked outcomes. Earlier T06-006/T27-006 evidence is retained. No writer or evaluator has run. The [three current plans](../README.md) direct further work.

## Current implementation

- [Preparation instructions 0.8](../instructions/README.md) interpret the request, recover relevant authority, select shared context and prepare management records. Manual invocation is required; repository routing is inactive.
- [Assignment format 0.6](../templates/README.md#structured-writer-assignment-and-generated-brief) and the [generator/checker](../tools/assignment.py) produce one readable brief from one structured record. The fixed order is target, requested work, boundaries, output, then instructions/context. Common instructions have titles and links; manuscript references have short pointers in Start here and Consult as needed.
- Boundaries require an author/source basis and plain wording. Shared atomic instructions remain linked in place. Manuscript annotations stay separate from target text; genuine conversation-local directions retain their origin. Avoid redundant requests, shared rules, boundary history and irrelevant source warnings.
- Required management issue state stays outside the default writer brief; declared blocking issues prevent successful handoff checks. The checker does not independently detect or settle scientific problems.
- Writers receive guided broad reading, including preceding same-level text and a broad plan where relevant. Recommendations are not an access whitelist. Evaluator retrieval retains its separate explicit-source policy; actual worker behavior is later-stage work.
- Candidate manuscript text and the writer's consulted-source/consequential-notes report have separate destinations. Stage 2 checks the plan, without creating a candidate or dispatching a worker.
- [External-project-v2 setup](../tests/run-templates/file-structure.md) reads shared Materials and Workflow in place. T06/T27 workspaces initially contain request.md and empty work/; the new dialogue variant also supplies a pinned dialogue.md. One exact target snapshot under generated Work supports management recovery; the writer reads the shared target.
- [Workflow v2](../tests/fixtures/workflow-v2/README.md) freezes the current 0.8 preparation instructions and 0.6 assignment contract. Historical T06/T27 runs retain [Workflow v1](../tests/fixtures/workflow-v1/README.md), the focused/general projects and their recorded layouts. The new scenarios use the versioned stage-2/conflict manuscript pools. Preparation pins shared inputs and never refreshes a fixture from repository files.

## Latest evidence

The latest [12 trials](stage-2-preparation-trials.md) each ran once using fresh **gpt-6.1-sol / medium** sessions in parallel batches. No workflow changes, hints, live retries or worker dispatch occurred. The six claimed sentence-preservation failures were assessment errors: the affected requests did not impose that restriction. Their corrected verdicts are satisfactory preparation. Both T17 placement branches work, and evidence/authority conflicts block handoff correctly. One panel criterion needs wording clarification. Direct-output assessment also finds excessive bulk reads/truncation and recovered tool errors. All supplied/shared identities remain unchanged. Infrastructure verification passes **56 tests**.

Earlier T06/T27 evidence below used Workflow v1. Verification at that implementation passed 48 unit/setup/export tests. These results are preserved, not silently regraded as trials of v2:

| Run | Operator assessment | Mechanical observations | Brief | Direct-output findings |
| --- | --- | --- | --- | --- |
| [T06-006](../tests/runs/T06-006/test-records/assessment.md) | Satisfactory for curated preparation | 101 passing | 427 words | Recovered source-path and working-directory errors; broad reads were truncated and followed by focused retrieval. |
| [T27-006](../tests/runs/T27-006/test-records/assessment.md) | Satisfactory for independent discovery/preparation | 97 passing | 418 words | Authority discovered from the broad indexed project; truncated broad reads followed by focused retrieval. |

Both briefs retain the scoped closing-statement protection without inventing a general tense rule or freezing internal order. Shared instructions and manuscript context are linked from the declared roots. Recommended reading omits source-administration/history clutter, and preparation explanations match the actual briefs. T06 and T27 recommend the same nine manuscript files, with different reading priorities. Their different source-pool curation prevents a controlled comparison of discovery effort.

Word counts describe briefs; linked full-file volume is not consumed model context. Mechanical totals vary with run artifacts and are not quality scores. Direct output records visible messages and tool calls/results, with truncation/coverage limits; it is not a complete filesystem audit.

## Earlier evidence and design changes

Historical inputs, outputs, verdicts and layouts remain in each run directory. This summary supersedes earlier descriptions of them as current setup.

| Runs | Contribution and limitations |
| --- | --- |
| [T06-001](../tests/runs/T06-001/README.md) | Baseline authority/output preparation; author review found path, scope and context problems. |
| [T06-002](../tests/runs/T06-002/README.md), [T06-003](../tests/runs/T06-003/README.md) | Generated briefs, broader v2 context, separate annotations and rooted paths; completed author reviews led to further assignment rules. T06-002's relocation preserved all 61 workspace files byte for byte. |
| [T06-004](../tests/runs/T06-004/README.md), [T06-005](../tests/runs/T06-005/README.md) | Structural checks passed in 004 but semantic review was partial. The satisfactory 005 repair removed unnecessary history, repeated scope guidance, irrelevant warnings and confusing target presentation. |
| [T27-001](../tests/runs/T27-001/README.md) | Initial broad-workspace discovery observation. Its original satisfactory verdict remains recorded, but later author review found optional-reading assessment too permissive. |
| [T27-002](../tests/runs/T27-002/README.md), [T27-003](../tests/runs/T27-003/README.md), [T27-004](../tests/runs/T27-004/README.md) | External manuscript trials: 002 failed snapshot/request checks; 003 retained irrelevant administration reading and a preparation/brief mismatch. Satisfactory 004 closed that repair loop. |
| [T27-005](../tests/runs/T27-005/README.md) | Satisfactory Sol 6.1 / medium trial on the same supplied bytes as high-reasoning 004; one trial per setting does not establish model/reasoning superiority. |

V2-derived fixtures omit the original duplicate stale sentence in annotations. T06/T27 requests explicitly required preservation of the closing statement; the six corrected requests did not. These scenarios do not repeat the original direct competing-text condition unchanged. No preparation result establishes actual writer compliance or author acceptance.

## Verification and remaining repair

The [12-scenario suite](../tests/cases/stage2/plan.md) has now run and been assessed. It covers T07/T22/T23 plus partial probes of T01–T03/T17; later full-case mappings remain unchanged. See the [results and targeted next work](stage-2-preparation-trials.md). Applicable-decision discovery needs repair before stage 2 exit; setup/checker success does not establish semantic completeness. No workflow repair or rerun was performed in this batch.

Preparing T17-in-place exposed a misplaced responsibility: writer output mixed a Work return path with final source placement. Format 0.6 removes writer placement mode. The manager records the author’s final-placement choice in task.output, preserves the input, and prepares an independent writer return file in Work. T17-in-place now expects a prepared writer packet and an in-place management plan, without source edits during preparation. Workflow v2 freezes the revised instructions/contracts; v1 and historical records remain unchanged. Actual writer-return handling and source replacement remain later-stage work.

Stage 3 introduces role contracts/report handling and the T01 live writer pilot. It must test context usability, actual retrieval, scope preservation and separate candidate/report returns. Repeated-run reliability, scientific correctness, full citation verification and academic quality remain unestablished. New-project initialization, substantive evaluation inventory, general claim-verification policy and numeric operational defaults remain deferred.

See the [testing guide](../tests/README.md) for mechanical checks and run commands. Contract/example checks are infrastructure evidence, not additional live passes.
