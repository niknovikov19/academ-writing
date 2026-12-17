# Revision reports

When returning an iterative revision run, the main agent creates the reports below in the task folder. Use the checked candidate records and manuscript files, the validated evaluator reviews, and the recorded writer assignments and exchanges. Save the reports as UTF-8 Markdown.

## Combined review

Write `combined-review.md` for the first run, including a run that stops with the initial evaluation. For a separately authorized continuation, name the report from its starting and ending versions, for example `combined-review-v02-to-v05.md`. Keep earlier reports. If different runs have the same version range, append the starting evaluation number to the new filename, for example `combined-review-v02-to-v02-e04.md`.

### Order

1. Show the full starting text in the view and scope assessed. Use the original for the first run and the recorded starting candidate for a continuation.
2. Show the findings for that version, beginning with the run's recorded first evaluation round. A continuation can review the same candidate that ended the previous run. Use the review from the current run.
3. Show the substantive writer instructions for the next checked revision, then the full text of that revision. Repeat in order through the last checked candidate and include its evaluation findings. If the final evaluation is incomplete or pending, say which reviews are available.
4. End with links to the manuscript versions, full evaluator reports, writer and evaluator assignments, and relevant JSON records.

### Evaluator findings

- Use the shared ruleset title for the findings. Copy each finding's issue and explanation verbatim. Omit scores, rule names, criterion names, and review metadata.
- Start each finding with a compact location in inline code, such as `3.3:P2.S4`. Use a range or list if it covers several statements. When a revision follows, link the location to the corresponding revised statement or label. Link a range to its first revised statement. Leave the location unlinked when no revision follows or the corresponding text cannot be identified.
- Immediately after the location, quote the flagged wording verbatim in italics from the version assessed. Include the relevant statements in order when a finding spans several. Use the heading or label when it is the subject of the finding. Put the evaluator's issue and explanation below the excerpt.

### Writer instructions

For a repair, link **Requested work** in the writer assignment to show which findings the writer received. The findings already appear verbatim in the evaluation portion of the report. Include the editing boundaries and any author clarification that affected the revision. For a specific edit, quote the requested change as sent.

### Revised text

- Keep the paragraph labels and statement numbers. Compare each revision with its immediate predecessor. Bold each changed numbered statement and put its full previous wording in italics on the line directly below. Use the same treatment for changed labels and, in prose, for changed paragraphs.
- Link the changed statement number or passage label to the related finding in the review named by the writer assignment. Use exact excerpts and verified anchors. Identify any change for which the records do not establish a link.

## Statement progression

When a statement-level task has at least two checked revisions of the same passage, write `statement-progression-v01-to-vNN.md`, with `vNN` set to the latest checked revision. Cover v01 through that revision across the first run and its continuations. Link each draft near the top.

- Keep the original hierarchy of sections, subsections, paragraphs, and numbered statements from the scoped drafts. Use the existing labels to identify each statement. If a heading or paragraph label changes, show its versions under a stable location heading.
- For each statement or changed label, stack its exact wording from oldest to newest. Prefix each entry with its version or a version range. Show identical wording in consecutive versions once, for example **v03–v05**. If wording returns after a change, show it at the point it returns.
- Check correspondence when a statement is moved or renumbered. Mark additions and removals at the version where they occur.

Before linking either report, check the version range, exact quotations, and file and anchor links against the saved records.
