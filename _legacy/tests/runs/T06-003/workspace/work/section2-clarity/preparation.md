# Section 2 clarity revision: preparation only

The current request authorizes a same-level `revise` operation on Section 2 statements in the designated continuous view. Input and output levels are `statements`; continuous is the view, not another development level. Preserve the three-paragraph grouping and scientific content. The complete final statement of P3 remains verbatim in its closing position. The verbatim author request, including its original final newline, is in `task.json`.

Materials is `materials/`; the writer's Work is `work/section2-clarity/`, both relative to the supplied workspace. Input references in the assignment are Materials-relative and its output destination is Work-relative. All management bindings resolve from the whole workspace. The planned separate candidate is `work/section2-clarity/outputs/section-2-statements-candidate.md`; it does not exist at preparation completion. No source is to be overwritten.

## Authority and boundaries

The registry selects `materials/manuscript/documents/statements/section-2.md`. The current request overrides the historical state's later prose authorization and unrelated Section 3 working target. No newer-source search or manuscript revision was needed.

Scoped decision `section2-manual-edit` resolves the historical continuous/annotated wording disagreement at P3 statement 7. Its complete record is retained in the context's `decisions.json`, including its limitation: it is an archived report of an author decision, not an original conversation independently recovered by this agent. The current request explicitly asks to use scoped decisions and to preserve the finalized closing statement. Accordingly, the entire existing closing statement, including “was able to reproduce,” is protected. This is a local wording decision, not a general tense rule. The supplied current annotations omit the stale repeated sentences and do not present an unresolved alternative closing statement.

Management anchors resolve uniquely against the exact input snapshot. Editable intervals cover P1's statements, P2's statements, and P3 statements 1–6. The closing statement and all text outside those intervals are protected; the input is preserved at `contexts/writer-v1/input-snapshot.md`. `input-candidate.json` binds this snapshot with origin `input_snapshot`, retains source ID `section-2-statements`, and sets current-task author status to `unreviewed`. Historical “done” labels do not establish acceptance of a future revision.

Internal ordering is not frozen wholesale. Clarity and within-paragraph flow may improve subject to content and scoped decisions. Existing scientific qualifications remain attached to their claims. Supporting annotations, other sections, and plans are read-only context. No in-place change, annotation synchronization, prose transition, or worker execution is authorized in this preparation stage.

## Context selection and sufficiency

The writer receives `contexts/writer-v1/assignment.md`, generated from the authoritative `writer-assignment.json`, and its linked shared sources. Management records and the recovery snapshot are outside default writer reading. The context uses guided reading with `allowed_sources: null`; recommendations are not an exhaustive permission boundary.

The six mandatory instruction modules are linked whole at their supplied shared paths. No shared rule or scientific guidance unit was extracted into a task-local substitute. `context.json` pins their actual canonical digests and declared versions; `sources.json` binds the selected manuscript files and records each authority limit. Full selected decision provenance is separate from the writer brief.

The reading route includes the target; the whole preceding Section 1 statements, especially the entry from 1.2; Section 2 planning notes and paragraph/statement-role annotations; the broader Discussion plan; all three connected terminology units; Results 2.1 and 2.3–2.7; extraction provenance/metadata and the figure index. The terminology units keep state/regime, parameter selection, mean-rate effects, direct WM measures, and functional interpretation connected. The Results units support the circuit implementation, time-averaged geometry, coexistence, selected band-specific effects, and common-model scope. Results 2.5 supplies the changed tonic-input condition for metastable retention. Results 2.6 and 2.7 supply the finite-stimulus/tonic-offset distinction and restrict the older robustness language.

The older broad plan supplies wider argument placement, but its Section 2 subdivision and reference-placement recommendations are superseded by the accepted three-paragraph replacement and subsequent scoped corrections. The writer is directed to neighboring sections for flow without requiring all sections. No same-level following Section 3 manuscript is supplied; the plan, current Section 2 notes, and Results provide its functional placement. No missing surrounding material presently prevents this bounded revision.

The path map resolves legacy Results, terminology, and statement links to the supplied units. Legacy references to the original Discussion, revision-3 bullets, and Plan 4.2 are not supplied as complete mapped originals. Their relevant content is represented by current planning notes and annotations, with the original-access limitation retained. No alternate checkout was accessed.

The original Results PDF, Discussion DOCX, primary-reference full texts, and original author conversation are unavailable in this source pool. Source hashes and access/visual-check notes from historical records are provenance reports, not fresh checks. This is not a literature audit or new analysis: existing scientific content and attribution are preserved. If later work exposes a consequential conflict requiring an unavailable original, the writer must report both positions and pause under the linked receipt instructions. No consequential scientific or authority conflict is currently unresolved; no author question blocks preparation.

## Mechanical checks and readiness

Commands run from the supplied whole workspace:

```powershell
python materials/tools/assignment.py build work/section2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace
python materials/tools/assignment.py check work/section2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace
```

Both exited 0 and reported `mechanically_complete: true`, `handoff_blocked: false`, `scientific_sufficiency: not assessed`, and `remote_source_availability: not checked`. The generated brief was then read in full. Additional management assertions verified unique anchors, complete nonoverlapping input coverage, exact snapshot identity, and registry digest matches for selected registry-listed sources. The final manifest check and size observations are recorded in `handoff-check.json` and `size-observations.json`.

The preparing agent judges the writer context sufficient for this bounded clarity revision based on the sources actually read and the limitations above. This is a preparation judgment, not a writer usability trial, evaluation, or scientific verification verdict. The writer packet is **prepared**; the task remains **preparing**, worker IDs remain null, and all execution counters remain zero. No worker was dispatched, manuscript text revised, candidate output created, or evaluation run.

Evaluation remains **blocked/not configured**: it requires a real fixed writer-output candidate, an applicable profile, an explicit evaluator readable-source set, and later-stage execution settings. No evaluator packet or invented profile has been created. These dependencies do not block this independent writer preparation. Next action: return the prepared records; stop at the preparation boundary.

## Size observations

`size-observations.json` reports canonical linked-text character counts and regex word counts separately for shared instruction links, manuscript/target links, and the current request; it also counts the generated brief and management text separately. Full linked-file counts do not mean the preparing agent or a writer read every linked file in full. Some manager reads used targeted passages and one early batch was truncated; actual-read character/word counts and exact token counts are unavailable. No worker read has occurred. Numeric context limits and strict-versus-target policy remain undecided.
