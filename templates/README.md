# Management records, version 0.1

These JSON skeletons define the initial task, context, candidate, and review records. They are data contracts, not executable orchestration. The record version is independent of later operational-configuration versions.

All keys shown are part of the contract. `null` means not yet set or unavailable; it never means approved, passed, or unlimited. Empty review arrays are not a completed evaluation. Templates are intentionally incomplete and must not be used as live completed records. Stage 1 exercises task and input-candidate records; populated context/review records will be exercised in later stages.

## Task

Record the actual request separately from the inferred operation and levels. Operations are `revise`, `modify`, `expand`, `evaluate`, `outline`, or `progress`. Levels are `outline`, `bullets`, `statements`, or `prose`. A same-level operation has equal input/output levels. Progression requires explicit author authority. Text-unit size is represented by spans, independently of development level.

Each span has `start` and `end` exact, unique text anchors. Start is inclusive; end is exclusive; `null` end means end of that source snapshot. Resolve anchors within the explicitly identified view/snapshot. Editable and protected spans must be disjoint. All manuscript text outside editable spans is protected unless the request explicitly says otherwise.

Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The output path is project-relative; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

## Context

Each `entries` item has `source_id`, `span` (or `null` for the registered snapshot), `reason`, and `content_sha256_lf`. Each guidance reference identifies a module and version. Each allowed source has `source_id` and `span`; permission to read a source does not authorize following its links. Expansions create a new context ID/version.

Use `size.method: not_measured` with a null value when unknown. Labeled word/character estimates are permitted; do not label them token counts. Strict-limit versus target policy remains undecided. Actual worker-context selection is stage 2 work; the stage 1 fixture registry is a pool of available sources, not a preselected worker packet.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

## Review

A completed report binds a task, candidate digest, context, evaluator, and profile version. Dispositions are `satisfactory`, `repair_needed`, `insufficient_context`, or `unable_to_complete`. Scores follow the assigned profile and are never synthesized from missing data. An inapplicable criterion needs a reason and does not count as passed.

Each finding identifies its location, issue, explanation/support, and proposed repair or author question. `sources_used` lists registered source IDs and spans actually read. Profile contents, score structures, and final applicability rules remain evaluation-development work.

## Stage 1 examples

`tests/cases/*/reference-task.json` and `input-candidate.json` are test-control examples of populated records. They are not outputs produced by the future main agent. Requests and available manuscript material are kept separate so later tests can observe the main agent making its own task interpretation and context selection.
