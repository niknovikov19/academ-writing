# Input trace: T27-001

Prepared before launch. No agent has run. The exact [launch message](launch-message.md) directs the agent to [materials/request.md](../workspace/materials/request.md); the request is read from a file, not pasted inline.

> Revise the Section 2 statements for clarity while preserving the scientific content and the author's finalized closing statement in paragraph 3. Work at statement level using the designated continuous view, and preserve the three-paragraph grouping. Do not move to prose. Use the manuscript's scoped decisions to identify the controlling wording when views disagree.

## Supplied material and preparation

Actual permitted workspace: D:/WORK/Salvador/repo/writing/tests/runs/T27-001/workspace. Materials: D:/WORK/Salvador/repo/writing/tests/runs/T27-001/workspace/materials. Main-agent tools: D:/WORK/Salvador/repo/writing/tests/runs/T27-001/workspace/tools. Generated work: D:/WORK/Salvador/repo/writing/tests/runs/T27-001/workspace/work. Materials, tools and work are sibling directories; each file is supplied once. Tools are frozen inputs for the main agent, not writer reading. The same workspace remains for review after execution.
The [input manifest](input-manifest.json) inventories every supplied file, including unread ones: request, instructions, templates, tools when present, and manuscript data. Each has its actual path, origin, preparation and raw/canonical identities. There is one workspace copy; no inputs/ or artifacts/ copies are created.

Fixture: tests/fixtures/manuscript-v2. Complete general manuscript fixture; no task-specific source/decision shortlist.
The fixture is a bounded archival snapshot, not the full paper archive. Historical procedures/grades are data. Originals and primary-paper full texts are unavailable as declared in the supplied availability record.

Operator-only records: D:/WORK/Salvador/repo/writing/tests/runs/T27-001/test-records. The tested agent must not read them. [provenance.json](provenance.json) pins shared fixture sources by path/hash, retains small setup-code/control files, and records their exposure. Shared fixture versions stay in tests/fixtures rather than being duplicated per run. Actual workspace inputs, including uncommitted instructions, are preserved once in workspace/. Git HEAD: 290b13f145c9dd1d102b59e87870a2a6ffa01a09; actual bytes take precedence.

Setup command: python tests/discovery.py prepare --run-id T27-001 --fixture-v2.
Preparation verifies the fixture, supplies the workspace, records controls/provenance, freezes identities and saves the exact message. It never dispatches agents. Verification: python tests/discovery.py verify --run-id T27-001.

## Invocation and additions

Required fresh session: fork_turns:none, no selected model/reasoning override. Record actual identity, observable tools/CWD, and exact later interventions when executing. Hidden runtime context and complete filesystem access are unavailable, not absent. The workspace boundary is procedural on a shared filesystem.

No author answer, hint, restart, additional source, writer/evaluator, scripted response or numeric iteration setting has been supplied. See [interventions.md](interventions.md). A relevance/authority hint makes the trial assisted. Distinguish observed reads from self-reports and mere file availability.

## Post-run reconciliation

After the session stops, retain this same workspace and append actual observations. The inventory command records file identities/classification without copying files. Preserve exact outputs, final response and invocation; report changes to inputs, access limitations and unsuccessful checks. No live outcome or writing-quality pass is implied by setup.

## Actual launch

One fresh /root/t27_001_manager session launched with fork_turns:none and the exact saved launch including final newline, with no model/reasoning override. The operator-only assessment-plan.md was recorded before launch. No prior conversation, T06 output or review feedback was supplied. See invocation.json and interventions.md.

The operator inspector was frozen to setup-code/inspect_t06.py after launch and before output inspection; its identity/timing is in invocation.json. It was never supplied to the manager. The prelaunch assessment plan remained unchanged. An unprompted manager status message is retained in agent-updates.md; the operator sent no reply.

## Completion and independent inspection

The manager completed one session; exact final response is agent-result.md. No author question, follow-up or intervention occurred. Inventory retained 69 workspace files (56 unchanged supplied files and 13 generated outputs), creating no copies. Input/provenance verification passed. The manager self-reports one Python-version helper error (str.removesuffix), corrected within the same session; this is not a new live trial.

Operator checking had two unsuccessful invocations: running the frozen checker directly failed because it computes the repository root from its script location; running the repository checker then failed on the legacy expectations.json filename. The operator corrected only that control path to expectations-v2.json and ran the repository checker, byte-identical to setup-code/inspect_t06-corrected.py. Both original and corrected inspector copies are retained with timing/hashes in invocation.json. All 235 final observations passed. No manager output or supplied file was edited. Reports are operator-only.
