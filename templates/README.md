# Management records, version 0.1

These JSON skeletons define the initial task, context, candidate, and review records. They are data contracts, not executable orchestration. The record version is independent of later operational-configuration versions.

All keys shown are part of the contract. `null` means not yet set or unavailable; it never means approved, passed, or unlimited. Empty review arrays are not a completed evaluation. Templates are intentionally incomplete and must not be used as live completed records. Stage 1 exercises task and input-candidate records. Stage 2 supplies context-preparation instructions and Markdown handoff templates; they have not yet been tested. Populated review records remain later-stage work.

## Task

Record the actual request separately from the inferred operation and levels. Operations are `revise`, `modify`, `expand`, `evaluate`, `outline`, or `progress`. Levels are `outline`, `bullets`, `statements`, or `prose`. A same-level operation has equal input/output levels. Progression requires explicit author authority. Text-unit size is represented by spans, independently of development level.

Each span has `start` and `end` exact, unique text anchors. Start is inclusive; end is exclusive; `null` end means end of that source snapshot. Resolve anchors within the explicitly identified view/snapshot. Editable and protected spans must be disjoint. All manuscript text outside editable spans is protected unless the request explicitly says otherwise.

Source IDs resolve through the manuscript registry. Decision IDs resolve through scoped decision records with provenance. The output path is project-relative; an unspecified author preference defaults to a separate candidate. `configuration_ref: null` and `evaluation.status: not_configured` are explicit setup gaps, not permission to start unlimited iteration or claim full evaluation.

Stage 2 records the verbatim author request in `request` and the concise operational interpretation in [preparation.md](preparation.md). `authority.source_ids` identifies material actually governing the task, not every available source. Register availability separately. Unresolved conflicts identify affected scope, conflicting sources/decisions, and the decision needed. IDs are stable within the supplied manuscript workspace.

Use `output.mode: separate_candidate` for the default writing output, `in_place` when explicitly requested, and `assessment` for evaluation-only output. An assessment path must not overwrite manuscript input. In-place execution requires a preserved pre-edit snapshot. Preparation records the plan without editing the input. A task awaiting a necessary answer uses `waiting for author` or `waiting for context`; otherwise context assembly uses `preparing`. A prepared packet does not move the task into execution or `ready for review`.

## Context

Each `entries` item has `source_id`, `span` (or `null` for the registered snapshot), `reason`, and `content_sha256_lf`. Each guidance reference identifies a module and version. Each allowed source has `source_id` and `span`; permission to read a source does not authorize following its links. Expansions create a new context ID/version.

Use `size.method: not_measured` with a null value when unknown. Labeled word/character estimates are permitted; do not label them token counts. Strict-limit versus target policy remains undecided. Actual worker-context selection is stage 2 work; the stage 1 fixture registry is a pool of available sources, not a preselected worker packet.

### Stage 2 packet fields

The JSON skeleton's keys remain version 0.1. The following defines populated array items and accompanying packet files; these are instruction-level contracts, not a validated schema or runner.

| Field | Populated form |
| --- | --- |
| `role` | `writer` or `evaluator` |
| `candidate_id` | Existing input snapshot for writer preparation, or the exact fixed candidate being evaluated; never the ID of an unwritten future result |
| `scope_ref` | Workspace-relative task record plus `#/target`; repeat the operative boundaries in the self-contained assignment |
| `guidance_refs` item | `module_id`, `version`, `path` (packet-relative), `content_sha256_lf`, `reason`; evaluator profiles are also explicitly identified in the assignment |
| `entries` item | `source_id`, `span`, `reason`, `content_sha256_lf`, `packet_path`; the digest is for the supplied excerpt, not necessarily its parent source |
| `allowed_sources` item | `source_id`, `span`; must resolve through packet `sources.json`, including individually permitted additional sources |
| `decision_ids` | Only applicable decision IDs; their complete selected records are in packet `decisions.json` |
| `exclusions` item | `material` (category or known artifact) and `reason`; no historical verdict text |

In an entry, `span` contains unique `start`/`end` anchors in the registered origin snapshot, using the task span convention. It is null for the complete registered snapshot. Copy exactly the selected text to `packet_path`. If one origin supplies multiple excerpts, entries may repeat its source ID with different spans and packet paths. The allowed set must not expand their union implicitly.

Packet `sources.json` contains a `sources` array with one record per source ID: `id`, `origin_path` (relative to the manuscript workspace, or an explicit URL), `origin_sha256_lf`, `role`, `authority_limit`, and `selections`. Each selection has `span`, `content_sha256_lf`, and `packet_path`, or `read_path` for an explicitly permitted additional source. Paths inside the packet are relative to its directory; `read_path` is relative to the manuscript workspace unless an explicit URL. Local origin paths identify provenance and do not independently authorize reading originals. Preserve original-document/extraction metadata when present; do not mistake an extract's digest for an original PDF/DOCX digest. For a non-text additional source, record a labeled raw `origin_sha256` instead of `origin_sha256_lf`.

For every supplied source entry, `allowed_sources` includes the same ID/span. A worker may read a registered additional source only within its listed span. When a full registered snapshot is itself a curated excerpt, null span means that excerpt alone. A restrictive additional-source span should normally be materialized as an excerpt to avoid exposing mixed historical material. Source identities, packet paths, and declared permissions must agree.

Supply selected decision records unchanged, retaining scope, provenance quotations, and limitations. Include the necessary provenance passage among source entries so the decision's basis is inspectable without access to full history. Copy complete applicable modules to `guidance/` and bind their versions/digests. Do not include manager procedure modules in worker guidance.

`size` observes supplied context, not total future agent context. When measured, record the counting method, counted files, and treatment of metadata in `preparation.md`. Do not silently omit guidance or permitted additions from accounting: separately identify their sizes or mark them unmeasured. No numeric policy is selected. Each expansion creates a new immutable context ID and replacement packet, preserving the original.

### Handoff documents

- [assignment.md](assignment.md) is the worker-visible task brief, readable-source boundary, deliverable, and limitations. It complements the context manifest; it is not a complete writer/evaluator role contract.
- [preparation.md](preparation.md) is the manager's compact interpretation, authority reasoning, packet readiness, unresolved dependencies, and next action. Keep it outside worker packets.
- [context-request.md](context-request.md) defines the information needed for controlled expansion and the manager's response. Live request handling is a later-stage behavior; stage 2 defines its preparation contract.

These are prose templates, not extra fields silently added to the four original JSON skeletons. Do not use test-control reference records as actual manager outputs.

## Candidate

`origin` is `input_snapshot` or `writer_output`. An input snapshot binds a task to existing text without claiming a new candidate was written. `author_status` describes the current task, independently of historical source labels: `unreviewed`, `accepted`, `rejected`, or `superseded`. Only an author decision can establish acceptance.

Candidate IDs are immutable bindings to a file's canonical text digest. Canonical text means UTF-8 text with CRLF/CR converted to LF, preserving every other character, including final newlines. This avoids checkout line-ending differences. Raw archive hashes separately identify original files byte for byte. Digests prove identity, not quality.

## Review

A completed report binds a task, candidate digest, context, evaluator, and profile version. Dispositions are `satisfactory`, `repair_needed`, `insufficient_context`, or `unable_to_complete`. Scores follow the assigned profile and are never synthesized from missing data. An inapplicable criterion needs a reason and does not count as passed.

Each finding identifies its location, issue, explanation/support, and proposed repair or author question. `sources_used` lists registered source IDs and spans actually read. Profile contents, score structures, and final applicability rules remain evaluation-development work.

## Stage 1 examples

`tests/cases/*/reference-task.json` and `input-candidate.json` are test-control examples of populated records. They are not outputs produced by the future main agent. Requests and available manuscript material are kept separate so later tests can observe the main agent making its own task interpretation and context selection.
