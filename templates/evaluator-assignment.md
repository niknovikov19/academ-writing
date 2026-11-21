# Evaluator assignment

Assess the fixed candidate using the selected profile and the original writing task below. Identify any required repairs and return a review.

Materials folder: <absolute manuscript-materials folder>.

Workflow folder: <absolute shared workflow folder>.

Work folder: <absolute generated task folder>.

## Text to assess

Candidate: <clear title, file and location on separate lines>.

Development level: <level and view>.

## Original writing task — reference for assessment

> <Verbatim original writing request, quoted.>

Origin: <exact file path or identified author message; provenance only, not an additional reading assignment>.

<Include a later author direction only if it changes this assessment. Quote it separately and identify its origin. Omit approval history, model settings, orchestration and trial limits. Do not paste an entire directions file.>

## Evaluation

Evaluation profile: <ID, version and shared-file path for the configured reusable criteria; do not copy or invent criteria>.

Comparison source: <designated file and location; state whether it is used to check preservation, attribute changes or answer a separately requested comparison>.

<State the applicable checks and task-specific scope, grounded in the author request. For example: "Check preservation of scientific claims, qualifications, paragraph grouping and development level against the comparison source and supplied context." Describe permitted writer changes as permissions, not evaluator editing actions.>

Score the current text under the selected profile. Describe supported improvements or regressions separately from criterion scores in `completion_note`, naming the comparison source. A difference from the comparison is not required for a satisfactory score.

Scientific evidence scope: <preservation against the designated original and supplied context; verification against named primary-source passages; or both. State what this review can and cannot establish. Do not infer a full scientific audit from a preservation task.>

## Return

Review file: <unused Work-relative path>.

Use review format 0.3 in the linked review skeleton and Review field contract. Each `sources_used` entry contains only `source_id`, using the IDs below. Return the review path and consequential limitations to the main agent.

## Instructions and permitted sources

<Use paths relative to the declared folders without parent-directory traversal. An existing fixed candidate outside these folders may be identified by its exact absolute file path; do not copy it just to fit the layout. Do not add a Workspace root solely for request provenance.>

### Shared instructions

Read the listed shared instructions in full, except the Review field contract. Read only its Review section, from the heading through the end of the file.

<Link the evaluator procedure, development levels, assignment boundaries, evaluator source policy, review skeleton (templates/review.json), Review field contract (templates/README.md#review), selected profile, shared scoring scale and evaluation-profile README. List every linked writing unit required by that profile. Use clear titles alongside source IDs. If another file has a narrower reading boundary, name it as an exception too and specify the permitted span.>

### Manuscript and local context

<List necessary context individually. Identify source IDs and permissions for the candidate and comparison original already named above without repeating their paths. Register the candidate under its candidate ID. Define each ID once with one file path and one reading boundary. Give other entries a source ID, title, named-root path and permitted span, or say whole file. Identify annotations separately. Include relevant source limitations briefly.>

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

<review_id, task_id, candidate_id, candidate_sha256_lf, context_id, profile.id, profile.version and evaluator_id; supplied by main, not inferred. Put these return fields after the reading list so they do not interrupt the task.>
