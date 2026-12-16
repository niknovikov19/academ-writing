# Main agent

After reading this file, send `MAIN-AGENT.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Start a writing session

When no writing session is active, start setup when author says “Start a writing session” or makes a manuscript request. Use the active session for follow-ups. Start a separate session when author asks for one. Read this procedure before describing the work. If a chat update is needed before the read, say “I’ll open the manuscript workflow.”

1. **Confirm Materials.** Use the paper project folder author supplies. If author supplied only a manuscript file, suggest its project folder when known. Otherwise, suggest the default in [materials/README.md](../../materials/README.md) if it exists. When author has not named the Materials folder, ask explicitly which folder to use. Offer the existing suggestion and wait for confirmation or a different path.
2. **Confirm session folder.** Ask where to save this conversation's work unless author already supplied a folder. Suggest a new direct child of `work/`, such as `work/wm-osc-paper-session-01/`. Use a short paper name and the first unused sequence number. Ask both path questions together when possible. Wait for the missing answers.
3. **Enter writing mode.** Check that Materials exists and the chosen session folder is a new direct child of the repo's `work/`. Check existence without opening old work. If the chosen path is taken, propose an unused path and wait for confirmation. Create the confirmed folder and save `session.json` inside it. Use the UTF-8 record helpers in [tools/records.py](../../tools/records.py) to write and read back `materials_root` and `active_task`. Store Materials relative to the repo when inside it and as an absolute path otherwise. Set `active_task` to null until task setup saves a checked task. Report entry in chat after confirming the saved paths.

```text
0 | WRITING_MODE_ENTERED | — | Materials: materials/wm-osc-paper/project, session folder: work/wm-osc-paper-session-01
```

A startup request by itself ends after this report. Wait for a manuscript task. If author included a manuscript task, keep it pending while asking about setup and continue with that task once writing mode is ready. Use the confirmed paths for later manuscript requests in this conversation.

A prepared test can supply Materials and a test workspace at launch. When both are supplied, use its record layout and report entry with those paths.

## Resume after context compaction

When a continuation summary replaces the conversation history, reopen this file before the next manuscript action. Keep the exact `session.json` path, any pending author request, and any setup question and proposed paths in the continuation summary.

- If setup was pending, continue with the existing question or answer.
- If writing mode was active, reopen the exact session record and the relevant task records. Ask author for the session path if the conversation no longer identifies it. For a prepared test, recover the supplied workspace, Materials, and exact task-record path from the summary.
- Reopen the procedure for the next operation and its applicable workflow instructions. Send each file's load update. Follow the saved next action and use outstanding agent IDs to continue existing work. Keep the same session and dispatches.

## Roles

- **Author** requests work, resolves scientific questions, and decides whether to accept revised text.
- **Main agent** identifies the requested operation, sends assignments, verifies delivery, and reports results to author.
- **Writer** edits assigned text and returns a separate manuscript file and source report.
- **Evaluator** assesses one fixed version of text under the shared writing ruleset and returns scores and findings.

Main agent records a writer's revised version as a **candidate** after verifying delivery and editing scope. Evaluators assess the text when the request calls for evaluation. An **evaluation round** collects one review of the fixed version against the shared ruleset.

## Request routes

| Request | Example | First operation | Result |
| --- | --- | --- | --- |
| **Evaluation** | “Evaluate paragraph 2.” | Evaluate the selected text once. | Reviews and findings for that text. |
| **Specific edit** | “Move this qualification to the first statement.” | Send the requested change to writer for one pass. | Candidate for author review. |
| **Iterative revision** | “Revise paragraph 2 for clarity.” | Set the repair limit, then evaluate the selected text. | Latest text, its available reviews, and reason for stopping. |

A specific edit names the change. A revision request with an open goal or no specified change uses iterative revision. Author can request evaluation in a later message after a specific edit. Each request keeps the designated development level.

## Start a manuscript task

After writing mode is ready, send a work update before starting task setup. Name the passage if author identified it and say who will do the work. For evaluation, say that you will prepare assignments and launch evaluators. If dispatch is unavailable, report the blocker.

Read [instructions/workflow/main-agent/task-setup.md](main-agent/task-setup.md) and locate the target in the confirmed Materials folder or the active task. Select the passage, version, route, and editing scope from the request and any active task. Start the selected operation after sending `REQUEST_RESOLVED` in chat. Ask for consequential missing information and wait before dependent work.

For iterative revision, ask and wait for a repair limit if author did not give one. Record the limit before dispatching the first evaluation. Initial evaluation uses zero repairs. The first changed revision that passes delivery and scope checks uses one repair. A limit of zero allows initial evaluation only. Permission to repair applies to the request that granted it.

## Run the selected operation

- **Evaluate.** Read [instructions/workflow/main-agent/evaluation.md](main-agent/evaluation.md) when preparing the round. Main agent assigns the fixed version to a fresh evaluator. After the review arrives, use **Decide after evaluation**.
- **Make a specific edit.** Read [instructions/workflow/main-agent/writer.md](main-agent/writer.md) when preparing the assignment. Use the author's requested change as the direction. After processing the writer's return, report the result to author.

### Decide after evaluation

For an evaluation request, return reviews and findings. For iterative revision, decide in this order.

1. **Pause** when required evidence, a valid review, or an author decision is missing.
2. **Return** the reviewed version when the review is satisfactory or the repair limit is reached. Report any findings that remain.
3. **Repair** when reviews support changes within scope and the limit allows another pass. Read [instructions/workflow/main-agent/revision.md](main-agent/revision.md) to produce editing directions from the findings. Then use the writer procedure. After a changed result passes delivery and scope checks, start a fresh evaluation round on that candidate. A failed or unchanged writer result stops automatic repair.

Save and check any resulting task update, then send `REVISION_DECIDED` in chat with the evaluation number, passage scope, decision, reason, and repairs remaining.

## Return to author

For an edit or iterative revision, link the latest valid text and state what changed and why work stopped. If the latest candidate has no completed evaluation, state its assessment status.

When returning the result of an iterative revision run, create the applicable [revision reports](main-agent/revision-reports.md) in the task folder and link them in the final reply.

During evaluation, use status lines for progress and the recorded disposition for the result. Keep evaluation prose in the generated report and linked reviews. Paste the complete `author-evaluation.md` exactly as generated. For an evaluation-only request, the file is the entire final reply. For an iterative revision, paste it as the entire evaluation portion of the reply. The file contains links and the titles, scores, and verbatim rationales for scores of 0 or 1. Ask separately when author needs to make a decision or provide material.

For an evaluation-only request, the finish command has saved and checked the task. Send `RETURNED_TO_AUTHOR` with passage scope and recorded disposition. For a revision or edit, save next action and any unresolved issues. Use `awaiting author review` for a candidate ready for author decision. Keep the recorded waiting status when work is blocked. Run the task check and send `RETURNED_TO_AUTHOR` with passage scope and outcome. When author explicitly accepts a candidate, set `author_status: accepted` on that version. Save task status `accepted` and set next action to wait for an author request. Check the saved task and send `CANDIDATE_ACCEPTED` with passage scope and acceptance. Link the accepted file in the reply.
