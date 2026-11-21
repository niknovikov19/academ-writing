# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task below. Return a review without revising the manuscript.

Folders: Materials = D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project; Workflow = D:/WORK/Salvador/repo/writing; Work = D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/work/C02-002.

## Text to assess

Title: Discussion Section 2 statements, continuous view
File: Work/outputs/writer/section-2-statements-v01.md
Location: whole file
Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/request.md (provenance only).

## Evaluation

Profile: discussion-structure, version 0.1, Workflow/instructions/evaluation/discussion-structure.json.
Comparison original: Materials/manuscript/documents/statements/section-2.md, whole file.
Check whether clarity and logical flow improve while scientific claims, qualifications, paragraph grouping and statement level are preserved. Reordering statements within a paragraph was permitted. Assess this three-paragraph section within its assigned role; annotations and planning notes provide context rather than new editing restrictions.
Scientific evidence scope: preservation against the original and supplied manuscript context; no independent citation verification. Shared annotations contain selected-source accounts, not newly verified primary papers. No external retrieval is authorized.

## Return

Review file: Work/outputs/evaluators/discussion-structure/section-2-statements-v01-review.json
Use format 0.3 from the linked skeleton and Review field contract. Assess every criterion using the shared scoring scale. Each sources_used entry contains only source_id. Write only the assigned review file; return its path and consequential limitations. Do not edit manuscripts or workflow records.

## Instructions and permitted sources

Shared guidance below permits whole-file reading except review-contract, which permits only the Review section.
- `evaluator` — evaluator: Workflow/instructions/evaluator.md
- `development-levels` — development levels: Workflow/instructions/development-levels.md
- `assignment-boundary` — assignment boundary: Workflow/instructions/assignment-boundary.md
- `evaluator-sources` — evaluator sources: Workflow/instructions/evaluator-sources.md
- `review-skeleton` — review skeleton: Workflow/templates/review.json
- `review-contract` — review contract: Workflow/templates/README.md (Review section only)
- `discussion-structure` — discussion structure: Workflow/instructions/evaluation/discussion-structure.json
- `prototype-scoring` — prototype scoring: Workflow/instructions/evaluation/scoring.json
- `evaluation-profiles` — evaluation profiles: Workflow/instructions/evaluation/README.md
- `paper-architecture` — paper architecture: Workflow/instructions/paper-architecture.md
- `paper-architecture-discussion` — paper architecture discussion: Workflow/instructions/paper-architecture-discussion.md

Manuscript context below permits whole-file reading. IDs are defined once here.
- `C02-002-writer-v01` — C02 002 writer v01: Work/outputs/writer/section-2-statements-v01.md
- `section-2-original` — section 2 original: Materials/manuscript/documents/statements/section-2.md
- `section-2-annotations` — section 2 annotations: Materials/manuscript/documents/annotations/section-2.md
- `section-2-planning` — section 2 planning: Materials/manuscript/documents/planning-notes/section-2.md
- `section-1-statements` — section 1 statements: Materials/manuscript/documents/statements/section-1.md
- `model-terminology` — model terminology: Materials/manuscript/documents/terminology/model-and-rate-shifts.md
- `wm-measures` — wm measures: Materials/manuscript/documents/terminology/wm-measures.md

Only listed files/spans are permitted; links do not expand access. Request additional sources through main. Do not read prior verdicts, writer rationale, test controls or process logs.

## Review identifiers

review_id: C02-002-discussion-structure-v01-review
task_id: C02-002
candidate_id: C02-002-writer-v01
candidate_sha256_lf: 5188183b0c8f99608b61843f08505c3354e4c879536398d143db18a8f16792d0
context_id: C02-002-discussion-structure-v01
profile: {"id":"discussion-structure","version":"0.1"}
evaluator_id: supplied by identity-only follow-up after launch.
