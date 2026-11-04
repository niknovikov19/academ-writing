# Operator verification commands

These checks did not launch agents or change manager artifacts.

Before launch:

- `python -m unittest discover -s tests -p 'test_*.py'`: 42 passed.
- `python tests/fixture_v2.py check`: 30 document units, 363,396 source characters; archive verification not requested.
- `python tests/discovery.py prepare --run-id T27-001 --fixture-v2`: 56 supplied files; no agent launched by setup.
- `python tests/discovery.py verify --run-id T27-001`: passed.

After manager completion:

1. `python tests/discovery.py inventory --run-id T27-001`: 69 files, no changed inputs, no workspace copies.
2. `python tests/discovery.py verify --run-id T27-001`: passed.
3. `python tests/runs/T27-001/test-records/setup-code/inspect_t06.py --run-id T27-001`: failed before inspection because the copied script infers repository root from its location. It attempted `test-records/tests/runs/T27-001/test-records/input-manifest.json`. The copy is retained as originally frozen.
4. `python tests/inspect_t06.py --run-id T27-001`: failed reading `control/expectations.json`; this v2 run retains `control/expectations-v2.json` instead. Corrected the operator script's filename only, retaining a separate corrected copy with identity in invocation.json.
5. `python tests/inspect_t06.py --run-id T27-001`: 235 observations passed, zero failures; checks.json retained.
6. `python tests/discovery.py verify --run-id T27-001`: passed again after operator reporting and documentation updates.

The original and corrected checker scripts are provenance copies; execute the repository command above because the script uses its repository location. The tested workspace stayed unchanged throughout these operator checks. There was one live main-agent session, no feedback, no writer/evaluator, and no live rerun.
