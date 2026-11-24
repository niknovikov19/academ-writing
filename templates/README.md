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

Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The management output path is workspace-relative for a separate candidate/assessment and the exact absolute source path for in-place replacement; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

Record the verbatim author request in `request` and the concise operational interpretation in [preparation.md](preparation.md). `authority.source_ids` identifies material governing the task. Register availability separately. Unresolved conflicts identify affected scope, conflicting sources/decisions, and the decision needed. IDs are stable within the supplied manuscript workspace.

Use `output.mode: separate_candidate` for ordinary editing, `in_place` when explicitly requested, and `assessment` for evaluation-only output. Main agent preserves manuscript input and records final placement. Writer returns revised text to a separate unused file under Work. For in-place requests, record the placement plan and return the separate candidate for review. Applying the replacement is outside the procedure. The [task setup procedure](../instructions/workflow/main-agent/task-setup.md) defines preparation and waiting statuses. The [writer procedure](../instructions/workflow/main-agent/writer.md) sets status to `writing` at dispatch. After delivery and scope checks pass, use `awaiting author review` for a specific edit and `awaiting evaluation` for an iterative revision.

## Iteration policy

For iterative revision, `task.configuration_ref` points to the UTF-8 task configuration file. Record the author's repair limit before first evaluation. For a new task, set `max_revisions` to that limit. For a new loop on an existing task, add the new authorized repairs to `progress.revisions` as described in [task setup](../instructions/workflow/main-agent/task-setup.md#record-the-repair-limit). The first changed repair that passes writer checks uses one repair. A limit of zero authorizes initial evaluation only. A specific edit uses no repair allowance.

## Context, version 0.2

Use [context.json](context.json) to bind shared guidance and manuscript sources for a worker.

Each `guidance_refs` entry has `module_id`, `version`, `path` (absolute for a shared external source, workspace-relative for a local file), `content_sha256_lf`, and `reason`. Each `entries` item has `source_id`, `path` (absolute for a shared external source, workspace-relative for a local file), readable `location` (or null), `content_sha256_lf`, and `reason`. Bind the linked file digest, not a manager-written summary. Technical target anchors remain in task.json. `assignment_ref` identifies the structured assignment; `scope_ref` points to the management task target.

`sources.json` contains a `sources` array: `id`, `path`, `origin_path` (absolute shared path, workspace-relative local path, or explicit URL), `content_sha256_lf` (or labeled raw hash), `role`, and `authority_limit`. Carry original-document/extraction provenance and transformation metadata where available. Never label an extract hash as the original PDF hash. `decisions.json` retains selected complete decision records and provenance, with references to their shared basis rather than copied scientific guidance.

For writers, `reading.mode` is `guided` and `allowed_sources` is null: selected entries are recommendations, not an exhaustive read set. For evaluators, mode is `listed` and allowed_sources lists `source_id` and the main agent's permitted `span`; any restricted evidence excerpt also has its path/digest/origin span recorded. New evaluator contexts define each permitted source ID once with one file and one reading boundary. The evaluator reports source IDs, not copies of these permission descriptions. No automatic linked-source access is granted to evaluators.

Record exclusions and their reasons. For `size`, record the method and what was counted, or use `not_measured` and a null value. Keep each context version and assign a new ID when it changes.

## Structured writer assignment and generated brief

[writer-assignment.json](writer-assignment.json) is the authoritative preparation record, version 0.7. The writer receives its generated Markdown and linked sources. The JSON also carries explicitly management-only issue state, which is checked before handoff but never printed in the brief. Do not send the JSON or other management records as default writer reading.

The generator fixes the five writer-facing sections: text to revise, requested work, editing boundaries, expected output, then instructions and context. It does not let the main agent choose a different presentation order.

- `folders`: `materials`, `workflow`, and `work`. Materials is the existing manuscript project and may be declared as an absolute external root. Workflow may also be declared as an absolute shared root; Work remains an existing workspace-relative folder, normally `work/<session-folder>/<task-id>` in ordinary chat. Common instruction paths use Workflow; manuscript/local-context paths use Materials; output destinations use Work. The brief declares roots and uses named relative references without parent-directory traversal. Tools live under shared Workflow/tools/ and remain main-agent utilities, outside writer reading.
- `target`: `folder` (`Materials` for initial writing or `Work` for revision), `title`, a `path` relative to that folder, and `location` (a literal heading/passage label or null for the whole file). Identify the designated text/view clearly. The renderer displays the title, file and location on separate labeled lines rather than joining them into one reference.
- `work`: one concise `request` and `development_level` (the output level for progression). Use the author's requested change for a specific edit or the direction from the [revision handoff](../instructions/workflow/main-agent/revision.md) for a repair. Keep review and finding links in management records. Give writer a report link when its reasoning or evidence is needed.
- `boundaries`: `may_change` and `must_stay` lists of plain task-specific instructions. Preserve author authority; do not add restrictions. Do not repeat shared rules without a task-specific reason. Include history only when needed to identify the controlling text. An empty must_stay list adds no task-specific preservation rule; shared instructions still apply.
- `output`: manuscript-text-only `deliverable`, unused Work-relative return-file `destination`, and `report`. There is no placement `mode` in writer formats 0.6/0.7. Both author placement choices use this same writer-return contract; final placement remains in task.output and is performed by the main agent. The required `report` is `{"delivery":"return_to_main_agent","contents":["consulted_sources","consequential_notes"]}`. The generator explicitly separates manuscript-only candidate content from this return. Main-agent execution handles writer returns; final placement/recovery execution remains later work.
- `materials.common_instructions` contains `title`, `path`, and `location` for each link. Link the [required writer procedures and writing priorities](../instructions/README.md) and the writing guides applicable to the task. Link whole files with null locations.
- `materials.manuscript_context`: both `start_here` and `consult_as_needed` lists. Each reference has `title`, `path`, `location`, and `pointer` (short text, or null when the title/location is enough). Use pointers to locate relevant passages or state a concrete source limitation, not to summarize the source. Both lists guide reading rather than restrict access. Empty lists are permitted; mechanical completeness does not establish context sufficiency.
- `materials.local_conversation`: `links` and `notes`. A genuinely needed dialogue-file reference has `title`, `path`, `location`, and `pointer`. Omit a redundant request.md link when its relevant content is already conveyed. Each inline note has `text`, `provenance`, and `at`: `target`, `work`, `boundaries`, or `output`. The generator labels its local origin and places it beside that section. Do not relabel shared guidance or source metadata as conversation-local.
- `management.issues`: records with `description` and Boolean `blocks_work`. Explicit `[]` means no declared issue. These records are not writer content. A blocking issue prevents successful `check` even though no issues section is rendered. Retain the full problem, source authority, dependencies and next action in task/preparation records too. Nonblocking management issues are not automatically sent to the writer; put a relevant source limitation in its pointer or a genuine local direction beside the affected instruction.

Local paths use forward slashes. HTTPS manuscript-paper references are permitted, but availability/content is not verified by the tool. Management bindings may be absolute for external manuscript files and workflow instructions; local work paths remain workspace-relative. Formats 0.6/0.7 reject output.mode: final placement belongs to the main agent, not the writer.

From the working workspace, substitute the declared Workflow root and run:

```powershell
python <Workflow>/tools/assignment.py build <task-folder>/contexts/<context>/writer-assignment.json --workspace .
python <Workflow>/tools/assignment.py check <task-folder>/contexts/<context>/writer-assignment.json --workspace .
```

`build` renders a draft even if management issues block handoff, and reports `handoff_blocked`. `check` rejects missing fields/core links, broken local references/locations, unsafe output paths, a stale or manually edited brief, a missing separate-report contract, and declared blocking issues. Requirements are independent of the manager's record in [assignment-requirements.json](../tools/assignment-requirements.json). A writer-facing note cannot override a blocking management issue.

The checker establishes structure and identity, not authority, clear titles, pointer brevity/usefulness, whether an explanation is necessary, source sufficiency, or scientific correctness. Main-agent instructions govern those judgments and future behavioral cases must assess them. Keep IDs, digests, technical anchors, source-selection reasoning and readiness outside default writer reading. Do not mark an issue nonblocking just to pass.

The writer reports usability problems only on receipt. [context-request.md](context-request.md) describes escalation; [preparation.md](preparation.md) is for management. Evaluator assignments still require a fixed candidate, real profile and explicit allowed-source set; the writer generator does not apply to them.

## Writer dispatch and receipt

Use [execution.md](execution.md) as the compact management-only dispatch/return record. The main agent supplies a fresh writer with the assignment path and working workspace, without the main conversation, and records the actual worker ID. Existing writer instructions and return requirements apply. Runtime dispatch uses the available agent interface; these templates do not implement a programmatic orchestrator.

After actual completion, run the read-only return check:

```powershell
python <Workflow>/tools/assignment.py check-return <record> --workspace <working-workspace>
```

This command supports formats 0.6 and 0.7. It requires the assigned nonempty UTF-8 file, a generated brief matching the structured assignment and no declared management blocker, then returns the workspace-relative file path and canonical assignment, brief and manuscript digests. The main agent compares the assignment/brief digests with those recorded at dispatch; checking against the current assignment alone does not prove that the dispatched assignment is unchanged. It does not change task/candidate records or establish source identity, scope compliance, manuscript/report separation or writing quality. The main agent performs the separate receipt checks in its procedure and records their results. Missing source reports, partial work or a reported blocking scientific conflict are not successful returns even when a file exists.

Keep the existing `check` for pre-dispatch readiness: it still requires an unused output destination. Do not rebuild an executed assignment or remove the return file to make it pass. Preserve failed returns. The main agent records a new unreviewed writer-output candidate only after receipt passes, then stops pending evaluation. No review or acceptance is implied.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

A review target's `path` may be workspace-relative or an absolute shared manuscript path. The evaluator context must register the same resolved file under the candidate ID and pin its digest. This permits reading an existing shared target; review output files still belong inside the working workspace. For evaluation-only tasks, the management-only recovery binding remains separate from the current shared-target binding.

## Review

A version 0.3 report binds a task, candidate ID/digest, context, evaluator and evaluation profile version. Each review covers one configured [evaluation profile](../instructions/evaluation/README.md). The configured reviews against the same candidate form one evaluation round.

- `coverage.assessed` lists criterion IDs. `inapplicable` and `not_assessed` contain objects with `criterion_id` and `reason`. Every profile criterion appears exactly once across these arrays.
- Each `scores` entry has `criterion_id`, integer `value`, `rationale` and `finding_ids`. Only assessed criteria receive scores. Use 0 for substantial repair, 1 for local repair and 2 for satisfactory. Reasons are required for all scores; 0/1 require linked findings. No averages, totals or compensating scores are permitted.
- Each `findings` entry has `id`, `criterion_ids`, `location`, `issue`, `explanation`, `repair_size` (`local` or `substantial`), `origin` (`introduced`, `preexisting` or `uncertain`), `evidence`, `repair` and `author_question`. Location identifies a precise candidate passage. Supply a repair purpose or an author question; the unused field is null. Do not infer introduced/preexisting status without a comparison basis.
- Each evidence entry has `source_id`, `location` and `support`. The support explains the relevant observation or rule; it need not reproduce source text. Evidence sources must be reported as consulted. For a shared problem, link one finding to all affected criteria in that review. Each assessed criterion's `finding_ids` must identify exactly its findings. The largest required repair determines its score; no required repair means 2.
- `sources_used` lists objects containing only `source_id`, for registered and permitted sources actually consulted, including shared guidance. For example: `{"source_id": "review-contract"}`. Each ID identifies one file and reading boundary defined by the main agent in the assignment/context. Do not add a `span` field or recreate permission descriptions. The candidate is registered under its candidate ID and must be reported as consulted. Main-agent records retain paths, reading boundaries and hashes. An ID does not authorize reading beyond that boundary or prove that any particular passage was read. Evidence `location` fields remain descriptions of the passages supporting findings; they are not permission labels.
- Each `unavailable_evidence` entry has affected `criterion_ids`, `needed` and `reason`. A criterion whose judgment requires missing evidence is not assessed and receives no score. Retain supported findings even when that criterion cannot be fully assessed. `completion_note` is null or concise comparison observations and limitations, identifying the comparison source when discussing changes; it must explain an `unable_to_complete` result. An actionable regression also needs a repair finding. Execution failure may leave criteria unassessed without falsely describing an evidence gap.

Dispositions are `satisfactory`, `repair_needed`, `insufficient_context` or `unable_to_complete`. A satisfactory profile has at least one assessed criterion, all applicable criteria assessed and scoring 2, and no required repairs or evidence gaps. A complete review with repairs is `repair_needed`; missing required evidence gives `insufficient_context`. An inapplicable criterion needs a reason and does not count as passed. Neither profile nor pair satisfaction establishes author acceptance.

Use [evaluator-assignment.md](evaluator-assignment.md) for the concise worker assignment. It separates the current assessment task from the quoted original writing task and links both the review skeleton and field contract. Keep approval history and execution settings in management records. Use [evaluation-execution.md](evaluation-execution.md) for management-only launch/receipt evidence. The main agent prepares each configured context before dispatch and checks each return:

```powershell
python <Workflow>/tools/review.py <review.json> --candidate <candidate.json> --profile <profile.json> --context <context.json> --workspace <workspace> --evaluator <actual-worker-id>
```

The validation script requires a version 0.2 listed evaluator context, the current fixed candidate, the selected evaluation profile and shared scoring file pinned in guidance_refs, and registered, pinned UTF-8 source files. For version 0.3 reviews, it verifies permitted source IDs without comparing descriptive wording. It also checks identity, coverage and score/finding/disposition consistency. The script does not grade scientific correctness, relevance or clarity of reasons, prove actual source access, check the separate assignment's content, or establish author authority. The main agent compares assignment/context digests with dispatch records and performs the remaining receipt checks. The writer assignment generator does not generate evaluator assignments.
