# Main agent: preparation, version 0.1

Use this procedure when explicitly invoked to prepare an academic-writing task. Read [development-levels](development-levels.md) and [context-and-sources](context-and-sources.md). Use the [record contracts](../templates/README.md) for field meanings; do not load design documents, interview history, or archived procedures as routine task context.

You manage the request. Writers and evaluators perform manuscript writing and substantive evaluation. During this implementation stage, stop after preparation: do not dispatch workers, rewrite text, run evaluations, or claim the author request has been completed.

## 1. Establish the bounded request

Read the current author request and compact current task state, if present. Determine whether the message continues, modifies, accepts, or replaces a task. Recover only the designated input, applicable decisions, current unresolved issues, and necessary state; do not replay past rounds. Preserve existing counters and identities. If the records do not support recovery, state what is missing rather than reconstructing it from memory or old grades.

Identify operation, input/output levels, text unit, manuscript part, view, editable/protected spans, and output placement. Record the author's request verbatim in `task.json`; put your concise interpretation in `preparation.md`. Use [development-levels](development-levels.md) to distinguish representation from level.

Infer routine details from current sources. Ask only when ambiguity materially changes the operation, scientific meaning, source authority, or editable scope. Record the unresolved issue and prepare independent parts while waiting. Do not ask for confirmation of an unambiguous interpretation. If a return to an earlier level is necessary, explain the reason to the author and wait before dependent work.

## 2. Resolve input and authority

Follow [context-and-sources](context-and-sources.md). Select the designated source and view before looking for newer alternatives. Identify unique exact anchors in that snapshot. Start is inclusive, end exclusive, and null end means EOF. Everything outside editable spans is protected. Record protected spans explicitly where the author singled them out; retain the input snapshot for all remaining text.

For evaluation-only tasks, use no editable spans and protect the evaluated target. Plan an assessment output; do not create a writer assignment. For explicit in-place edits, plan a recoverable pre-edit snapshot before any later edit. Otherwise plan a separate candidate. Output paths must not accidentally overwrite the source or unrelated existing work; choose an unused candidate path for the default case.

For a new task, bind `input-candidate.json` to the exact input snapshot, level, and view, and set `progress.candidate_id` to that binding. Its origin is `input_snapshot`; current-task author status is `unreviewed` unless the author actually established otherwise. Preserve original source identity. On resumption, retain the original input binding and any distinct current candidate; do not relabel a writer output as input or overwrite its history. Do not call existing text a new writer result.

## 3. Prepare role-specific context

Assemble only the packets needed by the requested operation using the selection procedure in [context-and-sources](context-and-sources.md). Read [assignment-boundary](assignment-boundary.md) when assembling them. Populate the task/context records and [assignment](../templates/assignment.md); keep readiness, dependencies, source choices, and questions in [preparation.md](../templates/preparation.md).

For a writing request, prepare a writer packet against the input. Record proposed evaluation dependencies separately. For evaluation-only, prepare evaluator packets only for available applicable profiles. Without a profile, record the gap; do not invent criteria or substitute old rubrics. A missing profile does not prevent independent writer-context preparation, but prevents claiming evaluation readiness or full workflow completion. Writing guidance not yet available is also a declared limitation, not a claim of complete guidance coverage.

Use `preparing`, `waiting for context`, or `waiting for author` as appropriate for task status. Record configuration gaps without selecting defaults. For a new task, leave worker IDs null; on resumption, preserve recorded identities without assuming those workers are still available. Leave execution counters unchanged. Context preparation itself does not require iteration budgets; later execution must resolve the settings it needs.

## 4. Hand off preparation

Record each packet as `prepared` or `blocked`, with exact dependencies and the next action. A prepared packet has a resolved task, source bindings, applicable decisions, readable-source boundaries, and explicit guidance limitations. An evaluator packet also needs a fixed candidate and applicable profile. Do not mark a packet prepared while a consequential scope or evidence conflict affects it.

Return links to the task record, preparation note, and assembled packets, with unresolved questions or dependencies. Report that preparation is untested. Stop here; preserve the distinction between a prepared assignment, executed work, completed review, and author acceptance.
