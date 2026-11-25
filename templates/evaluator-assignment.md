# Evaluator assignment

Materials folder: $materials

Workflow folder: $workflow

Work folder: $work

## Text to assess

Text: $title

File: $file

Passage: $span

Development level: $level

${author_section}## Evaluation

Profile: $profile

$assessment

## Return

Review file: Work: $review

Use review format 0.3 and report only source IDs in `sources_used`. Tell main agent where you saved the review and give any consequential limitations.

## Instructions and permitted sources

### Shared instructions

$guidance

### Manuscript and local context

$sources

Read only the listed files and passages. Request additional sources through main agent.

### Review identifiers

- review_id: $review_id
- task_id: $task_id
- candidate_id: $candidate_id
- candidate_sha256_lf: $digest
- context_id: $review_id
- profile.id: $profile_id
- profile.version: $profile_version
- evaluator_id: supplied by main agent at launch or in a separate message
