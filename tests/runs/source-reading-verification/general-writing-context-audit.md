# Section 5 General Writing evaluator context audit

The Section 5 General Writing evaluator received **one Markdown assignment and the text of all 23 sources registered for it**. I checked the evaluator’s tool outputs against the saved reading permissions. The reader returned every assigned line, including the continuation chunks. The inventory below reflects what reached the evaluator. The reasons describe each source’s assigned role, with examples of actual use where the review shows it. [Saved context](workspace/section-5-statements-evaluation/contexts/evaluation-01-general-writing/context.json#L180) · [Evaluator trace](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:41)

## How it reached the evaluator

1. **At launch**, the evaluator received the repository’s `AGENTS.md` guidance and workspace information in the session, alongside the standard runtime and tool instructions. The main agent’s launch message directed it to its assignment, and a separate message supplied its evaluator ID. The evaluator opened `assignment.md` directly with PowerShell `Get-Content`. That file supplied the target, development level, evidence instructions, source list, review identifiers, and return path. [Launch record](workspace/section-5-statements-evaluation/evaluation-01-prepared.json#L36) · [Direct read in trace](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:16)
2. **For source text**, it ran `read_evaluation_source.py` once per source ID, in two batches. The script opened the sibling `context.json` internally, looked up the ID, checked the file hash, and returned the allowed lines as numbered text. The main agent had used `prepare_evaluation.py` to create both files from the round input. [Round input](workspace/section-5-statements-evaluation/evaluation-01-input.json) · [Assignment generator](../../../tools/prepare_evaluation.py#L230) · [Source reader](../../../tools/read_evaluation_source.py#L32)
3. **For longer excerpts**, it followed the reader’s `--offset` commands. The annotations and loading results took two chunks each, and the model and retention results took three. It also reprinted the fidelity/protection results and literature notes from the tool cache. Those two replays added no new source text. [First manuscript batch](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:88) · [Cache replay and continuations](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:90)

## Instructions it fetched

The script returned 11 whole files and one excerpt. These are the line numbers from the live run. [Guidance output](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:41)

| Source ID | Text returned | Why it was fetched |
|---|---|---|
| `evaluator-procedure` | `evaluator.md`, 1–52 | Procedure for applying criteria, handling gaps, and returning findings. |
| `evaluator-sources` | `evaluator-sources.md`, 1–9 | Rules for using permitted sources and requesting more evidence. |
| `development-levels` | `development-levels.md`, 1–18 | Defines what a statement plan must make explicit and what can wait for prose. |
| `assignment-boundary` | `assignment-boundary.md`, 1–11 | Governs the evaluator’s role, scope, and permitted actions. |
| `review-skeleton` | `templates/review.json`, 1–18 | Supplies the JSON structure for the return. |
| `review-contract` | `templates/README.md`, 162–173 | Supplies the review field requirements, starting at `## Review`. |
| `general-writing` | `general-writing.json` v0.7, 1–158 | Supplies the nine criteria, questions, and `rule_sections`. |
| `writing-review-scoring` | `scoring.json` v0.2, 1–11 | Supplies the 0–2 scale and repair thresholds. |
| `writing-priorities` | `priorities.md` v0.1, 1–5 | Supplies the shared priorities for judging writing issues. |
| `writing-meaning` | `meaning.md` v0.3, 1–24 | Supplies rules for scientific scope, attribution, and comparisons. |
| `writing-flow` | `flow.md` v0.3, 1–26 | Supplies rules for reader preparation, logical connections, and references. |
| `writing-expression` | `expression.md` v0.3, 1–39 | Supplies rules for attachment, emphasis, parallelism, terminology, concision, and rhythm. |

The run confirms how `rule_sections` worked. The script returned the entire General Writing profile and the entire expression guide. For `writing-expression#parallelism-and-sentence-load`, the evaluator had both the reference in the profile and the guide text under the heading at line 19. The final review flagged the closing list for uneven parallelism under G2c. [Profile and guide in tool output](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:41) · [Parallel syntax assessment](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md#parallel-syntax-g2c)

## Manuscript material it fetched

All 11 entries came through the same reader. Several entries selected distinct passages from the same file. [Assigned passages](workspace/section-5-statements-evaluation/contexts/evaluation-01-general-writing/assignment.md#manuscript-and-local-context) · [Manuscript tool output](/C:/Users/aleks/.codex/sessions/2026/11/24/rollout-2026-11-24T23-08-11-01a210e3-bd97-7070-91db-fd0dcc245ec7.jsonl:88)

| Source ID | Text returned | Why it was fetched |
|---|---|---|
| `section-5-statements-evaluation-shared` | Section 5 plan, 11–49 | The text under review. It includes both 5.1 and 5.2 and all four paragraph blocks. |
| `section-purpose` | Same plan, line 9 | Gives the section’s intended synthesis and the gamma-amplitude boundary. The review cited it when flagging the broad section heading. |
| `section-5-annotations` | Same plan, 56–58, 61, 63, 65, 67, 69, 73–75, 78, 80, 82, 84, 86, 88, 92–94, 97, 99, 101, 103, 107–109, 112, 114, 116, 118 | Gives paragraph purposes and support notes. The review used them to interpret the prior-work comparisons and the intended scope of the model result. |
| `model-terminology` | `main_terminology.md`, 47–120 | Defines model-specific fidelity, loading, and protection terms for the claim checks. |
| `section-3-loading` | Section 3 statement plan, 17–34 | Provides the earlier loading argument and context for the proposed protection effect. |
| `section-4-context` | Section 4 statement plan, 11–45 | Provides the preceding argument and transition. The review cited it to establish that the synthesis concerns a *change* in firing-rate separation. |
| `results-harmonic-balance` | Results extract, 24–44 | Supplies the framework, validation, and state-geometry background for the closing synthesis. |
| `results-model-and-retention` | Results extract, 111–196 | Supplies baseline model behavior, retention, and switching. The review cited it to distinguish the selected circuit, the reduced-input variant, and the unforced rate difference. |
| `results-loading` | Results extract, 197–234 and 248 | Supplies the tonic-offset and brief-stimulus results behind the loading-threshold claims. |
| `results-fidelity-and-protection` | Results extract, 235–244 and 253–260 | Supplies the joint comparison, amplitude boundary, and competition hypothesis. The review cited it when qualifying the inverse relationship. |
| `local-literature-notes` | Derived Discussion extract, 1510, 1526–1527, 1543 | Supplies local accounts of the Zhang and Lewis-Peacock, van Ede, and de Vries comparisons. The review used them to check how the plan characterized the prior work. |

All 11 manuscript sources appear in `sources_used`. Four served as background reads in the saved review and have no finding-level citation: model terminology, Section 3, harmonic balance, and loading results. [Findings and source list](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md#findings)

## How the scope shaped the review

- **The target boundary controlled what could receive findings.** The assignment said to include `## Continuous view` and stop before `## Annotated view`. The reader returned lines 11–49 for that target. The contract, selected annotations, neighboring sections, and extracts served as evidence. All five findings identify locations inside the target. [Assignment scope](workspace/section-5-statements-evaluation/contexts/evaluation-01-general-writing/assignment.md#text-to-assess) · [Findings](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md#findings)
- **The development level set what counted as a defect.** At statement level, scope, attribution, qualifications, and argument links still matter. For example, the evaluator flagged the ambiguous coexistence qualifier and the closing list’s shift from a change in firing-rate separation to the baseline quantity itself. With no assigned preservation comparison, it marked G1b inapplicable. [Criterion assessments](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md#criterion-assessments)
- **The evidence boundary determined what could be scored.** The local notes supported the behavioral comparison but gave no experiment count. The evaluator requested that detail through the main agent, whose local search did not yield a confirming source. The evaluator received a follow-up instruction to proceed within the existing scope, left evidence support (G1c) unassessed, and returned `insufficient_context` with seven criteria scored. Independent citation verification was outside the assignment. [Execution note](workspace/section-5-statements-evaluation/evaluation-execution.md#round-1) · [Recorded evidence gap](workspace/section-5-statements-evaluation/outputs/evaluators/general-writing/section-5-statements-evaluation-shared-statements-e01-review.md#unavailable-evidence)
