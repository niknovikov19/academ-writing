# 4. Iterative loop

**Ready to launch.** This run starts at the original Section 3.1 (`v00`) and allows up to three checked repairs. The author launches a fresh main agent and reviews its reports. [Test plan](../../../docs/shared-writing-instructions-prototype/README.md#four-workflow-tests)

## Launch

1. Open a fresh Codex chat in this repository with **Sol 6.2** (`gpt-6.2-sol`) and **medium** reasoning.
2. Paste the prompt in [handoff.md](handoff.md). The prompt supplies the Materials and workspace paths through the setup record.
3. Review the main agent's stop reason, remaining findings, and linked reports.

## Prepared inputs

- [Setup record](setup.json) records paths, expected settings, source and ruleset digests, and the verbatim section heading.
- [Frozen v00 excerpt](inputs/v00.md) contains lines 17–34 of the original Continuous statement plan. It isolates the selected passage from repeated wording in the Annotated view for task-marker setup.
- [Evidence scope](inputs/evidence-scope.json) provides the same nine supporting passages as the baseline evaluation. The main agent resolves the paths for its workspace and records any evidence changes required during the run.
- [Iteration policy fixture](inputs/iteration-policy.json) authorizes up to three checked repairs. The main agent saves a task-local policy before the first evaluation.

The main agent creates the session, task, assignments, receipts, candidate files, and reports under `workspace/` during the run.

Setup checks passed for the source and ruleset digests and evaluator assignment preparation.

## Review the run

- Check that the main agent evaluated `v00` first, mapped each repair to a validated finding, used the same writer for subsequent repairs, and launched a fresh evaluator for each checked revision. Each writer and evaluator assignment should bind the same ruleset version and digest.
- Check the repair count, stop reason, remaining findings, and latest candidate's assessment status. A satisfactory review, a blocker, or an unchanged writer return can end the run before the three-repair limit.
- Open `combined-review.md` in the task folder and `statement-progression-*.md` if at least two revisions passed writer checks. Compare the first and last reviewed versions against the shared rules and source evidence. Look for missed rules and changes to scientific meaning.
