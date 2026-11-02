# Preparation instructions, version 0.1

Status: implemented for review; untested. Invoke explicitly for manuscript-task preparation. There is no active repository-wide routing file. Working on this repository's design or code does not invoke the manuscript workflow.

## Entry point and modules

Start the main agent with [main-agent.md](main-agent.md), the author's current request, and the manuscript workspace location. Read the following manager modules in full once; retain their versions rather than repeatedly reloading them.

| Module ID | Version | Readers | Purpose |
| --- | --- | --- | --- |
| `main-agent` | 0.1 | Main agent | Preparation procedure and stopping boundary |
| `development-levels` | 0.1 | Main agent and workers | Levels, views, and transition authority |
| `context-and-sources` | 0.1 | Main agent | Authority, selection, assembly, and expansion |
| `assignment-boundary` | 0.1 | Workers; main agent during assembly | Shared scope and retrieval contract |

Workers receive complete applicable modules, not the manager's whole instruction set. The [assignment template](../templates/assignment.md) carries task-specific directions. Additional writing guidance and evaluation profiles must be separately registered and applicable; none are supplied by this version. Do not import archived guidance to fill that gap automatically.

These modules implement preparation only. Writer/evaluator role contracts, dispatch, report handling, iterative execution, and operational defaults remain later stages. A preparation-ready packet is not authorization to run those unimplemented stages or a completed writing task.

## Workspace convention

Resolve record paths relative to the supplied manuscript workspace unless explicitly labeled otherwise. Keep the source registry and accepted decisions separate from task outputs. A preparation uses:

```text
tasks/<task-id>/
  task.json
  input-candidate.json
  preparation.md
  contexts/<context-id>/
    context.json
    assignment.md
    sources.json
    decisions.json
    guidance/
    sources/
```

Context packets are self-contained except for individually declared additional readable sources. Their `sources.json` maps source IDs to packet paths, original identity, selected spans, role, and authority limits. Context IDs are immutable; changes produce a new ID. This is a storage convention for an agent, not a programmatic runner.

When preparing evaluation of a future writer output, record that dependency instead of binding a packet to the old input. An executable evaluator packet can only be frozen after its candidate and applicable profile exist.
