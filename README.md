# Academic writing workflow

This repository develops an AI workflow for academic manuscript revision. The main agent manages the author's request, delegates writing and evaluation, validates returns and reports results to the author.

The workflow prepares writer and evaluator assignments, runs two evaluation profiles in parallel when applicable, and validates reviews. Reviews use format 0.4 and report source IDs. The main agent defines reading boundaries and evaluators use a shared source command to read within them. Iterative revision starts with evaluation of the selected text and uses the author's repair limit. Fresh evaluators assess each revision. Manuscript revisions are returned as separate candidates for author review.

## Work on a manuscript in chat

Open a Codex session in this repo and say **“Start a writing session”**, or begin with a manuscript request. Give the paper project folder and a new session folder under `work/`, or confirm the paths the main agent suggests. Wait for `WRITING_MODE_ENTERED`, which names both folders. Each task gets its own folder inside the session folder. Continue in the same chat to review candidates and request edits.

- “Evaluate Section 5.1 of the Discussion statements.”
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
