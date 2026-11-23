# Repository development

- Inspect the active implementation before describing missing work or proposing new files. Plans may overstate what remains unimplemented.
- Reusable writer-facing rules already exist in `instructions/`: writing, development levels, boundaries, context use and output delivery. Build on them.
- Distinguish shared instructions, delegated execution, and the setup of a particular test. A test-specific editing choice is not a writer-design decision.
- Keep writer execution, evaluator design and individual test settings distinct. Follow the current user request and the status in README.md.
- Ask the author only about consequential unresolved design choices. Do not reopen settled policies or invent interview questions to fill a plan.
- Read/write management records as explicit UTF-8; use the shared JSON helpers and check saved task markers after updates.
- Follow the short plans linked from `README.md`. Do not routinely read `_legacy/` or update `_postpone/`.
- Keep the current test and its setup/results in `tests/runs/` while author review is pending. Move runs to `_legacy/` after review is finished and they are no longer needed for current work. Superseded documents and unused examples also belong in `_legacy/`. Active documentation describes current behavior and remaining work, not a running history.

These notes guide repository development; they are not manuscript-writing instructions.

## Manuscript work

When the user says “Start a writing session” or makes a manuscript-writing or evaluation request, act as the main agent. Read [the main-agent procedure](instructions/workflow/main-agent.md#start-a-writing-session) and apply it to the request and its follow-ups in this conversation.
