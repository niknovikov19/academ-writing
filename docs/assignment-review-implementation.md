# Implementation of the T06-003 assignment review

Latest repair cycle: [T06-005](../tests/runs/T06-005/README.md) is satisfactory against the reviewed T06 preparation criteria. The fresh run preserves scope and source identity, passes 218 mechanical observations, and resolves the unnecessary boundary history, repeated scope reminder, irrelevant warning and target presentation issues. The brief is 458 words versus 682 in T06-004; linked manuscript files total 99,820 characters excluding the target. No writer/evaluator ran. This closes this repair cycle, not the wider behavioral/quality test plan.

Subsequent live evidence: [T06-004](../tests/runs/T06-004/README.md) confirms the structural controls but finds incomplete adherence to free-text content rules. See the [independent assessment](../tests/runs/T06-004/test-records/assessment.md). The paired behavioral probes below and actual writer trial remain outstanding; one positive preparation cannot establish them.

The [review decisions](writer-assignment-review.md#t06-003-content-review) are implemented in preparation instructions 0.5, writer receipt instructions 0.3, and assignment format 0.4. This changes the system that prepares future assignments. Historical T06 inputs, tools, outputs and operator records remain unchanged. No new live manager or writer trial was launched during implementation.

## Responsibility and verification

| Requirement | Responsible component | Evidence and remaining work |
| --- | --- | --- |
| Target, work, boundaries, output, then instructions/context | Generator fixes section order | Unit round trip checks the five headings in order |
| Common instructions use titles and references, without descriptions | Origin-specific schema and renderer | Extra note/pointer/description fields are rejected; mandatory core links still checked |
| Manuscript links have short pointers and two reading groups | Schema requires start_here and consult_as_needed; main agent chooses content | Unit checks group/placement preservation; pointer usefulness and reading priority need behavioral trials |
| Reading guidance does not restrict access | Main-agent/context/receipt instructions and generated explanation | Structural presence checked; future trials assess actual use |
| Direct plain boundaries, explanations only when necessary | Main-agent instructions | Behavioral cases must judge scope/clarity; exact T06 wording is not prescribed |
| Do not repeat common rules without a task-specific reason | Main-agent instructions | Future cases must distinguish redundancy from explicit author emphasis |
| Omit redundant original-request links | Main-agent instructions; example omits the link | Future cases compare an already conveyed request with genuinely additional dialogue |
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

These probes supplement the existing stage 2 subset rather than replace it or count as completed management cases. Select the concrete cases/variants before their authorized runs. Do not infer scientific correctness or writing quality from a cleaner assignment. Stage 3's live writer pilot must inspect whether the context is usable, what was consulted, and whether the returned candidate remains free of process/source-report notes.

## Compatibility and examples

The current tool rejects old assignment versions rather than silently migrating them. Earlier runs keep their frozen checkers. The reusable operator inspector understands 0.4 and the prior run format, but was not run over historical evidence during this change.

The [format example](../examples/writer-assignment/assignment.md) is hand-prepared demonstration data regenerated from its [JSON record](../examples/writer-assignment/writer-assignment.json). Its shared source text is not rewritten, no candidate has been created, and its source choices are not behavioral evidence. Detailed Results are consult-as-needed in this example under the author's delegation of minor review choices; this does not impose that choice on other requests.

Run structural verification with `python -m unittest discover -s tests -p 'test_*.py' -v` and the example's assignment.py check command. These commands do not dispatch agents. Check historical file identities separately without altering the runs.

Implementation verification: all 42 unit/setup tests pass (16 assignment, 11 focused fixtures, nine discovery/layout, six shared-fixture/setup). The regenerated example passes check, documentation file links resolve, and historical run directory hashes remain unchanged. No new live preparation or writer test ran.
