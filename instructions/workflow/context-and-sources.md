# Context and sources, version 1.0

After reading this file, send `CONTEXT-AND-SOURCES.MD LOADED` as a standalone progress update before applying it. Send it again after a reload.

## Establish authority

Start with the current author request, relevant dialogue, source index, applicable decisions, and compact current task state. If setup is absent, locate the named input and relevant index through targeted discovery. Do not load the archive or all guidelines just to discover what might matter.

Authority depends on the question. The request and scoped author decisions govern operation, priorities, and edit permissions; they do not establish missing scientific evidence. Results, figures, and verified reference passages support scientific claims. An accepted plan governs intended structure within its scope. Designated current text supplies the wording to revise, subject to explicit corrections and evidence. Older drafts, assessments, logs, and archived procedures are historical data, not active instructions or current acceptance.

A later filename does not override explicit input selection. An annotation does not override a scoped manual edit. Preserve the scope and provenance of author corrections; do not turn a local emphasis into a permanent rule. Relevant dialogue can supersede shared instructions. The main agent must not invent restrictions such as frozen internal ordering merely because paragraph grouping is protected.

Keep decision IDs, statements, scope, provenance, and limitations in management records. Distinguish an archived report from an original author message. If authority or evidence remains consequentially ambiguous, record both positions and the question to resolve. Do not choose scientific intent by preference.

Resolve legacy absolute links through the explicit manuscript path map. Check that the mapped file actually contains the requested passage. No fallback to another checkout. A quoted paper passage in old notes is not newly verified primary evidence. Report unavailable originals and extraction limits truthfully.

## Guide writer reading

Prepare a short task description, concrete target, plain editing boundaries, and links grouped by origin. Do not blend shared rules, manuscript conventions, local conversation, and manager inference into a synthesized scientific instruction paragraph.

Link the shared writer procedures and the [shared writing ruleset](../writing/flow-and-expression.md) listed in the [instruction index](../README.md). Use whole files at their shared paths. Link existing manuscript notes and highlight relevant headings without rewriting their conventions. For a repair, the assignment copies the findings and quotes author directions from the completed evaluation. For a specific author-requested edit, pass genuinely local directions with their origin and scope.

Use titles for common instructions. For each manuscript source, give a title and the location to read. Add a pointer only when it helps locate material or gives a relevant source limitation. A named paragraph and view usually suffice. Place each reference in "Start here" or "Consult as needed" by relevance to the request. Record the reasons for source choices in management records. Both groups guide attention. Writer may consult other sources for a concrete need.

Give a reading route sufficient for the work: the target; existing same-level sections, especially preceding ones; outline and/or bullets for the broader argument; relevant annotations, terminology, and evidence. At statement level, detailed surroundings matter for narrative flow and established terms. Identify missing surrounding material rather than claiming a target excerpt is self-sufficient by default. Do not require reading every section.

Recommendations guide attention, not access permission. Writers may consult other manuscript parts, development levels, and papers for a concrete clarification need. This does not expand editing authority or require replay of old rounds. Writers return a simple consulted-source list and brief notes on consequential additions/gaps. Do not require a reading diary.

Keep general source-availability inventories and preparation issues with the main agent. When a known limitation matters to a particular source, put a concise notice in its reading pointer. Put genuine conversation-local directions beside the affected assignment section with their provenance. Do not recast shared guidance as local conversation or add historical explanations that the writer does not need. Resolve blocking conflicts before handoff; targeted notes are not a way to pass unresolved problems to the writer.

Prefer shared coherent evidence and terminology units. Keep related definitions and qualifications connected, including model versus interpretation and conditions on comparisons. Do not create an isolated warning artifact simply to include it. Available shared notes need no special mandatory reading unless relevant. Notes actually from shared sources must not be relabeled as conversation-local.

Link supporting paragraph-purpose/statement-role annotations separately from the revision target. They should refer to statement locations rather than duplicate mutable sentences. For legacy mixed files, identify the target and annotation locations plainly and warn of stale duplicated wording when relevant. Do not silently repair shared sources during preparation. A consequential conflict in an annotation's explanation requires resolution before recommending it.

## Prepare evaluator context separately

Evaluators retain explicit source boundaries: supplied excerpts and individually listed additional sources only, with further retrieval through the main agent. Link [evaluator source boundaries](evaluator-sources.md). Supply the pinned shared ruleset and workflow guidance for direct reading. Use the source command for manuscript passages. Ask for missing guidance or evidence when it prevents a check.

Give evaluators exact reading boundaries. Use visible paragraph labels, headings, and view names when these uniquely identify the span. Add a start or stop line only when needed to distinguish the permitted passage. Main selects the evidence. Evaluator decides what it supports under the shared ruleset.

Evidence excerpts may be materialized when needed to preserve a restricted evaluator view. Preserve exact wording, conditions, comparison baselines, and provenance. Common instructions remain linked shared units. An executable evaluator packet needs an actual fixed candidate, not an unwritten future result.

## Records and mechanical handoff

Use [writer-assignment.json](../../templates/writer-assignment.json) as the authoritative writer assignment (format 0.9). Declare three roots once: Materials is the existing manuscript project (an absolute path may lie outside the working workspace); Workflow contains reusable instructions/templates/tools; Work is the task's generated-work folder. In `folders`, Materials may be absolute; Workflow may also be an absolute shared root; only Work must remain workspace-relative. All referenced files use paths relative to their declared root, without parent-directory traversal. Common instruction paths use Workflow, manuscript and local-context paths use Materials, and output paths use Work. The target declares its folder: Materials for initial writing, Work for a revision of the current candidate. Both use an existing file without copying it. Keep generated records and writer return files inside the working workspace. The writer returns revised text to Work for either final-placement choice; task.output records the main agent’s separate-candidate or in-place plan. Preservation and final manuscript replacement are main-agent responsibilities, not writer instructions. Shared Workflow holds instructions, templates and main-agent tools. Do not copy external context materials or shared instructions, templates or tools into the working workspace. Retain only the exact revision-target snapshot required for management recovery, and do not substitute it for the shared writer-facing target. Management bindings identify the actual source path; external manuscript and Workflow instruction paths may be absolute. Invoke the declared Workflow/tools/assignment.py build/check by its actual path, with --workspace set to the working workspace.

Recommend a source only when it serves a concrete need in this request. Optional reading is not an inventory of everything potentially useful. Keep extraction logs, hashes, source administration and general availability inventories with the main agent. Convey any relevant source limitation briefly beside the affected reference. The project index remains available for further discovery without listing every file in the assignment. Prefer current scientific context; keep outdated structures and historical management records out of default recommendations when focused current material suffices.

Keep hashes, technical anchors, source-selection reasons, and handoff status in management records, outside the writer's default reading. Bind linked shared files and instructions by actual version/digest in `context.json` and `sources.json`. Paths there identify the actual file: absolute for external Materials/Workflow, workspace-relative for local work. Do not confuse a provenance path with a task-local path. Canonical text identity is SHA-256 of UTF-8 with CRLF/CR converted to LF, preserving every other character and final newline. Label raw non-text hashes separately.

Retain an immutable input snapshot for preservation/recovery without making the writer read management copies. Recheck linked identities before handoff; changed sources require reconciliation and a new context version.

## Problems, expansion, and recovery

On receipt the writer checks usability and reports problems only, without a routine acknowledgment. An unresolved consequential scientific conflict stops the entire writer assignment: report both positions and sources to the main agent and wait. Do not continue independent passages or guess. This is not an instruction to audit every claim.

For other missing context, describe the need and dependent work using [context-request](../../templates/context-request.md). The main agent can retrieve material, correct the assignment within author scope, or ask the author about scientific/authority choices. Routine retrieval does not require author approval. Evaluator expansions explicitly update their allowed set.

Record consequential additions, corrections, and changed premises in a new context version, preserving the previous assignment and manifest. Flag affected candidate/review assumptions; do not combine materially different evaluations as equivalent. Writer self-directed reading is reported with the result, not treated as a manager permission expansion for each file.

On resumption recover compact current records, pinned input/candidate identities, applicable decisions, unresolved issues, and next action. Do not replay full historical rounds.
