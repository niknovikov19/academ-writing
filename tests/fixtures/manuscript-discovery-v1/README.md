# Shared manuscript discovery fixture, version 0.1

This is an implemented, bounded archival workspace for T27 and future requests on other manuscript units. Its 11 source documents span Section 2, three Section 3 subsections in two statement versions, paragraph plans/source notes, terminology, development state, Results and figure metadata, and a historical review audit. It is intentionally broader than a task-specific evidence packet; it is still a curated test corpus, not the full manuscript archive.

Only `manuscript/` is copied into a manager's source workspace. It has a general index/registry and exact path mappings. There is no task-filtered decision list or source-relevance annotation. Source contents retain their own historical status, authority reports, links, reviews, and procedural language as data. A general index may identify document kinds; it does not identify the controlling Section 2 wording.

`selection.json` is the operator's exact curation recipe: original archive path/raw hash, start/end anchors, and omission explanation for each document. `manifest.json` adds canonical excerpt identities, line ranges, and character counts. Text is preserved with CRLF/CR normalized to LF only. Some small Markdown documents are retained in full; longer files omit coherent tails. Original PDFs/DOCX and the full archive remain local; original conversations/primary-paper full texts are not supplied.

## Utilities

From repository root:

```powershell
python tests/discovery.py check
python tests/discovery.py check --verify-archive
python tests/discovery.py curate
```

Ordinary checks need no `_old/` directory. Optional provenance verification and explicit recuration require the exact pinned local originals. Curation checks every original before writing snapshots; routine checks never refresh data to make it pass. The recipe is fixed rather than reselected for each author request. Do not change it silently between repetitions; fixture changes need new identities and run disclosure.

Case design and controller-only expected observations are under [T27](../../cases/T27/plan.md). A runnable input preparation command is `python tests/discovery.py prepare --run-id T27-001`; it creates and freezes run inputs but **does not launch an agent**. See [test setup](../../README.md) for launch/evidence steps. No actual T27 management behavior is established by fixture checks.
