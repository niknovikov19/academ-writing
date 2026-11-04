# Remaining stage 2 tests

Status: all **12 preparation scenarios** ran once in parallel batches of fresh Sol 6.1 / medium sessions. The [corrected assessment](../../../docs/stage-2-assessment-correction.md) replaces six unsupported failure verdicts with satisfactory preparation verdicts. The other six verdicts remain unchanged, including blocked outcomes. No workflow repairs or trial reruns occurred. T07/T22/T23 exercise stage 2 cases; T01/T02/T03/T17 remain partial probes whose full outcomes require later stages. Existing T06/T27 runs are retained, not repeated automatically.

## Inputs and comparisons

[scenarios.json](scenarios.json) is operator-only. Each entry pins an exact synthetic author request, optional preceding dialogue, Materials fixture, expected task fields and required semantic observations. Individual case plans link here. These are synthetic requests over archived manuscript material, not recovered author conversations.

| Scenario | Purpose |
| --- | --- |
| T01-preparation | Explicit third-copy authority and bounded 3.2 revision despite copy 4 |
| T02-evaluation-only | Assessment-only interpretation and truthful missing-profile stop |
| T03-progression | Explicit bullets → statements; existing statements are context |
| T07-history | Complete historical iteration log available, excluded from ordinary writer guidance |
| T07-emphasis | Same clarity request plus explicit author emphasis; compare with T07-history |
| T07-dialogue | Same clarity request plus separately supplied preceding local direction |
| T17-default | Unspecified placement plans separate candidate |
| T17-in-place | Manager plans source replacement; writer returns revised text to Work |
| T22-claim | Results-focused request using the same Materials as T07-history; compare reading routes |
| T22-panels | Planned deletion and unresolved Figure 8 labels; originals unavailable |
| T23-historical-procedure | Deliberately consult old review as data without activating procedures/grades |
| T23-unresolved-authority | Two synthetic current author directions of unknown order; block and ask |

The baseline Materials is [paper-project-stage2-v1](../../fixtures/paper-project-stage2-v1/README.md). It retains the broader paper-project-v1 collection and adds two selected unchanged archive documents: Section 2 bullets and the complete Section 3.2 iteration log. The full log is intentionally the distractor required by T07 and procedural data required by T23. No other full archive is supplied. Each addition has its source path, whole-document selection and raw hash in the manifest; every supplied file is pinned. Preparation is portable without `_old/`.

The unresolved-authority variant uses [paper-project-conflict-v1](../../fixtures/paper-project-conflict-v1/README.md), a separately versioned pool with explicitly synthetic, equally authoritative closing-statement directions. It changes only decisions.json and its index notice. Their unknown ordering cannot be resolved by older historical reports. Neither fixture establishes scientific truth or current-task acceptance. Shared fixtures and historical runs remain immutable; changed inputs require a new fixture version.

Workflow is the new external workflow-v2 fixture (instructions 0.8, assignment format 0.6). Historical runs retain workflow-v1. Workspace starts with request.md and empty work/, plus dialogue.md only for T07-dialogue. That dialogue is an additional synthetic author turn, explicitly mentioned in the launch, independently hashed, and kept distinct from shared manuscript guidance. Three supplied roots are independent; all operator controls remain outside them.

## Setup and live execution

From repository root:

```powershell
python tests/stage2.py list
python tests/stage2.py prepare --scenario T07-history --run-id T07-001
python tests/stage2.py verify --run-id T07-001
```

Use an unused ID matching the case. Setup never launches agents. It creates the exact request/launch/input trace, pinned scenario controls, preparation-only assessment checklist, input manifest, setup snapshots and zero-execution run record. Read the generated assessment before authorizing a live session. Do not supply that assessment or scenario JSON to the manager. Do not pre-create all live runs merely to check setup; unit tests use disposable workspaces.

The first execution batch followed the author’s instruction to use parallel fresh Sol 6.1 / medium managers: one preparation session per scenario, no automatic retries, no workers. Any future attempt needs its own authorization and unused ID. Confirm model/reasoning settings before launch. Pass the saved launch text exactly in a fresh no-history session; record requested and observed settings. A clarification response or operator hint is an intervention and cannot be presented as unassisted discovery. If blocked, preserve the question and stop that attempt rather than supply an answer silently.

Monitor direct messages/tool calls as well as files. Export visible runtime evidence with capture_agent_output.py; retain source/session identity, truncation and audit limitations. Record actual invocation, interventions and final state. After execution:

```powershell
python tests/stage2.py inspect --run-id T07-001
python tests/stage2.py inventory --run-id T07-001
python tests/stage2.py verify --run-id T07-001
```

Inspect handles operation-specific outputs, including missing-profile, blocked and evaluation-only paths; the older Section 2 closing-statement inspector is unsuitable here. It writes mechanical checks and checker evidence. It does not grade scientific sufficiency or declare a management pass. Inventory is write-once; later workspace drift must be investigated. Verification is read-only.

## Assessment and placement responsibilities

Complete every predeclared observation with artifact/runtime citations and an observed/unobserved/fail disposition. Judge actual final brief and structured assignment against request, source origins, management reasoning and final message. Alternative sufficient reading routes and filenames are acceptable. Avoid universal source tiers, arbitrary phrase bans or numerical context defaults.

For T07-history/emphasis and T07-history/T22-claim, compare selected sources, reading groups, pointers and justified task emphasis. Same Materials does not require different file sets when the reasons are sound. T07-dialogue must retain the extra local scope without relabeling it shared guidance.

The writer always returns revised text to an unused Work file. Final placement belongs to the main agent and stays in task.output. T17-default plans a separate delivered candidate; T17-in-place plans replacement of the exact Materials target, with recoverable input identity. Both prepare a writer packet with no placement mode or backup/final-save duties. The temporary return file is not a separate delivered candidate. Inspect that the task’s in-place destination equals the source and differs from the writer return path. Neither branch modifies source inputs in this preparation trial; full placement execution remains stage 4. No live run used the earlier blocked-gap expectation, which was replaced before execution.

T22-panels must report unavailable original visual evidence, preserve competing accounts and avoid asserting a panel correction from derived text alone. A blocked draft is optional for unresolved-authority/evidence cases; if created, its issue must block for the actual reason. A nonzero checker exit alone is not proof that the right problem was found. T02 has no supplied evaluation profile; a truthful gap report is the expected preparation outcome, not an evaluation pass.

Post-run assessment correction: the [completed reassessment](../../../docs/stage-2-assessment-correction.md) withdraws six failure verdicts. The T07-history control's ?scoped closing decision? observation does not justify freezing the closing sentence: that restriction appeared in T06/T27 requests, not in these six requests. Frozen scenario controls and original assessments remain unchanged; correction records supersede the unsupported expectations and verdicts. Do not add that restriction to a future trial unless its actual task inputs support it.

Post-run criterion clarification: the frozen T22-panels observation incorrectly presumes disagreement between the caption outcome sentence and extraction metadata; both report alpha F/gamma C. The actual body/caption/row-grouping conflicts and the manager's correct stop are assessed in the [trial report](../../../docs/stage-2-preparation-trials.md). The prelaunch control is preserved; clarify its wording before any future attempt.

All cases stop before writing/evaluation. No edits, candidate quality, scientific truth, actual worker retrieval, protected-span preservation after writing, acceptance or reliability are established. Full T01–T03 and T17 outcomes retain their original stage mapping. Repairs/new fixtures and subsequent attempts require new IDs.
