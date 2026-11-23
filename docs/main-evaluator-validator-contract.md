# Main agent, evaluator and validation script

Documentation of the current contract. The operative rules are in the [main-agent evaluation procedure](../instructions/workflow/main-agent/evaluation.md), [evaluator instructions](../instructions/workflow/evaluator.md), and [Review field contract](../templates/README.md#review).

## Files and responsibilities

An **evaluation profile** is a reusable set of criteria in a shared file, such as [general-writing.json](../instructions/evaluation/general-writing.json) or [discussion-structure.json](../instructions/evaluation/discussion-structure.json). It contains an ID/version, criterion names and IDs, evaluation questions, writing-rule references and a scoring-rule reference. The main agent uses the profiles configured for the task. A profile remains fixed during a review and can be revised separately for later assignments.

The main agent writes a task-specific **assignment**, named `assignment.md`, containing:

| Item | Meaning |
| --- | --- |
| Task | Evaluation purpose, development level, evidence scope, and any earlier writing request that supplies an assessment requirement. |
| Target | Existing manuscript text or a writer return, identified by file, passage, candidate ID, and content hash. |
| Comparison source | Original manuscript file and passage, when preservation must be assessed. |
| Current section | For a paragraph-only return, the Continuous view assembled by main agent. Both evaluators read it in order. Reviews remain bound to the writer's paragraph. |
| Manuscript context | Relevant text, plans and evidence, with annotations identified separately. For Discussion, main points to the passage's purpose when the author or current plan states it. |
| Evaluation profile | Selected profile title and source ID. Shared instructions give its path. Review identifiers supply its ID and version. |
| Shared instructions | Workflow-relative paths for evaluator instructions, reading boundaries, writing rules, scoring rules, review skeleton and Review field contract. |
| Return | Exact JSON review destination and identifiers required in the review. |

Each readable file or section has a source ID, named-root path and permitted reading boundary in the assignment. Main agent may add a needed locator or note a source limitation. Evaluator decides what the supplied material supports. Main also records those definitions and hashes in `context.json` for validation. The evaluator reads the assignment and linked files, including its evaluation profile; it does not need `context.json`.

## Launch and reading

Main launches a fresh evaluator without the main conversation. The following example assumes main created an assignment for `task-1` in a working directory named `D:/writing-workspace`; these are illustrative generated-file paths.

> Act as the evaluator. Read this Markdown assignment:
> `D:/writing-workspace/work/task-1/contexts/general-writing/assignment.md`
>
> Use `D:/writing-workspace` as the working directory for your file tools. Read the target, comparison source, context, evaluation profile and instructions listed in the assignment, within their permitted reading boundaries. Write the JSON review to the destination in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.

The working directory is the base directory for file operations, not manuscript context. The assignment declares absolute source roots and its Work folder; the Return section identifies the output file inside Work. For parallel profiles, each evaluator receives its own assignment against the same target, without writer rationale, prior verdicts or the other evaluator's work.

Information passes through the launch message, the Markdown assignment and linked files. The profile supplies criteria; the evaluator's JSON review supplies results.

## Review and validation

The evaluator applies the profile to the assigned unit and development level. In a Discussion review it infers an unstated purpose from the supplied context and asks main when uncertainty would change the judgment. The evaluator marks a criterion inapplicable if none of its questions applies. If required context remains unavailable, it marks the affected criterion unassessed.

Criterion scores describe repairs still needed in the current text. Main names each comparison source and its purpose. The evaluator records supported improvements or regressions separately in `completion_note`; an actionable regression also receives a repair finding. Unchanged text can be satisfactory, and improved text can still need repair. Neither the score scale nor review format changes for these comparison observations.

The evaluator writes only its review file: criterion coverage, scores with reasons, located findings with evidence and repair purposes, missing evidence, disposition and consulted source IDs. Review format 0.3 reports IDs without repeating permission descriptions:

```json
{"sources_used": [{"source_id": "review-contract"}]}
```

The target may be a file inside the working directory or an explicitly bound absolute path to a shared manuscript file. The main agent records the same file and digest in the candidate and evaluator context. Evaluation does not require another content copy or a link. Review output files remain inside the working directory.

Main runs the validation script with the review, candidate record, evaluation profile, context record and evaluator ID. The script checks structure, identifiers, target identity, permitted source IDs, coverage and score/finding consistency. It does not assess writing quality, interpret descriptive wording or prove source access.

Main handles missing information and validation failures. It may request clarification or evidence-based reconsideration, but cannot demand a predetermined verdict or invent criteria. Corrected returns use new files; original reviews remain preserved. Main alone updates task status, candidate records and counters.

An evaluator reports a consequential scientific conflict and waits. Main agent presents unresolved consequential scientific disagreements to the author. The [main-agent procedure](../instructions/workflow/main-agent.md#decide-after-evaluation) decides whether to start a repair. Fresh evaluators assess each revised candidate using the applicable comparison and relevant context.

For revision, main reads the reviews, groups duplicate findings and formulates a self-contained writer task within the author's request. Main retains the mapping to review/finding IDs in management records. The writer receives the affected passages, problems and intended repairs; a report link is supplementary when its reasoning or evidence is needed. Main does not send scores as writing goals or ask the writer to decide between unresolved scientific positions.
