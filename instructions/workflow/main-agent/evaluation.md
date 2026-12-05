# Main-agent procedure for evaluation

After reading this file, send `EVALUATION.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Prepare evaluator assignments

Read just enough surrounding text and evidence to select source passages. Leave claim assessment to the evaluators. Use local manuscript sources for a manuscript review. Report gaps in local evidence. Retrieve external sources only when author includes external verification in the request.

**Input.** Use the selected version's candidate record. Select the [evaluation profiles](../../evaluation/README.md) that cover the request. Use General Writing for an open-ended review and add Discussion Structure for an open-ended Discussion review. Respect narrower scope or explicit profile choice. Keep profiles and scientific evidence scope fixed during iterative revision.

Save one UTF-8 `evaluation-NN-input.json` beside `task.json` with the workspace file editor, such as `apply_patch`. Pass the JSON directly to the editor so Unicode survives. Follow the [round input contract](../../../templates/README.md#evaluation-round-input). Choose the target boundary and list permitted supporting passages once. Include any evidence check, comparison, and author directions with their origin. Quote author directions only when they add an assessment requirement or their wording matters. Keep the verbatim request, repair limits, model settings, launch details, writer rationale, and earlier reviews in main-agent records.

For each profile, select the passages its criteria need, using `profiles` when a source serves only some evaluators. Use specific evidence passages and terminology entries. Select annotation lines that add information beyond the target and list them separately. Include relevant surrounding text and any stated purpose. Evaluator infers an unstated purpose and asks main agent if uncertainty changes judgment. Name the original for any assigned comparison and state why it is needed. Independent citation verification is a separate evaluation.

```powershell
python <Workflow>/tools/prepare_evaluation.py <evaluation-NN-input.json> --workspace <workspace>
```

The command writes the assignments and contexts, saves their bindings in `evaluation-NN-prepared.json`, and sets the task to `preparing`. It prints the prepared record path and exact launch messages. Main agent checks the assignments for scope and evidence sufficiency. Resolve a reported boundary or identity problem before dispatch.

### Assemble the Continuous view

Initial evaluation reads the selected original passage. In a plan with a Continuous and an Annotated view, select the Continuous view as the target. When a checked candidate contains only one revised paragraph, use the original recovery snapshot and exact boundary lines saved in `preparation.md` to assemble the surrounding section before preparing assignments. Create the parent folder and choose a new workspace-relative path under the task's `contexts/`, such as `work/<session-folder>/<task-id>/contexts/evaluation-02/section-5-continuous-v01.md`.

```powershell
python <Workflow>/tools/records.py assemble-view <task.json> --input-candidate <input-candidate.json> --candidate <candidate.json> --workspace <workspace> --view-start "<view heading>" --view-end "<next view heading>" --paragraph-start "<paragraph label>" --paragraph-end "<next paragraph or subsection heading>" --output <workspace-relative Markdown path>
```

Omit `--view-end` when the view ends at the end of the snapshot. Omit `--paragraph-end` when the paragraph ends at the end of the view. The command verifies the saved task, candidate identity, and passage boundaries. It inserts the paragraph and keeps the bytes outside that paragraph. Record the command and result in `evaluation-execution.md`. If assembly fails, report the problem and pause before dispatch.

Supply the assembled section as `current_section` in the round input. Both evaluators get the same file reference and assess the target paragraph in place. The writer's paragraph remains **Text to assess** and keeps its candidate ID and digest. Reuse a saved assembly only after verifying its bindings. For a candidate that already contains its surrounding section, use that section directly.

**Report.** After the command succeeds, send `EVALUATOR_ASSIGNMENTS_PREPARED` with the evaluation number, passage scope, and profiles.

## Send assignments to evaluators

Run the preparation command with `--check` before dispatch. Keep reviewed text fixed while reviews are pending.

Start one fresh evaluator per profile in parallel. Use the launch message printed by the preparation command verbatim. Read the evaluator defaults from [subagent-settings.json](subagent-settings.json) and pass the model and reasoning effort as launch options. Apply any explicit override. If the launch tool cannot apply the settings or run in parallel, report the limitation. Send each evaluator `evaluator_id: <actual-evaluator-ID>` after launch.

```powershell
python <Workflow>/tools/evaluation_round.py <prepared-record> --workspace <workspace> dispatch --evaluator <profile>=<actual-evaluator-ID>
```

Repeat `--evaluator` for each launched profile. Supply `--model` and `--effort` if you used overrides. The command records dispatch and updates the task to `evaluating`. Send `EVALUATION_STARTED` with the profiles that launched. Record launch failures and runtime-reported settings in [evaluation-execution.md](../../../templates/evaluation-execution.md) when applicable. If no evaluator starts, report the blocker.

### Handle questions and interruptions

Main agent resolves ordinary source requests. If evaluator needs another passage, retain the prior assignment and context. Save a new assignment and its sibling `context.json` with the added source, digest, and resolved line ranges. Update the read command to name the new assignment. Send the same evaluator the new assignment and record the exchange under the same evaluation number. When a blocker prevents work, retain reviews already returned. Keep evidence-gap details in the review or execution notes. Use the waiting status in chat. Ask author directly if they need to provide a source or make a scientific decision.

## Receive evaluator results

Wait for the completion message and JSON review. Use the workspace file editor to save the actual message as a UTF-8 file under Work. Check that findings address the assignment. Run the receipt command once per evaluator, in sequence.

```powershell
python <Workflow>/tools/evaluation_round.py <prepared-record> --workspace <workspace> receive --profile <profile> --completion-file <completion-file>
```

The command checks the dispatched bindings and review, renders the full Markdown review, and saves the receipt and updated task. After success, send `REVIEW_RECORDED` with the evaluation number, passage scope, profile, and disposition from the command. Use the [command options](../../../templates/README.md#evaluation-round-records) for returns corrected by the same evaluator or made against an updated context. Ask for substantive clarification only when a specific finding, passage, or rule warrants it. Resolve a Markdown delivery error separately and preserve the JSON review.

## Record combined outcome

```powershell
python <Workflow>/tools/evaluation_round.py <prepared-record> --workspace <workspace> finish
```

The command records the combined disposition, counter, and next action. It writes `author-evaluation.md` with links and exact evaluator text. If a profile cannot return a valid review, or a scientific issue requires a decision, pass `--blocker-file <note>` and use `--author-decision` when the author must decide. Send `EVALUATION_COMPLETED` or `EVALUATION_INCOMPLETE` with the evaluation number, passage scope, and recorded disposition only. For an evaluation request, the checked task is ready for `RETURNED_TO_AUTHOR`. For an iterative round, use the entry point to decide what comes next.

Use the commands above for routine evaluation records and checks. Read their usage instructions here or use `--help`. Open implementation files when diagnosing a concrete command error.
