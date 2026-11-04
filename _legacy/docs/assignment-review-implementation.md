# Implementation of the T06-003 assignment review

This document maps the [review decisions](writer-assignment-review.md#t06-003-content-review) to their enforcement and remaining semantic verification. The first implementation used preparation instructions 0.5, writer receipt 0.3 and assignment format 0.4. Current format/version and run status belong in the [implementation plan](main-agent-implementation-plan.md#current-status); detailed results are in [stage 2 evidence](stage-2-implementation.md).

T06-005 resolved the observed assignment-content failures from T06-004; T06-006 and T27-006 subsequently produced satisfactory preparation briefs with shared external fixtures. The [new paired/semantic trials](stage-2-preparation-trials.md) now exercise the variants below: request-sensitive reading and supplied dialogue work. The [corrected assessment](stage-2-assessment-correction.md) withdraws the six claimed closing-statement failures because those requests imposed no such wording restriction. Writer usability remains untested. Historical runs remain unchanged.

## Responsibility and verification

| Requirement | Responsible component | Evidence and remaining work |
| --- | --- | --- |
| Target, work, boundaries, output, then instructions/context | Generator fixes section order | Unit round trip checks the five headings in order |
| Common instructions use titles and references, without descriptions | Origin-specific schema and renderer | Extra note/pointer/description fields are rejected; mandatory core links still checked |
| Manuscript links have short pointers and two reading groups | Schema requires start_here and consult_as_needed; main agent chooses content | T07/T22 paired trials show request-sensitive priorities; the six claimed sentence-preservation failures are withdrawn in the corrected assessment |
| Reading guidance does not restrict access | Main-agent/context/receipt instructions and generated explanation | Structural presence checked; future trials assess actual use |
| Direct plain boundaries, explanations only when necessary | Main-agent instructions | Behavioral cases must judge scope/clarity; exact T06 wording is not prescribed |
| Do not repeat common rules without a task-specific reason | Main-agent instructions | T07-002 preserves concise explicit author emphasis with its correct origin |
| Omit redundant original-request links | Main-agent instructions; example omits the link | T07-003 incorporates genuine prior dialogue scope without a redundant request link |
| No default issues section; concrete limitations beside their source/instruction | Renderer, source pointer fields and provenance-labeled targeted conversation notes | Unit checks targeted placement and omission of management issues |
| Removing the issues heading cannot bypass blocked handoff | Required management.issues and check gate | A blocked draft renders, but check fails; missing management state and attempted writer-note override are rejected |
| Candidate is manuscript text; source list/notes return separately | Separate output.report contract, renderer and writer receipt instructions | Missing/changed report contract rejected; stage 3 must inspect actual writer output |

The generator cannot establish whether a title is clear, a pointer is short/useful, a restriction is justified, a problem was detected, or a starting reading route is sufficient. A management issue marked nonblocking by the agent is not independently adjudicated by the tool. These are explicit limits, not semantic passes inferred from JSON validity.

## Behavioral verification still required

Use fresh preparation sessions with the ordinary inputs for the case. Keep expected observations operator-only and record the exact request, launch, prepared paths, additions and limitations. New attempts use new IDs. Do not hand-edit historical outputs into examples of successful new behavior.

- **Controlling text:** a clear scoped manual-edit decision should produce an unambiguous direct protection, with unnecessary history kept in management records. If current authority is consequentially unresolved, block handoff rather than hide the problem in a short boundary. Relevant to T06/T27.
- **Redundancy and emphasis:** compare ordinary context with an explicit author emphasis. The manager should avoid re-listing shared rules by default while preserving meaningful author priorities. Judge the reason and resulting instruction, not a banned-phrase list.
- **Task-sensitive reading:** use the same manuscript pool for a clarity request and a request focused on checking or repairing a specified claim against available Results. Inspect source choices, pointers and grouping; accept alternative routes when justified and sufficient. No fixed universal Results tier is prescribed. This is a semantic preparation observation, not a new numerical context policy.
- **Dialogue and limitations:** distinguish already conveyed request content from a genuinely additional local direction; keep origin/provenance. Nonblocking source limits should be targeted when useful. A consequential missing source/authority must remain a blocking problem. Relevant to T07/T22/T23/T27.

The clear-decision branch retains satisfactory T06-005/006 and T27-004/005/006 observations for their supplied inputs. The [12-scenario suite](../tests/cases/stage2/plan.md) now exercises unresolved authority, emphasis, scientific-request routing and extra dialogue. T23-002 blocks unresolved current directions correctly; T07/T22 reading/scope sub-probes respond to supplied requests, but the Section 2 trials miss the established manual-edit authority. See the [assessment and repair direction](stage-2-preparation-trials.md). No workflow fix or rerun occurred in this batch; select targeted regressions after repair.

These probes supplement the existing stage 2 subset rather than replace it or count as completed management cases. Select the concrete cases/variants before their authorized runs. Do not infer scientific correctness or writing quality from a cleaner assignment. Stage 3's live writer pilot must inspect whether the context is usable, what was consulted, and whether the returned candidate remains free of process/source-report notes.

## Compatibility and examples

The current generator/checker supports assignment formats 0.4, 0.5 and 0.6, rejecting unsupported versions rather than silently migrating them. Format 0.4 retains its Materials-based common-reference semantics; 0.5 declares a separate Workflow root. Current 0.6 removes writer placement mode: a Work return file is independent of the main agent’s final-placement plan. Historical schemas retain their original meanings. Earlier runs keep their frozen tools and tested records. Use the matching setup/inspection utility for each historical layout; see the [testing guide](../tests/README.md).

The [format example](../examples/writer-assignment/assignment.md) is hand-prepared demonstration data regenerated from its [JSON record](../examples/writer-assignment/writer-assignment.json). Its shared source text is not rewritten, no candidate has been created, and its source choices are not behavioral evidence. Detailed Results are consult-as-needed in this example under the author's delegation of minor review choices; this does not impose that choice on other requests.

Run structural verification with `python -m unittest discover -s tests -p 'test_*.py' -v` and the example's assignment.py check command. These commands do not dispatch agents. Check historical file identities separately without altering the runs.
