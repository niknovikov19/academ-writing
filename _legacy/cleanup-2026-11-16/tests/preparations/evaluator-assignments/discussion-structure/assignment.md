# Evaluator assignment

Assess the fixed candidate against the selected criteria and the original writing task below. Return a review; do not revise the manuscript.

Materials folder: `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project`.
Workflow folder: `D:/WORK/Salvador/repo/writing`.
Work folder: `D:/WORK/Salvador/repo/writing/tests/preparations/evaluator-assignments`.
Paths marked Materials, Workflow or Work start in the corresponding folder.

## Text to assess

Section 2 statement revision.
Candidate file: `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001/outputs/section-2-candidate.md`.
Location: whole file.
Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/request.md`. The request is reproduced above; no additional read is needed.

Later author direction relevant to this assessment:

> citations should be a separate evaluation, usually low-priority. skip for now

Origin: author's citation clarification in the current dialogue, also retained in `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/author-directions.md`. This quotation supplies the direction; the directions file is not assigned reading.

## Evaluation

Profile: Workflow: `instructions/evaluation/discussion-structure.json`, version 0.1. Assess D1, D2, D3, D4 separately with the shared 0–2 scoring scale.

Compare with: Materials: `manuscript/documents/statements/section-2.md`, whole file.

Assess scientific preservation against that original and the listed manuscript context. Independent verification of cited papers is excluded. Ordinary checks of attribution and qualifications remain in scope. This review does not verify the independent scientific correctness of the original or its citations.

Apply the architecture and Discussion guidance to the role of Section 2 within the Discussion, using the listed plan and preceding section. Do not require this passage to perform every function of the whole Discussion.

Assess statement-level writing. Annotations explain intended roles; they do not prescribe fixed wording.

## Return

Write the review to Work: `outputs/discussion-structure-review.json`.
Use the review JSON skeleton and field contract listed below. Return the review path and consequential limitations to the main agent.

## Instructions and permitted sources

Each entry below permits the whole file, except the review field contract, which permits only its Review section. The candidate and comparison original identified above are also permitted whole files, with source IDs `P01-001-candidate-1` and `section-2-statements` respectively. Use the source IDs in parentheses when reporting consulted sources.

### Shared instructions

- Evaluator instructions (`evaluator`): Workflow: `instructions/evaluator.md`.
- Development levels (`development-levels`): Workflow: `instructions/development-levels.md`.
- Assignment boundaries (`assignment-boundary`): Workflow: `instructions/assignment-boundary.md`.
- Evaluator source policy (`evaluator-sources`): Workflow: `instructions/evaluator-sources.md`.
- Review field contract (`record-contract`): Workflow: `templates/README.md`, Review section only.
- Review JSON skeleton (`review-skeleton`): Workflow: `templates/review.json`.
- Structure and Discussion function (`discussion-structure`): Workflow: `instructions/evaluation/discussion-structure.json`.
- Scoring scale (`prototype-scoring`): Workflow: `instructions/evaluation/scoring.json`.
- Profile policy (`profile-policy`): Workflow: `instructions/evaluation/README.md`.
- Paper architecture (`paper-architecture`): Workflow: `instructions/paper-architecture.md`.
- Discussion guidance (`paper-architecture-discussion`): Workflow: `instructions/paper-architecture-discussion.md`.

### Manuscript context

- Preceding Section 1 statements (`section-1-statements`): Materials: `manuscript/documents/statements/section-1.md`. Preceding argument.
- Section 2 planning notes (`section-2-notes`): Materials: `manuscript/documents/planning-notes/section-2.md`. Section purpose.
- Section 2 annotations (`section-2-annotations`): Materials: `manuscript/documents/annotations/section-2.md`. Explanatory notes, separate from manuscript text.
- Model terminology (`terminology-model`): Materials: `manuscript/documents/terminology/model-and-rate-shifts.md`.
- Working-memory measures (`terminology-wm`): Materials: `manuscript/documents/terminology/wm-measures.md`.
- Wording conventions (`terminology-wording`): Materials: `manuscript/documents/terminology/wording.md`.
- Results 2.3 (`results-2-3`): Materials: `manuscript/documents/results/2-3.md`. Model implementation; supplied text extract.
- Results 2.4 (`results-2-4`): Materials: `manuscript/documents/results/2-4.md`. Geometry and coexistence; supplied text extract.
- Discussion plan (`discussion-plan`): Materials: `manuscript/documents/plans/discussion.md`. Section 2 within the Discussion.

Only these files are permitted. A provenance path above does not grant access. Links within a source do not expand permission. Request additional sources through the main agent.

### Review identifiers

| Field | Value |
| --- | --- |
| review_id | `P01-001-discussion-structure-assignment-preview-review` |
| task_id | `P01-001` |
| candidate_id | `P01-001-candidate-1` |
| candidate_sha256_lf | `a2eaaf30614031db6a5ea55f77f9acc52785aaeee1274b67df67430d0d0299ac` |
| context_id | `P01-001-discussion-structure-assignment-preview-1` |
| profile.id | `discussion-structure` |
| profile.version | `0.1` |
| evaluator_id | Supplied by the main agent when an evaluator is launched. Do not infer it. |
