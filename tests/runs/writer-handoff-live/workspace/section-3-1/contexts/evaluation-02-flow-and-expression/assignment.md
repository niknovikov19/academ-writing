# Evaluator assignment

Materials folder: D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: D:/WORK/Salvador/repo/writing/tests/runs/writer-handoff-live/workspace/section-3-1

## Text to assess

Text: Discussion Section 3.1, Continuous view, both paragraphs

File: Work: outputs/writer/section-3-1-statements-v03.md

Passage: Whole file.

Development level: Statements, Continuous view

## Evaluation

Read [Flow and expression](<D:/WORK/Salvador/repo/writing/instructions/writing/flow-and-expression.md>) directly. Its source ID is `flow-and-expression` and its assigned version is `1.0`.

Assess these groups once each: G1a, G1b, G2a, G2b. Ask the same question for each group: “Does the text you are evaluating follow these instructions?”

Preservation: Assess against the original for comparison.

## Return

Review file: Work: outputs/evaluators/flow-and-expression/section-3-1-statements-v03-statements-e02-review.json

Use review format 0.4. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Workflow guidance

Open these files directly. Report each consulted file by its source ID.

- evaluator-procedure | [Evaluator procedure](<D:/WORK/Salvador/repo/writing/instructions/workflow/evaluator.md>) | Whole file.
- evaluator-sources | [Evaluator source boundaries](<D:/WORK/Salvador/repo/writing/instructions/workflow/evaluator-sources.md>) | Whole file.
- development-levels | [Development levels](<D:/WORK/Salvador/repo/writing/instructions/workflow/development-levels.md>) | Whole file.
- assignment-boundary | [Assignment boundaries](<D:/WORK/Salvador/repo/writing/instructions/workflow/assignment-boundary.md>) | Whole file.
- review-skeleton | [Review skeleton](<D:/WORK/Salvador/repo/writing/templates/review.json>) | Whole file.
- review-contract | [Review field contract](<D:/WORK/Salvador/repo/writing/templates/README.md>) | Include “## Review” and continue to the end of the file.
- writing-review-scoring | [Scoring rules](<D:/WORK/Salvador/repo/writing/instructions/evaluation/scoring.json>) | Whole file.

## Manuscript and local context

Use the command for one manuscript source per tool call. Replace `<source-id>` with an ID from the list below. Use the continuation command only when you need more of that source.

```powershell
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/writer-handoff-live/workspace/section-3-1/contexts/evaluation-02-flow-and-expression/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing/tests/runs/writer-handoff-live/workspace'
```

- section-3-1-statements-v03 | Use the file and passage under **Text to assess**.
- section-2 | Preceding Discussion section | Materials: work_notes/discussion_sections_1_2_prose.md | Read only these lines (inclusive): 13–19.
- section-3-2 | Following Discussion subsection | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 35–52.
- paragraph-roles | Section 3.1 paragraph roles and annotations | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 75–110.
- results-loading | Results 2.6 and Figs. 7 and 8 (local extract) | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 197–209, 220–233, 248.
- loading-rationale | Loading proxy and paragraph division (manuscript notes) | Materials: work_notes/plan_4_4_section_3_sources.md | Read only these lines (inclusive): 355–367.
- literature-context | Literature support and access notes for Section 3.1 | Materials: work_notes/plan_4_4_section_3_sources.md | Read only these lines (inclusive): 131–137, 255–261.
- terminology | Mean-rate shifts and loading-threshold terminology | Materials: work_notes/main_terminology.md | Read only these lines (inclusive): 7–46, 75–90.
- results-competition | Results 2.7 and Fig. 9C hypothetical competitive extension | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 255–259.
- original-for-comparison | Original for comparison. Check that the revision preserves the established scientific meaning and qualifications. | Work: inputs/section-3-1-statements-v02.md | Whole file.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-02-flow-and-expression
- task_id: section-3-1
- candidate_id: section-3-1-statements-v03
- candidate_sha256_lf: 9fefcaa2989e3a69393d16e653714d1a1e493c23cfaa67c90c9e2fa10da7d975
- context_id: evaluation-02-flow-and-expression
- profile.id: flow-and-expression
- profile.version: 1.0
- evaluator_id: supplied by main agent at launch or in a separate message
