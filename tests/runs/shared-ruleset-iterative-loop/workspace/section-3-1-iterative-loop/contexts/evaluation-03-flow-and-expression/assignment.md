# Evaluator assignment

Materials folder: D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: D:/WORK/Salvador/repo/writing/tests/runs/shared-ruleset-iterative-loop/workspace/section-3-1-iterative-loop

## Text to assess

Text: Discussion 3.1, Continuous-view paragraphs 1 and 2

File: Work: outputs/writer/section-3-1-statements-v02.md

Passage: Whole file.

Development level: Statements, Continuous view

## Evaluation

Read [Flow and expression](<D:/WORK/Salvador/repo/writing/instructions/writing/flow-and-expression.md>) directly. Its source ID is `flow-and-expression` and its assigned version is `1.0`.

Assess these groups once each: G1a, G1b, G2a, G2b. Ask the same question for each group: “Does the text you are evaluating follow these instructions?”

Preservation: Assess against the original for comparison.

## Return

Review file: Work: outputs/evaluators/flow-and-expression/v02-statements-e03-review.json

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
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/shared-ruleset-iterative-loop/workspace/section-3-1-iterative-loop/contexts/evaluation-03-flow-and-expression/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing/tests/runs/shared-ruleset-iterative-loop/workspace'
```

- v02 | Use the file and passage under **Text to assess**.
- section-purpose | Section 3 contract | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 13.
- preceding-framework | Section 2 Continuous view | Materials: work_notes/plan_4_4_section_2_statements.md | Read only these lines (inclusive): 13–40.
- following-topic | Section 3.2 opening topic in Continuous view | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 35–39.
- p1-annotations | Section 3.1 P1 purpose and annotations | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 79–81, 84, 86, 88, 90, 92.
- p2-annotations | Section 3.1 P2 purpose and annotations | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 96–98, 101, 103, 105, 107, 109.
- terms | Terminology for regimes, mean-rate shifts and loading threshold | Materials: work_notes/main_terminology.md | Read only these lines (inclusive): 7–45, 75–89.
- loading-results | Results 2.6 loading estimate, Figure 7 comparisons and Figure 8 simulations | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 197–207, 222–233.
- competitive-evidence | Local support for competitive protection hypothesis | Materials: work_notes/plan_4_4_section_3_sources.md | Read only these lines (inclusive): 131–136.
- literature-support | Local checked source summaries for encoding, filtering and selective gating | Materials: work_notes/plan_4_4_section_3_sources.md | Read only these lines (inclusive): 255–261.
- original-for-comparison | Original for comparison. Check fidelity of the revision to the original scope and claims, and identify introduced issues. | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 17–34.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-03-flow-and-expression
- task_id: section-3-1-iterative-loop
- candidate_id: v02
- candidate_sha256_lf: 189b4485e516ae0886da0633d23406e0d872e42e190e298ca0fbe7b46815f854
- context_id: evaluation-03-flow-and-expression
- profile.id: flow-and-expression
- profile.version: 1.0
- evaluator_id: supplied by main agent at launch or in a separate message
