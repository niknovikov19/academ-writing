# Task setup and records

After reading this file, send `TASK-SETUP.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Identify text and scope

Start from the author's request and relevant decisions in this conversation. For a standalone request that names a manuscript file, open that file directly and locate the requested passage from its headings or labels. Set up fresh task records from the request and selected text. Read an earlier task only when author refers to it or the conversation has already established it as the active task. A matching file or passage alone gives no reason to search earlier tasks or test runs.

If author names a manuscript path, resolve it from the repo root or the confirmed Materials folder as indicated by the path. If author names only a passage, use the confirmed project index when available or search within Materials for its file and headings. Ask author which version to use if the passage occurs in several plausible files. Use [materials/README.md](../../../materials/README.md) or the named project index only when a required source needs locating. Apply [instructions/workflow/context-and-sources.md](../context-and-sources.md#establish-authority) for source authority and [instructions/workflow/development-levels.md](../development-levels.md) for level and view.

- Identify source file, version, view, passage, and development level. Use the version author selected. Resolve “this version” from the active task and conversation. Ask when ambiguity affects the target, scope, or scientific meaning. If a different level is needed, explain why and wait for author direction.
- Record what may change and what must stay. A pure evaluation of shared manuscript text has no editable spans. An iterative revision sets editing scope before the first evaluation, while the evaluator's assignment authorizes assessment only. A later evaluation of an existing candidate leaves the task's editing boundaries intact.
- For a statement plan with Continuous and Annotated views, use the Continuous view for revision. The Annotated view supplies context. A request to edit one paragraph authorizes edits to that paragraph in the Continuous view. Mirror wording in the Annotated view only when author explicitly asks.
- Record the selected unit separately from its source file. For a paragraph-level task, save exact Continuous view and paragraph boundaries in `preparation.md` for evaluation of a checked writer return.
- Bind exact, unique text markers in the original snapshot under `task.target`. Start includes its marker, end excludes its marker, and null end means end of file. Editable and protected spans cannot overlap. Everything outside editable spans stays protected. Give writer plain passage descriptions. If author later protects wording in a revised version, record that version and wording in the scoped decision and assignment. Keep markers in `task.target` tied to the original snapshot.

Main agent saves the first request verbatim in `task.json`, including the final newline when request came from a file. Save interpretation, current route, relevant follow-up directions and their origins, source choices, limit, and open questions in `preparation.md` using [templates/preparation.md](../../../templates/preparation.md). Use current records for follow-ups. Keep the task and bindings when working on its candidate within the established scope. When a follow-up to an evaluation-only task requests writing on shared text, start a task with editing scope and link that evaluation task in `preceding_task_id`.

## Set up folders and bind versions

| Root | Meaning |
| --- | --- |
| **Workflow** | Repository root. Common instructions, templates, and tools live here. |
| **Materials** | Existing manuscript project. Manuscript sources and notes stay here. |
| **Work** | Generated task folder inside the confirmed writing session folder. |

In ordinary chat, use the repository as the working workspace and put new tasks under `work/<session-folder>/<task-id>/`. Use Materials from the session record. Use a prepared test workspace and its task layout only when supplied at launch. For a follow-up on an existing task, use its existing folder and workspace. To create a fresh task, check whether the proposed task folder already exists. If it exists, choose an unused name without reading the existing folder's contents. Create `contexts/` and `outputs/` under Work. Declare absolute Workflow and Materials roots in assignment records and a workspace-relative Work root. In briefs, identify each root once and use paths from that root. Management bindings may use absolute paths for shared files. Read shared files in place. Retain one management-only copy of the original input for recovery and scope checks.

- **Original input.** Bind `input-candidate.json` to the recovery copy with `origin: input_snapshot`, original source identity, level, view, and digest. Keep this binding for all task checks.
- **Starting text in Materials.** If evaluation comes first, bind the shared file in a separate `candidate.json` with a new ID, `origin: input_snapshot`, the recovery binding as parent, and the file's absolute path and digest. Evaluators read the permitted passage through the assigned source command. If writing comes first, keep `input-candidate.json` as the starting binding and send writer the shared file. Set `progress.candidate_id` to the starting binding for the chosen operation. Keep the recovery copy outside assignments.
- **Starting text in Work.** Reuse the selected candidate binding in its task. Keep prior bindings and files. A new checked writer result gets a separate record and file. Name the selected version explicitly in each assignment.

Use `assessment` for an evaluation-only task and `separate_candidate` for ordinary editing. Record an unused workspace-relative destination in `task.output.path`. For a request to replace manuscript text in place, record `in_place` and the exact Materials path. Return the separate candidate for review. Applying the replacement remains outside this procedure.

### Name assignments and results

Put each assignment and `context.json` in its own folder under `contexts/`. Keep prior contexts when source permissions or work change. Use `outputs/writer/` for manuscript returns and `outputs/evaluators/<ruleset-id>/` for reviews. Name returns for the passage, level, and version, for example `outputs/writer/section-4-statements-v01.md`. Name reviews for the same text version and use a new filename for each later review or corrected return. Bind actual paths before dispatch.

## Save and check state

Read the [Task](../../../templates/README.md#task) and [Candidate](../../../templates/README.md#candidate) sections for task setup. Read other sections when the operation needs them. Use the file commands in each operation procedure. For management records that need manual saving, use `read_json` and `write_json` from [tools/records.py](../../../tools/records.py). Use explicit UTF-8 for all management JSON and manuscript Markdown. Bind shared files by SHA-256 of UTF-8 text with line endings normalized to LF. Preserve other characters, including final newlines.

After an original input binding exists, run the task check after every saved task update, before dispatch, and before accepting a return. Run from the working workspace.

```powershell
python <Workflow>/tools/records.py check-task <task.json> --input-candidate <input-candidate.json> --workspace .
```

Record a failed check and send `TASK_CHECK_FAILED` in chat. Preserve the failed record and pause dependent work until the scope and binding are reconciled. The check establishes identity and saved markers.

**Status.** Save `preparing` once scope and starting text are recorded. Check the task record. In ordinary chat, save the checked `task.json` path relative to the repo as `active_task` in the session record when starting a task or switching to it. Read back the saved path before continuing. Then send `REQUEST_RESOLVED` in chat with route, scope, and limit when applicable. Do this before selecting and reading supporting manuscript evidence for evaluator assignments. Use `waiting for author` or `waiting for context` with the unresolved issue and next action when work pauses. Send `WAITING_FOR_AUTHOR` in chat with the question or `WAITING_FOR_CONTEXT` with the missing source. If the source is still unknown, record the question in the preparation note and run the task check when the binding exists.

### Record the repair limit

For iterative revision, save a nonnegative integer limit before dispatching the first evaluation. Write an iteration policy record and link it from `task.configuration_ref`. Record its path and digest, the starting candidate ID and digest, and the first evaluation round number in the execution records. For a new task, `max_revisions` equals the authorized number of repairs. For a new loop on an existing task, record the starting `progress.revisions` count and set `max_revisions` to that count plus the new authorization. Keep prior configurations with their request. Only a changed repair that passes writer checks increments this counter. Direct edits, evaluations, and clarifications use no repair allowance. A later request needs its own authorization.

## Send operation status in chat

After saving and checking the task update, send the status as its own assistant progress message in chat. Tool output and task records serve as execution logs. Use four fields for operation status: <number> | <STATUS> | <scope> | <short reason or result>. Scope is the manuscript passage, for example 5.1:P1. Keep version labels, paths, and links in task records. The session entry report names both confirmed folders. File-load updates use their own one-line form. Group clickable artifact links in the final reply. Link a file sooner when author needs it to make a decision.

```text
0 | REQUEST_RESOLVED | 5.1:P1 | iterative revision, two repairs allowed
1 | EVALUATION_STARTED | 5.1:P1 | General Writing and Discussion Structure
1 | WRITING_STARTED | 5.1:P1 | evaluation found issues
1 | WRITING_COMPLETED | 5.1:P1 | evaluation found issues, revised statements 3 and 5
2 | EVALUATION_STARTED | 5.1:P1 | General Writing and Discussion Structure
```

Number writer passes and evaluation rounds separately from 1. All evaluators in a round share its number. Save each pass number with its assignment. Reuse it for dispatch, questions, corrections, and receipt for that pass. Use the evaluation number for the decision after evaluation and the associated repair direction. For the return to author, use the number of the operation that produced the result. Use 0 for request setup or other events outside a pass. Use an em dash for scope if author has yet to identify it. Keep the writing reason exactly as recorded. Append details only when useful.

The saved `progress.review_round` counter counts received evaluation rounds. The saved `progress.revisions` counter counts checked repairs.
