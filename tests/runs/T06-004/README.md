# T06-004: reviewed assignment rules, independently assessed

Outcome: **partially resolved**. One fresh main-agent preparation run preserved the correct T06 scope and passed 242 independent mechanical observations. The structured format changes work. Several prose-level rules still fail in the actual brief: unnecessary history, a repeated common boundary and an irrelevant figure warning remain. No writer or evaluator ran.

Start with the [actual assignment](workspace/work/section2-clarity/contexts/writer-v1/assignment.md) and the [operator assessment](test-records/assessment.md). The assessment compares each review decision with the result; it does not treat structural validity as full success.

## Resolved in this preparation

- Target appears before requested work; instructions/context are last.
- Common instructions have clear titles and references without descriptions.
- Manuscript context has five Start here and 14 Consult as needed references. Both are guidance, not access boundaries.
- The redundant original-request link and default issues section are absent. Issue tracking remains management-only and the checker retains its blocking gate.
- Candidate text and the consulted-source/consequential-notes return are explicitly separate.
- Statement level, continuous view, three groups, full finalized closing protection and separate-candidate planning are correct. Internal ordering is not globally frozen.
- Materials, Tools and Work are separate siblings. Shared instructions/sources are linked; no task-local guidance/evidence copies were created.

## Remaining issues

1. **Closing-protection history:** the second Must stay bullet quotes the full protected statement and appends a manual-edit explanation, although paragraph 3 statement 7 already identifies it uniquely.
2. **Repeated common boundary:** the final Must stay bullet repeats that supporting files are context and text outside the permitted statements must stay unchanged. This is the same class of redundancy identified in the review.
3. **Irrelevant source qualification:** the figure-index pointer adds a Figure 8 panel warning to a task whose target references Figures 1, 3 and 4. Some other pointers also mix navigation/availability commentary into reading guidance.

These are failures of semantic selection in free-text fields. They are not fixed by the successful section ordering/schema checks, and the artifacts have not been edited to remove them. See [quoted evidence and rationale](test-records/assessment.md#remaining-defects).

The brief is 682 whitespace-split words, down from 732. Full linked-file volume is 28,020 words, up from 21,986, largely because broader historical/registry material is linked. Those are whole-file measures, not actual reads or model context. Reading prioritization improves, but reduced consumed context and writer usability remain unproven.

## Execution and trace

The exact [author request](workspace/materials/request.md) and all 26 manuscript files match T06-003 byte for byte. Current instructions are 0.5, assignment format 0.4, and the workspace uses sibling materials/, tools/ and work/. One fresh /root/t06_004_manager ran with fork_turns:none and no selected model/reasoning override. No previous assignment, review transcript, expected answer or follow-up was supplied.

The [assessment plan](test-records/assessment-plan.md) was recorded before launch and withheld from the manager. See [exact launch](test-records/launch-message.md), [input trace](test-records/input-trace.md), [input identities](test-records/input-manifest.json), [comparison](test-records/comparison.json), [invocation](test-records/invocation.json), [final agent response](test-records/agent-result.md), and [directory map](file-structure.md).

The manager interpreted the request, read current guidance/context, selected sources and decisions, prepared [task/input records](workspace/work/section2-clarity/task.json) and a [JSON assignment](workspace/work/section2-clarity/contexts/writer-v1/writer-assignment.json), generated the brief, ran build/check and rechecked bindings. Its [preparation note](workspace/work/section2-clarity/preparation.md) and [execution log](workspace/work/execution-log.md) report its reasoning and an internally corrected Python compatibility error. No live retry was made.

Independent inspection verified all 48 supplied files unchanged and retained 14 generated files in the same workspace. [checks.json](test-records/checks.json) contains the 242 mechanical observations; [workspace-manifest.json](test-records/workspace-manifest.json) inventories files, and [measurements.json](test-records/measurements.json) separates full-file/brief counts. Counts are not scientific scores.

```powershell
python tests/discovery.py verify --run-id T06-004
python tests/inspect_t06.py --run-id T06-004
```

The inspector command writes only operator checks, not manager artifacts. Older T06 runs remain unchanged. Source selection is still task-curated; T27 discovery, negative blocking behavior, writer output, academic quality and reliability remain untested by this trial. No fixes or further live runs were performed after assessment.
