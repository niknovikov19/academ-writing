# Stage 1: records and fixture workspace

Status: implemented and fixture-checked, 2026-11-02. Main-agent runtime instructions and management cases have not been executed. Design baseline commit: `8852e44`.

This report preserves the stage 1 result and next steps as recorded then. Subsequent implementation and live preparation trials are tracked in the [current implementation plan](main-agent-implementation-plan.md#current-status).

## Deliverables

- [Record contracts](../templates/README.md) and JSON skeletons for task, context, candidate, and review.
- Curated T01/T06 fixtures with exact source selection recipes, raw archive hashes, canonical excerpt hashes, line ranges, and scoped decision provenance.
- An explicit map from registered old manuscript paths to available excerpts, with no fallback to arbitrary files or web retrieval.
- A portable workspace builder separating manager input, test-control expectations, and future worker contexts.
- Standard-library fixture checks and negative tests. These are preparation utilities, not an orchestration engine.

The author chose tracked curated excerpts while keeping the full manuscript archive local. `.gitignore` now excludes that archive and generated test workspaces; the existing PDF exclusion remains in place.

## Stage exit evidence

| Stage 1 condition | Evidence |
| --- | --- |
| Operation and level are unambiguous | T01/T06 reference records specify same-level statement revision and preserve the original requests. |
| Target version and view are explicit | T01 selects third-copy continuous statements while a fourth copy is available; T06 selects Section 2 continuous statements. |
| Editable/protected spans are identified | Unique, disjoint anchors and protected-span digests are checked. |
| Sources and authority are registered | Scoped decisions include matching archival quotations and limitations; every selected decision's provenance is available in its case. |
| Output is specified | Separate candidate paths are recorded; T06 exercises the unspecified-placement default. |
| Fixture is reproducible without the archive | Checks and workspace construction use the tracked excerpts only; a temporary clean-checkout test excludes `_old/` entirely. |
| Missing optional material is explicit | Original PDF/DOCX and primary-paper full texts are marked outside the portable fixture; their absence does not masquerade as verified evidence. |
| Test expectations stay outside role inputs | Materialized requests and sources are under `manager/`; reference records are under `control/`; `workers/` is intentionally empty. |

The available source pool is fourteen Markdown excerpts totaling 91,101 UTF-8 bytes at curation. It is not a worker context packet or a claim of minimally sufficient context. Selecting role-specific material is stage 2 work.

## Checks performed

```powershell
python tests/stage1.py check --verify-archive
python -m unittest discover -s tests -p test_stage1.py -v
python tests/stage1.py materialize --output stage1-review
```

The provenance check confirms that all fourteen excerpts match the pinned Markdown originals and recorded boundaries. Eleven fixture checks cover portability, source/decision identity, protected spans, candidate binding, link resolution, workspace separation, and deliberate corruption/unsafe paths. Workspace reconstruction succeeds without copying test expectations into manager input.

No writing, scientific verification, scoring profile, or management behavior is claimed to have passed. T06's first complete management execution remains stage 2; T01's remains stage 3. Production defaults, context-budget enforcement policy, and substantive evaluation criteria are unchanged and open.

## Next stage

Implement the manager's task interpretation and context preparation. Use these case inputs to produce actual task/context records, comparing them against the separate control records. Begin with T06 and the stage 2 context/source-selection subset in the [stage mapping](main-agent-test-plan.md#51-mapping-cases-to-implementation-stages).
