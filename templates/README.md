# Management record contracts

These JSON skeletons define the initial task, context, candidate, and review records. They are data contracts, not executable orchestration. The record version is independent of later operational-configuration versions.

All keys shown are part of the contract. `null` means not yet set or unavailable; it never means approved, passed, or unlimited. Empty review arrays are not a completed evaluation. Templates are intentionally incomplete and must not be used as live completed records. Preparation supplies task/input-candidate records and a structured writer assignment with a generated brief. Main-agent instructions also cover writer dispatch and receipt; mechanical checks and live evidence remain distinct. Populated review records remain later work.

## Record encoding and task validation

Management JSON is UTF-8. Use `read_json` and `write_json` from [records.py](../tools/records.py), including in generated preparation/update scripts. Do not rely on the host's default text encoding.

After saving a task update, and before dispatch or accepting a return, run from the working workspace:

```powershell
python <Workflow>/tools/records.py check-task <task.json> --input-candidate <input-candidate.json> --workspace .
```

The check is read-only. It verifies the input snapshot digest and target binding, then resolves unique, ordered editing/protection markers and rejects overlapping editable/protected spans. It leaves a failed record untouched. It complements the assignment/return-file checks; no scientific or writing-quality judgment is implied.

## Task

Record the actual request separately from the inferred operation and levels. Operations are `revise`, `modify`, `expand`, `evaluate`, `outline`, or `progress`. Levels are `outline`, `bullets`, `statements`, or `prose`. A same-level operation has equal input/output levels. Progression requires explicit author authority. Text-unit size is represented by spans, independently of development level.

Each span has `start` and `end` exact, unique text anchors. Start is inclusive; end is exclusive; `null` end means end of that source snapshot. Resolve anchors within the explicitly identified view/snapshot. Editable and protected spans must be disjoint. All manuscript text outside editable spans is protected unless the request explicitly says otherwise.

Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The management output path is workspace-relative for a separate candidate/assessment and the exact absolute source path for in-place replacement; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

Stage 2 records the verbatim author request in `request` and the concise operational interpretation in [preparation.md](preparation.md). `authority.source_ids` identifies material actually governing the task, not every available source. Register availability separately. Unresolved conflicts identify affected scope, conflicting sources/decisions, and the decision needed. IDs are stable within the supplied manuscript workspace.

Use `output.mode: separate_candidate` for the default writing output, `in_place` when explicitly requested, and `assessment` for evaluation-only output. An assessment path must not overwrite manuscript input. The main agent owns preservation and final placement. A writer always returns revised text to a separate unused file under Work; that return file is an intermediate result even when the author requested an in-place update. In-place execution requires a preserved pre-edit snapshot, unchanged source identity or reconciliation, and protected-text checks. Preparation records the plan without editing the input. Writer dispatch and receipt follow [main-agent.md](../instructions/main-agent.md), sections 5-7. Final placement remains later work. A task awaiting a necessary answer uses `waiting for author` or `waiting for context`; otherwise context assembly uses `preparing`. Actual dispatch changes status to `writing`; a completed return that passes receipt changes it to `awaiting evaluation`. Preparation alone does not establish either execution or readiness for author review.

## Context, version 0.2

The task, candidate, and review skeletons remain version 0.1. Context version 0.2 replaces task-local guidance/source copies as the writer default. Do not use the old version's `allowed_sources` as a writer access boundary.

Each `guidance_refs` entry has `module_id`, `version`, `path` (absolute for a shared external source, workspace-relative for a local file), `content_sha256_lf`, and `reason`. Each `entries` item has `source_id`, `path` (absolute for a shared external source, workspace-relative for a local file), readable `location` (or null), `content_sha256_lf`, and `reason`. Bind the linked file digest, not a manager-written summary. Technical target anchors remain in task.json. `assignment_ref` identifies the structured assignment; `scope_ref` points to the management task target.

`sources.json` contains a `sources` array: `id`, `path`, `origin_path` (absolute shared path, workspace-relative local path, or explicit URL), `content_sha256_lf` (or labeled raw hash), `role`, and `authority_limit`. Carry original-document/extraction provenance and transformation metadata where available. Never label an extract hash as the original PDF hash. `decisions.json` retains selected complete decision records and provenance, with references to their shared basis rather than copied scientific guidance.

For writers, `reading.mode` is `guided` and `allowed_sources` is null: selected entries are recommendations, not an exhaustive read set. For evaluators, mode is `listed` and allowed_sources lists `source_id` and exact permitted `span`; any restricted evidence excerpt also has its path/digest/origin span recorded. No automatic linked-source access is granted to evaluators.

Exclusions record categories or known artifacts and reasons, not historical verdict text. Observe size with a labeled method and counted categories, or use `not_measured` and null. Linked-source size differs from observed reads. Numeric policy stays undecided. Context changes create a new immutable context ID; retain old versions.

## Structured writer assignment and generated brief

[writer-assignment.json](writer-assignment.json) is the authoritative preparation record, version 0.6. The writer receives its generated Markdown and linked sources. The JSON also carries explicitly management-only issue state, which is checked before handoff but never printed in the brief. Do not send the JSON or other management records as default writer reading.

The generator fixes the five writer-facing sections: text to revise, requested work, editing boundaries, expected output, then instructions and context. It does not let the main agent choose a different presentation order.

- `folders`: `materials`, `workflow`, and `work`. Materials is the existing manuscript project and may be declared as an absolute external root. Workflow may also be declared as an absolute shared root; Work remains an existing workspace-relative folder, normally `work/<task-id>`. Common instruction paths use Workflow; manuscript/local-context paths use Materials; output destinations use Work. The brief declares roots and uses named relative references without parent-directory traversal. Tools live under shared Workflow/tools/ and remain main-agent utilities, outside writer reading. Format 0.4 remains supported with its original two-root, common-instructions-under-Materials meaning; it is not silently migrated.
- `target`: `title`, Materials-relative `path`, and `location` (a literal heading/passage label or null for the whole file). Identify the designated text/view clearly. The renderer displays the title, file and location on separate labeled lines rather than joining them into one reference.
- `work`: one concise `request` and `development_level` (the output level for progression).
- `boundaries`: `may_change` and `must_stay` lists of plain task-specific instructions. Preserve author authority; do not add restrictions. Do not repeat shared rules without a task-specific reason. Include history only when needed to identify the controlling text. An empty must_stay list adds no task-specific preservation rule; shared instructions still apply.
- `output`: manuscript-text-only `deliverable`, unused Work-relative return-file `destination`, and `report`. There is no placement `mode` in writer format 0.6. Both author placement choices use this same writer-return contract; final placement remains in task.output and is performed by the main agent. The required `report` is `{"delivery":"return_to_main_agent","contents":["consulted_sources","consequential_notes"]}`. The generator explicitly separates manuscript-only candidate content from this return. Main-agent execution handles writer returns; final placement/recovery execution remains later work.
- `materials.common_instructions`: references with exactly `title`, `path`, `location`. Descriptions, notes, and pointers are not allowed here. Link all six mandatory instruction units whole, with null locations; applicable additions remain shared links.
- `materials.manuscript_context`: both `start_here` and `consult_as_needed` lists. Each reference has `title`, `path`, `location`, and `pointer` (short text, or null when the title/location is enough). Use pointers to locate relevant passages or state a concrete source limitation, not to summarize the source. Both lists guide reading rather than restrict access. Empty lists are permitted; mechanical completeness does not establish context sufficiency.
- `materials.local_conversation`: `links` and `notes`. A genuinely needed dialogue-file reference has `title`, `path`, `location`, and `pointer`. Omit a redundant request.md link when its relevant content is already conveyed. Each inline note has `text`, `provenance`, and `at`: `target`, `work`, `boundaries`, or `output`. The generator labels its local origin and places it beside that section. Do not relabel shared guidance or source metadata as conversation-local.
- `management.issues`: records with `description` and Boolean `blocks_work`. Explicit `[]` means no declared issue. These records are not writer content. A blocking issue prevents successful `check` even though no issues section is rendered. Retain the full problem, source authority, dependencies and next action in task/preparation records too. Nonblocking management issues are not automatically sent to the writer; put a relevant source limitation in its pointer or a genuine local direction beside the affected instruction.

Local paths use forward slashes. HTTPS manuscript-paper references are permitted, but availability/content is not verified by the tool. Management bindings may be absolute for external manuscript files and workflow instructions; local work paths remain workspace-relative. Formats 0.4/0.5 retain their original output.mode field and checker semantics for historical records. Format 0.6 rejects that field rather than treating it as a writer instruction. The previous 0.3 contract is not silently reinterpreted by the current tool; historical runs retain their own frozen tool/contract and remain unchanged.

From the working workspace, substitute the declared Workflow root and run:

```powershell
python <Workflow>/tools/assignment.py build work/<task>/contexts/<context>/writer-assignment.json --workspace .
python <Workflow>/tools/assignment.py check work/<task>/contexts/<context>/writer-assignment.json --workspace .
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

This command supports format 0.6 only. It requires the assigned nonempty UTF-8 file, a generated brief matching the structured assignment and no declared management blocker, then returns the workspace-relative file path and canonical assignment, brief and manuscript digests. The main agent compares the assignment/brief digests with those recorded at dispatch; checking against the current assignment alone does not prove that the dispatched assignment is unchanged. It does not change task/candidate records or establish source identity, scope compliance, manuscript/report separation or writing quality. The main agent performs the separate receipt checks in its procedure and records their results. Missing source reports, partial work or a reported blocking scientific conflict are not successful returns even when a file exists.

Keep the existing `check` for pre-dispatch readiness: it still requires an unused output destination. Do not rebuild an executed assignment or remove the return file to make it pass. Preserve failed returns. The main agent records a new unreviewed writer-output candidate only after receipt passes, then stops pending evaluation. No review or acceptance is implied.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

## Review

A completed report binds a task, candidate digest, context, evaluator, and profile version. Dispositions are `satisfactory`, `repair_needed`, `insufficient_context`, or `unable_to_complete`. Scores follow the assigned profile and are never synthesized from missing data. An inapplicable criterion needs a reason and does not count as passed.

Each finding identifies its location, issue, explanation/support, and proposed repair or author question. `sources_used` lists registered source IDs and spans actually read. Profile contents, score structures, and final applicability rules remain evaluation-development work.
