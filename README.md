# Academic writing workflow

This repository develops an AI workflow for academic manuscript revision. The main agent manages the author's request, delegates writing and evaluation, validates returns and reports results to the author.

The workflow prepares writer and evaluator assignments, runs two evaluation profiles in parallel when applicable, and validates reviews. Reviews use format 0.3 and report source IDs. The main agent defines the files and reading boundaries. Iterative revision starts with evaluation of the selected text and uses the author's repair limit. Fresh evaluators assess each revision. Manuscript revisions are returned as separate candidates for author review.

## Work on a manuscript in chat

Open a Codex session in this repo and say **“Start a writing session”**, or begin with a manuscript request. Continue in the same session as you review candidates and request edits. The main agent resolves file paths, prepares the assignments, and links the results.

- “For a test, use the prototype manuscript. Evaluate paragraph 2 of Discussion Section 2 at statement level.”
- “Move the qualification in the second statement to the first statement.”
- “Revise that paragraph for clarity. Allow one repair round.”

See the [main-agent procedure](instructions/workflow/main-agent.md#start-a-writing-session) for how the session handles follow-ups. The main agent's [subagent settings](instructions/workflow/main-agent/subagent-settings.json) default writer and evaluator launches to Sol 6.2 with medium reasoning. The main agent uses the chat session's settings.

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
