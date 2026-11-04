# Paper architecture — core

## 1. How to use this reference

This file defines the general rhetorical jobs of papers and their components. It supplies functional defaults, not rigid templates. Scientific meaning and the actual needs of the argument take precedence over a familiar shape.

Interpret recommendations as one of four types:

- **Invariant:** a condition that must hold, such as evidence supporting the stated claim.
- **Default:** the normal starting structure, used unless the material gives a reason to differ.
- **Triggered procedure:** a method used when a specified problem occurs.
- **Optional technique:** a planning aid, not an acceptance criterion.

Do not convert defaults such as C-C-C, one contribution, or one result per figure into numerical rules.

## 2. The document-level contract

A scientific paper makes an argument about the meaning of its results. A proposal makes an argument that a defined goal is important, feasible, and worth pursuing. Maintain the best current one-sentence formulation of that central contribution or goal.

The central statement should be:

- accurate enough to survive comparison with the evidence or aims;
- comprehensive enough to organize the main parts;
- specific enough to guide inclusion and order;
- direct enough to be remembered;
- and no stronger than the evidence permits.

Treat it as provisional while the argument is developing. Lower-level work may reveal a need to revise it; follow the workflow's scope and authority rules before changing an accepted plan. A paper may contain several linked contributions, but their relation must be explicit; do not force unrelated results under a falsely singular slogan.

Every major unit should help establish the central contribution. Material can be scientifically correct and still be structurally unnecessary.

## 3. Contracts at each unit

### Paper

Organizes the problem, evidence, and interpretation so that the reader can understand and assess the central contribution.

### Section

Performs one recognizable part of the document-level argument. Its internal sequence should prepare the state needed by the next section.

### Subsection

Develops one coherent part of the section argument. Its scope should justify a distinct heading and its conclusion should contribute visibly to the section's progression.

### Paragraph

Advances one logical step. Its sentences may perform different functions, but those functions must converge on one paragraph job. For grouping, splitting, or combining paragraphs, use the workflow's “From broad outline to paragraph-grouped bullets” procedure.

### Statement

Performs an identifiable function within a particular paragraph's argument: context, premise, claim, evidence, interpretation, qualification, contrast, consequence, bridge, or conclusion. Its content and position must serve the paragraph's job and connect logically to neighboring statements. Evaluate these relationships together, not just the statement's isolated accuracy.

### Sentence

Expresses one or more statements in a form that preserves their meaning and hierarchy and places the intended topic and action or relation in visible grammatical positions.

### Figure or table

Makes the evidence for one communicative result or a tightly related result set interpretable. Its design, title, caption, and position must support the narrative rather than merely store data.

## 4. Multiscale C-C-C

Use the workflow's `LOW-LEVEL-STRUCTURE-CHECK` message when evaluating these functions.

Context → content → conclusion is a useful default at paper, section, paragraph, and some sentence-sequence levels:

- **Context:** gives the reader the established information and question needed to interpret what follows.
- **Content:** presents the approach, reasoning, evidence, or new information.
- **Conclusion:** states what follows and why it matters at the current scale.

At paragraph level, establish this progression when formulating statements; do not defer it to prose drafting. Each statement must contribute to the paragraph's development.

Use the pattern functionally. Do not force three visibly separate parts, repeat a conclusion that is already unmistakable, or add generic context merely to complete the pattern. A conclusion may also prepare the next unit, but it should not become a mechanical preview.

At every scale, evaluate the unit against the function of the level above and the logical adequacy of the level below.

## 5. Architectural evaluation

For any plan or draft, ask the questions relevant to its scope and working form:

- What is the current central contribution or goal?
- What job does this unit perform in establishing it?
- What does the reader know at the start of the unit?
- What new state should the reader reach at the end?
- Are the necessary premises and evidence present?
- Does each paragraph perform one main logical step?
- Do adjacent units build rather than repeat, compete, or zig-zag?
- Does the conclusion match the question and evidence?
- Are figures and tables integrated into the same argumentative sequence?
- Could any material be removed without weakening the argument? If so, why is it present?

Content bullets need enough substance to support the intended argument, not final narrative order. Statements and prose must express that argument in sequence. If a draft's structure is unclear, use the workflow's diagnosis procedure before polishing sentences.

## 6. High-leverage components

For a full paper, prioritize the central contribution, title, abstract, figures, and section sequence. These components shape the reader's first and often strongest model of the work. Revisit them after the body stabilizes so that they describe the same argument at different resolutions.

## 7. Section-specific modules

Load only the modules relevant to the current academic-writing task, in addition to this core file:

- `instructions/paper-architecture-introduction.md` for Introductions and rationale;
- `instructions/paper-architecture-results.md` for Results, figures, tables, and Results captions;
- `instructions/paper-architecture-discussion.md` for Discussions;
- `instructions/paper-architecture-methods.md` for Methods;
- `instructions/paper-architecture-summaries.md` for abstracts, titles, section summaries, and conclusions;
- `instructions/paper-architecture-proposals.md` for proposals and specific aims.

Load more than one module when the task coordinates several paper components. A task that evaluates only general organization may require the core file alone.

## 8. Conceptual basis

This architecture synthesizes the supplied writing guides on getting started, displaying data, explaining rationale, putting results in context, summarizing, organization within sections, and sentence clarity, together with Mensh and Kording's multiscale account of scientific-paper structure. The procedures here adapt those recommendations to a bidirectional workflow rather than treating them as fixed templates.
