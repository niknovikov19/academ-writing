# Management record contracts

These JSON skeletons define the initial task, context, candidate, and review records. They are data contracts, not executable orchestration. The record version is independent of later operational-configuration versions.

All keys shown are part of the contract. Use `null` for values that are unset or unavailable. Populate each skeleton with task-specific data. Preparation supplies task and input-candidate records and, for writing, a structured assignment with a generated brief. The [main-agent procedure](../instructions/workflow/main-agent.md) covers writer and evaluator dispatch and receipt.

## Record encoding and task validation

Management JSON is UTF-8. Use `read_json` and `write_json` from [records.py](../tools/records.py), including in generated preparation/update scripts. Do not rely on the host's default text encoding.

After saving a task update, and before dispatch or accepting a return, run from the working workspace:

```powershell
python <Workflow>/tools/records.py check-task <task.json> --input-candidate <input-candidate.json> --workspace .
```

The check is read-only. It verifies the input snapshot digest and target binding, then resolves unique, ordered editing/protection markers and rejects overlapping editable/protected spans. It leaves a failed record untouched. It complements the assignment and return-file checks. Evaluators judge scientific fidelity and writing quality. For a checked paragraph-only candidate, [assemble the Continuous view](../instructions/workflow/main-agent/evaluation.md#assemble-the-continuous-view) before evaluator dispatch. The assembled view is a permitted context source. The writer's candidate remains the review target.

## Writing session

Ordinary chat stores `session.json` in the confirmed session folder under `work/`. `materials_root` gives the paper project folder. `active_task` is null until a checked task exists. After that it gives the repo-relative path to the selected `task.json`. See [writing session startup](../instructions/workflow/main-agent.md#start-a-writing-session).

## Task

Record the actual request separately from the inferred operation and levels. Operations are `revise`, `modify`, `expand`, `evaluate`, `outline`, or `progress`. Levels are `outline`, `bullets`, `statements`, or `prose`. A same-level operation has equal input/output levels. Progression requires explicit author authority. Text-unit size is represented by spans, independently of development level.

Each span has `start` and `end` exact, unique text anchors. Start is inclusive; end is exclusive; `null` end means end of that source snapshot. Resolve anchors within the explicitly identified view/snapshot. Editable and protected spans must be disjoint. All manuscript text outside editable spans is protected unless the request explicitly says otherwise.

`ruleset` starts null. The first writer or evaluator preparation binds the guide path, ID, version, and digest. Later assignments for the task use that binding. Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The management output path is workspace-relative for a separate candidate/assessment and the exact absolute source path for in-place replacement; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

Record the verbatim author request in `request` and the concise operational interpretation in [preparation.md](preparation.md). `authority.source_ids` identifies material governing the task. Register availability separately. Unresolved conflicts identify affected scope, conflicting sources/decisions, and the decision needed. IDs are stable within the supplied manuscript workspace.

Use `output.mode: separate_candidate` for ordinary editing, `in_place` when explicitly requested, and `assessment` for evaluation-only output. Main agent preserves manuscript input and records final placement. Writer returns revised text to a separate unused file under Work. For in-place requests, record the placement plan and return the separate candidate for review. Applying the replacement is outside the procedure. The [task setup procedure](../instructions/workflow/main-agent/task-setup.md) defines preparation and waiting statuses. The [writer procedure](../instructions/workflow/main-agent/writer.md) sets status to `writing` at dispatch. After delivery and scope checks pass, use `awaiting author review` for a specific edit and `awaiting evaluation` for an iterative revision.

## Iteration policy

For iterative revision, `task.configuration_ref` points to the UTF-8 task configuration file. Record the author's repair limit before first evaluation. For a new task, set `max_revisions` to that limit. For a new loop on an existing task, add the new authorized repairs to `progress.revisions` as described in [task setup](../instructions/workflow/main-agent/task-setup.md#record-the-repair-limit). The first changed repair that passes writer checks uses one repair. A limit of zero authorizes initial evaluation only. A specific edit uses no repair allowance.

## Context, version 0.2

Use [context.json](context.json) to bind shared guidance and manuscript sources for a worker.

Each `guidance_refs` entry has `module_id`, `version`, `path` (absolute for a shared external source, workspace-relative for a local file), `content_sha256_lf`, and `reason`. Each `entries` item has `source_id`, `path` (absolute for a shared external source, workspace-relative for a local file), readable `location` (or null), `content_sha256_lf`, and `reason`. Bind the linked file digest, not a manager-written summary. Technical target anchors remain in task.json. `assignment_ref` identifies the structured assignment; `scope_ref` points to the management task target.

`sources.json` contains a `sources` array: `id`, `path`, `origin_path` (absolute shared path, workspace-relative local path, or explicit URL), `content_sha256_lf` (or labeled raw hash), `role`, and `authority_limit`. Carry original-document/extraction provenance and transformation metadata where available. Never label an extract hash as the original PDF hash. `decisions.json` retains selected complete decision records and provenance, with references to their shared basis rather than copied scientific guidance.

For writers, `reading.mode` is `guided` and `allowed_sources` is null. For evaluators, mode is `listed`. Evaluator `reading.direct_sources` lists the IDs of linked workflow guidance opened directly. Each manuscript permission in `reading.allowed_sources` gives a `source_id`, readable `span`, and resolved inclusive `lines` as `[first, last]` ranges. Each source ID identifies one file and one reading boundary. The assignment's read command uses these ranges and the saved file digest to print only the permitted lines. Existing contexts can use their recorded reading procedure.

Record exclusions and their reasons. For `size`, record the method and what was counted, or use `not_measured` and a null value. Keep each context version and assign a new ID when it changes.

## Structured writer assignment and generated brief

[writer-assignment.json](writer-assignment.json) is the authoritative preparation record, version 0.9. The writer receives its generated Markdown and linked sources. The JSON carries the saved review binding and preparation issues for the main agent.

The generator fixes the five writer-facing sections: text to revise, requested work, editing boundaries, expected output, then instructions and context. It does not let the main agent choose a different presentation order.

- `folders`: `materials`, `workflow`, and `work`. Materials is the existing manuscript project and may be declared as an absolute external root. Workflow may also be declared as an absolute shared root; Work remains an existing workspace-relative folder, normally `work/<session-folder>/<task-id>` in ordinary chat. Common instruction paths use Workflow; manuscript/local-context paths use Materials; output destinations use Work. The brief declares roots and uses named relative references without parent-directory traversal. Tools live under shared Workflow/tools/ and remain main-agent utilities, outside writer reading.
- `target`: `folder` (`Materials` for initial writing or `Work` for revision), `title`, a `path` relative to that folder, and `location` (a literal heading/passage label or null for the whole file). Identify the designated text/view clearly. The renderer displays the title, file and location on separate labeled lines rather than joining them into one reference.
- `work`: the `development_level` plus two fields that distinguish author requests from repairs. For a specific edit, put the author's requested change in `request` and leave `review` null. For a [repair](../instructions/workflow/main-agent/revision.md), leave both fields null when creating the record. The builder fills `review` with the round, receipt path, receipt digest, and review digest. **Requested work** contains each finding's ID, location, issue, and explanation from the task's completed review, in review order. Applicable author directions come from the saved evaluation input and appear as quotations with their origin.
- `boundaries`: `may_change` and `must_stay` lists of plain task-specific instructions. Preserve author authority; do not add restrictions. Do not repeat shared rules without a task-specific reason. Include history only when needed to identify the controlling text. An empty must_stay list adds no task-specific preservation rule; shared instructions still apply.
- `output`: manuscript-text-only `deliverable`, unused Work-relative return-file `destination`, and `report`. Writer formats 0.6 through 0.9 use the same return-file contract. Both author placement choices use this same writer-return contract; final placement remains in task.output and is performed by the main agent. The required `report` is `{"delivery":"return_to_main_agent","contents":["consulted_sources","consequential_notes"]}`. The generator explicitly separates manuscript-only candidate content from this return. Main-agent execution handles writer returns; final placement/recovery execution remains later work.
- `ruleset` starts null. `build` saves the guide path, ID, version, and digest in the writer assignment and task. `check` and `check-return` verify the binding.
- `materials.common_instructions` contains `title`, `path`, and `location` for each of the [required procedures and shared ruleset](../instructions/README.md). Link whole files with null locations.
- `materials.manuscript_context`: both `start_here` and `consult_as_needed` lists. Each reference has `title`, `path`, `location`, and `pointer` (short text, or null when the title/location is enough). Use pointers to locate relevant passages or state a concrete source limitation, not to summarize the source. Both lists guide reading rather than restrict access. Empty lists are permitted; mechanical completeness does not establish context sufficiency.
- `materials.local_conversation`: `links` and `notes`. A genuinely needed dialogue-file reference has `title`, `path`, `location`, and `pointer`. Omit a redundant request.md link when its relevant content is already conveyed. Each inline note has `text`, `provenance`, and `at`: `target`, `work`, `boundaries`, or `output`. The generator labels its local origin and places it beside that section. Do not relabel shared guidance or source metadata as conversation-local.
  For a repair, use empty `links` and `notes`. The builder quotes author directions from the saved evaluation input.
- `management.issues`: records with `description` and Boolean `blocks_work`. Explicit `[]` means no declared issue. These records are not writer content. A blocking issue prevents successful `check` even though no issues section is rendered. Retain the full problem, source authority, dependencies and next action in task/preparation records too. Nonblocking management issues are not automatically sent to the writer; put a relevant source limitation in its pointer or a genuine local direction beside the affected instruction.

Local paths use forward slashes. HTTPS manuscript-paper references are permitted, but availability/content is not verified by the tool. Management bindings may be absolute for external manuscript files and workflow instructions; local work paths remain workspace-relative. The main agent handles final placement.

From the working workspace, substitute the declared Workflow root and run:

```powershell
python <Workflow>/tools/assignment.py build <task-folder>/contexts/<context>/writer-assignment.json --workspace .
python <Workflow>/tools/assignment.py check <task-folder>/contexts/<context>/writer-assignment.json --workspace .
```

`build` renders a draft even if management issues block handoff, and reports `handoff_blocked`. `check` rejects missing fields/core links, broken local references/locations, unsafe output paths, a stale or manually edited brief, a missing separate-report contract, and declared blocking issues. Requirements are independent of the manager's record in [assignment-requirements.json](../tools/assignment-requirements.json). A writer-facing note cannot override a blocking management issue.

For a repair, `build` and `check` require the current completed review, the exact draft it covers, and the saved file digests. `check` compares the assignment with the Markdown regenerated from that review. If any finding requires author input or falls outside the editing boundaries, use the waiting status and record the finding and reason.

The checker establishes structure and identity, not authority, clear titles, pointer brevity/usefulness, whether an explanation is necessary, source sufficiency, or scientific correctness. Main-agent instructions govern those judgments and future behavioral cases must assess them. Keep IDs, digests, technical anchors, source-selection reasoning and readiness outside default writer reading. Do not mark an issue nonblocking just to pass.

The writer reports usability problems only on receipt. [context-request.md](context-request.md) describes escalation; [preparation.md](preparation.md) is for management. Use the evaluation preparation tool for evaluator assignments.

## Writer dispatch and receipt

Use [execution.md](execution.md) as the compact management-only dispatch/return record. The main agent supplies a fresh writer with the assignment path and working workspace, without the main conversation, and records the actual worker ID. Existing writer instructions and return requirements apply. Runtime dispatch uses the available agent interface; these templates do not implement a programmatic orchestrator.

After actual completion, run the read-only return check:

```powershell
python <Workflow>/tools/assignment.py check-return <record> --workspace <working-workspace>
```

This command supports writer formats 0.6 through 0.9. It requires the assigned nonempty UTF-8 file, a generated brief matching the structured assignment and no declared management blocker, then returns the workspace-relative file path and canonical assignment, brief and manuscript digests. For a repair in format 0.9, it checks the review saved on the assignment, even after the task advances to a new evaluation. The main agent compares the assignment and brief digests with those recorded at dispatch and performs the separate receipt checks for source identity, scope, and manuscript/report separation. Missing source reports, partial work or a reported blocking scientific conflict are not successful returns even when a file exists.

Keep the existing `check` for pre-dispatch readiness: it still requires an unused output destination. Do not rebuild an executed assignment or remove the return file to make it pass. Preserve failed returns. The main agent records a new unreviewed writer-output candidate only after receipt passes, then stops pending evaluation. No review or acceptance is implied.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

A review target's `path` may be workspace-relative or an absolute shared manuscript path. The evaluator context must register the same resolved file under the candidate ID and pin its digest. This permits reading an existing shared target; review output files still belong inside the working workspace. For evaluation-only tasks, the management-only recovery binding remains separate from the current shared-target binding.

## Evaluation round input

Save one UTF-8 `evaluation-NN-input.json` beside the task record. The preparation command reads the existing task, recovery binding (`input-candidate.json`), and selected candidate record. The selected candidate gives the target file, digest, development level, and any named view.

```json
{
  "task": "work/session-01/task-1/task.json",
  "candidate": "work/session-01/task-1/candidate.json",
  "round": 1,
  "target": {
    "title": "Discussion section 5.1",
    "boundary": {"start": "#### 5.1. Functional interpretation", "before": "#### 5.2. Scope and broader implications"}
  },
  "sources": [
    {
      "id": "section-4",
      "title": "Preceding Discussion statements",
      "file": "materials/paper/work_notes/section-4.md",
      "boundary": {"whole_file": true}
    },
    {
      "id": "results-loading",
      "title": "Stimulus loading results",
      "file": "materials/paper/results/stimulus-loading.md",
      "boundary": {"whole_file": true}
    }
  ]
}
```

- **Paths.** Task, candidate record and local source paths are relative to the working workspace. An explicitly bound shared source can use an absolute path. Materials comes from the session record. Supply `materials` in the input for a prepared workspace without a session record.
- **Passages.** Use `{"start": "exact first line", "before": "exact stop line"}` to include the first line and stop before the second. Both must be unique in the file. Use `null` for `before` to continue to the end. Use `{"lines": [[21, 26], [31, 31]]}` for inclusive line ranges, or `{"whole_file": true}`. A file can have a single view.
- **Sources.** List permitted manuscript passages. Use separate IDs for separate passages in one file, including annotations.
- **Optional assessment fields.** `comparison` contains `file`, `boundary`, `purpose` and a Boolean `preservation`. `current_section` contains `file` and `boundary` for an assembled passage in context. `directions` contains objects with `text` and `origin` for author directions that affect assessment.

Run from the working workspace.

```powershell
python <Workflow>/tools/prepare_evaluation.py <evaluation-NN-input.json>
```

The command writes one assignment and context and saves their paths, hashes, and the ruleset reference in `evaluation-NN-prepared.json`. It updates the checked task and prints the prepared record path and launch message. Run with `--check` before dispatch to verify that the saved files match and the review destination is unused. Identical artifacts can be reused.

## Evaluation round records

Use the [evaluation procedure](../instructions/workflow/main-agent/evaluation.md) for `evaluation_round.py` commands. Run them in sequence for one task. Paths passed to this tool are from the workspace. The tool uses the prepared record to find and check the task, candidate, shared ruleset, assignment, context, and review destination.

- `dispatch` saves the launched evaluator ID, launch settings and the prepared record digest in `evaluation-NN/dispatch.json`. The prepared record contains the launch messages. Use the execution note for runtime-reported settings and launch exceptions.
- `receive` uses the saved evaluator ID, context and ruleset to validate the review. It renders the full Markdown review, records an immutable receipt with the completion message and validation result, and updates the task. Run once per actual evaluator return. For a corrected return, use `--review <new-path>` beside the original. If a permitted reading change was recorded and sent in a follow-up, pass `--follow-up <binding.json>` in the task folder. This binding contains `assignment`, `assignment_sha256_lf`, `context`, and `context_sha256_lf` for the dispatched follow-up. Retain original assignments and returns.
- `finish` records `satisfactory` when the review is satisfactory, `incomplete` when the review is missing evidence or unable to complete, and `repair_needed` otherwise. Use `--blocker-file` for an unavailable review or a blocker that needs resolution, along with `--author-decision` when it requires the author's choice. The counter advances once the evaluator has a valid receipt. The tool writes `evaluation-NN/author-evaluation.md` with links and verbatim score-0 and score-1 rationales. Paste the whole file when returning the round. For intermediate iterative rounds, use the recorded review files to decide the next step.

The underlying `review.py` command can still validate a single review independently, including older review formats. It checks the review, candidate, ruleset, and context identities, consulted source IDs, coverage, and score/finding/disposition consistency. `--markdown` renders a full Markdown review beside the JSON. `--chat` returns rule group titles, scores, and verbatim 0/1 rationales for that one review. The round tool handles separate dispatch digests, receipt records and task state. Main agent assesses substantive relevance and presents consequential scientific disagreements to author.

## Review

A version 0.4 review binds a task, candidate ID and digest, context, evaluator, and shared ruleset ID and version in the existing `profile` field. Each review covers all assigned groups from the [shared ruleset](../instructions/writing/flow-and-expression.md). Group IDs are stored in the existing criterion fields. Each candidate receives one review per evaluation round.

- `coverage.assessed` lists criterion IDs. `inapplicable` and `not_assessed` contain objects with `criterion_id` and `reason`. Each assigned group appears exactly once across these arrays.
- Each `scores` entry has `criterion_id`, integer `value`, `rationale` and `finding_ids`. Only assessed criteria receive scores. Use 0 for substantial repair, 1 for local repair and 2 for satisfactory. Scores of 0 or 1 have a rationale and linked findings. Score 2 has `rationale: null` and an empty `finding_ids` array. Score each criterion independently.
- Each `findings` entry has `id`, `criterion_ids`, `location`, `issue`, `explanation`, `repair_size` (`local` or `substantial`), `origin` (`introduced`, `preexisting` or `uncertain`), `evidence`, `repair` and `author_question`. Location identifies a precise candidate passage. Evaluators leave `repair` null and use `author_question` for a genuine clarification. Use a comparison basis for introduced/preexisting status.
- Each evidence entry has `source_id`, `location` and `support`. The support explains the relevant observation or rule; it need not reproduce source text. Evidence sources must be reported as consulted. For a shared problem, link one finding to all affected criteria in that review. Each assessed criterion's `finding_ids` must identify exactly its findings. The largest required repair determines its score; no required repair means 2.
- `sources_used` lists objects containing only `source_id`, for registered and permitted sources actually consulted, including shared guidance. For example: `{"source_id": "review-contract"}`. Each ID identifies one file and reading boundary defined by the main agent in the assignment/context. Do not add a `span` field or recreate permission descriptions. Report the candidate under its candidate ID and the ruleset under its ruleset ID. Both are required. Main-agent records retain paths, reading boundaries and hashes. An ID does not authorize reading beyond that boundary or prove that any particular passage was read. Evidence `location` fields remain descriptions of the passages supporting findings; they are not permission labels.
- Each `unavailable_evidence` entry has affected `criterion_ids`, `needed` and `reason`. Mark criteria that depend on missing evidence as unassessed and retain any supported findings. Use short coverage reasons and put the details in `unavailable_evidence`. Leave `completion_note` null unless a substantive observation follows from the assigned comparison or an execution failure needs explanation. An `unable_to_complete` result requires the specific blocker in `completion_note`. An actionable regression also needs a repair finding.

Dispositions are `satisfactory`, `repair_needed`, `insufficient_context` or `unable_to_complete`. A satisfactory review has at least one assessed criterion, all applicable criteria assessed and scoring 2, and no required repairs or evidence gaps. A complete review with repairs is `repair_needed`; missing required evidence gives `insufficient_context`. An inapplicable criterion needs a reason and does not count as passed. Author acceptance is a separate decision.
