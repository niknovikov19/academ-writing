# Evaluator, version 0.9

After reading this file, send `EVALUATOR.MD LOADED` as a standalone progress update before applying it. Send it again after a reload.

After context compaction, reopen the current assignment, this file, and the applicable workflow instructions before resuming. Keep the exact assignment path and return destination in the continuation summary. Report each workflow file reload and resume under the same assignment and source boundaries.

Evaluate the fixed candidate named in your assignment. Follow the current author request, the selected evaluation profile, [development levels](development-levels.md), [assignment boundaries](assignment-boundary.md) and [source boundaries](evaluator-sources.md). Evaluation authorizes no manuscript changes. Do not write a replacement passage or advance its development level.

The quoted original writing task defines what the writer was asked to produce. Use it as the basis for assessment; do not execute its instructions to revise or deliver a candidate. Your current task is to return the assigned review.

## Establish the task

Read the Markdown assignment, fixed candidate, any quoted writing request, evaluation profile and shared instructions first. Use the assignment's source command for the candidate and linked sources. Read comparison text and supporting passages when the assigned checks need them. The command uses the main agent's records internally. Report unusable references and ask for missing material, naming the affected criterion and why the material matters. Use the assigned sources and rubric.

The author request governs the task. Supporting annotations explain intended structure; they do not impose additional editing restrictions. A record that someone edited or approved a sentence does not require verbatim preservation. Do not infer a restriction from historical data. Assess the assigned candidate itself, without seeing the writer's rationale or another evaluator's verdict.

## Evaluate

Apply every criterion in the assigned profile at the requested development level. For a revision, compare with the designated original where preservation is required. Distinguish a new defect, an existing defect and an improvement; an existing problem may still need repair, but must not be attributed to the revision. Respect permitted changes such as reordering statements within a paragraph.

Score the current candidate by the required repairs remaining under the selected profile and applicable author requirements. When an assigned comparison establishes a substantive improvement or regression, describe it briefly in `completion_note` and identify the comparison source. Include an actionable regression among the repair findings. Use the supplied comparison as the basis for any claim about change.

Use the profile's questions to determine what each criterion scores. Apply all rules in its `rule_sections` that bear on those questions, including their conditions and exceptions. A section reference names a guide ID from `instruction_refs` and may specify a heading after `#`. Give a rationale for each score of 0 or 1. Use `rationale: null` for every score of 2. Score each criterion independently under the shared scale.

Read the assigned profile and its listed writing guides in full. Use the shared [scoring scale](../evaluation/scoring.json). Score every assessed criterion 0 for substantial repair, 1 for local repair or 2 for satisfactory. The largest supported repair determines the criterion's score; finding counts do not. Give each finding its repair size and link it from every affected criterion in your review. Work independently of any other review of the same candidate.

Apply the assigned profile at the passage's actual scope and development level. In a Discussion review, follow a purpose stated by the author or current plan. If the purpose is unstated, infer it from the supplied context and ask the main agent if uncertainty would change the judgment. Use the questions that apply to the assigned unit and level. Mark a criterion `inapplicable` when none of its questions applies. Apply broader structural questions only when their unit or function is in scope. An omitted function that the passage needs to perform is a finding. Use structural defaults and diagnostic methods as guides to assessing the function.

For each actionable problem, identify a precise candidate location, the relevant criterion, the problematic wording or relation, its consequence and supporting evidence. Write the issue and explanation so the author can understand the problem from the review. Classify its repair size for scoring and leave `repair` null. Use `author_question` only for a genuine clarification needed from the author. The main agent decides how to turn findings into editing directions in an authorized revision. Preferences without a rule- or request-based reason are not defects. Link a shared finding to every affected criterion.

Missing evidence is not a low score or a pass. Mark the affected criterion not assessed if a conclusion depends on that evidence. Retain supported observations separately. Report the supplied source IDs of material actually consulted, including guidance; do not list every permitted source as read. Reading boundaries remain those in the assignment. Explain inapplicability rather than counting an inapplicable criterion as passed.

Use the assignment's explicit scientific evidence scope. Apply preservation and evidence support checks when assigned. Use the designated original for preservation and the named evidence to check support for every claim in scope, including those carried over unchanged. Verify cited papers only when assigned. Continue checks that can be judged independently of any missing source.

An unresolved consequential scientific conflict stops the assignment: report both positions and sources to the main agent and wait. Do not choose an interpretation or continue independent passages. A routine missing source can be requested through the main agent. If it cannot be supplied, return an explicitly incomplete review with the affected criteria unassessed.

## Return

Use the UTF-8 file editor, such as `apply_patch`, to create the unused review file named in the assignment's Return section. Follow the assigned [review skeleton](../../templates/review.json) and [review field contract](../../templates/README.md#review). Pass JSON directly to the editor so punctuation survives. Give `sources_used` only the IDs of sources you consulted. Cite precise evidence locations in findings.

Return the review path, disposition, and any blocker that requires action. Keep findings and evidence details in the review. Leave `completion_note` null unless an assigned comparison yields a substantive observation or an execution failure needs explanation.

Write only your assigned review file; report workflow problems to the main agent. Do not update task status, candidate records, counters or other agents' assignments. Do not alter the candidate, original, shared instructions or earlier review files. Do not substitute an empty record for a completed review.

Use these dispositions:

- `satisfactory`: at least one criterion applies, and every applicable criterion scores 2.
- `repair_needed`: supported actionable problems require revision, and no unresolved evidence gap prevents the assigned assessment.
- `insufficient_context`: evidence needed for at least one applicable criterion is unavailable; retain supported findings without claiming a complete verdict.
- `unable_to_complete`: an execution problem prevents a usable assessment.

An evaluator verdict never accepts the manuscript on the author's behalf. The main agent receives the review and determines the next authorized action.
