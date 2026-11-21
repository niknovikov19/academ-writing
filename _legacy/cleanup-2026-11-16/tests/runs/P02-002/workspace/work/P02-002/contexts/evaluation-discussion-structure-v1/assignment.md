# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task below. Return a separate review; do not revise the manuscript.

Materials folder: `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project`.
Workflow folder: `D:/WORK/Salvador/repo/writing`.
Work folder: `D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002`.
Paths below are relative to their named folders.

## Text to assess

Title: Revised Discussion Section 2 statement plan, continuous view.
File: `Work: outputs/section-2-candidate.md`.
Location: whole file.
Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: `D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/request.md` (provenance only).

> citations should be a separate evaluation, usually low-priority. skip for now

Origin: Author message in the current dialogue, retained in the supplied evaluation settings. This direction excludes independent citation verification from this assessment.

## Evaluation

Profile: `discussion-structure`, version 0.1, `Workflow: instructions/evaluation/discussion-structure.json`; criteria D1, D2, D3, D4.

Compare with the designated original: `Materials: manuscript/documents/statements/section-2.md`, whole file.
Check whether the candidate preserves scientific claims, qualifications and the three-paragraph grouping while improving clarity and logical flow at statement level. The writer could revise wording and reorder statements within a paragraph. Check the resulting argument at this level without requiring polished prose or additional Discussion functions outside Section 2’s role. Supporting annotations explain intended roles and do not fix wording or internal order.

Scientific evidence scope: Preservation against the designated original and supplied manuscript context; no independent verification of cited papers. The assessment can establish preservation and coherence against these supplied materials, not independent correctness of the cited papers. Check attribution and the argumentative use of literature within that scope. Original figures are unavailable; listed Results files are derived text with figure descriptions.

## Return

Review file: `Work: outputs/review-discussion-structure.json` (unused).
Use the linked review skeleton and Review field contract. Assess every criterion in the selected profile with the shared scoring scale. Return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records.

## Instructions and permitted sources

### Shared instructions

Whole-file permission applies to all guidance below except the explicitly restricted Review field contract.
- `evaluator`: Evaluator procedure, `Workflow: instructions/evaluator.md`.
- `development-levels`: Development levels, `Workflow: instructions/development-levels.md`.
- `assignment-boundaries`: Assignment boundaries, `Workflow: instructions/assignment-boundary.md`.
- `evaluator-sources`: Evaluator source boundaries, `Workflow: instructions/evaluator-sources.md`.
- `review-skeleton`: Review skeleton, `Workflow: templates/review.json`.
- `review-contract`: Review field contract, `Workflow: templates/README.md`; permission: `## Review section only; from ## Review through EOF`.
- `evaluation-policy`: Evaluation profile policy, `Workflow: instructions/evaluation/README.md`.
- `prototype-scoring`: Shared scoring scale, `Workflow: instructions/evaluation/scoring.json`.
- `discussion-structure`: Structure and Discussion function, `Workflow: instructions/evaluation/discussion-structure.json`.
- `paper-architecture`: Paper architecture, `Workflow: instructions/paper-architecture.md`.
- `paper-architecture-discussion`: Paper architecture discussion, `Workflow: instructions/paper-architecture-discussion.md`.

### Manuscript context

Whole-file permission applies to every manuscript entry below.
- `P02-002-candidate-1`: fixed candidate identified above.
- `section-2-statements`: designated original comparison identified above.
- `section-2-statements-notes`: Discussion Section 2 statement plan planning notes, `Materials: manuscript/documents/planning-notes/section-2.md`.
- `section-2-statements-annotations`: Discussion Section 2 statement plan annotations, `Materials: manuscript/documents/annotations/section-2.md`.
- `section-1-statements`: Discussion Section 1 statement plan (continuous), `Materials: manuscript/documents/statements/section-1.md`.
- `terminology-model-and-rate-shifts`: Manuscript terminology: model and rate shifts, `Materials: manuscript/documents/terminology/model-and-rate-shifts.md`.
- `terminology-wm-measures`: Manuscript terminology: wm measures, `Materials: manuscript/documents/terminology/wm-measures.md`.
- `results-2-3`: 2.3 Working memory model, `Materials: manuscript/documents/results/2-3.md`.
- `results-2-4`: 2.4 Effects of alpha and gamma oscillations on WM retention, `Materials: manuscript/documents/results/2-4.md`.
- `discussion-plan`: Discussion paragraph plan, `Materials: manuscript/documents/plans/discussion.md`. The older Section 2 layout is superseded by the current Section 2 planning notes; use paper-level logic and neighboring section roles.

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read writer rationale, another evaluator’s assignment or report, prior verdicts, test controls or historical process logs.

### Review identifiers

- review_id: `P02-002-review-discussion-structure-1`
- task_id: `P02-002`
- candidate_id: `P02-002-candidate-1`
- candidate_sha256_lf: `0d3dcd309b2713310bf349004b47e4951a6ea52fc4ec17237fa5f58f6f7bf641`
- context_id: `P02-002-evaluation-discussion-structure-v1`
- profile.id: `discussion-structure`
- profile.version: `0.1`
- evaluator_id: null at preparation; the main agent must supply the actual worker ID before any future return.
