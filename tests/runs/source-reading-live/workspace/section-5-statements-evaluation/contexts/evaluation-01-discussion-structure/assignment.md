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

Evidence support: Assess support within the permitted local manuscript evidence, especially the Fig. 9 comparison and gamma amplitude boundary, the tonic-offset estimate and separate pulse simulations, and the scope of the model and its proposed competitive extension. The permitted notes on the three cited studies are manuscript source summaries, with independent citation verification outside this review.

Preservation: No preservation comparison is required.

## Return

Review file: Work: outputs/evaluators/discussion-structure/section-5-statements-shared-statements-e01-review.json

Use review format 0.4. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Instructions and permitted sources

Read one source per tool call. Replace `<source-id>` with its ID from the lists below. Use the continuation command only when you need more of that source.

```powershell
python -B 'D:/WORK/Salvador/repo/writing/tools/read_evaluation_source.py' 'D:/WORK/Salvador/repo/writing/tests/runs/source-reading-live/workspace/section-5-statements-evaluation/contexts/evaluation-01-discussion-structure/assignment.md' '<source-id>' --workspace 'D:/WORK/Salvador/repo/writing/tests/runs/source-reading-live/workspace'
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

- section-5-statements-shared | Use the file and passage under **Text to assess**.
- section-purpose | Section 5 contract and paragraph jobs | Materials: work_notes/plan_4_4_section_5_statements.md | Read only these lines (inclusive): 9, 54–56, 71–73, 90–92, 105–107.
- prior-work-notes | Local source notes for the three prior-work comparisons | Materials: work_notes/plan_4_4_section_5_statements.md | Read only these lines (inclusive): 82, 84, 86, 123, 125.
- section-3-loading | Earlier Discussion statements on loading estimate and transient loading | Materials: work_notes/plan_4_4_section_3_statements_4.md | Read only these lines (inclusive): 17–25.
- section-4-fidelity | Preceding Discussion statements defining and interpreting fidelity | Materials: work_notes/plan_4_4_section_4_statements.md | Read only these lines (inclusive): 13–44.
- discussion-plan-logic | Plan 4.4 paper-level argumentative progression | Materials: work_notes/plan_4_4_enriched.md | Read only these lines (inclusive): 13–15.
- terminology | Model fidelity, loading threshold, and protection terminology | Materials: work_notes/main_terminology.md | Read only these lines (inclusive): 47–117.
- results-fidelity-threshold | Results ?2.7, Fig. 9 comparison and hypothetical circuit | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 235–243, 253–259.
- results-loading | Results ?2.6, tonic-offset estimate and pulse simulations | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 197–207, 224–226, 231–233.
- results-wm-circuit | Results ??2.3?2.5, operating points, forcing, switching and conditional retention | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 111–123, 127–129, 137–149, 175–181, 185–187, 212, 217.
- results-harmonic-balance | Results ?2.1, periodic response, mean rates and rate-plane geometry | Materials: work_notes/source_extracts/Results_clean_text.md | Read only these lines (inclusive): 24–43.

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: evaluation-01-discussion-structure
- task_id: section-5-statements-evaluation
- candidate_id: section-5-statements-shared
- candidate_sha256_lf: 722d36ba15a4513b7823f77375f71b7cfc08cd881feb9c5629d217498bbcb987
- context_id: evaluation-01-discussion-structure
- profile.id: discussion-structure
- profile.version: 0.4
- evaluator_id: supplied by main agent at launch or in a separate message
