# Main-agent procedure for evaluation

After reading this file, send `EVALUATION.MD LOADED` as a standalone chat update before applying it. Send it again after a reload.

## Prepare evaluator assignments

Use the linked templates to prepare the assignments. Read just enough surrounding text and evidence to select and verify source passages. Leave claim assessment to the evaluators. Use local manuscript sources for a manuscript review. If local evidence is insufficient, report the gap. Retrieve external sources only when the author includes external verification in the request.

**Input.** Use the selected text and its fixed binding from the task records. Select the existing [instructions/evaluation/README.md](../../evaluation/README.md) profiles that cover the requested assessment. Use General Writing for an open-ended review and add Discussion Structure for an open-ended Discussion review. Respect narrower scope or explicit profile choice. Record each profile ID, version, path, and digest in `evaluation.profile_refs`. Keep profiles and scientific evidence scope fixed during an iterative revision.

Main agent prepares one [templates/evaluator-assignment.md](../../../templates/evaluator-assignment.md) and one listed context per profile against the same text. Each assignment names exact file, passage, level, view, scope, and unused review path. Give task-specific checks once. The shared evaluator instructions and selected profile supply the procedure and criteria. Quote author directions only where they add an assessment requirement or their wording matters. Give their origin. Keep the verbatim request in the task record. Keep repair limits, model settings, launch details, preparation history, writer rationale, and earlier reviews in main-agent records. Omit the reference heading when no author direction needs to be quoted.

State whether preservation and evidence support are required. For comparisons, name the comparison file, passage, and purpose. First evaluation of the original needs no preservation comparison against itself. When evaluating a revision, give the designated original if needed to assess preservation. Scores concern repairs needed in the reviewed text. Ask for separate comparison observations when relevant. Independent citation verification is a separate evaluation. For Discussion, list relevant surrounding text and point to the passage where author or the current plan states the purpose, when available. Evaluator infers an unstated purpose from that context and asks main agent if uncertainty would change judgment.

### Assemble the Continuous view

Initial evaluation reads the original Continuous view. When a checked candidate contains only one revised paragraph, main agent inserts it into a copy of the Continuous view before preparing either evaluator assignment. Use the original recovery snapshot and exact boundary lines saved in `preparation.md`. Create the parent folder and choose a new workspace-relative path under the task's `contexts/`, such as `work/<session-folder>/<task-id>/contexts/evaluation-02/section-5-continuous-v01.md`.

```powershell
python <Workflow>/tools/records.py assemble-view <task.json> --input-candidate <input-candidate.json> --candidate <candidate.json> --workspace <workspace> --view-start "<view heading>" --view-end "<next view heading>" --paragraph-start "<paragraph label>" --paragraph-end "<next paragraph or subsection heading>" --output <workspace-relative Markdown path>
```

Omit `--view-end` when the view ends at the end of the snapshot. Omit `--paragraph-end` when the paragraph ends at the end of the view. The command verifies the saved task, candidate identity, and passage boundaries. It inserts the paragraph and keeps the bytes outside that paragraph. Record the command and result in `evaluation-execution.md`. If assembly fails, report the problem and pause before dispatch.

Give both evaluators the same file reference labeled **Current section**. Ask them to read that section in order and assess the named paragraph in place. Label the original **Original for comparison** when needed. The writer's paragraph remains **Text to assess** and keeps its candidate ID and digest. Record the assembled file as a separate permitted source with a shared ID, path, and digest in both contexts. When evaluating the same version again, reuse its assembly only after verifying those bindings. For a candidate that already contains its whole Continuous view, use that view directly.

### Set reading boundaries

- List the exact permitted files and passages in each assignment and in `context.json`. Use one ID, path, and reading boundary per source. Register the reviewed text under the candidate ID with the same file and digest as its binding. Distinguish the assessment target from any additional reading in that file. Name the comparison and relevant manuscript sources individually. Use `whole file` when applicable. Declare each named root once. Show source paths as plain named-root references, for example `Materials: work_notes/section-4.md`. An existing target outside named roots may use its exact absolute path.
- For a continuous passage, give the starting heading or label and the next heading or label where reading stops. Include or exclude each boundary explicitly. For scattered notes, list only their exact line numbers or ranges in a separate annotation entry, even when they share the target file. Verify the lines before dispatch. When a page heading and a scientific section heading mark different boundaries, use the heading that defines the permitted content.
- Link [instructions/workflow/evaluator.md](../evaluator.md), [instructions/workflow/evaluator-sources.md](../evaluator-sources.md), [instructions/workflow/development-levels.md](../development-levels.md), [instructions/workflow/assignment-boundary.md](../assignment-boundary.md), [templates/review.json](../../../templates/review.json), and the [Review field contract](../../../templates/README.md#review). Permit only the Review section of that contract. List any other limited source as an exception to whole-file access.
- Pin profile, scoring file, and all writing guides referenced by that profile in `guidance_refs`. Include them in allowed sources and link each complete guide at its shared path. Keep source identities and digests in management records. The evaluator reads the assignment and listed files. For remote evidence needed in a review, supply a pinned local passage with provenance.
- Inspect the actual assignment before dispatch. Resolve each displayed path from its named root and check that it points to the file recorded in `context.json`. Confirm saved file identities and check that each named view and span exists and resolves unambiguously. Confirm assessment scope, profile dependencies, comparison purpose, return identifiers, and unused output path. Record evidence gaps as dependencies. Resolve consequential gaps or report that assessment will be incomplete. Missing profiles block the affected assessment.

**Report.** When all assignments are ready, save `preparing`, context IDs, and next action. Run the task check and send `EVALUATOR_ASSIGNMENTS_PREPARED` in chat with the evaluation number, passage scope, and profiles. Keep assignment links for the final reply.

## Send assignments to evaluators

Main agent runs the saved task check and rechecks assigned text, original comparison when used, assignments, profiles, and allowed-source identities. Record exact launch messages, the shared evaluation number, binding and context references and digests, planned return files, evaluator IDs, and the model and reasoning effort passed at launch in `evaluation-execution.md` using [templates/evaluation-execution.md](../../../templates/evaluation-execution.md). Record the effective settings if the runtime reports them. Reconcile changed inputs before launch. Keep reviewed text fixed while reviews are pending.

Start one fresh evaluator per profile without the main or writer conversation. Read the evaluator defaults from [subagent-settings.json](subagent-settings.json) and pass the model and reasoning effort as launch options for each evaluator. Use any explicit evaluator override from the test setup. If the launch tool cannot apply either setting, report the limitation before dispatch. Launch configured evaluators in parallel. If parallel dispatch is unavailable, report the actual execution. Supply each evaluator its assignment, working workspace, and return identifiers. Send an identity-only follow-up if the evaluator ID becomes available after launch.

> Act as evaluator. Read <absolute assignment.md path> and use <absolute working workspace> for file operations. Assess the assigned text under the selected profile. Read only the permitted sources and passages. Write the review to the assigned file. Request more context through main agent.

After launch, save `evaluating`, evaluation status `in_progress`, context IDs, and next action. Run the saved task check. Send `EVALUATION_STARTED` in chat with the evaluation number, passage scope, and profiles actually launched. Record any launch failure under the affected profile and retain any independent work. If no evaluator started, report the blocker and skip `EVALUATION_STARTED`. Dispatch does not increment `progress.review_round`.

### Handle questions and interruptions

Main agent resolves ordinary source requests. If evaluator needs another passage, retain the prior context, record the new allowed source and digest in a new context, update the assignment, and send the same evaluator the exact follow-up. Record the exchange and keep the same evaluation number. When a scientific conflict or missing evidence blocks work, retain returned reviews from other evaluators. Record the dependency, save and check the waiting status, and report the blocker in chat. Main agent presents consequential scientific disagreement to author.

## Receive evaluator results

Wait for actual completion message and assigned UTF-8 JSON review. Save the completion message, validation command, and check results in `evaluation-execution.md`. Run the saved task check and review validation. Use recorded dispatch bindings and verify assignment, context, profile, source, and text identities before accepting the return.

```powershell
python <Workflow>/tools/review.py <review.json> --candidate <candidate.json> --profile <profile.json> --context <context.json> --workspace <workspace> --evaluator <actual-evaluator-id>
```

Follow the [Review field contract](../../../templates/README.md#review) for criterion coverage, scores, findings, reasoning, and missing evidence. Validate allowed source IDs and disposition. When the assignment requires an assembled Current section, check that the review's sources used include its ID. Compare context digest separately with the applicable dispatch or follow-up. Main agent checks that reasons and findings address the assignment. Evaluator supplies substantive judgment. Ask the same evaluator for corrections or clarification grounded in a specific rule or passage. Keep original returns and use a new path for corrections. Keep a failed return in the execution record and the candidate unchanged.

After each valid review, record path, digest, profile, disposition, and unresolved issues. Save and check any task update, then send a separate `REVIEW_RECORDED` chat message with the evaluation number, passage scope, profile, and outcome. Keep the review link for the final reply. Wait for all selected profiles before reporting the combined result. If one cannot finish, retain usable reviews and report the round as incomplete.

## Record combined outcome

Use `satisfactory` when every selected profile is satisfactory. Use `repair_needed` when a review identifies a required repair and no review is incomplete. Use `incomplete` when evidence is missing, an evaluator is unable to complete the review, or a valid return cannot be obtained. Keep reports independent. Group duplicate findings in a separate summary and keep each score in its own profile. A consequential scientific disagreement requires author decision before repair.

Increment `progress.review_round` once when all selected profiles supply valid reviews, including a valid review that reports missing evidence. A failed return or receipt correction uses no extra round. Save `review received` for a received round or the appropriate waiting status for unresolved blockers. Save next action and run the saved task check. Send `EVALUATION_COMPLETED` in chat with the shared evaluation number, passage scope, and combined disposition, or `EVALUATION_INCOMPLETE` with what is missing. Return the reviewed text, review links, and findings to the entry point for its next decision.
