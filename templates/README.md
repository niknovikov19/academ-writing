# Management record contracts

These JSON skeletons define the initial task, context, candidate, and review records. They are data contracts, not executable orchestration. The record version is independent of later operational-configuration versions.

All keys shown are part of the contract. `null` means not yet set or unavailable; it never means approved, passed, or unlimited. Empty review arrays are not a completed evaluation. Templates are intentionally incomplete and must not be used as live completed records. Stage 1 exercises task and input-candidate records. Stage 2 supplies revised preparation instructions and a structured writer assignment with generated brief; mechanical and live evidence are tracked separately. Populated review records remain later-stage work.

## Task

Record the actual request separately from the inferred operation and levels. Operations are `revise`, `modify`, `expand`, `evaluate`, `outline`, or `progress`. Levels are `outline`, `bullets`, `statements`, or `prose`. A same-level operation has equal input/output levels. Progression requires explicit author authority. Text-unit size is represented by spans, independently of development level.

Each span has `start` and `end` exact, unique text anchors. Start is inclusive; end is exclusive; `null` end means end of that source snapshot. Resolve anchors within the explicitly identified view/snapshot. Editable and protected spans must be disjoint. All manuscript text outside editable spans is protected unless the request explicitly says otherwise.

Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The output path is project-relative; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

Stage 2 records the verbatim author request in `request` and the concise operational interpretation in [preparation.md](preparation.md). `authority.source_ids` identifies material actually governing the task, not every available source. Register availability separately. Unresolved conflicts identify affected scope, conflicting sources/decisions, and the decision needed. IDs are stable within the supplied manuscript workspace.

Use `output.mode: separate_candidate` for the default writing output, `in_place` when explicitly requested, and `assessment` for evaluation-only output. An assessment path must not overwrite manuscript input. In-place execution requires a preserved pre-edit snapshot. Preparation records the plan without editing the input. A task awaiting a necessary answer uses `waiting for author` or `waiting for context`; otherwise context assembly uses `preparing`. A prepared packet does not move the task into execution or `ready for review`.

## Context, version 0.2

The task, candidate, and review skeletons remain version 0.1. Context version 0.2 replaces task-local guidance/source copies as the writer default. Do not use the old version's `allowed_sources` as a writer access boundary.

Each `guidance_refs` entry has `module_id`, `version`, workspace-relative `path`, `content_sha256_lf`, and `reason`. Each `entries` item has `source_id`, workspace-relative `path`, readable `location` (or null), `content_sha256_lf`, and `reason`. Bind the linked file digest, not a manager-written summary. Technical target anchors remain in task.json. `assignment_ref` identifies the structured assignment; `scope_ref` points to the management task target.

`sources.json` contains a `sources` array: `id`, `path`, `origin_path` (workspace-relative or explicit URL), `content_sha256_lf` (or labeled raw hash), `role`, and `authority_limit`. Carry original-document/extraction provenance and transformation metadata where available. Never label an extract hash as the original PDF hash. `decisions.json` retains selected complete decision records and provenance, with references to their shared basis rather than copied scientific guidance.

For writers, `reading.mode` is `guided` and `allowed_sources` is null: selected entries are recommendations, not an exhaustive read set. For evaluators, mode is `listed` and allowed_sources lists `source_id` and exact permitted `span`; any restricted evidence excerpt also has its path/digest/origin span recorded. No automatic linked-source access is granted to evaluators.

Exclusions record categories or known artifacts and reasons, not historical verdict text. Observe size with a labeled method and counted categories, or use `not_measured` and null. Linked-source size differs from observed reads. Numeric policy stays undecided. Context changes create a new immutable context ID; retain old versions.

## Structured writer assignment and generated brief

[writer-assignment.json](writer-assignment.json) is the authoritative record, version 0.3. Its six required content parts are work/level, target, plain editing boundaries, materials by origin, expected output/destination, and issues, plus declared folders and a record version. Keep internal IDs, digests, technical anchors, and reasoning in management files.

- `folders`: declare `materials: materials` and `work: work/<task-id>`, each relative to the supplied workspace root. The workspace's `materials/` and `work/` are siblings; neither writer root contains the other. Both declared folders must exist. The brief prints their absolute locations once and uses `Materials:` and `Work:` references thereafter, without parent-directory navigation. File references are plain paths from these roots, not Markdown links relative to the brief. The generic format still accepts other contained roots (including `.`) for historical or standalone examples; new live-run setup enforces the sibling layout.
- `work`: one concise `request` and `development_level` (the requested output level for progression).
- `target`: existing Materials-relative `path` and `location` (a literal heading/passage label, or null for the whole file). Identify view/version naturally.
- `boundaries`: `may_change` and `must_stay` lists in ordinary language. An empty must_stay list means no additional task-specific preservation rule, not permission to disregard shared instructions.
- `materials`: groups with `origin`, `links`, and `notes`. Origins are `common instructions`, `manuscript context`, and `local conversation`. Each file reference has a Materials-relative `path`, `location` (or null), and a short reading `note`. Do not copy source content into notes. Inline notes are allowed only for local conversation, each with `text` and `provenance`; do not invent a local origin for shared material.
- `output`: `deliverable`, Work-relative `destination`, and `mode` (separate_candidate by default, or in_place when authorized). Include the concise consulted-source list in the expected eventual result.
- `issues`: list of `description` and Boolean `blocks_work`; an empty list explicitly renders "None."

Main-agent utilities live in sibling `tools/`, outside Materials and writer reading. From the supplied workspace root, run:

```powershell
python tools/assignment.py build work/<task>/contexts/<context>/writer-assignment.json --workspace .
python tools/assignment.py check work/<task>/contexts/<context>/writer-assignment.json --workspace .
```

`build` generates assignment.md beside the record; `check` rejects missing fields, missing mandatory shared instruction links, broken local file/heading references, unsafe output paths, a stale/manually changed brief, and declared blocking issues. Requirements live independently in [assignment-requirements.json](../tools/assignment-requirements.json). All six mandatory instruction files must be linked whole under common instructions. Local read paths use forward slashes from Materials; output paths are relative to Work. Parent-directory navigation is rejected. The management task/context records keep workspace-relative paths; the main agent resolves the assignment folders when binding those records. HTTPS manuscript-paper links are permitted; their availability/content is not verified mechanically.

The checker cannot establish authority, sufficient context, whether a passage really is an annotation, or scientific correctness. The main agent performs that review. It must not mark a consequential issue nonblocking just to obtain a successful check. A blocked draft can be rendered for review; it cannot pass handoff. Complete execution/report validation remains stage 3.

[preparation.md](preparation.md) and source/context/decision manifests remain management-only by default. The writer receives the brief and its linked shared sources, and checks usability on receipt, reporting problems only. [context-request.md](context-request.md) describes problem reporting. Evaluator assignments retain a separately prepared candidate/profile/allowed-source brief; this writer generator does not apply to them.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

## Review

A completed report binds a task, candidate digest, context, evaluator, and profile version. Dispositions are `satisfactory`, `repair_needed`, `insufficient_context`, or `unable_to_complete`. Scores follow the assigned profile and are never synthesized from missing data. An inapplicable criterion needs a reason and does not count as passed.

Each finding identifies its location, issue, explanation/support, and proposed repair or author question. `sources_used` lists registered source IDs and spans actually read. Profile contents, score structures, and final applicability rules remain evaluation-development work.

## Stage 1 examples

`tests/cases/*/reference-task.json` and `input-candidate.json` are test-control examples of populated records. They are not outputs produced by the future main agent. Requests and available manuscript material are kept separate so later tests can observe the main agent making its own task interpretation and context selection.
