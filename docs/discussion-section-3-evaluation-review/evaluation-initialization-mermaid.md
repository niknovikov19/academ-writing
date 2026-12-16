# Evaluation initialization

Round 01 · General Writing · v00

```mermaid
flowchart TB
    main(["Main agent<br/>Sets up the round"])
    spec["evaluation-01-input.json"]
    records["Existing task.json<br/>and candidate.json"]
    prepare["prepare_evaluation.py"]
    prepared["evaluation-01-prepared.json<br/>Contains the launch message"]
    brief["assignment.md<br/>Contains both source lists"]
    context["context.json<br/>Contains allowed source boundaries"]
    launch(["Main agent<br/>Launches the evaluator"])
    evaluator(["Evaluator<br/>Reads the assignment"])
    dispatch["evaluation_round.py dispatch"]
    saved["dispatch.json"]
    reader["read_evaluation_source.py"]
    sources["Listed guides and manuscript files"]
    excerpt(["Evaluator<br/>Receives the permitted text"])

    main -->|writes| spec
    main -->|runs| prepare
    spec -->|input to| prepare
    records -->|read by| prepare
    prepare -->|creates| prepared
    prepare -->|creates| brief
    prepare -->|creates| context
    prepared -->|supplies launch message| launch
    launch -->|sends assignment path and evaluator ID| evaluator
    brief -->|read by| evaluator
    launch -->|runs after launch| dispatch
    prepared -->|input to| dispatch
    dispatch -->|creates| saved
    evaluator -->|runs with assignment path and a source ID| reader
    context -->|read by| reader
    sources -->|read by| reader
    reader -->|returns the selected passage| excerpt

    classDef agent fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef script fill:#fef3c7,stroke:#a16207,color:#713f12
    class main,launch,evaluator,excerpt agent
    class prepare,dispatch,reader script
```

Preparation sets `task.json` to `preparing`. Dispatch sets it to `evaluating`.

## Open the files

- **Main agent setup** — [Round input](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01-input.json) · [Task](../../work/wm-osc-paper-session-05/discussion-section-3/task.json) · [Candidate](../../work/wm-osc-paper-session-05/discussion-section-3/candidate.json) · [Prepared round](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01-prepared.json) · [Dispatch record](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01/dispatch.json)
- **Evaluator handoff** — [Assignment](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-general-writing/assignment.md) · [Context used by the reader script](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-general-writing/context.json)
- **Python scripts** — [Prepare evaluation](../../tools/prepare_evaluation.py) · [Record dispatch](../../tools/evaluation_round.py) · [Read a source](../../tools/read_evaluation_source.py)
