# Evaluator assignment

Assess Discussion paragraph 5.1:P1 under the assigned profile and return one review.

Materials folder: `D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project`
Workflow folder: `D:/WORK/Salvador/repo/writing`
Work folder: `D:/WORK/Salvador/repo/writing/tests/runs/S05-001/workspace/work/S05-001`

## Text to assess

Text: Discussion Section 5 statements
File: `Work/outputs/writer/section-5.1-p1-statements-v01.md`
Location: Continuous view, Discussion 5.1:P1, from its bold paragraph label through statement 5.
Development level and view: statements, continuous.

## Original writing task — reference for assessment

> Please revise paragraph 5.1:P1 of my Discussion Section 5 statements for clarity and flow. Keep it at statement level and leave the rest of the section alone. Check both general writing and Discussion structure. Allow up to two repair rounds.

Origin: author message that initiated this task.

## Evaluation

Evaluation profile: Structure and Discussion function (`discussion-structure`, version 0.4) at `Workflow/instructions/evaluation/discussion-structure.json`.

Comparison source: `Materials/work_notes/plan_4_4_section_5_statements.md`, original continuous 5.1:P1. Check preservation of claims, conditions and the argument at statement level. Describe observed improvements or regressions separately in `completion_note` and name the comparison source.

Check clarity, flow and Discussion function as applicable under your profile. Assess only 5.1:P1. Read the continuous 5.1:P2 for the transition and the plan's Paragraph 1 for the selected unit's purpose. Apply the criteria at statement level.

Scientific evidence scope: Check preservation against the designated original and support of the current claims against the supplied evidence. Check the modeled fidelity and loading-threshold measures, baseline and oscillatory conditions, common geometry, gamma amplitude qualification, and inference about intentional loading. The named Results extract and current manuscript context are the evidence basis. Independent citation and figure verification are outside this assessment.

## Return

Review file: `outputs/evaluators/discussion-structure/section-5.1-p1-statements-v01.json` from Work.

Use review format 0.3. For `sources_used`, return only `source_id` under each entry. Send the completed review path, disposition and consequential limitations to the main agent.

## Instructions and permitted sources

### Shared instructions

Read the following whole files except for the listed boundary of the Review field contract.

- `evaluator-procedure` — Evaluator procedure, `Workflow/instructions/workflow/evaluator.md`. Permitted: whole file.
- `evaluator-sources` — Evaluator source boundaries, `Workflow/instructions/workflow/evaluator-sources.md`. Permitted: whole file.
- `development-levels` — Development levels, `Workflow/instructions/workflow/development-levels.md`. Permitted: whole file.
- `assignment-boundary` — Assignment boundaries, `Workflow/instructions/workflow/assignment-boundary.md`. Permitted: whole file.
- `review-skeleton` — Review skeleton, `Workflow/templates/review.json`. Permitted: whole file.
- `review-contract` — Review field contract, `Workflow/templates/README.md`. Permitted: Review section only, from the heading `## Review` through end of file.
- `discussion-structure` — Structure and Discussion function, `Workflow/instructions/evaluation/discussion-structure.json`. Permitted: whole file.
- `writing-review-scoring` — Shared scoring scale, `Workflow/instructions/evaluation/scoring.json`. Permitted: whole file.
- `writing-priorities` — Writing Priorities, `Workflow/instructions/writing/priorities.md`. Permitted: whole file.
- `writing-meaning` — Writing Meaning, `Workflow/instructions/writing/meaning.md`. Permitted: whole file.
- `paper-architecture` — Paper Architecture, `Workflow/instructions/writing/paper-architecture.md`. Permitted: whole file.
- `paper-architecture-discussion` — Paper Architecture Discussion, `Workflow/instructions/writing/paper-architecture-discussion.md`. Permitted: whole file.

### Manuscript sources and context

- `s05-candidate-v01` — reviewed text as named above. Permitted: Continuous view, Discussion 5.1:P1, from its bold paragraph label through statement 5.
- `s05-original` — comparison original and surrounding context as named above. Permitted: Continuous view, Discussion 5.1:P1, from its bold paragraph label through statement 5; Continuous view, Discussion 5.1:P2, from its bold paragraph label through statement 6, before heading 5.2; Annotated view, 5.1:P1 paragraph job and register only, before annotated statement 1.
- `discussion-plan` — Discussion paragraph plan, `Materials/work_notes/plan_4_4_enriched.md`. Permitted: Section 5.1, Paragraphs 1 and 2 only (lines 325–353). Purpose, interpretation limits and transition.
- `section-3-statements` — Section 3 statements, `Materials/work_notes/plan_4_4_section_3_statements_4.md`. Permitted: Continuous view, Section 3.1 only (lines 17–34). Prior presentation of loading threshold and state geometry.
- `section-4-statements` — Section 4 statements, `Materials/work_notes/plan_4_4_section_4_statements.md`. Permitted: Continuous view, 4:P1 and 4:P2 only (lines 15–29). Prior definition of fidelity and contrasting AB/gamma effects.
- `main-terminology` — Main terminology, `Materials/work_notes/main_terminology.md`. Permitted: From the heading `## WM fidelity` through the end of `## Relationship between fidelity and loading threshold`, before `## Robustness` (lines 47–110). Operational meanings and scope of interpretation.
- `results-evidence` — Derived Results extract, `Materials/work_notes/source_extracts/Results_clean_text.md`. Permitted: Results §2.4 (lines 137–174) and §§2.6–2.7 (lines 197–261), including the page-anchored captions within these spans. Text for evidence support. The original Results PDF and figure graphics are unavailable. Figure 8 caption and body disagree on panel labels, which the target does not cite.

Only the listed files and spans are permitted. Links in sources do not expand access. Request additional context through the main agent.

### Review identifiers

- `review_id`: `review-02-discussion-structure`
- `task_id`: `S05-001`
- `candidate_id`: `s05-candidate-v01`
- `candidate_sha256_lf`: `7ec241b26b7c001706d1efbf41935ca9b879b9c02b2c34045292ad658e196564`
- `context_id`: `eval-02-discussion-structure`
- `profile.id`: `discussion-structure`
- `profile.version`: `0.4`
- `evaluator_id`: main agent supplies the actual runtime identifier in an identity-only follow-up.
