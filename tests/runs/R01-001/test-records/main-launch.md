Execute R01-001 using `instructions/main-agent.md` and its linked templates and tools.

Workflow: the repository root. Resolve the instruction path and the two folder paths below from Workflow.

Materials: `materials/wm-osc-paper/project/`.

Working workspace: `tests/runs/R01-001/workspace/`.

Read `request.md` and `configuration.json` in the working workspace. The request defines the author's revision scope. The configuration identifies the statement plan and target location. Its target and paper source paths are relative to Materials. Determine the revision task, select relevant context and prepare the writer assignment yourself.

Use the configured worker settings and both evaluation profiles. Run the two evaluators in parallel on each candidate. Apply the configured one-revision limit and return the latest candidate and its reviews for author review. Keep all generated work inside the working workspace. Preserve the original materials.

Retain the actual assignments, worker replies, review receipts and decisions. Use the paper sources supplied under Materials. The Section 4 prose is reserved for author review. The current request and shared workflow instructions govern the task.
