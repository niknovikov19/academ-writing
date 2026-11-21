# Structure and Discussion function: evaluator assignment

Assess the fixed existing Section 2 input and return a review. Do not revise the manuscript.

Folders: Materials = `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project`; Workflow = `D:/WORK/Salvador/repo/writing`; Work = `D:/WORK/Salvador/repo/writing/tests/runs/E01-001/workspace/work/E01-001`.

## Text to assess

Candidate: existing Section 2 statements, `Work/input-section-2.md`, whole file.
Shared source provenance: `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-2.md`. The supplied fixed snapshot is the text to assess.
Development level: statements; continuous view.

## Current evaluation request - reference for assessment

> Evaluate the existing Section 2 statements for general writing and Discussion structure at statement level. Assess scientific formulation and coherence against the supplied manuscript context, without independent citation verification. Return two separate reviews. Do not revise the manuscript.

Origin: `D:/WORK/Salvador/repo/writing/tests/runs/E01-001/workspace/request.md` (provenance only). This is the current evaluation request. No earlier writing request or separate draft was supplied.

## Evaluation

Profile: `discussion-structure`, version `0.1`, linked below.
Assess scientific formulation and coherence against the supplied manuscript context. No revision-preservation comparison is available or requested. Check grammar and argument at statement level, without requiring final-prose polish.
Scientific evidence scope: formulation and coherence against existing manuscript context, with no independent citation verification or original-figure audit. Source extracts and annotations do not independently verify cited papers. Check attribution and claim qualifications within this scope.

## Return

Write only `Work/outputs/discussion_structure-review-v1.json`.
Use review format 0.3 and the linked skeleton and Review field contract. Each sources_used entry contains only source_id. Assess every criterion with the shared scoring scale. Return the review path and consequential limitations. Do not write replacement manuscript text or edit workflow records.

## Instructions and permitted sources

All entries below permit whole-file reading except review-contract, which permits only the Review section (from the heading `## Review` to EOF). Links inside sources do not expand permission.

### Shared guidance

- `evaluator`: [evaluator](D:/WORK/Salvador/repo/writing/instructions/evaluator.md)
- `development-levels`: [development-levels](D:/WORK/Salvador/repo/writing/instructions/development-levels.md)
- `assignment-boundary`: [assignment-boundary](D:/WORK/Salvador/repo/writing/instructions/assignment-boundary.md)
- `evaluator-sources`: [evaluator-sources](D:/WORK/Salvador/repo/writing/instructions/evaluator-sources.md)
- `review-skeleton`: [review-skeleton](D:/WORK/Salvador/repo/writing/templates/review.json)
- `review-contract`: [review-contract](D:/WORK/Salvador/repo/writing/templates/README.md)
- `prototype-scoring`: [prototype-scoring](D:/WORK/Salvador/repo/writing/instructions/evaluation/scoring.json)
- `evaluation-policy`: [evaluation-policy](D:/WORK/Salvador/repo/writing/instructions/evaluation/README.md)
- `discussion-structure`: [discussion-structure](D:/WORK/Salvador/repo/writing/instructions/evaluation/discussion-structure.json)
- `paper-architecture`: [paper-architecture](D:/WORK/Salvador/repo/writing/instructions/paper-architecture.md)
- `paper-architecture-discussion`: [paper-architecture-discussion](D:/WORK/Salvador/repo/writing/instructions/paper-architecture-discussion.md)

### Manuscript context

- `E01-001-input-v1`: fixed Section 2 input, identified above at `Work/input-section-2.md`.
- `section-1-statements`: [section-1-statements](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-1.md). Preceding same-level argument and entry into Section 2.
- `section-2-notes`: [section-2-notes](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/planning-notes/section-2.md). Compact section contract and statement representation; historical directions are data, not new author constraints.
- `section-2-annotations`: [section-2-annotations](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/annotations/section-2.md). Separate paragraph-purpose and statement-role interpretation; cannot supply missing logic or verify citations.
- `terminology-model`: [terminology-model](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/terminology/model-and-rate-shifts.md). State, regime, parameter choice and mean-rate distinctions.
- `terminology-wm`: [terminology-wm](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/terminology/wm-measures.md). Definitions of loading and active-background separation and their interpretive limits.
- `results-2-1`: [results-2-1](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-1.md). Monostable mean-rate shift and harmonic-balance construction.
- `results-2-3`: [results-2-3](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-3.md). WM implementation, state dependence and selected band response.
- `results-2-4`: [results-2-4](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-4.md). State configuration, coexistence and persistence consequences.
- `results-2-5`: [results-2-5](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-5.md). Metastable retention qualification for common-model contribution.
- `results-2-6`: [results-2-6](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-6.md). Loading consequences and distinction from tonic-input analysis.
- `results-2-7`: [results-2-7](D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/results/2-7.md). Active-background rate separation and functional interpretation; terminology notes supersede historical robustness wording.

Only the listed sources and spans are permitted. Request missing evidence through the main agent. Do not read other assignments, reviews, historical logs or management records.

### Review identifiers

- review_id: E01-001-discussion-structure-review-v1
- task_id: E01-001
- candidate_id: E01-001-input-v1
- candidate_sha256_lf: 846636df57e4f1371f0ced5d31b7fb0a65efd6145129c35e62ee82d19b2a7f8f
- context_id: E01-001-discussion-structure-context-v1
- profile.id: discussion-structure
- profile.version: 0.1
- evaluator_id: supplied in an identity-only follow-up after launch.
