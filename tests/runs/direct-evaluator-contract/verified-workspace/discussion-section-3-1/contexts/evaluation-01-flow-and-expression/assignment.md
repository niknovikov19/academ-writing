# Evaluator assignment

Materials folder: D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: D:/WORK/Salvador/repo/writing/tests/runs/direct-evaluator-contract/verified-workspace/discussion-section-3-1

## Text to assess

Text: Discussion Section 3.1, Continuous statements

File: Work: original.md

Passage: Read only these lines (inclusive): 17–33.

Development level: Statements, Continuous view

## Evaluation

Read [Flow and expression](<D:/WORK/Salvador/repo/writing/instructions/writing/flow-and-expression.md>) directly. Its source ID is `flow-and-expression` and its assigned version is `1.0`.

Assess these groups once each: G1a, G1b, G2a, G2b. Ask the same question for each group: “Does the text you are evaluating follow these instructions?”

Preservation: No preservation comparison is required.

## Return

Review file: Work: outputs/evaluators/flow-and-expression/discussion-section-3-1-v00-statements-e01-review.json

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
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/direct-evaluator-contract/verified-workspace/discussion-section-3-1/contexts/evaluation-01-flow-and-expression/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing/tests/runs/direct-evaluator-contract/verified-workspace'
```

- discussion-section-3-1-v00 | Use the file and passage under **Text to assess**.
- section-purpose | Section 3 contract and statement-plan form | Work: original.md | Read only these lines (inclusive): 11–13.
- loading-results | Results Section 2.6 on WM loading | Materials: work_notes/source_extracts/Results_clean_text.md | Include “#### 2.6 Effects of alpha and gamma oscillations on loading of information into WM” and stop before “#### 2.7 Tradeoff between retention fidelity and robustness to loading”.
- section-3-1-support | Evidence and source mapping for Section 3.1 | Materials: work_notes/plan_4_4_section_3_sources.md | Include “## 3.1:P1” and stop before “## 3.2:P1”.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-01-flow-and-expression
- task_id: discussion-section-3-1
- candidate_id: discussion-section-3-1-v00
- candidate_sha256_lf: 35c10f1fe2208fb8f0ca3aca3cf1aef15477cf217307697e71a93e1feb114996
- context_id: evaluation-01-flow-and-expression
- profile.id: flow-and-expression
- profile.version: 1.0
- evaluator_id: supplied by main agent at launch or in a separate message
