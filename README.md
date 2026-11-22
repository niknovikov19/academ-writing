# Academic writing workflow

This repository develops an AI workflow for academic manuscript revision. The main agent manages the author's request, delegates writing and evaluation, validates returns and reports results to the author.

Implemented: writer preparation/execution, two parallel evaluator profiles, scoring and review validation. New reviews use format 0.3 and report source IDs only; the main agent defines the corresponding files and reading boundaries. A bounded revision cycle is implemented: the same writer receives repairs, fresh evaluators review the revision, and the main agent returns the result for author review. Each authorized cycle uses its task configuration's revision limit. In-place manuscript placement remains unimplemented.

| Location | Purpose |
| --- | --- |
| [Instructions](instructions/README.md) | Workflow procedures, academic writing guides, and evaluation profiles. |
| [Evaluation profiles](instructions/evaluation/README.md) | Nine general-writing criteria and six Discussion-structure criteria, scored 0–2. |
| [templates/](templates/README.md) | Current assignment and record formats. |
| [tools/](tools/) | Assignment handling, UTF-8 records and review validation. |
| [Evaluation contract](docs/main-evaluator-validator-contract.md) | Explanation of inputs, outputs and responsibilities. |
| [materials/](materials/README.md) | Manuscript sources for prototype work. |
| [tests/](tests/README.md) | Current automated checks. |

Current plans:

- [Evaluation criteria inventory](plans/evaluation-criteria-inventory.md): current criteria and upcoming scoring tests.
- [Later work](plans/later-work.md): identified follow-ups outside that immediate path.

[_legacy/](./_legacy/README.md) holds completed runs, superseded documents and historical records. Do not read it during ordinary project work. [_postpone/](./_postpone/README.md) holds useful deferred reference material; do not update it with routine progress.
