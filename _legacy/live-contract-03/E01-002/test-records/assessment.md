# E01-002: shared-target fix and rerun

The path fix passed the live rerun. A fresh main agent prepared both assignments and launched two isolated evaluators in parallel, all Sol 6.1 / medium. Both evaluators read the shared Section 2 file in Materials directly. Both first-return format-0.3 reviews passed validation. No snapshot-delivery exception, link, extra content copy or receipt correction was required.

## Change and checks

`tools/review.py` now resolves an explicitly bound absolute candidate path in the same way as an absolute context-source path. Relative candidates keep their existing path checks. Target hashes, candidate/context file agreement, permitted source IDs, coverage and score/finding consistency remain checked. Review outputs must still be inside the working workspace. The main-agent instructions distinguish the private recovery binding from the current shared-target binding.

A focused regression check exercises both profiles against an external target, verifies that validation changes no input files, and rejects changed target content, a different candidate source file, relative parent traversal and an external review output. All 35 automated tests passed.

The live request and profile choices were reused from E01-001; only direct target delivery and its assertions changed. [case.json](case.json) records expectations before launch; [main-launch.md](main-launch.md) retains the exact handoff. No prior assignments, verdicts or expected grades were supplied to workers. The source-title issue was outside this work's scope.

Independent [checks.json](checks.json) confirms the absolute Materials target binding, matching private recovery copy, exclusion of that copy from evaluator reading, one content copy only, exact request, pinned dispatch identities, actual runtime settings, two fork-none launches before first completion, both first-return receipts and one recorded pair. All 74 pinned inputs remained unchanged. Visible evaluator calls confirm direct reading of the Materials file. No writer ran, and no manuscript revision or source replacement occurred.

## Reviews and scope

General writing scored G1-G4 2, satisfactory. Discussion structure scored D1/D2 2 and D3/D4 1, repair_needed. Its two local findings concern the explicit connection between geometry and WM operations and the inferential limits of experiment-motivated tuning. Both findings have locations, assigned criteria, evidence and repair purposes. No grade was prescribed, and a manuscript repair verdict is not a validation failure. These judgments remain for author review; this task did not authorize manuscript revision or a further evaluation round.

The main agent retained both judgments without averaging or changing them, recorded pair status repair_needed and advanced review_round once. Candidate author status remains unreviewed, with writer ID null and revisions/resets 0. One management command-line JSON parsing error was recovered before state writes; no worker restart or review correction followed. Some combined source reads were truncated and followed by focused reads.

Runtime exports preserve visible assistant messages and tool calls/results, excluding hidden reasoning, privileged inputs and encrypted content. They are not a complete access audit. The test establishes the shared-target delivery/receipt path for this trial; it does not establish evaluator reliability, citation correctness or a revision cycle. No second substantive pair was run.
