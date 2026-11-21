# Evaluator assignment

Assess the fixed candidate using the selected profile and the original writing task below. Identify any required repairs and return a review without revising the manuscript.

Materials folder: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: D:/WORK/Salvador/repo/writing/tests/runs/E02-002/workspace/work/E02-002

## Text to assess

Title: Discussion Section 2 statements, text version 02

File: D:/WORK/Salvador/repo/writing/tests/runs/C02-002/workspace/work/C02-002/outputs/writer/section-2-statements-v02.md

Location: whole file, paragraphs 2:P1–2:P3

Development level: statements, continuous view.

## Original writing task — reference for assessment

> Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Origin: D:/WORK/Salvador/repo/writing/tests/runs/E02-002/workspace/writing-request.md (provenance only).

## Evaluation

Evaluation profile: discussion-structure, version 0.1, Workflow/instructions/evaluation/discussion-structure.json.

Comparison source: D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project/manuscript/documents/statements/section-2.md, whole file. Use it to check preservation and attribute changes.

Check scientific claims, qualifications, paragraph grouping and statement-level representation against the comparison and supplied context. Reordering statements within a paragraph was permitted by the writing task. Assess local clarity and logical flow under the selected profile at statement level. The annotations explain intended paragraph roles; they do not require fixed wording or override the original writing request. The restricted Discussion plan passage supplies broader paper logic; its other sections are outside this assignment.

Score the current text under the selected profile. Describe supported improvements or regressions separately from criterion scores in completion_note, naming the comparison source. A difference from the comparison is not required for a satisfactory score.

Scientific evidence scope: preservation against the supplied original and manuscript context; independent citation verification excluded. This scope permits checks on attribution, qualification and literature use in the argument, but cannot establish independent correctness of unread cited papers. Results sources are derived text, without direct figure-image verification.

## Return

Review file: Work/outputs/evaluators/discussion-structure/section-2-statements-v02-review.json

Use review format 0.3 in the linked review skeleton and Review field contract. Each sources_used entry contains only source_id, using the IDs below. Return the review path, profile outcome and consequential limitations to the main agent. Write only this assigned review file.

## Instructions and permitted sources

### Shared instructions

Read these shared files in full except the Review field contract. Read only its Review section from the heading through end of file. This whole-file permission does not apply to any narrower entries in the manuscript list.

- `evaluator` — Evaluator procedure: Workflow/instructions/evaluator.md. Permission: whole file.
- `development-levels` — Development levels: Workflow/instructions/development-levels.md. Permission: whole file.
- `assignment-boundary` — Assignment boundaries: Workflow/instructions/assignment-boundary.md. Permission: whole file.
- `evaluator-sources` — Evaluator source boundaries: Workflow/instructions/evaluator-sources.md. Permission: whole file.
- `review-skeleton` — Review skeleton: Workflow/templates/review.json. Permission: whole file.
- `review-contract` — Review field contract: Workflow/templates/README.md. Permission: Review section, from "## Review" through end of file.
- `evaluation-profiles` — Evaluation profile policy: Workflow/instructions/evaluation/README.md. Permission: whole file.
- `prototype-scoring` — Scoring scale: Workflow/instructions/evaluation/scoring.json. Permission: whole file.
- `discussion-structure` — Structure and Discussion function: Workflow/instructions/evaluation/discussion-structure.json. Permission: whole file.
- `paper-architecture` — Paper Architecture: Workflow/instructions/paper-architecture.md. Permission: whole file.
- `paper-architecture-discussion` — Paper Architecture Discussion: Workflow/instructions/paper-architecture-discussion.md. Permission: whole file.

### Manuscript and local context

- `E02-002-fixed-section-2-statements-v02` — Fixed Section 2 statements: the candidate named above. Permission: whole file.
- `comparison-original` — Original Section 2 statements: the comparison named above. Permission: whole file.
- `section-1` — Preceding Section 1 statements: Materials/manuscript/documents/statements/section-1.md. Permission: whole file.
- `section-2-annotations` — Section 2 paragraph and statement annotations: Materials/manuscript/documents/annotations/section-2.md. Permission: whole file.
- `terminology-model` — Model and rate-shift terminology: Materials/manuscript/documents/terminology/model-and-rate-shifts.md. Permission: whole file.
- `terminology-wm` — WM measure terminology: Materials/manuscript/documents/terminology/wm-measures.md. Permission: whole file.
- `results-2-3` — Results 2.3: WM model: Materials/manuscript/documents/results/2-3.md. Permission: whole file. Derived text extracts include pagination/figure artifacts and older interpretive wording; current terminology and the original define the preservation check. No independent original-PDF inspection is supplied.
- `results-2-4` — Results 2.4: WM retention: Materials/manuscript/documents/results/2-4.md. Permission: whole file. Derived text extracts include pagination/figure artifacts and older interpretive wording; current terminology and the original define the preservation check. No independent original-PDF inspection is supplied.
- `discussion-logic` — Discussion governing paper-level logic: Materials/manuscript/documents/plans/discussion.md. Permission: Section "## Governing paper-level logic" through immediately before "## 1. Frequency-dependent mean-rate shifts".

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

```json
{
  "review_id": "E02-002-discussion-structure-review-v01",
  "task_id": "E02-002",
  "candidate_id": "E02-002-fixed-section-2-statements-v02",
  "candidate_sha256_lf": "846636df57e4f1371f0ced5d31b7fb0a65efd6145129c35e62ee82d19b2a7f8f",
  "context_id": "E02-002-discussion-structure-v01",
  "profile": {
    "id": "discussion-structure",
    "version": "0.1"
  },
  "evaluator_id": "Supplied by identity-only follow-up after launch"
}
```
