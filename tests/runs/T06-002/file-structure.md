# T06-002 directory map

There is one retained working folder: **workspace/**. It contains the files supplied to the tested main agent and the work that agent added. **test-records/** contains evidence created or collected by the supervising assistant (the operator).

The operator relocated this completed run with the author's agreement. All 61 workspace files remain byte-identical: 48 supplied inputs and 13 agent-created outputs. The run was not repeated. See [relocation.json](test-records/relocation.json).

This is the preserved single-workspace-v1 internal layout. New runs separate Materials and Work into siblings; see the [current directory contract](../../run-templates/file-structure.md). This historical workspace is not reorganized internally.

## Current layout

```text
tests/runs/T06-002/
├── README.md                         Result report and review starting points
├── file-structure.md                 This map
├── workspace/                        The single retained agent workspace
│   ├── request.md                    Supplied author request
│   ├── instructions/                 Supplied reusable workflow instructions
│   │   └── writing/                  Shared writing core
│   ├── templates/                    Supplied record templates/contracts
│   ├── tools/                        Supplied assignment generator/checker
│   ├── manuscript/                   Supplied, task-curated manuscript pool
│   │   ├── README.md
│   │   ├── registry.json
│   │   ├── decisions.json
│   │   ├── path-map.json
│   │   ├── optional-resources.json
│   │   └── documents/
│   │       ├── statements/           Section 2 target and preceding Section 1
│   │       ├── annotations/          Supporting purposes and statement roles
│   │       ├── planning-notes/       Status, basis, scope and section contracts
│   │       ├── plans/                Broader Discussion plan
│   │       ├── terminology/          Connected manuscript definitions
│   │       ├── results/              Shared Results subsections/provenance
│   │       ├── instructions/         Archived manuscript state/decisions
│   │       └── work_notes/
│   │           └── source_extracts/  Extraction metadata and figure index
│   ├── execution-log.md              Created by the tested main agent
│   └── tasks/                        Created by the tested main agent
│       └── section-2-clarity/
│           ├── task.json
│           ├── input-candidate.json
│           ├── preparation.md
│           ├── preparation-checks.json
│           ├── prepare_records.py
│           ├── finalize_records.py
│           ├── input/
│           │   └── section-2-continuous.md
│           └── contexts/
│               └── writer-context-v1/
│                   ├── writer-assignment.json
│                   ├── assignment.md
│                   ├── context.json
│                   ├── sources.json
│                   └── decisions.json
└── test-records/                     Operator-only evidence
    ├── run.json                      Status, identities and current paths
    ├── launch-message.md             Exact historical launch message
    ├── invocation.json               Actual invocation and known limits
    ├── input-trace.md                Supplied inputs and chronological account
    ├── input-manifest.json           Initial file identities/origins/current paths
    ├── interventions.md              No additional inputs after launch
    ├── agent-result.md               Exact preserved final response
    ├── workspace-manifest.json       File classification and recorded identities
    ├── checks.json                   Current mechanical-check results
    ├── inspect_workspace.py          Operator's checker; no copying step
    ├── provenance.json               Shared-source references and frozen setup code
    ├── relocation.json               Old-to-current paths and byte-identity proof
    ├── control/                      Operator's case/selection/reference files
    ├── setup-code/                   Small frozen scripts used in original setup
    └── history/                      Earlier operator manifests/checker/results
```

## Who created what?

The operator supplied `request.md`, `instructions/`, `templates/`, `tools/`, and `manuscript/` before the trial. The manuscript pool was prepared from shared fixture v2; its transformations predate the tested agent. `manuscript/documents/instructions/` contains archived manuscript data, despite its name. Active workflow instructions are in `workspace/instructions/`.

The tested agent, `/root/t06_002_manager`, added `tasks/` and `execution-log.md`. The input snapshot under `tasks/section-2-clarity/input/` is its preservation copy of the target, used for identity/recovery. Its helper scripts generated records; `assignment.md` was generated from `writer-assignment.json`. No writer or evaluator ran and no candidate was written.

The operator created the run's README, this map, and everything under `test-records/`, including preserving the agent's final response. Controls, setup evidence and operator reports were outside the tested agent's permitted workspace. `provenance.json` references shared fixture files at their versioned repository paths rather than retaining another full source copy. Small setup scripts and control files remain frozen locally.

## What to review

Start with [workspace/tasks/section-2-clarity/contexts/writer-context-v1/assignment.md](workspace/tasks/section-2-clarity/contexts/writer-context-v1/assignment.md). It links to shared files within this same workspace.

The structured assignment is the generator's authoritative input. Task, candidate, preparation, context, source and decision records are management material, outside default writer reading. The input snapshot and helper scripts are also management material. The planned `outputs/` directory does not exist because the run stopped at preparation.

## Historical paths

The exact launch message, final response and agent-authored files still contain the actual paths used during execution. Those historical texts were preserved unchanged. For current navigation use this map and the [run report](README.md).

The former `tests/.workspaces/T06-002/manager/`, `tests/runs/T06-002/inputs/manager/`, and `tests/runs/T06-002/artifacts/` now map to `tests/runs/T06-002/workspace/`. Their duplicate directories have been removed. Earlier operator records are under `test-records/history/`; shared setup sources are located by `test-records/provenance.json`. The [general run layout](../../run-templates/file-structure.md) applies to future experiments.
