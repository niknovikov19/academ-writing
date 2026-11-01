# Project understanding

This repository will be used to develop an AI-based workflow for academic writing. The aim is to support sustained work on research manuscripts with reliable instruction following, sound scientific reasoning, and high-quality prose.

## Starting point

The `_old/` directory contains earlier instructions and writing guides. Those instructions were developed and used in the context of one specific paper. They are historical material to study, rather than an accepted specification for the new workflow.

The user reports that the earlier approach worked to some extent but was unreliable. It sometimes produced absurd results, overfit to the local conversation, and clearly violated crucial instructions. Its writing quality was also noticeably inferior to ChatGPT in chat mode, even with the best available models and long reasoning.

These reports establish the problems the project needs to address. They do not yet establish their causes or show that any particular model, interface, or instruction design is responsible.

## Intended outcome

The workflow should help develop the scientific argument as well as its expression. Correct facts and compliant formatting alone are insufficient: the resulting text should be coherent, precise, readable academic prose.

Reliability includes preserving scientific meaning, evidence boundaries, and consequential author decisions; following the current task; and applying instructions at the appropriate scope. A correction to one passage should not silently become a rule for unrelated passages. Useful context should remain available across sustained work without allowing obsolete decisions or incidental conversation to dominate later writing.

The broader intent is a workflow that can be used beyond the original paper. Which elements should be general, field-specific, manuscript-specific, or task-specific remains to be decided.

## What the archive currently suggests

An initial review of the archived Markdown files identified possible contributors to the reported failures:

- General guidance, manuscript state, paragraph-specific corrections, and review history are mixed across the instruction set.
- Extensive procedural requirements and repeated self-evaluation may give an appearance of verification without reliably detecting defects.
- Intermediate plans and statements may preserve weak choices when later revision is constrained to minimal changes.
- The instructions describe many errors to avoid but give less concrete guidance on producing excellent prose.

These are working hypotheses from an initial review, not established explanations. The original writing-guide PDFs and paired examples of tasks, conversations, and resulting drafts have not yet been assessed.

The archive also contains principles worth examining further, including source verification, evidence-matched claims, paragraph-level argument, and preservation of author decisions. Their presence does not establish that the old workflow successfully implemented them.

## Current scope and open questions

The current task is to establish a shared understanding of the project. Development steps are deferred at the user's request. No replacement workflow, evaluation method, instruction architecture, or implementation has been agreed.

Open questions include the intended range of academic fields and document types, the balance between author interaction and autonomous work, how project knowledge should persist, and how writing quality and reliability should be assessed. The reasons for the reported quality difference between the earlier workflow and ChatGPT in chat mode also remain unresolved.
