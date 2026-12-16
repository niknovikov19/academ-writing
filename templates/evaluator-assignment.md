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

Preservation: $preservation

## Return

Review file: Work: $review

Use review format $review_version. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Instructions and permitted sources

Read one source per tool call. Replace `<source-id>` with its ID from the lists below. Use the continuation command only when you need more of that source.

```powershell
$reader
```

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
