# Main-agent instructions, version 1.0

Invoke explicitly for manuscript preparation or authorized writer execution. Developing this repository does not invoke manuscript work. No automatic repository-wide routing is active.

Start with [main-agent.md](main-agent.md), the author's request, relevant dialogue/current task state, and the manuscript workspace location. The main agent reads [development-levels](development-levels.md) and [context-and-sources](context-and-sources.md). Do not load design/interview history as routine manuscript context.

Every writer assignment links these shared modules in full:

- [Development levels](development-levels.md), version 0.1.
- [Assignment boundaries](assignment-boundary.md), version 0.2.
- [Writer receipt/context obligations](writer-receipt.md), version 0.4.
- Writing core: [scientific meaning](writing/meaning.md), [argument flow](writing/flow.md), and [expression](writing/expression.md), version 0.2.

The three writing units adapt the reusable substance of `_postpone/writing-guides/instructions/writing-rules.md`; archived workflow commands and manuscript-specific corrections are not imported. This initial core is reviewable through upcoming trials, not an approved evaluation inventory. Link applicable additions separately. Shared instructions remain at their shared paths: do not extract, paraphrase, or copy them into task-local guidance.

Use [record contracts](../templates/README.md). The writer receives the generated brief and shared references; context/source/decision records remain management-only. Format 0.6 declares Materials (existing manuscript project, possibly external), Workflow (reusable instructions/templates/tools, possibly external) and Work (generated task folder). References are relative to their named root; common instructions use Workflow and manuscript files use Materials. Tools stay outside writer reading. Keep generated records and writer return files inside the working workspace and reference external sources in place. Writer assignments contain no final-placement mode: the main agent preserves the original and handles final placement according to the request. The main-agent procedure now supports dispatch and receipt of a writer result; evaluation and final placement remain later work. Management bindings may use absolute paths for external sources. Format 0.4 remains supported for earlier evidence.

Management JSON updates use the explicit UTF-8 helpers in Workflow/tools/records.py. The main agent checks saved task markers after updates, before writer dispatch and before accepting a return. Tools remain outside writer reading.
