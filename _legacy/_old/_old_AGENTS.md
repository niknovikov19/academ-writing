# Project instructions

## Instruction routing

Before substantive work, read every instruction file applicable to the current task. Within the same agent context, do not reread an unchanged file that remains available.

### Manuscript context

Before the first substantive task in an agent context concerning the WM OSC manuscript, read `project-info.md` in full.

After the file has been read successfully, send this exact standalone progress line:

`PROJECT-INFO-LOADED`

Send the marker once for each complete load or reload. Do not send it merely because the file was located. Treat the loaded context as active for the remainder of the agent context.

If `project-info.md` cannot be read in full, identify the problem before substantive manuscript work and do not send the load marker.

Treat `project-info.md` as stable project background, scientific constraints, and claim boundaries. Treat `writing-state.md` as the changeable record of current source files, accepted decisions, active work, and deferred branches.

### Academic writing

An academic-writing task includes planning, drafting, revising, shortening, evaluating, or explaining manuscript, proposal, abstract, caption, or other research prose.

When the task concerns the WM OSC manuscript, read `project-info.md` before the writing files below.

Before the first academic-writing task in an agent context, read the applicable writing set in full and in this order:

1. `instructions/writing-workflow.md`
2. `instructions/paper-architecture.md`
3. every section-specific architecture module applicable to the task, selected from:
   - `instructions/paper-architecture-introduction.md` for Introductions and rationale;
   - `instructions/paper-architecture-results.md` for Results, figures, tables, and Results captions;
   - `instructions/paper-architecture-discussion.md` for Discussions;
   - `instructions/paper-architecture-methods.md` for Methods;
   - `instructions/paper-architecture-summaries.md` for abstracts, titles, section summaries, and conclusions;
   - `instructions/paper-architecture-proposals.md` for proposals and specific aims;
4. `instructions/writing-rules.md`
5. `instructions/writing-edge-cases.md`

Load only the relevant section-specific module or modules. If a task coordinates several paper components, load each implicated module in the order listed above. A task limited to general writing principles or document-level organization may require the architecture core alone.

If `writing-state.md` exists, read it after the applicable instruction files when the task concerns the manuscript represented there.

After the applicable writing files have been read successfully, send this exact standalone progress line:

`WRITING-TIPS-LOADED`

Send the marker once for each complete load or reload of the writing set. Do not send it merely because the files were located. Treat the loaded instructions as active for the remainder of the agent context.

If an applicable file cannot be read in full, identify the missing file before substantive work and do not send the load marker.

Apply `writing-workflow.md` to every academic-writing task. Use `paper-architecture.md` for general rhetorical function, the applicable section-specific architecture module for that component's functions, `writing-rules.md` as the detailed acceptance criteria, and `writing-edge-cases.md` as a regression suite rather than as prose to imitate.

Reread the applicable files when:

- a file changes;
- context compaction or a long interruption makes its exact requirements unavailable;
- or a recurring failure suggests that an applicable instruction was missed.

### DOCX files

Before the first task in an agent context that requires opening, extracting, inspecting, or modifying a DOCX file, read:

- `instructions/docx-analysis.md`

A task involving both DOCX access and academic writing requires both instruction sets. The DOCX instructions are unnecessary when all relevant text has been pasted into the conversation.

## Legacy directories

Ignore every directory named `_legacy` and everything inside it unless the user explicitly asks to inspect historical or superseded material.

- Exclude `_legacy` directories from file discovery, repository-wide searches, content searches, inventories, and source selection.
- Do not read, summarize, compare, edit, or cite their contents as current project material.
- A reference to a file inside `_legacy` from an active file does not make that legacy file active. Follow the reference only when the user requests it or when the current task cannot be completed without it; in the latter case, identify the dependency before opening the file.

## Precedence within this instruction set

- The current user request defines the task and scope.
- Current manuscript evidence and explicit user corrections override older summaries.
- Preserve scientific meaning, evidence, claim strength, causality, and necessary qualifications unless the user explicitly changes them.
- `writing-workflow.md` controls the process.
- `paper-architecture.md` and the applicable section-specific architecture modules supply functional defaults, not rigid templates.
- `writing-rules.md` supplies acceptance criteria.
- `writing-edge-cases.md` helps detect known failures but never overrides the current context.
- `writing-state.md`, when present, records the latest accepted working decisions, active sources, and terminology. Do not silently replace accepted decisions with a more convenient formulation.
- `project-info.md` supplies stable manuscript background and constraints. More recent user corrections, manuscript evidence, and accepted decisions in `writing-state.md` take precedence.
- Material inside `_legacy` directories is historical provenance only and never overrides active sources.
