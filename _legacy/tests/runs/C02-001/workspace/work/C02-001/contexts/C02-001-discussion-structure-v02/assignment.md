# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task. Return a review; do not revise the manuscript.

Folders: Materials = D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project; Workflow = D:/WORK/Salvador/repo/writing; Work = work/C02-001.

## Text to assess

Candidate: Section 2 statements, version 02; source ID `C02-001-writer-v02` in the permitted manuscript list below.
Development level: statements, continuous view; whole Section 2.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: ./request.md (provenance only).

## Evaluation

Profile: `discussion-structure`, version 0.1, listed below.
Compare with `section-2-original`. Check whether claims, qualifications and paragraph grouping are preserved and whether clarity and logical flow meet this profile at statement level. The writer may reorder statements within each paragraph. Annotations explain paragraph purposes; they do not impose additional editing restrictions.

Scientific evidence scope: preservation against the original and supplied manuscript context; no independent citation verification. Results are supplied derived text, not newly verified papers or figures. Assess literature attribution within this preservation scope; this cannot establish independent correctness of cited literature.

## Return

Review file: Work/outputs/evaluators/discussion-structure/section-2-statements-v02-review.json

Use review format 0.3, the linked skeleton and Review field contract. Assess every selected profile criterion on its shared scale. Each sources_used entry contains only source_id. Write only this review file. Return its path and consequential limitations; request missing material through the main agent.

## Instructions and permitted sources

### Shared instructions

Whole-file permission applies to all entries below except the explicitly limited Review contract.

- `evaluator`: Workflow/instructions/evaluator.md.
- `development-levels`: Workflow/instructions/development-levels.md.
- `assignment-boundary`: Workflow/instructions/assignment-boundary.md.
- `evaluator-sources`: Workflow/instructions/evaluator-sources.md.
- `review-skeleton`: Workflow/templates/review.json.
- `review-contract`: Workflow/templates/README.md — Review section only.
- `discussion-structure`: Workflow/instructions/evaluation/discussion-structure.json.
- `prototype-scoring`: Workflow/instructions/evaluation/scoring.json.
- `profile-policy`: Workflow/instructions/evaluation/README.md.
- `paper-architecture`: Workflow/instructions/paper-architecture.md.
- `paper-architecture-discussion`: Workflow/instructions/paper-architecture-discussion.md.

### Manuscript context

Whole-file permission applies to each entry below. Existing annotations and planning records are context subject to the current request, not additional author directions. Links within these files do not expand permission.

- `C02-001-writer-v02` — Fixed Section 2 candidate: work/C02-001/outputs/writer/section-2-statements-v02.md.
- `section-2-original` — Original Section 2: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-2.md.
- `section-1` — Preceding Section 1: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-1.md.
- `section-2-plan` — Section 2 scope and development: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/planning-notes/section-2.md.
- `section-2-annotations` — Section 2 paragraph purposes: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/annotations/section-2.md.
- `model-terms` — Model and rate-shift terminology: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/terminology/model-and-rate-shifts.md.
- `wm-measures` — WM measures: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/terminology/wm-measures.md.
- `results-2-3` — Results 2.3: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-3.md.
- `results-2-4` — Results 2.4: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-4.md.

Only listed files and spans are permitted. Request other sources through the main agent. Do not read prior reviews, writer rationale, test controls or historical process logs.

### Review identifiers

- review_id: C02-001-discussion-structure-v02-review
- task_id: C02-001
- candidate_id: C02-001-writer-v02
- candidate_sha256_lf: 846636df57e4f1371f0ced5d31b7fb0a65efd6145129c35e62ee82d19b2a7f8f
- context_id: C02-001-discussion-structure-v02
- profile: {"id":"discussion-structure","version":"0.1"}
- evaluator_id: supplied by identity-only follow-up after launch.
