# Writing edge cases and regression tests

Use this compact suite during evaluation to detect recurring failures that can survive ordinary rule checking. Match the underlying failure, not the example's vocabulary. Apply the repair principle in context rather than copying it mechanically.

## 1. Content inventory treated as narrative sequence

**Bad process**

> A paragraph contains bullets for a result, mechanism, qualification, and comparison. The agent expands them in their existing order, one sentence per bullet.

**Failure:** Bullets are a fluid content workspace, not an ordered argument. Their source order may produce an unprepared opening, misplaced emphasis, or weak conclusion.

**Repair test:** Establish the paragraph's entry context, question, development, conclusion, and handoff. Then reorder, combine, split, or omit material as authorized.

## 2. Missing content concealed by fluent statements

**Bad process**

> A bullet says “compare mechanisms.” The agent supplies a plausible comparison and presents it as the paragraph's established conclusion.

**Failure:** Fluent formulation silently makes a substantive author decision.

**Repair test:** Recover the intended content from linked sources. If it requires a new interpretation, identify it as a proposal before relying on it as accepted content.

## 3. Incomplete bullets treated as a blocker

**Bad process**

> Asked to extend paragraph bullets from the supplied sources, the agent asks the user to complete them before it can proceed.

**Failure:** Readiness for statement construction has been imposed on the content-development task.

**Repair test:** Develop the bullets within scope by recovering content, making supported syntheses, and flagging new proposals. Return bullets unless a later stage was also requested.

## 4. An accepted plan changed for drafting convenience

**Bad process**

> While drafting, the agent merges two planned paragraphs because a combined sentence is easier to write, although the paragraphs perform different jobs.

**Failure:** A local convenience overrides an accepted structural decision.

**Repair test:** Preserve the plan. If it creates a genuine conflict, diagnose that conflict and propose the smallest structural change instead of adopting it silently.

## 5. Repair performed at the wrong structural level

**Bad process**

> An ambiguous modifier leads to redesign of the section, or removal of repetition deletes the premise required by the paragraph's conclusion.

**Failure:** The repair either expands beyond the cause or improves the surface while damaging the argument.

**Repair test:** Ascend only until the cause is clear, then revise the smallest authorized span and reevaluate its parent and downstream relations.

## 6. Sentence polishing begins before the argument is settled

**Bad process**

> The agent produces several variants of a final sentence while the paragraph still mixes unrelated jobs or lacks a supported conclusion.

**Failure:** Wording choices remain arbitrary because the underlying statement structure is unresolved.

**Repair test:** Suspend polishing, decompose the affected passage, repair the statement relations, and then formulate the prose.

## 7. Statements treated as independent items

**Bad process**

> Each statement is locally accurate, so the agent freely reorders or transfers statements between paragraphs without reassessing the sequence.

**Failure:** A statement's role, position, and relations to its paragraph and neighboring statements are part of the statement plan.

**Repair test:** Evaluate statements in the uninterrupted paragraph sequence. After moving, adding, deleting, or materially revising one, reevaluate the affected paragraph and its connections.

## 8. Annotations used to compensate for defective statements

**Bad process**

> Notes label a statement as an interpretation and explain its transition, but the continuous statement presents an unqualified fact and the sequence remains abrupt.

**Failure:** Annotations can describe intended logic without expressing it to the reader.

**Repair test:** Encode claim status, attribution, scope, and logical relations in the statements themselves. Evaluate the complete sequence without annotations.

## 9. Source links treated as sufficient evidence

**Bad process**

> The agent expands bullets or writes statements from source labels, titles, abstracts, or remembered summaries without reading the linked passages.

**Failure:** Relevant citations can still be assigned the wrong content, modality, comparison, or role. A backlink is a retrieval route, not verification.

**Repair test:** Read the claim-supporting source material, recover the intended meaning and qualifications, and place citations in literature-dependent statements or prose.

## 10. Accurate facts assembled without a paper-part argument

**Bad process**

> A Discussion paragraph restates results, adds one accurate sentence per cited paper, and ends with a method detail.

**Failure:** Correct facts and citations do not explain the result's meaning. The literature remains reorderable, and no interpretive conclusion advances the Discussion.

**Repair test:** Organize present results and prior work around the paper part's rhetorical question, and state what the synthesis establishes for the larger argument.

## 11. C-C-C applied as a visible template

**Bad process**

> The paragraph opens with a generic claim, lists information, and closes by repeating the opening so that context, content, and conclusion are all present.

**Failure:** Formal labels or repeated sentences do not create functional progression.

**Repair test:** Ensure that context establishes the need, content develops it, and the conclusion states what follows. Omit ceremonial elements when the function is already fulfilled.

## 12. One evaluation layer compensates for another

**Bad process**

> After criticism of weak structure, the revision gains visible transitions but retains vague subjects and unsupported claims; after criticism of style, it becomes a clean fact inventory without an argument.

**Failure:** Scientific meaning, paper-part function, low-level structure, and style are independent acceptance gates.

**Repair test:** Evaluate each applicable layer after substantive revision and accept the candidate only when all pass together.

## 13. Deferred work lacks a resumable contract

**Bad process**

> “Discuss limitations later.”

**Failure:** The placeholder does not preserve the unit's purpose, evidence, required conclusion, or unresolved decision.

**Repair test:** Record the parent unit, job, entry context, intended conclusion or handoff, sources, unresolved choices, and status.
