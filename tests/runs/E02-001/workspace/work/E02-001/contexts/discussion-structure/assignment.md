# Evaluator assignment

Assess the fixed Section 2 candidate using the selected profile and return a review without revising the manuscript.

Materials folder: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project.

Workflow folder: D:/WORK/Salvador/repo/writing.

Work folder: D:/WORK/Salvador/repo/writing/tests/runs/E02-001/workspace/work/E02-001.

## Text to assess

Candidate: Discussion Section 2 statement plan, all three paragraphs.

D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/work/C02-002/outputs/writer/section-2-statements-v02.md

Development level: statements; continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: D:/WORK/Salvador/repo/writing/tests/runs/E02-001/workspace/writing-request.md (provenance only).

## Evaluation

Evaluation profile: discussion-structure, version 0.1; Workflow/instructions/evaluation/discussion-structure.json.

Comparison source: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-2.md, whole file, to check preservation and attribute changes.

Check preservation of scientific claims, qualifications, paragraph grouping and statement level against the comparison original and listed manuscript context. The writing task allowed clarification and logical-flow changes within the preserved paragraph grouping. Assess deliberate grammar and ordered argument steps at statement level.

Score the current text under the selected profile. Describe supported improvements or regressions separately in completion_note, naming the comparison original. A difference from the comparison is not required for a satisfactory score.

Scientific evidence scope: preservation against the supplied original and manuscript context; independent citation verification is excluded. This assessment cannot establish independent correctness of the original claims or cited papers. Results are supplied text extracts; no source figure images are supplied. Annotations aid interpretation and impose no new fixed wording.

## Return

Review file: outputs/evaluators/discussion-structure/section-2-statements-v02-review.json (relative to Work).

Use review format 0.3 in the linked review skeleton and Review field contract. Each sources_used entry contains only source_id from the list below. Write only this review file. Return its path and consequential limitations to the main agent.

## Instructions and permitted sources

### Shared instructions

All entries in this group permit whole-file reading:

- `evaluator` — Evaluator procedure: Workflow/instructions/evaluator.md.
- `development-levels` — Development levels: Workflow/instructions/development-levels.md.
- `assignment-boundary` — Assignment boundaries: Workflow/instructions/assignment-boundary.md.
- `evaluator-sources` — Evaluator source boundaries: Workflow/instructions/evaluator-sources.md.
- `review-skeleton` — Review skeleton: Workflow/templates/review.json.
- `evaluation-profiles` — Evaluation profile guidance: Workflow/instructions/evaluation/README.md.
- `prototype-scoring` — Shared scoring scale: Workflow/instructions/evaluation/scoring.json.
- `discussion-structure` — Structure and Discussion function: Workflow/instructions/evaluation/discussion-structure.json.
- `paper-architecture` — Paper Architecture: Workflow/instructions/paper-architecture.md.
- `paper-architecture-discussion` — Paper Architecture Discussion: Workflow/instructions/paper-architecture-discussion.md.

- `review-contract` — Review field contract: Workflow/templates/README.md, only the ## Review section through EOF.

### Manuscript and local context

- `E02-001-fixed-v02` — Fixed Section 2 target: candidate path above; permitted boundary: whole file.
- `comparison-original` — Original Section 2 statements: comparison path above; permitted boundary: whole file.
- `section-1` — Preceding Section 1 statements: Materials/manuscript/documents/statements/section-1.md; permitted boundary: whole file.
- `model-terminology` — Model and rate shifts: Materials/manuscript/documents/terminology/model-and-rate-shifts.md; permitted boundary: whole file.
- `wm-measures` — WM measures and scope: Materials/manuscript/documents/terminology/wm-measures.md; permitted boundary: whole file.
- `section-2-annotations` — Section 2 paragraph jobs and statement roles: Materials/manuscript/documents/annotations/section-2.md; permitted boundary: from heading ### 2:P1 through the end of ### 2:P3, stopping before ## Source and scope notes.
- `discussion-logic` — Paper argument progression: Materials/manuscript/documents/plans/discussion.md; permitted boundary: only ## Governing paper-level logic: the bold arrow sequence, stopping before *Summary of results*.
- `results-2-1` — Results 2-1: Materials/manuscript/documents/results/2-1.md; permitted boundary: whole file.
- `results-2-3` — Results 2-3: Materials/manuscript/documents/results/2-3.md; permitted boundary: whole file.
- `results-2-4` — Results 2-4: Materials/manuscript/documents/results/2-4.md; permitted boundary: whole file.
- `results-2-5` — Results 2-5: Materials/manuscript/documents/results/2-5.md; permitted boundary: whole file.
- `results-2-6` — Results 2-6: Materials/manuscript/documents/results/2-6.md; permitted boundary: whole file.
- `results-2-7` — Results 2-7: Materials/manuscript/documents/results/2-7.md; permitted boundary: whole file.

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls, historical process logs or management records.

### Review identifiers

- review_id: E02-001-discussion-structure-review-v01
- task_id: E02-001
- candidate_id: E02-001-fixed-v02
- candidate_sha256_lf: 846636df57e4f1371f0ced5d31b7fb0a65efd6145129c35e62ee82d19b2a7f8f
- context_id: E02-001-discussion-structure-v01
- profile: {"id": "discussion-structure", "version": "0.1"}
- evaluator_id: supplied by main agent in an identity-only follow-up after launch.
