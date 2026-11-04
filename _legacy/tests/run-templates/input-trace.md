# Run input trace: <run ID>

Status: <planned / frozen before launch / completed / reconstructed retrospectively>
Case and stage: <IDs>; instructions baseline: <commit plus any uncommitted patch identity>

Store this file at test-records/input-trace.md within the [run layout](file-structure.md). Current T06/T27 setup supplies independent external Materials and Workflow roots; workspace/ contains request.md and generated work/ and is retained after the run. Utilities live under Workflow/tools/. Pin all local and external input identities in input-manifest.json; record outputs with a workspace inventory rather than copying the workspace. Shared fixture/manifests are referenced by path/hash; small setup-code/control records can be retained under test-records/. Historical layouts retain their actual supplied paths.

This trace records what was deliberately supplied or made available, not an assertion that every file was read. Store it outside the tested agent's permitted roots unless it is explicitly an input. Preserve the agent's exact messages, not a paraphrase of their intent.

## Exact request and launch

- Exact launch message: <link to preserved launch-message.md; include the complete tool message>
- Author request: <verbatim text and link to preserved request.md; if inline, identify its message>
- Passed inline versus read from files: <explicit distinction>
- Invocation: <agent task name/ID, inherited-history setting, explicit model/reasoning overrides or none; unavailable resolved values marked unavailable>
- Permitted workspace and shared Materials/Workflow roots, initial working directory if known, entry-point paths, and task Work/output path: <actual absolute paths and their repository-relative equivalents; identify operator-only manifests outside supplied roots>

## Everything else supplied or made available

| Input/category | Exact supplied path or message | Preserved content/version | Origin and purpose | Prepared for testing? How? | Exposure/read evidence |
| --- | --- | --- | --- | --- | --- |
| <instructions/templates> | <paths> | <commit/hash/snapshot> | <reusable workflow> | <copied/modified/unchanged> | <inline / available / observed read / self-reported read> |
| <manuscript index/current state/decisions> | <paths> | <identity> | <pre-existing project state or constructed fixture> | <filters, selections, summaries, annotations> | <exposure> |
| <documents/evidence/history> | <every path or file-level manifest link> | <identities> | <original paths/URLs> | <selected passages, mutations, omissions> | <exposure> |
| <configuration/role scripts/tools> | <paths/settings> | <identity> | <trial mechanics> | <explicit settings> | <exposure> |

The file-level `input-manifest.json` must inventory every supplied file, including files the agent did not read: actual supplied path, repository-relative path where possible, preserved or reconstructable content, origin, role, raw and/or clearly labeled canonical digest, preparation/transformations, and exposure. A directory path alone is not a complete inventory. Keep unavailable resources separate from readable inputs. Record task-selected filtering even when its output is called manuscript context.

## Preparation and isolation

<List exact setup commands or scripts/version/arguments; all generated/copied/test-specific data locations; fixture selection and transformation rules; synthetic decisions/annotations/mutations; broader data omitted; control-material locations and access boundary. Explain which tasks the fixture was prepared for. Label planned paths and missing hashes honestly; freeze actual identities before launch.>

## Runtime context and limitations

<State known runtime/tool/skill environment, inherited history, preloaded repository instructions if any, network/external-resource access, and access enforcement. System/platform content or resolved model settings that cannot be exported are unavailable, not absent. Do not claim a complete account of hidden runtime context or filesystem access.>

## Chronological additions after launch

| Sequence/time if known | Sender → recipient | Exact preserved message or supplied file | Changed permissions/data/configuration | Effect on interpretation |
| --- | --- | --- | --- | --- |
| <number> | <actor> | <verbatim content link> | <changes or none> | <independent baseline / assisted discovery / other> |

Include progress requests, feedback, clarifications, context additions, author decisions, and retries/restarts. Explicitly say none if there were none. Preserve outputs as outputs; if fed back into the tested agent, they also become inputs from that point onward.

## Post-run reconciliation

<Link source-read/tool evidence with its provenance: independently observed versus self-reported. Record accesses outside the declared set, missing trace evidence, and any difference between intended and actual supplied input. Freeze/preserve input evidence; never silently rewrite it to match a later run.>
