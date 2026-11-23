# Evaluation profiles

| Profile | What it checks |
| --- | --- |
| [General writing](general-writing.json) | Nine criteria on scientific claims, sentence construction, local flow, terminology, and economy. |
| [Discussion structure](discussion-structure.json) | Six criteria on paragraph purpose, argument progression, interpretation, prior work, limits and alternatives, and implications. |

Each profile is a shared, versioned set of questions. Its `instruction_refs` point to [academic writing guides](../writing/README.md) relative to the Workflow root. Its `scoring_ref` points to the shared [0–2 scale](scoring.json) relative to the profile folder. The main agent links the configured profile and its dependencies in the assignment and keeps them fixed during the review.

The questions define what each score measures. Each `rule_sections` entry names a guide ID from `instruction_refs` and can select an exact heading with `#`, as in `writing-expression#parallelism-and-sentence-load`. The cited sections supply the applicable rules and their conditions.

See the [main-agent evaluation procedure](../workflow/main-agent/evaluation.md#prepare-evaluator-assignments) for scope and dispatch, and the [evaluator procedure](../workflow/evaluator.md#evaluate) for applicability, scoring, and return.
