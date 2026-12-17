# Main agent to writer handoff

For a repair, the writer reads **Requested work** in `assignment.md`. The script fills that section from the completed evaluation of the exact draft the writer will revise.

```mermaid
flowchart TB
    review["Completed evaluator review<br/>All findings for the draft being repaired"]
    main(["Main agent<br/>Checks the author's editing boundaries<br/>and chooses supporting materials"])
    build["assignment.py build<br/>Copies every finding from the review"]
    markdown["assignment.md<br/>Requested work contains the findings word for word"]
    writer(["Writer<br/>Makes the smallest changes that address the findings"])

    review -->|findings| build
    review -->|scope check| main
    main -->|draft, boundaries and sources| build
    build --> markdown
    markdown -->|main agent sends the file path| writer

    classDef agent fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef script fill:#fef3c7,stroke:#a16207,color:#713f12
    class main,writer agent
    class build script
```

`assignment.py check` verifies that the review covers the assigned draft and that **Requested work** matches the saved review. If a finding requires an author decision or falls outside the editing boundaries, the main agent records the reason and pauses the repair. A specific edit requested by the author uses the author's requested change under **Requested work**. [Writer procedure](../instructions/workflow/main-agent/writer.md)

## Example from v02

Finding F2 says that “with gamma facilitating loading and AB impeding it” repeats the preceding result. In the original run, the main agent asked the writer to recast the comparison more broadly. The current builder copies F2's location, issue, and explanation as written, along with F1 and F3. [v02 evaluator review](../tests/runs/shared-ruleset-iterative-loop/workspace/section-3-1-iterative-loop/outputs/evaluators/flow-and-expression/v02-statements-e03-review.md#f2) · [Original writer assignment](../tests/runs/shared-ruleset-iterative-loop/workspace/section-3-1-iterative-loop/contexts/writer-03/assignment.md#requested-work)
