# Stage 2: task and context preparation

Status: the agreed T06-003 assignment-review rules are implemented. Preparation instructions are version 0.5, writer receipt/source-report instructions 0.3, and assignment format 0.4. The [implementation mapping](assignment-review-implementation.md) distinguishes mechanical enforcement from semantic requirements that still need fresh behavioral evidence. No new live manager/writer/evaluator trial was run for this change; stage 2 exit conditions remain unverified.

## Current implementation

- [Main-agent instructions](../instructions/main-agent.md) require concise direct boundaries, authority for restrictions, no unnecessary repeated common rules or history, useful source pointers, task-sensitive reading priorities and targeted limitations. The original request is retained verbatim in management records; a redundant writer link is omitted.
- [Assignment contract](../templates/README.md#structured-writer-assignment-and-generated-brief) and [generator/checker](../tools/assignment.py) fix target/work/boundaries/output/context order. Common instructions have titles and references only. Manuscript links use Start here and Consult as needed, with short pointers. Genuine local notes retain provenance and appear beside the affected section.
- Management issue state remains required and is never rendered as a default issues section. Declared blocking issues prevent successful check even when the brief looks complete. The tool does not independently discover or adjudicate scientific problems.
- The candidate file is manuscript text only; the required source-list/consequential-notes return to the main agent is separate. Stage 2 verifies the instruction/contract; stage 3 must verify actual writer behavior and return mechanics.
- [Writing core](../instructions/README.md) stays shared and linked whole. The common guidance is not copied or recomposed into task-local files. Writer reading is guided and broad; evaluator access still uses its separate explicit-source policy.
- [Fixture v2](../tests/fixtures/manuscript-v2/README.md) separates target and annotations, provides preceding Section 1 and a Discussion plan, and organizes coherent Results/terminology. T06 remains task-curated, while T27 uses the general source pool. No shared scientific fixture source was edited by this implementation.
- [Future setup](../tests/run-templates/file-structure.md) uses sibling workspace/materials/, tools/ and work/, with operator-only test-records/ outside workspace. Setup freezes actual input bytes and records provenance, exact launch/request and interventions. It never dispatches agents. No T27-001 or new T06 run was prepared here.
- The [hand-prepared example](../examples/writer-assignment/assignment.md) demonstrates the new format; it is not a main-agent or writer result.

## Existing live evidence

T06-001 is the historical baseline, produced under instructions committed as f659392. Its author review exposed scope/context and path issues. T06-002 used revised shared context, a generated brief and fixture v2; 245 mechanical observations passed, preserving 48 inputs plus 13 generated files. T06-003 used declared sibling Materials/Work roots with format 0.3; 250 mechanical observations passed, preserving 48 inputs plus 15 generated files. Its [assignment content review](writer-assignment-review.md#t06-003-content-review) is complete and led to the current changes.

All three run directories remain as recorded. T06-002's earlier relocation preserved 61 files byte for byte; T06-003 keeps tools inside Materials as actually tested. New tooling placement and assignment format do not rewrite those historical observations. The prior briefs were 782 and 732 whitespace-split words respectively; size alone is not a quality result. No writer/evaluator has used these packets. T27 has not run, and unassisted manuscript-context discovery remains untested.

## Verification and next evidence

Run `python -m unittest discover -s tests -p 'test_*.py' -v` for mechanical contracts, generator behavior, handoff gating, fixtures and setup. Run `python tools/assignment.py check examples/writer-assignment/writer-assignment.json --workspace .` for the regenerated example. The new assignment tests cover the five-section order, title-only common references, reading groups/pointers, targeted notes, hidden management issues with preserved blocking, and separate output/report requirements.

Semantic verification is still pending. Fresh preparation trials must assess clear and justified boundaries, necessary explanations, redundancy versus author emphasis, genuine extra dialogue, and useful source priorities across different tasks. They must not require exact example phrases. See [behavioral probes](assignment-review-implementation.md#behavioral-verification-still-required) and the existing [stage mapping](main-agent-test-plan.md#51-mapping-cases-to-implementation-stages). Actual writer usability and academic quality remain stage 3/later work.

Current mechanical checks do not establish semantic sufficiency, source authority, scientific correctness, remote-paper availability, author acceptance, or reliability. Evaluation inventory, general claim-verification policy, numeric context/iteration defaults, full execution contracts and repository routing remain deferred.

Implementation verification: all 42 unit/setup tests pass (16 assignment, 11 focused fixtures, nine discovery/layout, six shared-fixture/setup). The regenerated example passes check, documentation file links resolve, and historical run directory hashes remain unchanged. No new live preparation or writer test ran.
