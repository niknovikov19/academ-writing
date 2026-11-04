# Generated writer brief

Do not fill this file by hand. Populate [writer-assignment.json](writer-assignment.json), then run:

```powershell
python tools/assignment.py build tasks/<task>/contexts/<context>/writer-assignment.json --workspace .
python tools/assignment.py check tasks/<task>/contexts/<context>/writer-assignment.json --workspace .
```

The tool generates assignment.md beside the record. It renders six parts: work/level, target, plain editing boundaries, links grouped by origin, expected output/destination, and issues (explicitly "None" when empty). Paths in the record are relative to the supplied workspace root; generated Markdown links are relative to the brief.

Keep hashes, technical anchors, internal IDs, test status, and management reasoning in the task/context/preparation records. Local conversation notes are separate from shared instructions and manuscript context. Link shared instructions and annotations; do not paste their content here.

This generator is for writer assignments. Evaluator briefs still require a fixed candidate, an applicable profile, and an explicit allowed-source set; they do not use the writer's broader reading policy.
