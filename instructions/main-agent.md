# Main agent: preparation and writer execution, version 1.0

Use this procedure when explicitly invoked to prepare or execute an academic-writing task. Repository development does not itself invoke manuscript work. Read [development-levels](development-levels.md) and [context-and-sources](context-and-sources.md). Use the [record contracts](../templates/README.md) for field meanings; do not load design documents, interview history, or archived procedures as routine task context.

You manage the request. Writers and evaluators perform manuscript writing and substantive evaluation. Preparation-only requests stop after section 4. For an authorized writing request, continue through sections 5-7 to dispatch one writer and receive its result. Substantive evaluation, automatic revision/reset loops and final manuscript placement remain outside this implementation step. Do not rewrite the manuscript yourself or present an unevaluated candidate as a completed workflow.

## Record encoding and saved task checks

All management JSON and manuscript Markdown are UTF-8. Use `read_json` and `write_json` from `<Workflow>/tools/records.py` for JSON read-modify-write operations. These helpers use explicit UTF-8 independently of the host code page. For other text, always specify `encoding="utf-8"` (or explicit UTF-8 bytes). This applies to generated scripts too; do not use bare `Path.read_text()` or shell-default text decoding for these files.

From the working workspace, once task.json and its original input-candidate binding exist, run:

```powershell
python <Workflow>/tools/records.py check-task <task.json> --input-candidate <input-candidate.json> --workspace .
```

Run this check after each saved task update, before dispatch and before accepting a return. It verifies the saved editing/protection markers against the identity-bound input snapshot, including unique starts/ends, order and disjoint editable/protected spans. It does not assess scientific meaning or writing quality. A failure blocks dispatch or acceptance; preserve the failed record and report the affected work. Do not guess a new editing scope or claim receipt passed from the assignment check alone.

A JSON update can use the shared helpers as follows, substituting actual paths:

```python
import sys
sys.path.insert(0, "<Workflow>/tools")
from records import read_json, write_json
value = read_json("<task.json>")
value["status"] = "writing"
write_json("<task.json>", value)
```

## 1. Establish the bounded request

Read the current author request and compact current task state, if present. Determine whether the message continues, modifies, accepts, or replaces a task. Recover only the designated input, applicable decisions, current unresolved issues, and necessary state; do not replay past rounds. Preserve existing counters and identities. If the records do not support recovery, state what is missing rather than reconstructing it from memory or old grades.

Identify operation, input/output levels, text unit, manuscript part, view, editable/protected spans, and output placement. Record the author's request verbatim in `task.json` (when supplied as a UTF-8 file, retain its exact decoded text, including its final newline) and retain relevant dialogue/decisions with provenance; put your concise interpretation in `preparation.md`. Interpret the request in that context, including any applicable instruction it supersedes. Use [development-levels](development-levels.md) to distinguish representation from level.

Give the writer one concise task description. Do not add a standalone link to the original request when its relevant content is already conveyed by the task and boundaries. Include additional conversation context only when it supplies something the writer needs; retain its origin.

Infer routine details from current sources. Ask only when ambiguity materially changes the operation, scientific meaning, source authority, or editable scope. Record the unresolved issue and prepare independent parts while waiting. Do not ask for confirmation of an unambiguous interpretation. If a return to an earlier level is necessary, explain the reason to the author and wait before dependent work.

## 2. Resolve input and authority

Follow [context-and-sources](context-and-sources.md). Select the designated source and view before looking for newer alternatives. Identify unique exact anchors in that snapshot for management checks only. Start is inclusive, end exclusive, and null end means EOF. Everything outside editable spans is protected. Record protected spans explicitly where the author singled them out; retain the input snapshot for all remaining text. Explain the target and boundaries plainly in the writer assignment; never expose this anchor notation there. Every restriction needs authority in the request, relevant dialogue, or applicable instructions.

State editing restrictions directly. Include history or rationale only when the writer needs it to identify the controlling text. Do not repeat common instructions without a task-specific reason, such as an explicit author emphasis. Keep decision provenance and the reasons for restrictions in management records; clear writer boundaries must still identify the permitted passages and protected text. Use plain wording appropriate to the current task, not fixed phrases from earlier examples.

For evaluation-only tasks, use no editable spans and protect the evaluated target. Plan an assessment output; do not create a writer assignment. Final placement belongs to you, not the writer. Record it in task.output: use in_place with the exact absolute Materials target path when explicitly requested, separate_candidate with an unused workspace-relative path otherwise. Retain a recoverable pre-edit snapshot before any later replacement. Independently assign the writer an unused Work-relative return file containing revised text only. Keep placement/backup directions out of the writer request; retain their authority in management records. A temporary writer return file does not change an author request for an in-place update. Do not replace the source during preparation.

For a new task, bind `input-candidate.json` to the exact input snapshot, level, and view, and set `progress.candidate_id` to that binding. Its origin is `input_snapshot`; current-task author status is `unreviewed` unless the author actually established otherwise. Preserve original source identity. Retain one exact input snapshot under the task Work folder and bind input-candidate.json to that snapshot; a pointer to the mutable shared original is not a recovery snapshot. This preservation copy is management-only and is the explicit exception to the prohibition on copying manuscript context. The writer still reads the shared target in Materials. On resumption, retain the original input binding and any distinct current candidate; do not relabel a writer output as input or overwrite its history. Do not call existing text a new writer result.

## 3. Prepare role-specific context

Assemble only the packets needed by the requested operation using the selection procedure in [context-and-sources](context-and-sources.md). Read [assignment-boundary](assignment-boundary.md) when assembling them. Populate the task/context records and authoritative [writer assignment](../templates/writer-assignment.json); keep readiness, dependencies, source choices, and questions in [preparation.md](../templates/preparation.md).

For a writing request, prepare a writer packet against the input. Record proposed evaluation dependencies separately. For evaluation-only, prepare evaluator packets only for available applicable profiles. Without a profile, record the gap; do not invent criteria or substitute old rubrics. A missing profile does not prevent independent writer-context preparation or authorized writer execution, but prevents claiming evaluation readiness or full workflow completion. Link the mandatory writing core and applicable additions. A missing mandatory instruction blocks writer handoff; do not declare coverage from a self-chosen list.

Record preparation issues in the assignment's management-only state and retain the substantive problem, dependencies and authority in task/preparation records. Any unresolved consequential scope or scientific conflict blocks handoff. Do not relabel it nonblocking to pass the checker. Give the writer a concrete limitation beside the affected source or instruction only when it affects the work; do not send a general availability/readiness inventory or a default issues section.

Use `preparing`, `waiting for context`, or `waiting for author` as appropriate for task status. Record configuration gaps without selecting defaults. For a new task, leave worker IDs null; on resumption, preserve recorded identities without assuming those workers are still available. Leave execution counters unchanged. Context preparation itself does not require iteration budgets. One writer dispatch and its necessary clarifications do not start an automatic revision loop. Record actual runtime settings; do not infer unlimited retries from missing configuration.

## 4. Hand off preparation

Before building, review the writer-facing strings against the request and linked common instructions. For each boundary, ask what task-specific information it adds beyond the identified target and permitted passages. Remove reminders whose only purpose is to restate the shared editing-scope rule. When paragraph/statement references already identify protected text uniquely, use those references without quoting the protected passage or appending its authority history. Keep the authority evidence in management records.

For each source pointer, identify the present task need it serves. Apply the same necessity review to optional references: potential usefulness alone does not earn a recommendation. Source administration stays with management; use brief targeted limitations rather than recommending extraction/provenance inventories. Do not add warnings about other figures, sections or hypothetical future work merely because the source mentions them. Prefer focused current planning/decision/terminology units when they contain the needed information; a large historical working-state file is not a default writer reference. Record any genuine reason for recommending it in preparation.md. Review this content before accepting mechanical success; the checker cannot perform these judgments. After building, inspect the actual references in the generated Markdown and structured assignment, not just the intended source list in preparation.md. Remove references whose purpose is source extraction, provenance, availability administration or historical process. A known limitation justifies a concise notice beside the affected scientific source, not an additional extraction-manual link. Ensure preparation.md describes the actual final selection.

Use assignment format 0.6 and its generated order: target, requested work, editing boundaries, expected output, then instructions/context. Fill the origin-specific reference fields; common instructions have titles and references only, manuscript context has short pointers in "Start here" or "Consult as needed," and genuine local notes retain provenance and appear beside the affected instruction. The writer return file is manuscript text only; the consulted-source list and consequential notes are a separate return to the main agent. The writer output record has no placement mode. Receive and check returned text under section 7. Preparation only records the final-placement plan; applying that replacement remains later work. Final placement must preserve input identity and protected text, reconcile any intervening source changes, and retain a recoverable pre-edit snapshot.

The run supplies the actual Materials and Workflow roots. Both may be outside the working workspace; reference their existing files in place. Declare their absolute paths as `folders.materials` and `folders.workflow`, and `folders.work: work/<task-id>`. Create task contexts/ and planned outputs/ under that Work folder. Common instruction references use Workflow; manuscript references use Materials; output paths use Work. Management bindings may use absolute paths for external manuscript sources and shared workflow instructions. Main-agent utilities live under the declared Workflow's tools/; invoke them by their actual path. Do not copy shared instructions, templates, tools or manuscript context into the working workspace. Retain the single management-only revision-target recovery snapshot required above. Avoid parent-directory navigation. Historical formats 0.4/0.5 retain their recorded writer-output semantics and layouts; do not migrate old records implicitly.

Record each packet as `prepared` or `blocked`, with exact dependencies and the next action. A prepared writer assignment has resolved scope/authority, source bindings, applicable decisions, broad context reading guidance, and a generated brief. From the working workspace run `python <Workflow>/tools/assignment.py build <record> --workspace .` and the corresponding `check` before handoff, substituting the actual declared Workflow path; required failures block it. Independently judge context sufficiency. Keep management metadata out of default writer reading. Evaluators retain explicit readable-source boundaries. An evaluator packet also needs a fixed candidate and applicable profile. Do not mark a packet prepared while a consequential scope or evidence conflict affects it.

For a preparation-only request, return links to the task record, preparation note and assembled packets, with unresolved questions or dependencies, and stop. For an authorized writing request, continue below only if the writer packet is prepared. Distinguish a prepared assignment, executed work, completed review and author acceptance.


## 5. Dispatch the writer

Run the saved task check above, then recheck the assignment with `python <Workflow>/tools/assignment.py check <record> --workspace <working-workspace>`. Recheck the linked source/instruction identities against the prepared context records and the input snapshot against its candidate binding. A changed source requires reconciliation and an updated context before dispatch. Do not weaken these checks because a file exists or an earlier preparation passed.

Start a fresh writer for a new bounded task, without inheriting the main agent's conversation. Use the prepared Markdown assignment and its linked shared instructions; the existing writer-facing modules govern behavior. Supply the working workspace and absolute assignment path. The launch message can be this short:

> Act as the writer for the assignment at <absolute assignment.md path>. Your working workspace is <absolute workspace path>. Read the assignment and follow its linked common instructions. Return the manuscript and separate report as assigned. Address questions or blocking problems to the main agent.

Substitute actual paths. Keep management records, tests, expected answers, unrelated dialogue and historical logs out of the launch. The writer reads shared materials in place. Do not copy them into its workspace. A runtime that cannot isolate the writer from the main conversation does not meet this dispatch requirement; report that limitation rather than claiming an isolated run.

Record the exact launch message, assignment/context/input-candidate references, the `assignment_sha256_lf` and `brief_sha256_lf` values from the pre-launch check, actual worker identifier and available runtime settings in management-only [execution.md](../templates/execution.md). Unknown runtime settings remain unknown. Save `progress.writer_id`, set task status to `writing`, and set the next action to await this writer. Keep the current input-candidate binding until a complete return passes receipt. Dispatch records do not themselves increment revisions, reviews or writer resets.

Use the same live writer for necessary clarifications within this task. Do not silently start a duplicate or replay the task because a session is slow, paused or unavailable. If execution is interrupted, preserve the worker identity and observed status, and record the recovery needed. Do not treat a partial output file as a completed return.

## 6. Handle writer questions and interruptions

The writer reports receipt problems only; a routine acknowledgment is unnecessary. For a missing source or unclear reference, provide the needed link or corrected assignment within author scope. The writer may also retrieve additional context under its existing reading policy. Do not require permission for each read or send the whole management history in response.

An unresolved consequential scientific conflict pauses the entire writer assignment. Record both positions, sources and the affected work. Present scientific disagreements or necessary author choices to the author and wait; do not choose an interpretation or ask the writer to continue other passages. Use `waiting for author` or `waiting for context` as appropriate. Resolve routine file/path problems yourself.

If new information changes the assignment materially, retain the previous context and create a new context version. Send the same writer the revised assignment or focused clarification, and record the exact follow-up and its basis in execution.md. Existing output files are not overwritten: use a new return destination if one has already been written. Do not count clarification alone as a manuscript revision. Resume only after the blocking dependency is resolved.

If the writer fails or returns an unusable deliverable, retain its response and any partial file, leave the current candidate unchanged, and record the problem and next action. Do not invent a successful candidate, silently repair manuscript text yourself, or launch an unbounded retry/reset loop.

## 7. Receive and record the writer result

Wait for an actual writer completion response. Preserve that response, including its separate consulted-source list and consequential notes, in execution.md. A completion message without the assigned manuscript file, or a file accompanied by a blocking scientific conflict, is not a successful return. Missing reports are receipt problems; ask the same writer for missing information without inventing it.

Run `python <Workflow>/tools/assignment.py check-return <record> --workspace <working-workspace>`. This read-only command checks that the generated brief matches the structured assignment, validates assignment structure and absence of declared blockers, and checks the assigned nonempty UTF-8 return file. It reports the canonical assignment, brief and manuscript digests. Compare the assignment and brief digests with the dispatch record; a mismatch requires reconciliation and prevents accepting the result as a return against the original assignment. The ordinary `check` remains a pre-writing check and must still reject an already occupied output destination. Do not delete the result or rebuild the assignment to force that check to pass.

The return command does not establish source identity, editing-scope compliance, absence of process notes or scientific/writing quality. Separately recheck the prepared source identities, the input recovery snapshot and the writer's reported problems. Inspect that the returned file contains the assigned manuscript deliverable, with the source report and process notes kept separate. Compare protected text with the input snapshot where verbatim preservation applies. Apply these comparisons to the assigned return unit; do not demand copies of surrounding material that the writer was not asked to return. Leave claims about scientific fidelity and writing quality for evaluation. Any unresolved receipt problem prevents promoting the result to the current candidate.

Preserve consulted-source references and consequential additions/gaps in the management context records, without copying source content or inventing verification. If a changed premise or source affects the task, create a new context version and identify the affected assumptions before continuing. Unavailable evidence remains unavailable.

After receipt passes, populate the existing [candidate template](../templates/candidate.json) as a new, immutable record: a new candidate ID, this task ID, `origin: writer_output`, the prior input/current candidate as `parent_candidate_id`, the target source ID, the workspace-relative returned-file path, its canonical digest, and the assigned output level and view. Set `author_status: unreviewed`. Record factual substantive changes and unresolved limitations without turning them into a quality verdict. Preserve the input candidate and earlier records. Do not alter the returned file after binding its digest.

Set `progress.candidate_id` to the new binding, retain the writer identifier, and use task status `awaiting evaluation`. After saving the task update, run the saved task check again. Report receipt passed only if that persisted task is valid. Record both the task-marker and return-file check commands/results, remaining gaps and next action. Initial drafting does not increment `revisions`; no evaluation has occurred, so leave review counters and evaluation status unchanged. Return links to the candidate and the management execution record, explaining that the text is unevaluated. Stop before evaluator dispatch, automatic revision or final placement. Keep the source manuscript and its recovery snapshot intact.
