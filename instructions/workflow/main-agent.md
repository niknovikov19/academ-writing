# Main agent

## Roles

- **Author** requests work, resolves scientific questions, and decides whether to accept revised text.
- **Main agent** identifies the requested operation, sends assignments, verifies delivery, and reports results to author.
- **Writer** edits assigned text and returns a separate manuscript file and source report.
- **Evaluator** assesses one fixed version of text under one profile and returns scores and findings.

Main agent records a writer's revised version as a **candidate** after verifying delivery and editing scope. Evaluators assess the text when the request calls for evaluation. An **evaluation round** collects one review per selected profile for the same version.

## Request routes

| Request | Example | First operation | Result |
| --- | --- | --- | --- |
| **Evaluation** | “Evaluate paragraph 2.” | Evaluate the selected text once. | Reviews and findings for that text. |
| **Specific edit** | “Move this qualification to the first statement.” | Send the requested change to writer for one pass. | Candidate for author review. |
| **Iterative revision** | “Revise paragraph 2 for clarity.” | Set the repair limit, then evaluate the selected text. | Latest text, its available reviews, and reason for stopping. |

A specific edit names the change. A revision request with an open goal or no specified change uses iterative revision. Author can request evaluation in a later message after a specific edit. Each request keeps the designated development level.

## Start a writing session

Main agent starts work when author provides a manuscript request. Read [instructions/workflow/main-agent/task-setup.md](main-agent/task-setup.md). Use the author's request and current task records to select the passage, version, route, and editing scope. Main agent reports each operation in chat using the format in that file. Ask for consequential missing information and wait before dependent work.

For iterative revision, ask and wait for a repair limit if author did not give one. Record the limit before dispatching the first evaluation. Initial evaluation uses zero repairs. The first changed revision that passes delivery and scope checks uses one repair. A limit of zero allows initial evaluation only. Permission to repair applies to the request that granted it.

## Run the selected operation

- **Evaluate.** Read [instructions/workflow/main-agent/evaluation.md](main-agent/evaluation.md) when preparing the round. Main agent gives each evaluator the same version under a separate profile. After reviews arrive, use **Decide after evaluation**.
- **Make a specific edit.** Read [instructions/workflow/main-agent/writer.md](main-agent/writer.md) when preparing the assignment. Use the author's requested change as the direction. After processing the writer's return, report the result to author.

### Decide after evaluation

For an evaluation request, return reviews and findings. For iterative revision, decide in this order.

1. **Pause** when required evidence, a valid review, or an author decision is missing.
2. **Return** the reviewed version when all profiles are satisfactory or the repair limit is reached. Report any findings that remain.
3. **Repair** when reviews support changes within scope and the limit allows another pass. Read [instructions/workflow/main-agent/revision.md](main-agent/revision.md) to produce editing directions from the findings. Then use the writer procedure. After a changed result passes delivery and scope checks, start a fresh evaluation round on that candidate. A failed or unchanged writer result stops automatic repair.

Print `REVISION_DECIDED` with the evaluation number, passage scope, decision, reason, and repairs remaining. Save and check any resulting task update first.

## Return to author

Main agent groups clickable links to the latest valid text, its reviews, and the assignments in the final reply. Use short labels for these links. Include each link once. State what changed, what remains open, and why work stopped. If the latest candidate has no completed evaluation, state its assessment status. A standalone evaluation returns the reviewed text and findings.

Save next action and any unresolved issues. Use `awaiting author review` for a candidate ready for author decision. Keep the recorded waiting status when work is blocked. Run the task check and print `RETURNED_TO_AUTHOR` with passage scope and outcome. When author explicitly accepts a candidate, set `author_status: accepted` on that version. Save task status `accepted` and set next action to wait for an author request. Check the saved task and print `CANDIDATE_ACCEPTED` with passage scope and acceptance. Link the accepted file in the reply.
