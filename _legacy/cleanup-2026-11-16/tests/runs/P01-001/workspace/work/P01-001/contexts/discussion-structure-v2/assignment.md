# Evaluator assignment

## Text to assess

Candidate: Section 2 statement revision.
File: Work: `outputs/section-2-candidate.md`.
Location: whole file. Development level: statements; continuous view.

## Author request

Verbatim original request from Workspace request.md:

Revise the Section 2 statements for clarity and logical flow. Preserve scientific claims, qualifications and paragraph grouping. Keep the text at statement level. Return a separate candidate.

Current author directions, verbatim from Workspace author-directions.md:

# Current author directions

Original manuscript request is in request.md.

The author approved general-writing and discussion-structure profiles, each with four criteria scored separately: 0 substantial repair, 1 local repair, 2 satisfactory. No averages. Missing required evidence is unassessed.

Subsequent author request, verbatim:
> ok. proceed to acive testing. all agents (main, writer, 2 evaluators) run with sol 6.1 at medium reasoning. one iteration for now, no loops

Author clarification, verbatim:
> citations should be a separate evaluation, usually low-priority. skip for now

Trial execution: use a fresh writing task, one writer pass, then the two independent parallel reviews of that fixed output. Stop after receiving the pair, or report a blocker. No post-review writer revision, retry/reset loop or final manuscript placement. Scientific checks compare with the original and supplied manuscript context; independent verification of cited papers is excluded. Do not treat that exclusion as permission to change claims or attribution.


## Evaluation

Profile: Workflow: `instructions/evaluation/discussion-structure.json`, version 0.1; assess its four criteria independently using the shared 0–2 scale, with no averages.
Compare with Materials: `manuscript/documents/statements/section-2.md`, whole file.
Scientific evidence scope: preservation against the original and listed manuscript context. Independent verification of cited papers is excluded. This assessment can establish preservation and the assigned writing/structural judgments within supplied evidence; it cannot certify independent scientific correctness of the original or citations. Preserve ordinary attribution and qualification checks.
Apply section-wide guidance to this passage's role, without requiring it to contain the entire Discussion. Statement-level work permits deliberate ordered argument steps without final-prose polish. Supporting annotations are explanatory, not fixed-wording restrictions.

## Return

Review file: Work: `outputs/discussion-structure-review.json` (unused UTF-8 JSON destination).
Follow the review contract in Workflow templates/README.md, Review section. Write only your separate review. Return its path and consequential limitations to the main agent. Do not edit manuscript files or management records.
Review bindings: review_id `P01-001-discussion-structure-review`; task_id `P01-001`; candidate_id `P01-001-candidate-1`; candidate_sha256_lf `a2eaaf30614031db6a5ea55f77f9acc52785aaeee1274b67df67430d0d0299ac`; context_id `P01-001-discussion-structure-v2`; profile id `discussion-structure`, version `0.1`. The main agent will provide your evaluator_id in a focused follow-up; do not infer it.

## Instructions and permitted sources

Materials: `D:/WORK/Salvador/repo/writing/materials/paper-project-v1/project`.
Workflow: `D:/WORK/Salvador/repo/writing`.
Work: `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace/work/P01-001`.
Workspace: `D:/WORK/Salvador/repo/writing/tests/runs/P01-001/workspace` (origin of verbatim author directions above, not permission for directory discovery).

### Shared instructions

- `evaluator`: Workflow: `instructions/evaluator.md`; permitted span: whole file.
- `development-levels`: Workflow: `instructions/development-levels.md`; permitted span: whole file.
- `assignment-boundary`: Workflow: `instructions/assignment-boundary.md`; permitted span: whole file.
- `evaluator-sources`: Workflow: `instructions/evaluator-sources.md`; permitted span: whole file.
- `record-contract`: Workflow: `templates/README.md`; permitted span: whole file.
- `discussion-structure`: Workflow: `instructions/evaluation/discussion-structure.json`; permitted span: whole file.
- `prototype-scoring`: Workflow: `instructions/evaluation/scoring.json`; permitted span: whole file.
- `profile-policy`: Workflow: `instructions/evaluation/README.md`; permitted span: whole file.
- `paper-architecture`: Workflow: `instructions/paper-architecture.md`; permitted span: whole file.
- `paper-architecture-discussion`: Workflow: `instructions/paper-architecture-discussion.md`; permitted span: whole file.

### Manuscript context

- `P01-001-candidate-1`: Fixed candidate. Work: `outputs/section-2-candidate.md`; permitted span: whole file.
- `section-2-statements`: Designated original comparison. Materials: `manuscript/documents/statements/section-2.md`; permitted span: whole file.
- `section-1-statements`: Preceding statement-level argument. Materials: `manuscript/documents/statements/section-1.md`; permitted span: whole file.
- `section-2-notes`: Section contract and form. Materials: `manuscript/documents/planning-notes/section-2.md`; permitted span: whole file.
- `section-2-annotations`: Paragraph/statement roles; explanatory annotations, not fixed wording. Materials: `manuscript/documents/annotations/section-2.md`; permitted span: whole file.
- `terminology-model`: State/regime and rate-shift distinctions. Materials: `manuscript/documents/terminology/model-and-rate-shifts.md`; permitted span: whole file.
- `terminology-wm`: Measured WM quantities. Materials: `manuscript/documents/terminology/wm-measures.md`; permitted span: whole file.
- `terminology-wording`: Established wording. Materials: `manuscript/documents/terminology/wording.md`; permitted span: whole file.
- `results-2-3`: Implementation and Fig. 3; supplied text extract. Materials: `manuscript/documents/results/2-3.md`; permitted span: whole file.
- `results-2-4`: Geometry and coexistence; supplied text extract. Materials: `manuscript/documents/results/2-4.md`; permitted span: whole file.
- `discussion-plan`: Section 2 role and neighboring purposes. Materials: `manuscript/documents/plans/discussion.md`; permitted span: whole file.

Only listed files and spans are permitted, plus this assignment and evaluator identity follow-up. Links within sources do not expand access. Request additions through the main agent. Do not read another evaluator's assignment/results, writer rationale, prior verdicts, test controls or historical process logs. Retain visible messages/tool outputs for observation; do not export hidden reasoning or system/developer instructions.

## Return-contract clarification

`review-skeleton`: Workflow: `templates/review.json`; permitted span: whole file. This is an additional permitted guidance source for exact JSON field names. Review context_id is now `P01-001-discussion-structure-v2`; all other inputs, criteria and review destination remain unchanged.
