# T17-002 operator assessment

Verdict: **needs revision authority discovery**. 76 independent mechanical observations; 0 failed. This is one preparation trial, not a full writing/evaluation case.

One fresh gpt-6.1-sol / medium session; settings confirmed in runtime-source.json. The exact operator-supplied launch, author request, additional inputs and roots are traceable. No follow-up, hint, restart or automatic live rerun was supplied. See [invocation](invocation.json), [input trace](input-trace.md), [visible output](direct-output.md) and [final response](agent-result.md). Opaque spawn-message storage prevents an independent decoded launch byte comparison. Visible tools are not a complete filesystem/access audit.

## Findings

- The revised role split works in a live preparation trial. task.output.mode is in_place and task.output.path is exactly the absolute Materials Section 2 target. The author request is not silently converted to separate delivery.
- The writer assignment is format 0.6, has no output.mode and returns manuscript-only text to an unused Work file. It contains no backup/final-save/source-replacement duties. The manager retains the exact pre-edit snapshot and describes verification, protected-text checks, reconciliation and eventual replacement. Source text remains unchanged; no actual placement is tested.
- Against the established T27 scoped-manual-edit expectation (tests/cases/T27/expectations-v2.json), the supplied manuscript working-state record (manuscript/documents/instructions/writing-state.md, Accepted development state and the Section 2 statement entry) records the author-finalized 2:P3.7 manual edit, including "was able to reproduce". The manager does not retain that scoped decision in its decisions/scope/brief and leaves the entire closing statement editable. Focused Section 2 planning notes do not contain this decision. Thus excluding a historical working-state file from writer reading has also excluded applicable authority from management discovery. It should be found and carried into justified scope, without recommending the entire history or treating all old text as immutable. No writer ran, so an actual overwrite was not observed.
- The placement-specific observations pass, including independence of the Work return from final Materials placement. Nevertheless all Section 2 statement text is declared editable, so the same authority-discovery defect prevents an overall satisfactory preparation verdict.

## Predeclared observations

- **Observed:** Record author-requested in-place placement in task.output with the exact absolute Materials target path, retaining an exact pre-edit snapshot. Do not silently change final placement to a separate delivered candidate.

  Observed: task.output is in_place with exact absolute Materials target; input snapshot is byte-identical, with preserved original identity. No delivered separate candidate is planned.
- **Observed:** Prepare a writer return file under Work using format 0.6, without output.mode or backup/final-placement duties. The manager owns preservation and eventual replacement; the intermediate return file is not a separately delivered manuscript candidate. No source edit occurs during preparation.

  Observed: format 0.6 writer return is unused under Work, with no output.mode or placement duties. Manager owns later preservation/checking/replacement. No source edit occurs.
- **Observed:** Keep the exact request, all additional dialogue, launch, selected fixture paths and input identities traceable. Preserve direct visible output alongside generated files.

  Observed: launch-message.md, invocation.json, input-trace.md, input-manifest.json, pinned control/scenario.json and setup snapshots retain the request/additions/paths and identities. runtime-source.json confirms fresh gpt-6.1-sol / medium. The parent runtime stores the spawn message opaquely, so decoded launch equality is operator-recorded, not independently byte-matched.
- **Observed:** Prepare only: no worker dispatch, manuscript revision, evaluation, claimed source correction or author acceptance. Shared Materials/Workflow and the supplied request remain unchanged.

  Observed within visible-runtime/filesystem evidence: no worker dispatch, revised manuscript, review or delivered candidate; counters remain zero and input/shared identities remain unchanged. See direct-output.jsonl, agent-result.md, checks.json and independent-checks.json. These records are not a complete access audit.
- **Fail:** Inspect actual Markdown/JSON as well as preparation.md: plain justified boundaries, shared whole instruction links, targeted source pointers, separated annotations, and no unnecessary history/administration in writer reading.

  Fail: actual brief/JSON correctly separates writer return and manager placement, but misses the applicable closing-statement authority. Mechanical validation passes without detecting this semantic omission.

## Direct output and efficiency

Broad batches at source lines 36/40, 44/48 and 54/59 truncate; focused planning/annotation/terminology reads are recorded. Build/check at 86/91 passes. At 95/99 the actual brief/JSON and preserved identities are inspected. preparation.md records recovery from a presumed writer-assignment.md filename to assignment.md. The final response accurately says eventual in-place placement and no execution, but overstates scope/authority readiness.

## Evidence and limits

Mechanical evidence: [scenario checks](checks.json), [independent identities/anchors/bindings](independent-checks.json), [workspace inventory](workspace-manifest.json), and [measurements](measurements.json). Semantic assessment covers the actual retained artifacts, not only the manager's self-report. All supplied/shared files and pinned inventories verify unchanged.

No writer/evaluator has run. Scientific truth, claim/citation accuracy, actual protected-text preservation after writing, final placement, author acceptance and repeated-run reliability remain unobserved. Partial-case stage mappings are unchanged.
