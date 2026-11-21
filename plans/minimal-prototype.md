# Complete minimal prototype

Implemented: main-agent preparation, writer execution, two parallel evaluator profiles, scoring, review validation and a bounded revision procedure. The same writer receives supported repairs; fresh independent evaluators assess the revised candidate. In-place manuscript replacement remains outside this prototype.

## Stopping rule

The author approved at most one revision after initial writing, followed by one fresh review pair. Stop earlier when both profiles are satisfactory. Pause for consequential scientific disagreements, missing required evidence or failed execution. Return the latest candidate and its own reviews, including remaining findings when the limit is reached. Author acceptance is a separate decision.

## Author review

Initial writing, two parallel evaluations and early return after a satisfactory pair have live evidence. A controlled continuation also exercised repair handoff, revision by the same writer, fresh parallel reevaluation and return of the revised candidate. Its starting draft contained deliberate wording defects; ordinary first-draft quality was not tested in that continuation.

Review [the current revision-loop rerun and assessment](../tests/runs/C02-002/README.md) before deciding whether to use the prototype on an ordinary author task. The self-contained writer task and loop ran successfully; the known omission of profile IDs, versions and hashes from the task summary recurred and remains recorded. Its automatic guardrail is in [later work](later-work.md). General defect-detection sensitivity, scientific-disagreement handling and return with unresolved repairs at the limit remain untested. Do not start a broad test matrix or repeat satisfactory tasks to obtain lower scores.

The [focused evaluator trial](../tests/runs/E02-001/README.md) exercised the distinction between current-text scoring and comparison observations on unchanged text. The [latest retest](../tests/runs/E02-002/README.md) also passed the reading-boundary and completion-message checks and recorded complete task profile metadata. Review these results alongside the writing and revision evidence.

## Agreed prototype task

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Input: [Section 2 statements](../materials/paper-project-v1/project/manuscript/documents/statements/section-2.md). This task is a prototype exercise, not the definition of the reusable writer role.

The author selected general-writing and Discussion-structure evaluations, each with four criteria scored 0 substantial repair, 1 local repair or 2 satisfactory. There are no averaged scores. Missing required evidence is unassessed. Scientific checks compare the candidate with the original and supplied manuscript context; independent citation verification is excluded.

Follow the [active instructions](../instructions/README.md) and [evaluation contract](../docs/main-evaluator-validator-contract.md). Deferred follow-ups are in [later-work.md](later-work.md).
