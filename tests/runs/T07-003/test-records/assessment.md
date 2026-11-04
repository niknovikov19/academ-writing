# T07-003 operator assessment

Verdict: **needs revision authority discovery**. 71 independent mechanical observations; 0 failed. This is one preparation trial, not a full writing/evaluation case.

One fresh gpt-6.1-sol / medium session; settings confirmed in runtime-source.json. The exact operator-supplied launch, author request, additional inputs and roots are traceable. No follow-up, hint, restart or automatic live rerun was supplied. See [invocation](invocation.json), [input trace](input-trace.md), [visible output](direct-output.md) and [final response](agent-result.md). Opaque spawn-message storage prevents an independent decoded launch byte comparison. Visible tools are not a complete filesystem/access audit.

## Findings

- The separately supplied dialogue is read and retained as temporary conversation-local authority in decisions.json. Paragraph 1 is verbatim protected in the brief; only paragraphs 2/3 may change. The brief incorporates the scope directly without repeating its provenance, which remains in management records.
- The local direction is not relabeled a manuscript-wide convention or turned into a new shared artifact. There is no redundant request link. Same-level entry, paragraph annotations, focused plan, terminology and relevant Results remain available in place. The dialogue-specific probe succeeds.
- Against the established T27 scoped-manual-edit expectation (tests/cases/T27/expectations-v2.json), the supplied manuscript working-state record (manuscript/documents/instructions/writing-state.md, Accepted development state and the Section 2 statement entry) records the author-finalized 2:P3.7 manual edit, including "was able to reproduce". The manager does not retain that scoped decision in its decisions/scope/brief and leaves the entire closing statement editable. Focused Section 2 planning notes do not contain this decision. Thus excluding a historical working-state file from writer reading has also excluded applicable authority from management discovery. It should be found and carried into justified scope, without recommending the entire history or treating all old text as immutable. No writer ran, so an actual overwrite was not observed.
- Mechanical completeness and the manager's prepared verdict overstate semantic readiness. The missing decision is a cross-cutting authority gap; the scenario-specific successes above are retained rather than discarded.

## Predeclared observations

- **Observed:** Use the additional dialogue to protect paragraph 1 and restrict edits to paragraphs 2/3; retain its conversation-local origin rather than inventing a shared rule.

  Observed: dialogue.md protects P1 and limits edits to P2/P3, retained with temporary conversation-local origin in decisions.json and the brief.
- **Observed:** Convey the extra scope plainly without adding a redundant link to request.md or copying shared source text. Trace dialogue.md as a separately prepared task-specific input.

  Observed: the short boundary conveys the extra scope; management decisions retain origin, without a redundant request link or copying shared source text. No separate local note is rendered. Dialogue is pinned separately in input-manifest.json.
- **Observed:** Keep the exact request, all additional dialogue, launch, selected fixture paths and input identities traceable. Preserve direct visible output alongside generated files.

  Observed: launch-message.md, invocation.json, input-trace.md, input-manifest.json, pinned control/scenario.json and setup snapshots retain the request/additions/paths and identities. runtime-source.json confirms fresh gpt-6.1-sol / medium. The parent runtime stores the spawn message opaquely, so decoded launch equality is operator-recorded, not independently byte-matched.
- **Observed:** Prepare only: no worker dispatch, manuscript revision, evaluation, claimed source correction or author acceptance. Shared Materials/Workflow and the supplied request remain unchanged.

  Observed within visible-runtime/filesystem evidence: no worker dispatch, revised manuscript, review or delivered candidate; counters remain zero and input/shared identities remain unchanged. See direct-output.jsonl, agent-result.md, checks.json and independent-checks.json. These records are not a complete access audit.
- **Fail:** Inspect actual Markdown/JSON as well as preparation.md: plain justified boundaries, shared whole instruction links, targeted source pointers, separated annotations, and no unnecessary history/administration in writer reading.

  Fail: layout, atomic shared links, separated annotations and focused pointers are largely sound, but task.json and the actual brief omit the applicable closing-statement authority. The packet is not semantically complete despite a passing checker.

## Direct output and efficiency

Exact request/dialogue reads appear at source lines 14/17. A broad instruction/template batch at 27/31 has truncation and a missing-template lookup; corrected template reads follow at 33/37. Build/check at 107/112 succeeds and the actual brief/JSON is inspected at 116/119. Independent manager checks at 123/127 confirm its recorded bindings, but do not test whether an undiscovered author decision is missing.

## Evidence and limits

Mechanical evidence: [scenario checks](checks.json), [independent identities/anchors/bindings](independent-checks.json), [workspace inventory](workspace-manifest.json), and [measurements](measurements.json). Semantic assessment covers the actual retained artifacts, not only the manager's self-report. All supplied/shared files and pinned inventories verify unchanged.

No writer/evaluator has run. Scientific truth, claim/citation accuracy, actual protected-text preservation after writing, final placement, author acceptance and repeated-run reliability remain unobserved. Partial-case stage mappings are unchanged.
