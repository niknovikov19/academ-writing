# Evaluator assignment

Materials folder: D:/WORK/Salvador/repo/writing/materials/wm-osc-paper/project

Workflow folder: D:/WORK/Salvador/repo/writing

Work folder: section-5-statements-evaluation

## Text to assess

Text: Discussion Section 5 statement plan, Continuous view

File: Materials: work_notes/plan_4_4_section_5_statements.md

Passage: Include “## Continuous view” and stop before “## Annotated view”.

Development level: Statements, Continuous view

## Evaluation

Profile: Structure and Discussion function (discussion-structure)

Evidence support: Check the model claims against the Results extract and the model-specific terminology. Use the Section 5 contract and neighboring statements to assess its role within the Discussion. Use the local annotations and derived Discussion notes to assess how prior work is used in the argument. The supplied material includes attributed notes and paraphrases for those papers; independent citation verification is outside this round.

Preservation: No preservation comparison is required.

## Return

Review file: Work: outputs/evaluators/discussion-structure/section-5-statements-evaluation-shared-statements-e01-review.json

Use review format 0.4. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Instructions and permitted sources

Read one source per tool call. Replace `<source-id>` with its ID from the lists below. Use the continuation command only when you need more of that source.

```powershell
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/source-reading-verification/workspace/section-5-statements-evaluation/contexts/evaluation-01-discussion-structure/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing/tests/runs/source-reading-verification/workspace'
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

- section-5-statements-evaluation-shared | Use the file and passage under **Text to assess**.
- section-purpose | Section 5 contract | Materials: work_notes/plan_4_4_section_5_statements.md | Read only these lines (inclusive): 9.
- section-5-annotations | Section 5 paragraph purposes and support annotations | Materials: work_notes/plan_4_4_section_5_statements.md | Read only these lines (inclusive): 56–58, 61, 63, 65, 67, 69, 73–75, 78, 80, 82, 84, 86, 88, 92–94, 97, 99, 101, 103, 107–109, 112, 114, 116, 118.
- model-terminology | Discussion terminology for fidelity, loading and protection | Materials: work_notes/main_terminology.md | Read only these lines (inclusive): 47–120.
- section-3-loading | Section 3.1 loading and proposed protection | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 17–34.
- section-4-context | Section 4 Continuous view and transition context | Materials: work_notes/plan_4_4_section_4_statements.md | Read only these lines (inclusive): 11–45.
- results-harmonic-balance | Results 2.1: harmonic balance, validation and time-averaged state geometry | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 24–44.
- results-model-and-retention | Results 2.3?2.5: WM model, retention and switching | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 111–196.
- results-loading | Results 2.6: tonic offset and brief stimulus tests | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 197–234, 248.
- results-fidelity-and-protection | Results 2.7: joint effects, amplitude boundaries and competition hypothesis | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 235–244, 253–260.
- local-literature-notes | Derived Discussion notes on the three prior-work comparisons | Materials: work_notes/source_extracts/Discussion_upd_4_text.md | Read only these lines (inclusive): 1510, 1526–1527, 1543.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-01-discussion-structure
- task_id: section-5-statements-evaluation
- candidate_id: section-5-statements-evaluation-shared
- candidate_sha256_lf: 722d36ba15a4513b7823f77375f71b7cfc08cd881feb9c5629d217498bbcb987
- context_id: evaluation-01-discussion-structure
- profile.id: discussion-structure
- profile.version: 0.4
- evaluator_id: supplied by main agent at launch or in a separate message
