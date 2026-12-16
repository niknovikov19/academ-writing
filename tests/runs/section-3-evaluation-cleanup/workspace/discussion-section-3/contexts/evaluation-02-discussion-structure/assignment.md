# Evaluator assignment

Materials folder: D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: tests/runs/section-3-evaluation-cleanup/workspace/discussion-section-3

## Text to assess

Text: Discussion Section 3, Continuous statements

File: Work: outputs/writer/section-3-statements-v01.md

Passage: Whole file.

Development level: Statements, Continuous view

## Evaluation

Profile: Structure and Discussion function (discussion-structure)

Preservation: Assess against the original for comparison.

## Return

Review file: Work: outputs/evaluators/discussion-structure/discussion-section-3-v01-statements-e02-review.json

Use review format 0.4. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Instructions and permitted sources

Read one source per tool call. Replace `<source-id>` with its ID from the lists below. Use the continuation command only when you need more of that source.

```powershell
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/section-3-evaluation-cleanup/workspace/discussion-section-3/contexts/evaluation-02-discussion-structure/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing'
```

### Shared instructions

- evaluator-procedure | Evaluator procedure | Workflow: instructions/workflow/evaluator.md | Whole file.
- evaluator-sources | Evaluator source boundaries | Workflow: instructions/workflow/evaluator-sources.md | Whole file.
- development-levels | Development levels | Workflow: instructions/workflow/development-levels.md | Whole file.
- assignment-boundary | Assignment boundaries | Workflow: instructions/workflow/assignment-boundary.md | Whole file.
- review-skeleton | Review skeleton | Workflow: templates/review.json | Whole file.
- review-contract | Review field contract | Workflow: templates/README.md | Include “## Review” and continue to the end of the file.
- discussion-structure | Structure and Discussion function | Workflow: instructions/evaluation/discussion-structure.json | Whole file.
- writing-review-scoring | Scoring rules | Workflow: instructions/evaluation/scoring.json | Whole file.
- writing-priorities | Writing priorities, version 0.1 | Workflow: instructions/writing/priorities.md | Whole file.
- writing-meaning | Scientific meaning, version 0.3 | Workflow: instructions/writing/meaning.md | Whole file.
- paper-architecture | Paper architecture, version 0.2 | Workflow: instructions/writing/paper-architecture.md | Whole file.
- paper-architecture-discussion | Discussion, version 0.2 | Workflow: instructions/writing/paper-architecture-discussion.md | Whole file.

### Manuscript and local context

- discussion-section-3-v01 | Use the file and passage under **Text to assess**.
- section-3-purpose | Role and limits of Discussion Section 3 | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 11–13.
- section-3-annotations | Original paragraph roles, evidential qualifications and support | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 75–181.
- section-2 | Preceding Discussion statement plan | Materials: work_notes/plan_4_4_section_2_statements.md | Include “## Continuous view” and stop before “## Annotated view”.
- model-results | Erasure, activation, conditional retention and loading results | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 137–234.
- prior-work | Local Discussion evidence and prior-model comparisons | Materials: work_notes/plan_4_4_section_3_sources.md | Read only these lines (inclusive): 22–225.
- terminology | Mean-rate and loading terminology | Materials: work_notes/main_terminology.md | Read only these lines (inclusive): 7–46, 75–90, 121–135.
- original-for-comparison | Original for comparison. Check preservation of the original scientific content, qualifications, and paragraph roles alongside improvements to clarity and scope. | Materials: work_notes/plan_4_4_section_3_statements_4.md | Include “## Continuous view” and stop before “## Annotated view”.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-02-discussion-structure
- task_id: discussion-section-3
- candidate_id: discussion-section-3-v01
- candidate_sha256_lf: 179119e3dc60b83aae8eefddcbc625ab5c386f811ddb2f7bddf097246ef99066
- context_id: evaluation-02-discussion-structure
- profile.id: discussion-structure
- profile.version: 0.4
- evaluator_id: supplied by main agent at launch or in a separate message
