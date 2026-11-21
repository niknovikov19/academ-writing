# Academic writing workflow

This repository develops an AI workflow for academic manuscript revision. The main agent manages the author's request, delegates writing and evaluation, validates returns and reports results to the author.

The [Section 4 revision trial](tests/runs/R01-001/README.md) used one repair round and awaits author review. The [evaluator retest](tests/runs/E02-002/README.md) and earlier tests remain available for review: [E02-001](tests/runs/E02-001/README.md), [C02-002](tests/runs/C02-002/README.md), [C02-001](tests/runs/C02-001/README.md), [C01-001](tests/runs/C01-001/README.md).

Implemented: writer preparation/execution, two parallel evaluator profiles, scoring and review validation. New reviews use format 0.3 and report source IDs only; the main agent defines the corresponding files and reading boundaries. A bounded revision cycle is implemented: the same writer receives repairs, fresh evaluators review the revision, and the main agent returns the result for author review. The agreed prototype allows at most one revision. In-place manuscript placement remains unimplemented.

| Location | Purpose |
| --- | --- |
| [instructions/](instructions/README.md) | Active main-agent, writer and evaluator instructions. |
| [Evaluation profiles](instructions/evaluation/README.md) | General writing and Discussion structure; four criteria each, scored 0-2. |
| [templates/](templates/README.md) | Current assignment and record formats. |
| [tools/](tools/) | Assignment handling, UTF-8 records and review validation. |
| [Evaluation contract](docs/main-evaluator-validator-contract.md) | Explanation of inputs, outputs and responsibilities. |
| [materials/](materials/README.md) | Manuscript sources for prototype work. |
| [tests/](tests/README.md) | Current automated checks. |

Current plans:

- [Minimal prototype](plans/minimal-prototype.md): remaining work toward a complete writing/evaluation/revision cycle.
- [Later work](plans/later-work.md): identified follow-ups outside that immediate path.

Writing, parallel evaluation and the current source-ID reporting contract have live evidence. Evaluators can read an explicitly bound shared target directly. Controlled continuations exercised a self-contained repair task, revision by the same writer and fresh parallel reevaluation. A focused unchanged-content trial exercised the distinction between current-text scores and comparison observations. General defect-detection sensitivity, scientific-disagreement handling and return with unresolved repairs at the revision limit remain untested. The current retest recorded complete evaluation-profile metadata. Earlier runs sometimes omitted IDs, versions and hashes from the task summary.

[_legacy/](./_legacy/README.md) holds completed runs, superseded documents and historical records. Do not read it during ordinary project work. [_postpone/](./_postpone/README.md) holds useful deferred reference material; do not update it with routine progress.
