# Combined review of v00 and v01

The First Repair test changed only Section 3.1, paragraph 1, statement 3. The Re-evaluation test independently assessed the full checked revision. [Full v00, findings, writer direction, and v01](../shared-ruleset-first-repair/workspace/section-3-1-first-repair/combined-review.md) · [Full v01 review](workspace/section-3-1-re-evaluation/outputs/evaluators/flow-and-expression/section-3-1-first-repair-v01-statements-e01-review.md)

## Repair of the tonic-offset rationale

**v00** · “We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.”

**Baseline F3** · The argument skipped how activity reaches the active regime during the pulse and how it can persist after the pulse ends. The writer was asked to make those steps explicit while preserving the distinction from the brief-stimulus simulations. [Finding and writer direction](../shared-ruleset-first-repair/workspace/section-3-1-first-repair/combined-review.md#f3)

**v01** · “We used the tonic offset at which the background regime disappears as a proxy for the loading threshold. A pulse above that offset eliminates the background regime and, if it lasts long enough, allows activity to settle into the active regime. Activity can then persist there after the pulse ends and bistability returns.” [Checked revision](inputs/v01.md#L7)

**Fresh review** · The missing premise from baseline F3 did not recur. The fresh review raised a separate concern at the transition into this statement. It asks for a clearer connection between the preceding statement's “additional excitation” and the tonic offset. Both terms were present in `v00`. [v01 F1](workspace/section-3-1-re-evaluation/outputs/evaluators/flow-and-expression/section-3-1-first-repair-v01-statements-e01-review.md#f1)

## Findings across both reviews

| Concern | Baseline | Re-evaluation |
| --- | --- | --- |
| P1 statements 2–3. Additional excitation and the tonic offset | | F1 flags the implicit connection. |
| P1 statement 3. Reaching the active regime and persistence after the pulse | F3 | The revision states both steps. The finding did not recur. |
| P1 statements 3–4. Transition from proxy to brief simulations | F2 | F2 identifies the same transition and also asks for the unforced control comparisons. |
| P2 statement 1. Focus shifts to recordings | F1 | The wording is unchanged. The finding did not recur. |
| P2 statements 2–3. Competitive protection | F4 | F3 again identifies the missing premise about how recruitment of a competitor disrupts the stored representation. |
| P2 statement 5. Model result and functional interpretation | F5 | The wording is unchanged. The finding did not recur. |

The two reviews both recorded `repair_needed` and gave G1a 1, G1b 2, G2a 1, and G2b 1. The finding count went from five to three. The unchanged wording at two previously flagged locations shows that the independent reviews differed in which problems they surfaced. [Baseline review](../shared-ruleset-baseline-evaluation/workspace/section-3-1-statements/outputs/evaluators/flow-and-expression/section-3-1-statements-original-statements-e01-review.md) · [Re-evaluation review](workspace/section-3-1-re-evaluation/outputs/evaluators/flow-and-expression/section-3-1-first-repair-v01-statements-e01-review.md)
