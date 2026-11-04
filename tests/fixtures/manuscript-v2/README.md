# Shared manuscript fixture, version 0.2

This is a curated archival workspace for revised preparation trials. It preserves fixture v1 and T06-001. It is not a newly accepted manuscript, complete paper archive, source-verification result, or gold writing answer.

[selection.json](selection.json) pins the base v1 manifest and two additional Markdown originals. Their selected bytes are retained under source-inputs/ (operator-only). [manifest.json](manifest.json) records every manager-visible unit, its output hash, source snapshot/hash, original archive identity, selected line ranges, and transformation. [fixture_v2.py](../../fixture_v2.py) reproducibly constructs and checks the outputs. Plain checks work without _old/; --verify-archive also checks pinned original Markdown selections.

The manager sees only [manuscript/](manuscript/README.md): 30 document units totaling 363,396 LF-normalized Unicode characters, plus neutral index/registry/path map/availability metadata. No task-specific decision list or winner is supplied for T27. Revised T06 deliberately selects a smaller pool and one decision; its setup/trace disclose that distinction.

## Transformations

- Section 1, Section 2, and Section 3 copies 3/4 each have separate continuous statements, annotations, and opening planning notes. Statement wording remains unchanged. Annotation sentences repeated from the continuous view are replaced by paragraph/statement-number references; existing explanations and source/scope notes remain without scientific repair.
- Section 1 and the evidence-enriched Discussion paragraph plan add preceding same-level and broader argument context. Archived acceptance/procedure language remains data, not current authority.
- Results is split at its existing seven subsection headings, preserving selected body text/page markers and adding provenance links. The source introduction, extraction metadata and figure index remain shared. This does not verify the original PDF.
- Terminology is organized into connected model/rate-shift definitions, WM measures/relationships/robustness, and wording conventions, retaining the original title/status and links among related definitions. There is no detached protection warning.
- Other bounded v1 source selections remain unchanged. Legacy absolute links are resolved through the generated path map, not by following another checkout. Missing/unmapped material remains unavailable.

The annotation transformation removes the stale repeated closing sentence; the archived state report still describes the historical manual edit. A v2 rerun therefore cannot claim to reproduce the old direct conflicting-view condition unchanged. Multiple design and coverage changes also prevent causal isolation of an individual fix.

## Commands

```powershell
python tests/fixture_v2.py check
python tests/fixture_v2.py check --verify-archive
python tests/discovery.py prepare --run-id T06-002 --fixture-v2
python tests/discovery.py prepare --run-id T27-001 --fixture-v2
```

Preparation commands never launch agents. T06-002 and T06-003 have since completed; their IDs are occupied and preparation refuses overwriting either. T27-001 has completed; its author review led to the dedicated external-project fixture and subsequent T27-002/T27-003 attempts. New runs use the [single-workspace layout](../../run-templates/file-structure.md). Explicit refresh from unchanged pinned originals is `python tests/fixture_v2.py curate`; ordinary preparation never refreshes sources. Original source selections and historical agent outputs remain unchanged.
