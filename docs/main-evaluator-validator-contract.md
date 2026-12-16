# Evaluation handoff and validation

## Prepare the handoff

The main agent binds a fixed candidate and the [shared Flow and expression ruleset](../instructions/writing/flow-and-expression.md). The writer and evaluator use the same guide path, version, and digest throughout the task.

The main agent saves a [round input](../templates/README.md#evaluation-round-input) with the candidate record, target boundary, and permitted evidence. The preparation tool creates one Markdown assignment and its sibling `context.json`. The assignment gives the evaluator these items.

| Item | What the evaluator receives |
| --- | --- |
| Target | Candidate, exact passage, development level, and view when relevant |
| Writing rules | Direct link to the pinned Markdown guide, its source ID and version, and the group IDs to assess |
| Workflow | Direct links to the evaluator procedure, source boundaries, scoring scale, review skeleton, and contract |
| Manuscript sources | Source IDs, exact reading boundaries, and the command that returns one permitted passage per call |
| Additional requirements | Relevant author directions and any assigned preservation comparison |
| Return | Unused review path, format version, and review identifiers |

The saved context binds guidance and manuscript source digests. `reading.direct_sources` lists guidance IDs. `reading.allowed_sources` lists manuscript IDs and inclusive line ranges. The manuscript reader resolves the ID in the assigned context, checks the source digest, and returns only the permitted numbered lines with a continuation when needed.

## Launch and assess

The main agent runs the preparation check, launches a fresh evaluator with the printed message, and sends the runtime evaluator ID. The evaluator opens the assignment and reads the guide and workflow files directly. It retrieves the candidate and any needed manuscript evidence through the assigned source command.

For each group, the evaluator asks “Does the text you are evaluating follow these instructions?” It applies the group's conditions at the requested level and scope. The largest supported repair determines the score. Evidence gaps and inapplicability have separate outcomes. See the [evaluator procedure](../instructions/workflow/evaluator.md) and [review format](../templates/README.md#review).

The evaluator saves the JSON review and returns its path, disposition, and any blocker. It reports the source IDs of the material it used. The review uses the existing `profile` field for the ruleset identity and the existing `criterion_id` fields for group IDs.

## Verify and record

The main agent saves the completion message and runs `evaluation_round.py receive`. The validator checks the candidate, evaluator, context and ruleset identities, required consulted source IDs, one coverage result per group, score and finding consistency, and evidence-gap status. It verifies the bound file digests. Source usage in JSON is the evaluator's report. A test that needs proof of actual reads checks the evaluator's tool trace against the assigned file paths and bounds.

The round tool saves a receipt and renders the Markdown review with the group titles from the guide. `finish` records the disposition and produces the author report with links and verbatim rationales for scores of 0 or 1. The main agent uses validated findings to prepare a scoped writer repair when authorized. A fresh evaluator assesses the next checked candidate.
