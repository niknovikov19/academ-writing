# Flow and expression

**Review** `evaluation-01-flow-and-expression-evidence`

**Reviewed file** `section-3-1/inputs/section-3-1-statements-v02.md`

**Reviewed passage**

Whole file.

**Outcome** Repair needed

## Criterion assessments

### Connect the next claim to the established context (G1a)

**Score** 1 / 2

The reference to curve shifts needs a clearer antecedent at the geometric explanation.

**Findings** F1

### Avoid unnecessary qualifications (G1b)

**Score** 1 / 2

The empirical comparison repeats an immediately adjacent qualification of the modeled loading effects.

**Findings** F2

### Connect each new step to the preceding argument (G2a)

**Score** 1 / 2

The brief-stimulus step needs an explicit connection to the scope of the tonic-offset proxy.

**Findings** F3

### Include the premise the conclusion depends on (G2b)

**Score** 1 / 2

The proxy-to-simulation inference and the proposed selective protection each leave a necessary premise implicit.

**Findings** F3, F4

## Findings

### F1

**Location** P1, statement 2, second sentence (line 6)

**Repair size** local · **Origin** uncertain

“These shifts in the time-averaged E/I curves” has no clear local antecedent.

The preceding sentence states how close the circuit is to the bifurcation under gamma and AB. It has yet to state how forcing shifts the curves. The demonstrative makes the reader infer the geometric cause while also tracking the change in proximity that it produces.

**Evidence**

**section-3-1-statements-v02** · P1, statements 1–2 (lines 5–6)

The opening establishes mean-rate shifts generally, then states the direction of the change in bifurcation proximity before referring to shifts in the curves.

**results-loading** · Fig. 7 phase-plane discussion (lines 222–226)

The intersection changes provide the geometric explanation for background-regime loss or preservation under forcing.

**flow-and-expression** · G1a

A new claim should connect to the point the reader is already following.

### F2

**Location** P2, statement 1 (line 13)

**Repair size** local · **Origin** uncertain

“with gamma facilitating loading and AB impeding it” repeats the loading directions from the immediately preceding statement.

P1 ends with “gamma-facilitated and AB-impeded loading,” and P2 already refers back to those opposite effects. Repeating the two directions in the intervening qualification delays the comparison with the recording results without narrowing its scope.

**Evidence**

**section-3-1-statements-v02** · P1, statement 5 and P2, statement 1 (lines 9 and 13)

The closing synthesis names both directions, and the opening of the next paragraph repeats both as a qualification of the immediately available model result.

**flow-and-expression** · G1b

Repeat qualifications only when the reader needs them to understand the claim or determine its scope.

### F3

**Location** P1, transition from statement 3 to statement 4 (lines 7–8)

**Repair size** local · **Origin** uncertain

“as predicted from the lower threshold” and “as predicted from the higher threshold” skip the inference from a long-pulse proxy to brief-stimulus loading.

Statement 3 explains why the fixed tonic offset is informative for a pulse held long enough for the circuit to settle. Statement 4 treats the threshold as a prediction for brief pulses without stating that the simulations check whether the same direction of modulation carries over to transient loading. That step matters because the operating threshold depends on the protocol.

**Evidence**

**section-3-1-statements-v02** · P1, statements 3–4 (lines 7–8)

The rationale explicitly depends on settling during a long pulse, followed by brief-pulse comparisons attributed directly to the lower or higher threshold.

**loading-rationale** · Loading-proxy rationale (lines 361–364)

The brief-stimulus comparisons test whether the tonic-offset analysis captures the direction of loading modulation under transient conditions. The thresholds remain distinct.

**results-loading** · Results 2.6, rationale and simulation results (lines 201 and 233)

Results states the assumption that the two protocols would show similar oscillatory effects and describes the brief-stimulus simulations used to test it.

**terminology** · Operational definition (lines 75–81)

The loading threshold is defined under a specified stimulus protocol.

**flow-and-expression** · G2a and G2b

Connect a new question to the previous step and supply the premise that makes the inference follow.

### F4

**Location** P2, statement 3 (line 15)

**Repair size** local · **Origin** uncertain

“the higher loading threshold under AB could protect stored content” omits the condition that the AB input must allow existing activity to persist.

The statement explains how a higher threshold could stop a distractor from recruiting a competitor. For that selective blockade to protect the stored content, the forcing must also preserve the active memory population. The following theta precedent states both sides of the effect, but the proposed AB extension leaves the maintenance condition implicit.

**Evidence**

**section-3-1-statements-v02** · P2, statements 3–4 (lines 15–16)

The AB hypothesis describes suppression of competitor recruitment. The theta precedent explicitly couples loading blockade with preservation of existing activity.

**section-3-2** · P1, statements 1–4 (lines 39–42)

The weaker loading-modulation input preserved both regimes in the current circuit, whereas stronger AB caused erasure. The maintenance condition is consequential for the proposed extension.

**results-loading** · Results 2.6, brief-stimulus simulations (line 233)

In the tested single circuit, the alpha input used to block loading left the active regime intact when presented after successful loading.

**results-competition** · Results 2.7, Fig. 9C sketch (lines 255–259)

The competitive extension treats an already active population as the representation to be protected when a distractor targets an idle population.

**literature-context** · Support mapping (lines 133–136)

The existing circuit establishes loading effects. Preservation against competition remains a proposed extension, while the earlier model supplies a functional precedent for selective gating.

**flow-and-expression** · G2b

State premises necessary to draw the conclusion.

## Sources consulted

- `flow-and-expression`
- `evaluator-procedure`
- `evaluator-sources`
- `development-levels`
- `assignment-boundary`
- `review-skeleton`
- `review-contract`
- `writing-review-scoring`
- `section-3-1-statements-v02`
- `section-2`
- `section-3-2`
- `paragraph-roles`
- `results-loading`
- `results-competition`
- `loading-rationale`
- `literature-context`
- `terminology`
