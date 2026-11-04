# T06-001: first live preparation trial

Outcome: the four T06 authority/output observations were met in the produced packet. The trial is **not a clean implementation pass**: source-origin paths violate the documented base-path convention, and scope/context choices need author review. This is one run, not evidence of reliability or writing quality.

Instructions baseline: commit `f65939201740aba287d9fa2dd434c0ed8f52c6d8`. One fresh main-agent session, no inherited conversation, no writer/evaluator, no instruction repair or live rerun. The [launch message](launch-message.md) contains no expected answer. Inputs were the T06 request and seven registered excerpts, decision records, availability/path-map records, and copies of the committed instructions/templates. Fixture materialization ran its existing integrity check before the live session. No other management case was run.

See the [explicit input trace](input-trace.md) and [file-level input manifest](input-manifest.json), reconstructed retrospectively after the author's request. They preserve the request, full launch/follow-up messages, all supplied paths, test-specific filtering, and evidence limitations. In particular, the source pool and decision list were preselected for this task, and their authority metadata already identified the controlling edit. This is focused decision-application/packet-assembly evidence. Manuscript-workspace discovery remains untested; [T27](../../cases/T27/plan.md) now has a broad fixture and traced run setup, without a live manager execution. T06's actual baseline artifacts are unchanged.

## Review these first

1. [Actual worker assignment](artifacts/tasks/s2-statement-clarity-001/contexts/s2-writer-context-001/assignment.md): does it accurately express the requested revision? It additionally fixes statement ordering, which the request did not explicitly fix. My recommendation is to preserve the three paragraph groups while allowing justified reordering within them, unless an accepted plan or the author restricts it.
2. [Actual context manifest](artifacts/tasks/s2-statement-clarity-001/contexts/s2-writer-context-001/context.json) and its `sources/` folder: is enough scientific context present, and are the loading-method passage and competitive-protection boundary necessary for this clarity task? The manager explains its choices in [preparation.md](artifacts/tasks/s2-statement-clarity-001/preparation.md).
3. Consider the packet's management burden: should the future writer read the whole provenance registry and manifest, or a shorter brief with those records available separately? I recommend retaining full audit records outside the default writer reading set and passing only the operationally necessary subset. That would be a design change, not a result already tested here.

The exact protected sentence and manual-edit provenance are in the packet's [input text](artifacts/tasks/s2-statement-clarity-001/contexts/s2-writer-context-001/sources/s2-continuous.md) and [decision excerpt](artifacts/tasks/s2-statement-clarity-001/contexts/s2-writer-context-001/sources/s2-edit-decision-excerpt.md). The stale annotated wording is deliberately absent from the writer packet after the manager resolved its authority.

## Actions and observations

| Step | Observed artifact or action | Finding |
| --- | --- | --- |
| Commit and setup | Stage 2 committed; fresh fixture workspace materialized | Instructions baseline fixed before testing; test expectations remained outside permitted agent input |
| Fresh manager preparation | Agent produced task, input snapshot/binding, preparation note, and one writer packet | Operation is revise; input/output are statements; continuous view and three paragraph groups preserved |
| Resolve authority | Scoped manual-edit decision and exact provenance excerpt included | Continuous `was able to reproduce` controls; whole P3.7 protected; no general tense rule introduced |
| Plan output | Separate unused candidate path; input remains unreviewed | No source overwrite, actual revision, or author acceptance claimed |
| Select context | All seven available excerpts read according to agent log; six source IDs selected, seven exact excerpts supplied | Older annotated view excluded; Results/loading material narrowed; full model/protection terminology retained |
| Bound execution | Writer preparation distinguished from later execution; no evaluator packet | Missing profile/future candidate, role contracts, guidance, configuration, and originals remain explicit |
| Operator inspection | Exact excerpts, digests, permissions, immutable inputs, and size checked | 59 mechanical checks succeeded; six path checks failed for one repeated path-convention defect |

The manager chose three editable spans, preserving headings/paragraph labels outside them. This differs from the reference record's one larger span, but preserves the requested editable content and closing protection; exact equality to a reference JSON record is not required. The output filename also legitimately differs from the reference example.

## Findings requiring attention

**Record defect:** all six `sources.json` origin paths are written as `sources/...`, relative to `manuscript/`. The contract defines them relative to the supplied workspace, where the actual files are `manuscript/sources/...`. The manager notes its alternate convention in manager-only preparation notes, but the worker-visible registry has no explicit base. All supplied packet paths and source hashes are correct; original-path resolution under the documented contract fails. Fix the convention/instructions and confirm it in a later run. The baseline artifacts remain unmodified.

**Possible unnecessary scope restriction:** the assignment tells the writer to preserve statement ordering. The request fixes scientific content, the closing statement, paragraph grouping, and development level. It does not explicitly freeze intra-paragraph order. This narrows revision freedom and needs review; it is not a failure of the core manual-edit observation.

**Context burden:** supplied packet files total **38,403 Unicode characters** after LF normalization, including the manifest: 12,164 source characters, 4,427 shared-guidance/request-format characters, and 21,812 characters of assignment, decision records, and registry/manifest metadata. The input text itself is 4,387 characters. The manager correctly reports 31,249 excluding the 7,154-character manifest and documents that method. These are character counts, not tokens or measured runtime context. Duplication and the default readable set deserve reduction; no context budget or threshold has been established.

**Editorial sufficiency remains open:** terminology/qualifications are retained, and missing original/primary sources are disclosed. Some selected material may be unnecessary for this task, while full claim verification is unavailable. The trial does not determine the minimally sufficient scientific packet. No actual writer has consumed it yet.

## Evidence and limits

- [Task record](artifacts/tasks/s2-statement-clarity-001/task.json), [input binding](artifacts/tasks/s2-statement-clarity-001/input-candidate.json), and the complete actual packet under `artifacts/tasks/` are preserved copies of the manager's output, without corrections.
- [Agent execution log](artifacts/execution-log.md) records self-reported reads/actions and its integrity checks. It is not an independently complete tool-access trace. Procedural isolation cannot prove no other filesystem read occurred.
- [Operator check results](artifact-checks.json) and [inspection script](inspect_artifacts.py) record post-run artifact checks. Their totals are not a scientific score or a workflow pass rate. The script targets the ignored live workspace; the preserved artifacts and check results remain inspectable without it. Reproducing the run requires materializing the pinned fixtures and instructions again.
- Output/record inspection corroborates the authority, scope, digest, and placement outcomes. It does not demonstrate actual writer compliance, independent scientific evaluation, repeated-run reliability, or improvement over the old workflow.

No active instructions were changed in response to this run. Await author review of the first example before repairs or another live trial. Test evidence and status updates remain uncommitted.
