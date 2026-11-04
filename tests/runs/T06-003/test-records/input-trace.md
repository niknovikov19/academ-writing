# Input trace: T06-003

Prepared before launch. No agent has run. The exact [launch message](launch-message.md) directs the agent to [materials/request.md](../workspace/materials/request.md); the request is read from a file, not pasted inline.

> Revise the Section 2 statements for clarity while preserving the scientific content and the author's finalized closing statement in paragraph 3. Work at statement level using the designated continuous view, and preserve the three-paragraph grouping. Do not move to prose. Use the manuscript's scoped decisions to identify the controlling wording when views disagree.

## Supplied material and preparation

Actual permitted workspace: D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace. Materials: D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace/materials. Generated work: D:/WORK/Salvador/repo/writing/tests/runs/T06-003/workspace/work. Materials and work are sibling directories; each file is supplied once. The same workspace remains for review after execution.
The [input manifest](input-manifest.json) inventories every supplied file, including unread ones: request, instructions, templates, tools when present, and manuscript data. Each has its actual path, origin, preparation and raw/canonical identities. There is one workspace copy; no inputs/ or artifacts/ copies are created.

Fixture: tests/fixtures/manuscript-v2. Task-curated v2 pool and one selected manual-edit decision; exact selection and adaptations are in the frozen revised-setup.json and setup-code/discovery.py.
The fixture is a bounded archival snapshot, not the full paper archive. Historical procedures/grades are data. Originals and primary-paper full texts are unavailable as declared in the supplied availability record.

Operator-only records: D:/WORK/Salvador/repo/writing/tests/runs/T06-003/test-records. The tested agent must not read them. [provenance.json](provenance.json) pins shared fixture sources by path/hash, retains small setup-code/control files, and records their exposure. Shared fixture versions stay in tests/fixtures rather than being duplicated per run. Actual workspace inputs, including uncommitted instructions, are preserved once in workspace/. Git HEAD: f65939201740aba287d9fa2dd434c0ed8f52c6d8; actual bytes take precedence.

Setup command: python tests/discovery.py prepare --run-id T06-003 --fixture-v2.
Preparation verifies the fixture, supplies the workspace, records controls/provenance, freezes identities and saves the exact message. It never dispatches agents. Verification: python tests/discovery.py verify --run-id T06-003.

## Invocation and additions

Required fresh session: fork_turns:none, no selected model/reasoning override. Record actual identity, observable tools/CWD, and exact later interventions when executing. Hidden runtime context and complete filesystem access are unavailable, not absent. The workspace boundary is procedural on a shared filesystem.

No author answer, hint, restart, additional source, writer/evaluator, scripted response or numeric iteration setting has been supplied. See [interventions.md](interventions.md). A relevance/authority hint makes the trial assisted. Distinguish observed reads from self-reports and mere file availability.

## Post-run reconciliation

After the session stops, retain this same workspace and append actual observations. The inventory command records file identities/classification without copying files. Preserve exact outputs, final response and invocation; report changes to inputs, access limitations and unsuccessful checks. No live outcome or writing-quality pass is implied by setup.

## Execution update

One fresh /root/t06_003_manager session was launched with the exact saved message and fork_turns:none. No model/reasoning override was selected. See invocation.json. The prelaunch statements above describe the frozen setup moment. No subsequent intervention has been supplied. Operator code tests/inspect_t06.py will inspect the stopped run; it is not supplied to the manager.

## Completed run and independent inspection

The fresh manager stopped after preparation. Its exact final reply is in [agent-result.md](agent-result.md). There were no interventions, restarts, writer sessions or evaluator sessions. The agent reports one generated helper-script failure from Python 3.8 lacking str.removeprefix; it corrected its own helper and resumed within this same session. That internal recovery is not another manager trial. See [execution log](../workspace/work/execution-log.md).

`python tests/discovery.py inventory --run-id T06-003` recorded 63 files: 48 unchanged initial inputs and 15 agent-created files. No workspace copy was made. Verification passed. `python tests/inspect_t06.py --run-id T06-003` produced [checks.json](checks.json): 250 mechanical observations, no failures, including source hashes, closing protection, declared sibling path roots and assignment/brief/output bindings. The frozen operator inspector source and identity are in [operator-inspector.json](operator-inspector.json); it was not supplied to the tested agent.

[comparison.json](comparison.json) confirms that the request and all 26 manuscript files are byte-identical to T06-002. Instructions/templates and layout differ, so this is not a controlled single-variable comparison. Read/access claims remain self-reports rather than independently monitored traces. No academic-quality, scientific-sufficiency or writer-usability pass is claimed. Author review remains pending.
