# Main agent: preparation, version 0.5

Use this procedure when explicitly invoked to prepare an academic-writing task. Read [development-levels](development-levels.md) and [context-and-sources](context-and-sources.md). Use the [record contracts](../templates/README.md) for field meanings; do not load design documents, interview history, or archived procedures as routine task context.

You manage the request. Writers and evaluators perform manuscript writing and substantive evaluation. During this implementation stage, stop after preparation: do not dispatch workers, rewrite text, run evaluations, or claim the author request has been completed.

## 1. Establish the bounded request

Read the current author request and compact current task state, if present. Determine whether the message continues, modifies, accepts, or replaces a task. Recover only the designated input, applicable decisions, current unresolved issues, and necessary state; do not replay past rounds. Preserve existing counters and identities. If the records do not support recovery, state what is missing rather than reconstructing it from memory or old grades.

Identify operation, input/output levels, text unit, manuscript part, view, editable/protected spans, and output placement. Record the author's request verbatim in `task.json` and retain relevant dialogue/decisions with provenance; put your concise interpretation in `preparation.md`. Interpret the request in that context, including any applicable instruction it supersedes. Use [development-levels](development-levels.md) to distinguish representation from level.

Give the writer one concise task description. Do not add a standalone link to the original request when its relevant content is already conveyed by the task and boundaries. Include additional conversation context only when it supplies something the writer needs; retain its origin.

Infer routine details from current sources. Ask only when ambiguity materially changes the operation, scientific meaning, source authority, or editable scope. Record the unresolved issue and prepare independent parts while waiting. Do not ask for confirmation of an unambiguous interpretation. If a return to an earlier level is necessary, explain the reason to the author and wait before dependent work.

## 2. Resolve input and authority

Follow [context-and-sources](context-and-sources.md). Select the designated source and view before looking for newer alternatives. Identify unique exact anchors in that snapshot for management checks only. Start is inclusive, end exclusive, and null end means EOF. Everything outside editable spans is protected. Record protected spans explicitly where the author singled them out; retain the input snapshot for all remaining text. Explain the target and boundaries plainly in the writer assignment; never expose this anchor notation there. Every restriction needs authority in the request, relevant dialogue, or applicable instructions.

State editing restrictions directly. Include history or rationale only when the writer needs it to identify the controlling text. Do not repeat common instructions without a task-specific reason, such as an explicit author emphasis. Keep decision provenance and the reasons for restrictions in management records; clear writer boundaries must still identify the permitted passages and protected text. Use plain wording appropriate to the current task, not fixed phrases from earlier examples.

For evaluation-only tasks, use no editable spans and protect the evaluated target. Plan an assessment output; do not create a writer assignment. For explicit in-place edits, plan a recoverable pre-edit snapshot before any later edit. Otherwise plan a separate candidate. Output paths must not accidentally overwrite the source or unrelated existing work; choose an unused candidate path for the default case.

For a new task, bind `input-candidate.json` to the exact input snapshot, level, and view, and set `progress.candidate_id` to that binding. Its origin is `input_snapshot`; current-task author status is `unreviewed` unless the author actually established otherwise. Preserve original source identity. On resumption, retain the original input binding and any distinct current candidate; do not relabel a writer output as input or overwrite its history. Do not call existing text a new writer result.

## 3. Prepare role-specific context

Assemble only the packets needed by the requested operation using the selection procedure in [context-and-sources](context-and-sources.md). Read [assignment-boundary](assignment-boundary.md) when assembling them. Populate the task/context records and authoritative [writer assignment](../templates/writer-assignment.json); keep readiness, dependencies, source choices, and questions in [preparation.md](../templates/preparation.md).

For a writing request, prepare a writer packet against the input. Record proposed evaluation dependencies separately. For evaluation-only, prepare evaluator packets only for available applicable profiles. Without a profile, record the gap; do not invent criteria or substitute old rubrics. A missing profile does not prevent independent writer-context preparation, but prevents claiming evaluation readiness or full workflow completion. Link the mandatory writing core and applicable additions. A missing mandatory instruction blocks writer handoff; do not declare coverage from a self-chosen list.

Record preparation issues in the assignment's management-only state and retain the substantive problem, dependencies and authority in task/preparation records. Any unresolved consequential scope or scientific conflict blocks handoff. Do not relabel it nonblocking to pass the checker. Give the writer a concrete limitation beside the affected source or instruction only when it affects the work; do not send a general availability/readiness inventory or a default issues section.

Use `preparing`, `waiting for context`, or `waiting for author` as appropriate for task status. Record configuration gaps without selecting defaults. For a new task, leave worker IDs null; on resumption, preserve recorded identities without assuming those workers are still available. Leave execution counters unchanged. Context preparation itself does not require iteration budgets; later execution must resolve the settings it needs.

## 4. Hand off preparation

Use assignment format 0.4 and its generated order: target, requested work, editing boundaries, expected output, then instructions/context. Fill the origin-specific reference fields; common instructions have titles and references only, manuscript context has short pointers in "Start here" or "Consult as needed," and genuine local notes retain provenance and appear beside the affected instruction. The candidate file is manuscript text only; the consulted-source list and consequential notes are a separate return to the main agent. Full writer-return mechanics remain later-stage work.

The supplied workspace has sibling `materials/`, `tools/` and `work/` directories. Materials contains request, instructions, manuscript and templates. Tools contains supplied main-agent utilities and is outside writer reading; all generated records belong under Work. Create `work/<task-id>/` with `contexts/` and planned `outputs/` beneath it. Declare `folders.materials: materials` and `folders.work: work/<task-id>` in the assignment. The writer sees readable `Materials:` references for inputs and `Work:` references for outputs. Neither declared folder contains the other. Management paths remain relative to the whole workspace, e.g. `materials/manuscript/...` and `work/<task-id>/outputs/...`; do not put that prefix in Materials-relative writer references or generate parent-directory navigation.

Record each packet as `prepared` or `blocked`, with exact dependencies and the next action. A prepared writer assignment has resolved scope/authority, source bindings, applicable decisions, broad context reading guidance, and a generated brief. From the workspace root run `python tools/assignment.py build <record> --workspace .` and `check` before handoff; required failures block it. Independently judge context sufficiency. Keep management metadata out of default writer reading. Evaluators retain explicit readable-source boundaries. An evaluator packet also needs a fixed candidate and applicable profile. Do not mark a packet prepared while a consequential scope or evidence conflict affects it.

Return links to the task record, preparation note, and assembled packets, with unresolved questions or dependencies. Distinguish mechanical checks from actual manager/writer trials; report only what was observed. Stop here; preserve the distinction between a prepared assignment, executed work, completed review, and author acceptance.
