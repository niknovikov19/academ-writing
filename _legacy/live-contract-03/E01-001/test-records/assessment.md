# E01-001 assessment

The source-ID-only contract passed one live evaluation-only trial. A fresh main agent prepared two assignments, launched independent evaluators in parallel, received their first returns and validated both as review format 0.3. All three agents used Sol 6.1 / medium. No writer ran and no receipt correction was needed.

The test also exposed a separate target-path limitation and a smaller assignment-readability issue. Those findings remain open; no workflow code or instructions were changed during this trial.

## Assessment basis

[case.json](case.json) retains the exact operator-written request implementing the author-approved test, supplied evaluation settings and seven expectations recorded before launch. It is not a historical writing request. The main agent received only that request/settings, roots, execution limits and the [exact launch](main-launch.md), followed by the [snapshot clarification](operator-followups.json). It received no prepared assignment, candidate binding, source shortlist, expected score or prior verdict.

| Expectation | Observed result |
| --- | --- |
| Task and target | Exact evaluation request retained, including final newline. Existing Section 2 input is bound as an input snapshot at statement level. No writer result, earlier writing request or comparison was invented. |
| Clean submission | Both actual assignments identify the evaluation task, fixed target, roots, profile, guidance, context, review destination and return IDs. The request is quoted as assessment reference. Operational history and trial controls are excluded. Source labels could be more readable; see below. |
| Independent execution | Actual runtime settings confirm Sol 6.1 / medium for main and both workers. Two fork-none evaluators launched before the first completion. No writer, worker replacement or second pair. |
| Reading boundaries | Each profile's writing dependencies, evaluator rules, scoring and Review-only field contract are listed and pinned. Evaluators read their Markdown assignments and listed files; they did not need management JSON. Citation/figure verification and revision preservation were explicitly excluded. |
| Source-ID response | Both first returns use version 0.3. Every `sources_used` entry contains only a permitted `source_id`, including the fixed target ID. No permission-description field or label correction. |
| Receipt and reasons | Both actual validation commands passed. Independent checks confirm assignment/context/candidate/source identities and consistent coverage, scores and disposition. Reasons are passage-specific; no required repairs were identified. |
| Stop and integrity | One pair recorded, review_round 1, revisions/resets 0, writer ID null, input candidate author-unreviewed. All 74 pinned shared/supplied files are unchanged. Snapshot and original have identical content. |

## Target-path limitation

Before creating the packets, main found that `tools/review.py` resolves `candidate.path` through a function that permits only files inside the working workspace. The documented shared-source setup therefore could not use the external manuscript file directly. A symbolic link would also be rejected after resolution. No link was created.

The operator explicitly allowed the one required recovery snapshot to serve as the evaluator target for this trial, lifting its management-only reading restriction. Main used that same single file for the input binding, target source ID and review validation, while retaining the shared source path as provenance and checking equality before dispatch and receipt. This clarification changed file delivery, not the request, criteria or target text. No additional manuscript copy or utility change was made.

Thus, the live result establishes format-0.3 handoff and receipt for a workspace-local fixed target. Direct external-candidate validation remains unsupported. The recovery must not be mistaken for an agreed general requirement that every evaluator receive a copied manuscript.

## Assignment readability

Many link titles repeat internal IDs, for example `section-1-statements` and `prototype-scoring`, instead of showing readable titles alongside those IDs. Paths and meanings remain recoverable, and workers completed their tasks, but the main-agent procedure and assignment template call for clear source titles. This is a minor remaining presentation issue; the trial does not justify saying that every aspect of the submission is polished. Original assignments remain unchanged.

## Judgment and direct outputs

General writing scored G1-G4 2; Discussion structure scored D1-D4 2. Both dispositions are satisfactory. The general review checks the STP rationale, operating-point dependence, time-averaged geometry, associative experimental predicates, explicit baseline and deliberate parameter selection. The Discussion review checks the three paragraph jobs, their progression from Section 1, interpretive use of the model results, literature roles and limits. These observations match the assigned text and supplied section contract. Neither review claims comparison with a prior revision or verification of unread papers/figures. No clear unsupported restriction or rationale/text contradiction was found in the independent spot-check.

Visible runtime retains actual launches, identity follow-ups, source reads, completion messages and receipt commands. Workers used their own configured profiles and returned reviews rather than manuscript edits. Some combined reads were truncated, followed by focused reads. This is an observed efficiency issue already identified for later work. The main agent's final response accurately reports one limited review pair and the target-path limitation.

[checks.json](checks.json) records independent structural, identity and state checks. Visible runtime exports exclude hidden reasoning, privileged inputs and encrypted launch text. They are not a complete access or consumed-context audit. No scores were prescribed. One all-satisfactory pair does not establish defect-detection sensitivity or exercise repair, revision or reevaluation. No second round was run.
