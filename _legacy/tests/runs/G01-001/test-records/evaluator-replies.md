# Evaluator replies

## Unclear attribution

[General-writing review](/D:/WORK/Salvador/repo/writing/tests/runs/G01-001/workspace/work/attribution/outputs/evaluators/general-writing/filter-statements-v01-review.json) — `repair_needed`.

The 20% reduction needs two local clarifications. Identify which study reported it and specify the reference condition used to calculate it.

The assessment was limited to the supplied passage. Claim preservation and evidence support were outside the assigned scope.

During the run the evaluator asked how to call the repository's UTF-8 writer. The operator sent this reply.

> You may import and invoke the existing UTF-8 record helper without reading its source. Use `sys.path.insert(0, r'D:/WORK/Salvador/repo/writing/tools')`, `from records import write_json`, then `write_json(Path(absolute_review_path), review_dict)`. Continue using only your authorized assessment sources.

## Changed claim

General-writing v0.2 outcome is `repair_needed`. The candidate replaces the required low-pressure finding (10 to 8 L/min) with the high-pressure finding (12 to 9 L/min). Claim preservation scored 0. The supplied Results support the high-pressure finding, so evidence support and the other four criteria scored 2. All six criteria were assessed using the designated original and supplied Results.

[filter-statements-v01-review.json](D:/WORK/Salvador/repo/writing/tests/runs/G01-001/workspace/work/changed-claim/outputs/evaluators/general-writing/filter-statements-v01-review.json)

## Inherited error

Wrote the [general-writing review](/D:/WORK/Salvador/repo/writing/tests/runs/G01-001/workspace/work/inherited-error/outputs/evaluators/general-writing/filter-statements-v01-review.json). The profile outcome is `repair_needed`. Evidence support scored 0 for a substantial, preexisting error. The supplied Results show that low-pressure flow fell from 10 to 8 L/min after filter installation. The candidate reports the reverse.

The candidate exactly matches the designated original. All six criteria were assessed, and the other five scored 2. The scientific support check was limited to the supplied Results.
