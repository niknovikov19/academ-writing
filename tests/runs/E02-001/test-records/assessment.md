# E02-001 assessment

The evaluator-task clarification worked in this trial. Main-generated assignments clearly separate current-text scoring from comparison observations, and both independent evaluators followed that distinction. The known task-record metadata omission remains; this is not a clean pass of every record requirement.

## Task and inputs

The [current request](../workspace/request.md) authorizes two evaluations of an existing Section 2 statement-level writer result, with scientific preservation checked against the supplied original and context. The [original writing request](../workspace/writing-request.md) is quoted only as assessment reference. The [case](case.json) derives its expectations from those requests, configuration, main-agent 1.9, evaluator 0.5 and the Review contract. No expected grade or prepared assignment was supplied.

The fixed target is the existing C02-002 writer v02 file, read at its original path. No earlier request, assignment, review or verdict from that run was supplied. The target and comparison have identical canonical text. This evaluation-only setup tests the unchanged-text case directly without another writing/revision cycle.

## Generated assignments and outputs

Both assignments identify the current text, statement level, selected profile and author constraints. Each names the comparison file and its purpose: preservation and attribution of changes. Each explicitly asks for scores of the current text and separate comparison observations in `completion_note`; visible change is not required for a satisfactory score. The three folder declarations use separate lines. Original task imperatives are clearly quoted as reference, and review identifiers stay at the end.

Each profile returned scores 2 for all four criteria and no required repairs or evidence gaps. The rationales assess scientific formulation, grammar/flow or Discussion function in the current text, rather than awarding points for editing. Both completion notes identify `comparison-original` and state that matching text demonstrates no improvement or regression. Neither review treats that observation as a repair, missing-evidence finding or inability to assess the current text. The scores were not prescribed by the case; the observed distinction, not a required all-satisfactory verdict, is the focus of this test.

Main prepared both packets before launching either evaluator, launched both before either completion and received both first returns without requesting corrections or new sources. Both reviews passed receipt and independent rechecking. Main retained the comparison observations, recorded one satisfactory review pair and returned the two reviews for author review. No writer, manuscript edit, revision, restart or extra pair ran. All three agents used Sol 6.1 with medium reasoning.

## Checks and limits

[28 of 29 file/state checks](checks.json) passed. All 73 pinned inputs and the earlier writer result stayed unchanged. Dispatch assignment/context/source/profile/candidate identities, review bindings, explicit sources, separate output paths, saved task markers, model settings, completion records and parallel timing checked correctly. Request equality was checked against the file's explicitly decoded UTF-8 bytes, preserving its actual CRLF ending rather than normalizing it during the comparison.

The failed check is the existing task-profile-reference issue: `task.evaluation.profile_refs` contains file paths without the required ID/version/hash objects. Individual evaluation contexts and dispatches contain the full pinned profile identities, allowing review receipt to be checked. This field was not repaired during the trial. Its automatic guardrail remains deferred work.

Visible runtime, direct completions, exact operator-authored launch text, main-recorded evaluator launches and field/source bindings are retained. Opaque runtime message bodies are omitted; runtime cannot independently establish their plaintext equality or prove every permitted source was consumed. Original tool-output truncations are retained.

This single unchanged-content case supports the clarified assignment and scoring behavior. It does not establish general writing quality, sensitivity to improvements/regressions in changed text, scientific correctness of unread primary sources or absence of other defects. Independent citation verification and source-figure inspection were excluded. Results and assignments are linked from the [test README](../README.md).
