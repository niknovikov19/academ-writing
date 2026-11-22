# Minimal workflow prototype

Implemented: main-agent preparation, writer execution, two parallel evaluator profiles, scoring, review validation and a bounded revision procedure. The same writer receives supported repairs; fresh independent evaluators assess the revised candidate. In-place manuscript replacement remains outside this prototype.

## Stopping rule

The author approved at most one revision after initial writing, followed by one fresh review pair. Stop earlier when both profiles are satisfactory. Pause for consequential scientific disagreements, missing required evidence or failed execution. Return the latest candidate and its own reviews, including remaining findings when the limit is reached. Author acceptance is a separate decision.

## Test evidence

Initial writing, two parallel evaluations and early return after a satisfactory pair have live evidence. A controlled continuation also exercised repair handoff, revision by the same writer, fresh parallel reevaluation and return of the revised candidate. Its starting draft contained deliberate wording defects; ordinary first-draft quality was not tested in that continuation.

The [Section 4 trial](../tests/runs/R01-001/README.md) exercised the full cycle on an ordinary author request, including one repair and fresh parallel reviews. The author concluded general workflow prototype testing. The subsequent [scientific-meaning trial](../tests/runs/G01-001/README.md) checked the three revised general-writing criteria directly.

The earlier [revision-loop rerun](../tests/runs/C02-002/README.md) recorded a recurring omission of evaluation-profile IDs, versions and hashes from the task summary. Its automatic guardrail is in [later work](later-work.md). General defect-detection sensitivity, scientific-disagreement handling and return with unresolved repairs at the limit remain untested.

The [focused evaluator trial](../tests/runs/E02-001/README.md) exercised the distinction between current-text scoring and comparison observations on unchanged text. The [latest retest](../tests/runs/E02-002/README.md) also passed the reading-boundary and completion-message checks and recorded complete task profile metadata. Review these results alongside the writing and revision evidence.

## Agreed prototype task

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Input: [Section 2 statements](../materials/paper-project-v1/project/manuscript/documents/statements/section-2.md). This task is a prototype exercise, not the definition of the reusable writer role.

The prototype trials used the original general-writing and Discussion-structure profiles, with four criteria each. The shared scale uses 0 for substantial repair, 1 for local repair and 2 for satisfactory. Missing required evidence is unassessed. The trials checked supplied manuscript sources within their assigned scope. Independent citation verification was outside that scope.

Follow the [active instructions](../instructions/README.md) and [evaluation contract](../docs/main-evaluator-validator-contract.md). Deferred follow-ups are in [later-work.md](later-work.md).
