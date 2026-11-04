# Stage 2: task and context preparation

Preparation is implemented, with satisfactory T06-006 and T27-006 observations. Stage 2 coverage is incomplete; no writer or evaluator has run. The [implementation plan](main-agent-implementation-plan.md#current-status) owns overall progress and next steps; this document describes the implemented preparation behavior and its evidence.

## Current implementation

- [Preparation instructions 0.7](../instructions/README.md) interpret the request, recover relevant authority, select shared context and prepare management records. Manual invocation is required; repository routing is inactive.
- [Assignment format 0.5](../templates/README.md#structured-writer-assignment-and-generated-brief) and the [generator/checker](../tools/assignment.py) produce one readable brief from one structured record. The fixed order is target, requested work, boundaries, output, then instructions/context. Common instructions have titles and links; manuscript references have short pointers in Start here and Consult as needed.
- Boundaries require an author/source basis and plain wording. Shared atomic instructions remain linked in place. Manuscript annotations stay separate from target text; genuine conversation-local directions retain their origin. Avoid redundant requests, shared rules, boundary history and irrelevant source warnings.
- Required management issue state stays outside the default writer brief; declared blocking issues prevent successful handoff checks. The checker does not independently detect or settle scientific problems.
- Writers receive guided broad reading, including preceding same-level text and a broad plan where relevant. Recommendations are not an access whitelist. Evaluator retrieval retains its separate explicit-source policy; actual worker behavior is later-stage work.
- Candidate manuscript text and the writer's consulted-source/consequential-notes report have separate destinations. Stage 2 checks the plan, without creating a candidate or dispatching a worker.
- [External-project-v2 setup](../tests/run-templates/file-structure.md) reads shared Materials and Workflow in place. The working workspace initially contains only request.md and empty work/. One exact target snapshot under generated Work supports management recovery; the writer reads the shared target.
- [Workflow v1](../tests/fixtures/workflow-v1/README.md) freezes instructions, templates and utilities. T06 uses the [focused project](../tests/fixtures/paper-project-focused-v1/README.md), with 21 selected units and a supplied scoped decision. T27 uses the [broader project](../tests/fixtures/paper-project-v1/README.md), with 30 units and no task-specific shortlist. Preparation pins shared inputs and never refreshes a fixture from repository files.

## Latest evidence

Both runs below used fresh **gpt-6.1-sol / medium** sessions concurrently, with no hints, repair feedback or worker dispatch. Shared manuscript and Workflow files remained unchanged. The last implementation verification passed **48 unit/setup/export tests**.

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

V2-derived fixtures omit the original duplicate stale sentence in annotations. Current runs preserve the historically reported scoped manual edit; they do not repeat the original direct competing-text condition unchanged. No preparation result establishes actual writer compliance or author acceptance.

## Remaining verification

Complete **T07, T22 and T23**, plus partial preparation probes of **T01–T03 and T17**, before assessing stage 2 exit. Integrate the relevant [semantic variants](assignment-review-implementation.md#behavioral-verification-still-required) into those preparations: redundancy versus deliberate author emphasis, task-sensitive source priority, additional dialogue and consequential limitations. Select concrete inputs before execution; do not infer these variants passed from an ordinary clarity task.

Stage 3 introduces role contracts/report handling and the T01 live writer pilot. It must test context usability, actual retrieval, scope preservation and separate candidate/report returns. Repeated-run reliability, scientific correctness, full citation verification and academic quality remain unestablished. New-project initialization, substantive evaluation inventory, general claim-verification policy and numeric operational defaults remain deferred.

See the [testing guide](../tests/README.md) for mechanical checks and run commands. Contract/example checks are infrastructure evidence, not additional live passes.
