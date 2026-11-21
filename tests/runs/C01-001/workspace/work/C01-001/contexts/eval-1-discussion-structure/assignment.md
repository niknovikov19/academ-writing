# Evaluator assignment

Assess the fixed candidate against the selected profile and original writing task. Return a review without revising manuscript text.

Materials: `D:\WORK\Salvador\repo\writing\materials\paper-project-v1\project`. Workflow: `D:\WORK\Salvador\repo\writing`. Work: `D:\WORK\Salvador\repo\writing\tests\runs\C01-001\workspace\work\C01-001`.

## Text to assess

Title: Section 2 statements, continuous view.
File: `Work: outputs/candidate-01.md`.
Location: whole file. Development level: statements.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: `D:\WORK\Salvador\repo\writing\tests\runs\C01-001\workspace\request.md` (provenance only).

## Evaluation

Selected profile: `discussion-structure`, version `0.1`, `Workflow: instructions/evaluation/discussion-structure.json`.
Compare with the original Section 2 statements listed below. Check whether the candidate improves clarity and logical flow while preserving scientific claims, qualifications and three-paragraph grouping at statement level. Reordering within paragraphs was permitted. Assess this passage's role using the preceding section, Section 2 planning and annotations. Annotations support interpretation without imposing fixed wording.

Scientific evidence scope: preservation against original and supplied manuscript context; no independent citation verification. This can establish preservation within that scope, not independent correctness of original claims or citations. Source links within manuscript notes are not permission to retrieve additional evidence.

## Return

Write only `Work: outputs/review-1-discussion-structure.json`. Use review format 0.3 in the linked skeleton and Review field contract. Each sources_used entry contains only source_id. Assess every selected criterion under the shared scale; return the review path and consequential limitations to the main agent. Do not edit manuscript files or management records.

## Instructions and permitted sources

### Shared instructions

The following files are permitted whole except the Review field contract, limited to its Review section:

- `evaluator` — Evaluator procedure: `Workflow: instructions/evaluator.md`.
- `development-levels` — Development levels: `Workflow: instructions/development-levels.md`.
- `assignment-boundary` — Assignment boundaries: `Workflow: instructions/assignment-boundary.md`.
- `evaluator-sources` — Evaluator source boundaries: `Workflow: instructions/evaluator-sources.md`.
- `review-skeleton` — Review JSON skeleton: `Workflow: templates/review.json`.
- `review-contract` — Review field contract: `Workflow: templates/README.md` — Review section only.
- `evaluation-profiles` — Evaluation profile policy: `Workflow: instructions/evaluation/README.md`.
- `discussion-structure` — Structure and Discussion function: `Workflow: instructions/evaluation/discussion-structure.json`.
- `prototype-scoring` — Shared scoring scale: `Workflow: instructions/evaluation/scoring.json`.
- `paper-architecture` — Paper Architecture: `Workflow: instructions/paper-architecture.md`.
- `paper-architecture-discussion` — Paper Architecture Discussion: `Workflow: instructions/paper-architecture-discussion.md`.

### Manuscript context

All following entries have whole-file permission.

- `C01-001-candidate-01` — Section 2 candidate named above.
- `section-2-original` — Original Section 2 statements: `Materials: manuscript/documents/statements/section-2.md`.
- `section-1` — Preceding Section 1 statements: `Materials: manuscript/documents/statements/section-1.md`.
- `section-2-planning` — Section 2 planning notes: `Materials: manuscript/documents/planning-notes/section-2.md`.
- `section-2-annotations` — Section 2 role annotations: `Materials: manuscript/documents/annotations/section-2.md`.
- `model-terminology` — Model and rate-shift terminology: `Materials: manuscript/documents/terminology/model-and-rate-shifts.md`.
- `wm-measures` — WM measures: `Materials: manuscript/documents/terminology/wm-measures.md`.

Only the listed files and boundaries are permitted. Linked files do not expand access. Request additional context through the main agent. Do not read prior verdicts, writer rationale or historical process logs. Annotations include source references and historical explanatory notes; these are supplied context rather than newly verified primary evidence.

### Review identifiers

```json
{
  "review_id": "C01-001-review-1-discussion-structure",
  "task_id": "C01-001",
  "candidate_id": "C01-001-candidate-01",
  "candidate_sha256_lf": "888382accb4602a4684e600eb53037e342774f4fda67da3d4c02a93e0d3de0b1",
  "context_id": "C01-001-eval-1-discussion-structure",
  "profile": {
    "id": "discussion-structure",
    "version": "0.1"
  },
  "evaluator_id": "/root/c01_001_main/eval_1_discussion"
}
```
