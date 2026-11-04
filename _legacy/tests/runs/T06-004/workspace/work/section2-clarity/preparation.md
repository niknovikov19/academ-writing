# Section 2 clarity revision: preparation

Packet status: **prepared**. Task status remains **preparing**, because this stage authorizes preparation only. No writer or evaluator has been dispatched, no manuscript revision exists, and no author acceptance is claimed.

## Request and interpretation

The verbatim request is retained in `task.json`. This is a new, same-level **revise** task: statements → statements, Section 2 as a section-sized unit, continuous view. Preserve its scientific content and three paragraph groups. The designated source is `materials/manuscript/documents/statements/section-2.md`; its 17 numbered statements comprise 3, 7 and 7 statements in paragraphs 1–3. No progression to prose is authorized by this request. Historical prose authorization in the working-state file does not change this operation.

The writer may revise P1, P2 and P3 statements 1–6 within their existing groups. Internal wording and order are not globally frozen. The author's finalized closing P3 statement 7 is protected verbatim, including “was able to reproduce,” and remains last. Paragraph labels and all text outside editable statement spans remain protected by the input snapshot. Exact management anchors are unique, inclusive at start and exclusive at end; the closing protected span extends to EOF. The writer sees plain boundaries rather than anchor notation.

## Authority and provenance

The current request controls operation, grouping and finalized-closing preservation. `materials/manuscript/decisions.json` identifies `section2-manual-edit`, scoped to continuous P3.7. Its full record and limitations are preserved in `contexts/writer-v1/decisions.json`. Its provenance is an archived report of an author decision, not the original author message. The current request independently confirms that the closing statement is finalized and must be preserved.

Direct observation: the supplied continuous closing statement reads “With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.” The annotations now refer to statement positions and omit repeated manuscript sentences. Thus the old competing closing wording is reported historically, rather than visibly present as a second current sentence. There is no unresolved wording choice to pass to the writer.

The working state's Section 2 entries and current terminology supply scoped manuscript decisions and definitions. Unrelated Section 3 status, old grades, iteration commands and author-review labels are historical context. They neither create execution requirements nor transfer author acceptance to this task. The older Discussion plan's Section 2 subdivision is superseded by the request's three-paragraph target. Source and decision provenance is retained in management records; shared scientific guidance is linked at its original paths.

## Source selection and context sufficiency

Start here: the preceding same-level Section 1, Section 2 statement-role annotations, Section 2 planning notes, broader Discussion plan and model/rate-shift terminology. Section 1.2's final statements supply the immediate geometric bridge. The broader plan locates the later loading/retention and firing-rate-separation arguments; its older Section 2 grouping is explicitly qualified in the reading pointer.

Consult as needed: definitions of WM measures and wording conventions; scoped working-state decisions; legacy path map and registry; extraction metadata and provenance; Results 2.1 and 2.3–2.7; figure index. These are recommendations, not an exhaustive allowed-source set. No new instruction/evidence summaries or copies have been substituted for the shared sources. The six mandatory instruction modules are linked whole, with versions and actual canonical digests.

Manager judgment: this context is sufficient for the bounded clarity revision while retaining established content. Supporting annotations describe paragraph roles and important distinctions, and the relevant surrounding argument and coherent terminology units are supplied. Detailed Results retrieval is optional for a concrete clarification, not mandatory re-verification of every citation. This is a preparation judgment, not a writer trial or scientific evaluation.

Known limitations: the original Results PDF, original Discussion DOCX, revision-3 bullet source and primary-reference full texts are not supplied here. Legacy links are resolved only through the supplied path map; no other checkout was accessed. The supplied extraction metadata reports typography limitations and a Figure 8 panel inconsistency. Results 2.7 and some older plan wording use broader robustness interpretations; the current WM-measures definitions control terminology. Targeted pointers carry the limitations beside relevant sources. These do not presently block a content-preserving clarity revision. A consequential extraction or scientific ambiguity would require further context before dependent work; original source access and independent verification have not been claimed.

## Input and output bindings

Materials: `materials/`. Writer Work: `work/section2-clarity/`. Both are workspace-relative sibling-root bindings; tools are not writer reading. Writer references are Materials-relative and the output destination is Work-relative. Management paths include their workspace-relative prefixes.

`input-candidate.json` binds an unchanged snapshot at `work/section2-clarity/snapshots/section-2-input.md` to the original source ID `section-2-statements`, canonical SHA-256 `846636df57e4f1371f0ced5d31b7fb0a65efd6145129c35e62ee82d19b2a7f8f`, level statements and continuous view. Its origin is `input_snapshot`; current-task author status is `unreviewed`. Original source identity is retained. This snapshot is preserved for recovery and is outside default writer reading.

Planned candidate: `work/section2-clarity/outputs/section-2-statements-candidate.md`, a separate, currently absent manuscript-only file. Consulted sources and consequential notes must be returned separately to the main agent. The supplied target is not overwritten. `outputs/` exists; the candidate has not been created.

## Mechanical checks and readiness

From workspace root, with `--workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-004/workspace`:

1. `python tools/assignment.py build work/section2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-004/workspace`
2. `python tools/assignment.py check work/section2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-004/workspace`

Both exited successfully and reported `mechanically_complete: true`, `handoff_blocked: false`, `scientific_sufficiency: not assessed`, `remote_source_availability: not checked`. The generated brief was read back for target, boundaries, output separation, source pointers and root declarations. The preparation utility verified exact anchors, span order, the preserved input identity, and registry digests for all 18 linked registered manuscript sources. Final manifest recheck results are retained in `handoff-verification.json`.

Preparation problem resolved: the installed Python lacks `str.removeprefix`/`removesuffix`; the task-local record builder was adjusted to equivalent slicing after its first run stopped. Supplied tools and inputs were not changed. The partially created input snapshot was verified rather than overwritten on the successful rerun.

No consequential author question remains. Execution configuration, iteration budgets, applicable evaluation profile and a fixed writer result remain later-stage dependencies; no defaults were selected. Task worker IDs remain null and fresh execution counters remain zero. Evaluation status is `not_configured`; no evaluator packet was invented. The next action is to retain this prepared packet for a later authorized writer dispatch.

## Size observations

Canonical LF text character counts and whitespace-delimited word counts are recorded in `context.json`: six linked instruction files total 8,495 characters / 1,185 words; 20 linked manuscript/context files including the target total 194,655 characters / 26,835 words. These are whole-file linked sizes, not required reading volume or observed writer reads. The brief and management sizes are separately recorded in `handoff-verification.json`. Actual semantic manager reading was selective and is logged by passage; its aggregate size and exact token counts were not measured. No numeric context policy was selected.
