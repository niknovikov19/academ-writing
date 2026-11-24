# Main-agent procedure for writing

After reading this file, send `WRITER.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Prepare writer assignment

**Input.** Use the selected text and editing boundaries from task setup. Choose the editing direction from one of two sources.

- **Author request.** Use the specific change author requested. Record the request as authority.
- **Evaluation found issues.** Use the editing direction from [instructions/workflow/main-agent/revision.md](revision.md). The direction identifies the reviewed version, problems to fix, and intended repairs. Keep the link from each repair to its finding in management records.

Main agent uses the same [templates/writer-assignment.json](../../../templates/writer-assignment.json) and checks for both. Use `target.folder: Materials` for an existing manuscript source and `target.folder: Work` for an existing candidate in the task folder. Give its path from the declared root. Choose a separate unused file under `outputs/writer/` for manuscript text. Keep backup and placement directions in management records.

State the requested change once in a short, self-contained direction. Include earlier conversation only when writer needs it for this pass. Give the origin of any such direction. A separate link to the original request is unnecessary when the assignment already states the work and boundaries. Identify what may change on this pass and what must stay. If a repair concerns statements 3 and 5, permit changes only to those two statements and protect the other statements in the input to this pass. Describe restrictions in plain wording and ground each in the request, scoped decisions, or applicable instructions. Use precise passage names instead of quoting fixed text when the names suffice. Give writer context needed for the requested work. The assignment should make sense without opening evaluation reports. Link a report only when its particular evidence or reasoning is needed. Keep scores and management records out of the assignment.

Follow [instructions/workflow/context-and-sources.md](../context-and-sources.md#guide-writer-reading) and [instructions/workflow/assignment-boundary.md](../assignment-boundary.md). Include the four required references listed in [tools/assignment-requirements.json](../../../tools/assignment-requirements.json) and the writing guides that apply to this task. Link shared instructions with titles. Give short reading pointers for manuscript sources under **Start here** and **Consult as needed**. Keep annotations separate from target text and identify any relevant differences between views. Pass conversation-specific directions separately with their origin. In `context.json` use guided reading. The writer may consult other sources for a concrete need within the assignment's reading policy.

Select sources by what writer needs for this pass. Review both lists for each repair. Keep the reason for each source choice in management records. In the assignment, give the source title and passage. Add a short pointer only if it helps writer locate material or understand a source limitation. Put a required change in **Requested work** once, grounded in the author request or repair findings. Writer decides how to make that change.

Ask writer to return only the unit author asked to revise unless author requests a different deliverable. For one statement-plan paragraph, return its label and revised numbered statements. The full source and neighboring paragraphs stay available through context links.

Save the structured assignment, context, source identities, and preparation decisions. Build and check the Markdown assignment using [templates/README.md](../../../templates/README.md#structured-writer-assignment-and-generated-brief). Use the writer assignment format required by the generator. Inspect the generated brief and structured assignment for correct target, scope, requested output, and context links. Make sure the saved preparation note reflects the final selection. For a repair, read the generated brief on its own without opening the reviews. It must name the input text, problem, intended change, and exact editing boundaries. Remove redundant directions, process history, and source-administration links. Record preparation issues in the management-only part of the structured assignment. Unresolved consequential conflicts block handoff even when a brief can be built.

**Report.** After the assignment passes its checks, save `preparing`, context ID, and next action. Run the task check and send `WRITER_ASSIGNMENT_PREPARED` in chat with writing number, passage scope, and the exact reason `author request` or `evaluation found issues`. A blocked assignment uses the waiting status for its dependency.

## Send assignment to writer

Main agent runs the saved task check and pre-dispatch assignment `check`. Recheck the target, input snapshot, and linked source and instruction identities against their prepared bindings. Reconcile changed inputs before dispatch. A new context keeps the previous assignment and bindings.

Start a fresh writer for the first writing pass of a task. Read the writer defaults from [subagent-settings.json](subagent-settings.json) and pass the model and reasoning effort as launch options. Use any explicit writer override from the test setup. If the launch tool cannot apply either setting, report the limitation before dispatch. Give writer the absolute Markdown assignment path and working workspace in the launch message. Isolate writer from the main conversation. For later passes, send the new assignment to the same live writer. If the runtime cannot provide a fresh isolated session or the previous writer is unavailable for a follow-up, report the blocker and preserve its identity. Keep management records out of the launch.

> Act as writer. Read the assignment at <absolute assignment.md path> and use <absolute working workspace> for file operations. Follow the linked instructions. Return manuscript text and a separate report as assigned. Address questions and blocking problems to main agent.

In `execution.md`, record the exact message, writing number and reason, assigned text, context and input binding, assignment and brief digests from the check, writer ID, and the model and reasoning effort passed at launch. Record the effective values if the runtime reports them. For a follow-up, retain the new context and exact follow-up separately. Save `progress.writer_id`, status `writing`, and next action. Dispatch uses no repair allowance. After the saved task passes its check, send `WRITING_STARTED` in chat with writing number, passage scope, and the exact reason `author request` or `evaluation found issues`.

### Handle questions and interruptions

Writer reports problems with the assignment when they occur. Main agent resolves routine path or source issues. For a material change, save a new context and send the same writer a correction or clarification. Keep exact exchanges in `execution.md`. Choose a new return path if writer already wrote a file. Clarification keeps the same writing number.

When a consequential scientific conflict remains, stop the assignment and record both positions, sources, and the affected work. Save the appropriate waiting status and send it in chat with the missing source or author question. Keep partial work and the writer's response if a session fails. Resume only after the dependency is resolved. A slow or interrupted session does not authorize a duplicate writer.

## Receive writer result

Wait for the actual completion message and the assigned manuscript file. Store the message, consulted-source list, and consequential notes in `execution.md`. Ask the same writer for missing return information. Use `check-return` from [templates/README.md](../../../templates/README.md#writer-dispatch-and-receipt) and compare the reported assignment and brief digests with the dispatch record. Keep the original brief and returned file.

Run the saved task check. Separately confirm source identities, delivery of the assigned manuscript unit, separation of manuscript text from process notes, and compliance with editing boundaries. Compare original protected text with the original snapshot. Compare wording protected by later author directions with the version author specified. Apply these comparisons only to the assigned return unit. Compare wording outside this pass's changes with the exact version writer received. Confirm that a paragraph-only return contains its label and revised statements. Keep the writer's source report separate. Keep source additions and gaps in the context record and update context when a premise changes. Evaluators assess scientific fidelity and writing quality.

- **Changed result passes.** Bind it as a new `writer_output` candidate with an unused ID, parent ID of the input to this pass, path, digest, level, view, and `author_status: unreviewed`. Keep earlier bindings and files. Update `progress.candidate_id`. Set evaluation status to `pending` if profiles are configured, or `not_configured` otherwise. For iterative revision, increment `progress.revisions` once and save `awaiting evaluation`. For a specific edit, save `awaiting author review`. Save next action and run the task check. Send `WRITING_COMPLETED` in chat with writing number, passage scope, the exact reason `author request` or `evaluation found issues`, and a short description of what changed.
- **Result cannot pass.** Keep the prior text binding and preserve the failed return. Save the unresolved issue, waiting status, and next action. Run the task check and send `WRITING_BLOCKED` in chat with writing number, passage scope, the exact reason, and delivery problem or dependency. Increment no repair counter.
- **Result is unchanged.** Keep the prior text binding and preserve the return. Stop automatic repair. Save `awaiting author review` and next action. Run the task check and send `WRITING_UNCHANGED` in chat with writing number, passage scope, the exact reason, and any open findings. Increment no repair counter.

Main agent records checks, results, and next action in `execution.md`. Return the candidate or the reason work stopped to the entry point. The entry point chooses the next operation.
