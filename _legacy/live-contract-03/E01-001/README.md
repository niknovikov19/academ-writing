# E01-001: live evaluation contract 0.3

One fresh main agent prepared and dispatched two evaluators in parallel against the existing Section 2 statements. All used Sol 6.1 / medium. No writer ran.

Both first returns used review format 0.3 with source IDs only and passed validation without corrections. Both profiles scored all four criteria 2; no repairs or evidence gaps were reported. Independent checks passed; shared inputs and manuscript text were unchanged.

Two qualifications remain: validation requires a target inside the working workspace, so this trial used the one existing input snapshot after an explicit operator clarification; several assignment links use technical IDs instead of readable titles. See the [assessment](test-records/assessment.md).

Review:

- General writing: [assignment](workspace/work/E01-001/general_writing-assignment-v1.md), [response](workspace/work/E01-001/outputs/general_writing-review-v1.json).
- Discussion structure: [assignment](workspace/work/E01-001/discussion_structure-assignment-v1.md), [response](workspace/work/E01-001/outputs/discussion_structure-review-v1.json).
- [Execution and receipts](workspace/work/E01-001/execution-receipts.json), [independent checks](test-records/checks.json).
- [Exact main-agent launch](test-records/main-launch.md), [operator follow-ups](test-records/operator-followups.json), [request/expectations](test-records/case.json), [input paths](test-records/input-trace.json).
- Visible direct outputs: [main](test-records/main-runtime.json), [general evaluator](test-records/general_writing-runtime.json), [Discussion evaluator](test-records/discussion_structure-runtime.json).

`workspace/` contains the two supplied input files and main-generated task files. `test-records/` contains operator setup, expectations, hashes, runtime exports, independent checks and assessment. Shared workflow and manuscript sources were read in place, except the sole permitted target snapshot. No prior run context was used.

This completed run is historical evidence, not an active instruction or supported runner. Recorded absolute paths and original bytes retain the pre-archive layout under `tests/runs/E01-001/`. Read this archive only for an author-requested review or investigation. Exports exclude hidden reasoning and privileged inputs; some tool outputs were truncated. The trial does not establish evaluator sensitivity, scientific correctness or a complete revision cycle.
