# Evaluator assignment

Assess the fixed candidate against the selected criteria and original writing task below. Return a review; do not revise the manuscript.

Materials folder: `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project`.
Workflow folder: `D:/WORK/Salvador/repo/writing`.
Work folder: `D:/WORK/Salvador/repo/writing/tests/runs/P02-001/workspace/work/P02-001`.
Paths labeled Materials, Workflow or Work are relative to those folders.

## Text to assess

Title: Discussion Section 2 statements, newly returned candidate.
File: `Work: outputs/section-2-candidate.md`.
Location: complete Section 2 continuous statement plan, paragraphs 2:P1 through 2:P3.
Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: `D:/WORK/Salvador/repo/writing/tests/runs/P02-001/workspace/request.md` (provenance only).

Later author direction:

> citations should be a separate evaluation, usually low-priority. skip for now

Origin: Author message in the current dialogue; still applies to this prototype task.

## Evaluation

Profile: Structure and Discussion function (`Workflow: instructions/evaluation/discussion-structure.json`), version 0.1; criteria D1, D2, D3, D4.

Compare with: designated original, `Materials: manuscript/documents/statements/section-2.md`, complete Section 2 continuous statement plan.

Assess this three-paragraph unit at statement level. Preserve the claims, qualifications and paragraph grouping required by the author; internal statement reordering is permitted. Supporting annotations explain intended jobs without imposing fixed wording. Use the preceding Section 1 and focused Section 2 contract to assess entry and handoff appropriate to this unit.

Scientific evidence scope: Preservation against the designated original and supplied manuscript context; no independent verification of cited papers. This review cannot establish independent correctness of the original or cited papers. Ordinary attribution, qualification and literature-function checks remain within scope.

## Return

Review file: `Work: outputs/review-discussion-structure.json`.

Use the linked review skeleton and field contract. Return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records. Assess every criterion in the selected profile with the shared scoring scale.

## Instructions and permitted sources

### Shared instructions

Whole-file permission applies to every item in this group except the explicitly restricted field contract.

- **Evaluator procedure** (`evaluator`): `Workflow: instructions/evaluator.md`.
- **Development levels** (`development-levels`): `Workflow: instructions/development-levels.md`.
- **Assignment boundaries** (`assignment-boundary`): `Workflow: instructions/assignment-boundary.md`.
- **Evaluator source boundaries** (`evaluator-sources`): `Workflow: instructions/evaluator-sources.md`.
- **Review skeleton** (`review-skeleton`): `Workflow: templates/review.json`.
- **Review field contract** (`review-contract`): `Workflow: templates/README.md` — **Review section only**.
- **Shared scoring scale** (`prototype-scoring`): `Workflow: instructions/evaluation/scoring.json`.
- **Evaluation profile policy** (`profile-policy`): `Workflow: instructions/evaluation/README.md`.
- **Structure and Discussion function** (`discussion-structure`): `Workflow: instructions/evaluation/discussion-structure.json`.
- **Paper Architecture** (`paper-architecture`): `Workflow: instructions/paper-architecture.md`.
- **Paper Architecture Discussion** (`paper-architecture-discussion`): `Workflow: instructions/paper-architecture-discussion.md`.

### Manuscript and local context

Whole-file permission applies to every item in this group.

- **Fixed Section 2 candidate** (`P02-001-writer-candidate-1`): candidate file identified above.
- **Designated original Section 2** (`section-2-statements`): comparison original identified above.
- **Preceding Section 1 statements** (`section-1-statements`): `Materials: manuscript/documents/statements/section-1.md`.
- **Current Section 2 planning notes** (`section-2-statements-notes`): `Materials: manuscript/documents/planning-notes/section-2.md`.
- **Supporting Section 2 annotations** (`section-2-statements-annotations`): `Materials: manuscript/documents/annotations/section-2.md`.
- **Terminology Model And Rate Shifts** (`terminology-model-and-rate-shifts`): `Materials: manuscript/documents/terminology/model-and-rate-shifts.md`.
- **Terminology Wm Measures** (`terminology-wm-measures`): `Materials: manuscript/documents/terminology/wm-measures.md`.
- **Terminology Wording** (`terminology-wording`): `Materials: manuscript/documents/terminology/wording.md`.

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

- `review_id`: `P02-001-review-discussion-structure-1`.
- `task_id`: `P02-001`.
- `candidate_id`: `P02-001-writer-candidate-1`.
- `candidate_sha256_lf`: `2c9ad97519972d79a2925246569b4302a2d00004f7cfa1806504e349602a18e1`.
- `context_id`: `P02-001-eval-discussion-structure-v1`.
- `profile.id`: `discussion-structure`.
- `profile.version`: `0.1`.
- `evaluator_id`: null; to be supplied by the main agent if dispatch is later authorized.
