# Stage 1 test setup

This is an offline fixture setup for an instruction-based writing workflow. It does not dispatch agents, select the final worker context, rewrite manuscript text, or implement the substantive evaluation inventory.

Stage 2 [preparation instructions](../instructions/README.md) are now written but untested. The author deferred testing during implementation. The commands below exercise stage 1 infrastructure; they do not execute or validate the new manager instructions. New stage 2 cases and fresh-agent runs remain to be prepared when testing is authorized.

Requires Python 3.8 or later; standard library only. Run commands from the repository root:

```powershell
python tests/stage1.py check
python -m unittest discover -s tests -p test_stage1.py -v
python tests/stage1.py materialize --output stage1-review
```

The final command creates `tests/.workspaces/stage1-review/` and refuses to overwrite an existing workspace. Pick a new output name for another run. It rejects destinations outside `tests/.workspaces/`.

## Workspace layout

Each T01/T06 workspace contains:

```text
T01/
  manager/
    request.md
    manuscript/
      registry.json
      decisions.json
      path-map.json
      optional-resources.json
      sources/*.md
  control/
    case.json
    reference-task.json
    input-candidate.json
    protected-spans.json
  workers/
```

`manager/` is the future main-agent input. The registry describes available source excerpts; it is not a preselected writer context. `control/` contains test expectations and reference records for the test operator. Do not include it in main-agent or worker assignments. `workers/` is empty until context selection is implemented in stage 2. Filesystem separation is procedural, not an access-control mechanism.

The reference task is an example of the [task contract](../templates/README.md), not evidence that a main agent interpreted the request. The input candidate binds existing source text, not a new writer output. Neither prepared case has executed or passed its management test.

## Curated sources and provenance

The author chose to track small self-contained excerpts, leaving the full `_old/paper/` and `_old/work_notes/` archive local. The fourteen source excerpts under `fixtures/sources/` are unchanged selections from pinned Markdown sources. `selection.json` records exact anchors and raw source hashes; `manifest.json` records the selected line ranges and canonical excerpt hashes. UTF-8 content is preserved with newline normalization only.

The copied text contains old absolute links and occasional historical procedures. They remain source data. `path-map.json` maps only explicitly registered original files to available excerpts. `stage1.resolve_link` returns the candidate source IDs and preserves a fragment, but does not imply that every original passage is available or follow links. Unknown paths have no fallback to the old project or the web. The manager must find a supplied passage or request additional context.

`decisions.json` records scoped decisions with quotations and provenance limitations. In particular, T06 relies on an archived report of the author's manual edit. That is a deliberately stated fixture assumption, not a claim that the original author conversation is present or that a general tense rule has been established.

The archive includes outdated reference choices in some bullet/source notes. Their registry authority limits make this explicit. The designated statement version and scoped decisions control the fixture; old notes do not silently reopen those choices. Required primary-paper verification beyond the excerpts is a later dependency, not a completed stage 1 check.

## Optional local provenance check

The ordinary checks and materializer work without any `_old/` files. If the full archive is present, verify raw source hashes, exact selections, and recorded line ranges:

```powershell
python tests/stage1.py check --verify-archive
```

The original PDF, DOCX, and primary reference full texts are outside the portable fixture. `optional-resources.json` reports these limitations; their absence does not fail core stage 1 checks. The local provenance check validates the Markdown originals used for curation, not every optional resource or the scientific truth of their contents.

For an intentional fixture refresh from the exact pinned local originals:

```powershell
python tests/stage1.py curate
```

This explicit command rewrites the curated snapshots, manifest/path map, and reference case records. It refuses originals whose raw hashes changed. Review changes to the selection recipe or expectations before recuration. It never edits the original archive. Routine checks do not refresh fixtures to make a changed input pass.

## What is checked

Checks cover excerpt identity, source/decision registration and quotations, source-link mappings, record structure, input candidate binding, unambiguous/disjoint editable and protected spans, protected text identity, and separate-candidate placement. Negative tests exercise changed content, wrong bindings, overlapping scope, unsupported decision quotations, unsafe or unknown paths, and accidental mixing of expectations into manager inputs. A clean-checkout test proves no archive dependency; a newline test checks portability.

These are fixture and record checks only. T06's first full management execution is stage 2; T01's is stage 3. See the [stage mapping](../docs/main-agent-test-plan.md#51-mapping-cases-to-implementation-stages).
