# Main agent, evaluator and validation script

Documentation of the implemented contract, not additional agent instructions. New reviews use format 0.3 and report consulted source IDs only. Historical format 0.2 retains exact source-section-label validation; existing reviews and recorded results remain unchanged. The operative rules are in the [main-agent procedure](../instructions/main-agent.md), [evaluator instructions](../instructions/evaluator.md) and [Review field contract](../templates/README.md#review).

## What an evaluation profile is

An **evaluation profile** is a reusable set of evaluation criteria, stored in a shared JSON file. It contains an ID and version, criterion names and IDs, evaluation questions, references to relevant writing rules, and the path to the scoring rules. It contains no manuscript text or task-specific source list.

The prototype has two evaluation profiles:

- [General writing](../instructions/evaluation/general-writing.json): scientific meaning, statement construction, local information flow, and terminology/concision.
- [Discussion structure](../instructions/evaluation/discussion-structure.json): paragraph purpose, argument progression, interpretation/contribution, and use of literature/limitations.

The author chose these two sets for the prototype. The main agent takes that choice from the task configuration and links each evaluator's assignment to the corresponding existing file. The evaluator does not choose or create evaluation criteria.

An evaluation profile is shared across assignments, not generated for each assignment. Its version and contents remain fixed during a review. Revising its criteria is a separate development decision; a revised version can be used in later assignments.

## How the main agent passes the task

The main agent writes a task-specific **assignment**, a Markdown file named `assignment.md`. It launches a fresh evaluator with a short message containing that file's absolute path. The evaluator reads the assignment and the files it identifies. The evaluator does not inherit the main agent's conversation.

The main agent also maintains `context.json`, which records source IDs, paths, permitted sections and content hashes for validation. Source IDs, paths and reading boundaries appear in `assignment.md` for the evaluator. The evaluator reads `assignment.md` and its linked files, including the evaluation profile named in the assignment. The evaluator does not need to read `context.json`; that file is for the main agent and validation script.

## What the assignment contains

| Item | Meaning |
| --- | --- |
| Evaluation task | What to assess, the development level and evidence scope. The original author request is quoted as reference for assessment. |
| Target | The fixed writer candidate: manuscript file, passage, candidate ID and content hash. This is the text being evaluated. |
| Comparison source | The original manuscript file and passage, when the task requires checking preservation. |
| Manuscript context | Other manuscript sections, planning notes, terminology and evidence needed to assess the target. Annotations are identified separately. |
| Evaluation profile | The ID, version and shared-file path of the evaluation profile configured for this task. |
| Shared instructions | Links to evaluator instructions, development-level and source-boundary rules, applicable writing rules, the review skeleton and the Review field contract. |
| Return | The exact JSON review-file destination and the task, candidate, context, evaluation profile and evaluator identifiers required in the review. |

Every readable file or section has a source ID, path and permitted reading boundary in the assignment. The main agent keeps those definitions consistent with `context.json`.

The **assignment** describes one evaluation task: its target, context and output. The **evaluation profile** defines reusable criteria. For example, [this P02-002 assignment](../tests/runs/P02-002/workspace/work/P02-002/contexts/evaluation-general-writing-v1/assignment.md) links to the existing general-writing evaluation profile. The main agent does not copy or rewrite those criteria in the assignment.

## Concrete launch example

The historical P02-002 assignment illustrates the path layout below. That run retains review format 0.2; new assignments use format 0.3. An illustrative launch message is:

> Act as the evaluator. Read this Markdown assignment:
> `D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace/work/P02-002/contexts/evaluation-general-writing-v1/assignment.md`
>
> Use this directory as the working directory for your file tools:
> `D:/WORK/Salvador/repo/writing/tests/runs/P02-002/workspace`
>
> The assignment identifies the target, comparison source, permitted context, evaluation profile and shared instructions. Read those files within the listed reading boundaries. Write the JSON review to the file named in the assignment's Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.

The **working directory**, previously called the workspace path, is the base directory for the evaluator's file operations. It is not the manuscript context. In this example, the assignment declares `Work` as the `work/P02-002` subfolder of that directory. Its Return section names `Work: outputs/review-general-writing.json` as the review destination.

The launch message supplies file locations. `assignment.md` supplies task-specific directions and source links. The evaluation profile, such as `general-writing.json`, supplies criteria and is read by the evaluator. `context.json` supplies source bindings to the main agent and validation script. The evaluator's JSON review supplies the result. When several evaluation profiles run in parallel, each evaluator receives its own assignment against the same fixed target, without writer rationale, previous verdicts or the other evaluator's work.

## Evaluation, validation and receipt

The evaluator assesses the target and writes only its review file. The review contains criterion coverage, scores with reasons, located findings with evidence and repair purposes, missing evidence, an overall disposition and consulted source IDs. The evaluator reports existing source IDs without repeating permission descriptions, for example:

```json
{"sources_used": [{"source_id": "review-contract"}]}
```

The main agent runs the validation script with the review, candidate record, evaluation profile, context record and evaluator ID. The script checks structure, identifiers, target identity, permitted source IDs, criterion coverage and score/finding consistency. It does not assess writing quality, interpret descriptive wording or prove which material was read.

The main agent handles missing information and validation failures. It may request clarification or evidence-based reconsideration from the same evaluator; it does not demand a predetermined score or verdict. Corrected returns use new files; originals remain preserved. The main agent owns task status, candidate records and iteration counters.

Additional sources require a request to the main agent. An evaluator reports a consequential scientific conflict and waits; the main agent presents unresolved consequential scientific disagreements to the author. Receipt is not author acceptance and does not itself authorize manuscript revision.
