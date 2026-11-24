# Evaluator assignment

Materials folder: <absolute manuscript-materials folder>.

Workflow folder: <absolute shared workflow folder>.

Work folder: <generated task folder, relative to the working workspace>.

## Text to assess

Text: <clear title>.

File: <named-root path>.

Passage to assess: <view and exact passage boundaries>.

Development level: <level and view>.

## Author directions — reference for assessment

<Omit this section when no author direction needs to be quoted for assessment.>

> <Quote author directions only where they add an assessment requirement or their wording matters.>

Origin: <exact file path or identified author message; provenance only, not an additional reading assignment>.

<Include later directions only when they change this assessment. Give their origin. Keep repair limits, approval history, model settings, and dispatch details in main-agent records.>

## Evaluation

Evaluation profile: <profile title and source ID from Shared instructions.>

Surrounding text: <if applicable, name the permitted range and its view separately from the assessment target. For an assembled Continuous view, use the label Current section and give its path and permitted span. Read it in order and assess the named paragraph in place.>

Original for comparison: <when applicable, name the original file, passage and reason for comparison. Omit this line when no comparison is needed.>.

<Add only requirements specific to this assessment that the target, level, profile and evidence scope do not already convey. List relevant surrounding text and any stated Discussion purpose under Manuscript and local context.>

Scientific evidence scope: <state whether preservation against the designated original is required and whether support against supplied manuscript evidence is required. Identify the claims and evidence in scope.>

## Return

Review file: <unused Work-relative path>.

Use review format 0.3 in the linked review skeleton and Review field contract. Each `sources_used` entry contains only `source_id`, using the IDs below. Return the review path and consequential limitations to the main agent.

## Instructions and permitted sources

<Use plain paths relative to their named folders, such as `Materials: work_notes/section-4.md`. Do not format named-root paths as Markdown links. Check each path and reading span against the source and the prepared context record. An existing fixed candidate outside these folders may be identified by its exact absolute file path; do not copy it just to fit the layout. Do not add a Workspace root solely for request provenance.>

### Shared instructions

Read the listed shared instructions in full, except the Review field contract. Read only its Review section, from the heading through the end of the file.

<List the evaluator procedure, development levels, assignment boundaries, evaluator source policy, review skeleton (templates/review.json), Review field contract (templates/README.md#review), selected profile, and shared scoring scale. List each shared guide named by the profile. Use clear titles alongside source IDs. If another file has a narrower reading boundary, name it as an exception too and specify the permitted span.>

### Manuscript and local context

<List necessary context individually. Identify source IDs and permissions for the candidate, surrounding text, and comparison original already named above without repeating their paths. Register the candidate under its candidate ID. Define each ID once with one file path and one reading boundary. Give other entries a source ID, title, named-root path and permitted span, or say whole file. For a continuous passage, give the start and stop headings or labels and say which are included. List scattered annotations in a separate entry with exact lines or line ranges. Add only a needed locator or source limitation. Leave interpretation and criterion judgments to evaluator.>

Only these listed files and spans are permitted. Links within a source do not expand permission. Request additional sources through the main agent. Do not read prior verdicts, writer rationale, test controls or historical process logs.

### Review identifiers

<review_id, task_id, candidate_id, candidate_sha256_lf, context_id, profile.id, profile.version and evaluator_id; supplied by main, not inferred. Put these return fields after the reading list so they do not interrupt the task.>
