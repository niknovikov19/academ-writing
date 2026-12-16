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

Read [$guide_title](<$guide_path>) directly. Its source ID is `$profile_id` and its assigned version is `$profile_version`.

Assess these groups once each: $group_ids. Ask the same question for each group: “Does the text you are evaluating follow these instructions?”

Preservation: $preservation

## Return

Review file: Work: $review

Use review format $review_version. Save the JSON with the UTF-8 file editor. Give main agent the path, disposition, and any blocker that requires action.

## Workflow guidance

Open these files directly. Report each consulted file by its source ID.

$guidance

## Manuscript and local context

Use the command for one manuscript source per tool call. Replace `<source-id>` with an ID from the list below. Use the continuation command only when you need more of that source.

```powershell
$reader
```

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
