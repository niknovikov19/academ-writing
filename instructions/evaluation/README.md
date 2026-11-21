# Prototype evaluation profiles

The author selected two parallel reviews: [general writing](general-writing.json) and [structure and Discussion function](discussion-structure.json). Each has four scored criteria. Both use the shared [0–2 scale](scoring.json). These are a prototype subset, not the complete evaluation inventory.

Read each profile's linked instruction units whole, at their shared paths. Paths in `instruction_refs` are relative to Workflow; `scoring_ref` is relative to the profile folder. The profiles identify evaluation questions and their rule sections without copying the writing rules into assignments. Shared role instructions and evidence sources must also be listed explicitly in each assignment. The three restored instruction units come from `_postpone/writing-guides/instructions/`; only obsolete process commands and references were adapted. Other deferred guides and the original teaching PDFs remain outside routine evaluator reading.

An evaluation profile is a shared, versioned set of criteria. The main agent uses the evaluation profiles configured for the task; it does not create criteria while preparing an assignment. Each assignment links its evaluation profile, whose version and contents remain fixed during that review. New review files use format 0.3 and report consulted source IDs only. The main agent's assignment/context defines the corresponding files and reading boundaries; the evaluator does not repeat those descriptions in its source report.

## Scoring

Score each criterion separately, using the largest repair required by its supported findings. A substantial repair scores 0, local repairs alone score 1, and no required repair scores 2. Number of findings alone does not determine repair size. The same problem may affect several criteria; reference it without inflating the number of distinct problems. Reasons and located findings must support judgments; a stylistic preference alone is not a required repair.

Every assessed criterion has one score and a rationale. Scores 0 and 1 require at least one finding linked to that criterion. A finding records whether it needs local or substantial repair. A missing evidence item gives the affected criterion `not_assessed`, with a reason and no score. It does not lower the score of independently assessable criteria. An inapplicable criterion also has a reason and no score. Do not mark a missing required function inapplicable merely to obtain a pass.

There are no means, totals, weights or compensating scores. A profile is satisfactory only when every applicable criterion was assessed and scored 2. An all-inapplicable review cannot establish a satisfactory result. A usable incomplete review has disposition `insufficient_context`, retaining any supported findings. A complete review with a required repair has disposition `repair_needed`. Execution failure uses `unable_to_complete`, with an explanation. See the [review contract](../../templates/README.md#review).

## Scope and overlap

The general-writing evaluator examines scientific formulation, grammar and local connections. The Discussion evaluator examines paragraph jobs, progression and interpretive function. Some overlap is expected; independence is more important than forcing an artificial partition. Neither evaluator reads the other's assignment, report or rationale. The main agent reconciles duplicate findings after both return and presents consequential disagreements to the author.

Both assess the same fixed candidate, at the same development level and under the same author request. Each receives only the evidence needed for its criteria. The assignment must state the scientific evidence scope explicitly: preservation against the original and supplied context, verification against individually listed primary sources, or both. These profiles do not silently decide that scope or authorize retrieval. A preservation comparison cannot certify that the original claims or citations are correct. A claim of source verification needs the relevant source passages; missing required evidence remains unassessed.

The author treats independent citation verification as a separate evaluation, usually low-priority. It is excluded from the first live parallel trial: assess preservation against the original and supplied manuscript context without independently verifying cited papers. Retain ordinary checks on attribution, qualifications and how literature is used in the argument. Do not report unverified citations as verified or invent a citation-verification profile during this trial.

For statement-level work, require deliberate grammar and ordered argument steps, not final-prose polish or one statement per eventual sentence. Discussion jobs apply according to this passage's role in the larger section; every paragraph need not contain literature, limitations or every Discussion function. Whole-paper completeness is outside a passage review unless explicitly assigned. Annotations aid interpretation but cannot compensate for absent logic in the candidate or impose new fixed wording.

## Parallel receipt

Use two fresh evaluators with separate contexts and unused review paths. Prepare both before dispatch, then start both without waiting for the first result. Keep the candidate fixed until both have returned or a blocker is reported. Each review receives its own contract and identity check. The two reviews form one evaluation round; main-agent records are updated by the main agent only. These profiles do not authorize revision, restart or manuscript placement. Main-agent section 11 governs an authorized bounded revision cycle, with fresh evaluators for each candidate.
