# Main Terminology for the Discussion

Status: accepted terminology for the next Plan 4 revision and subsequent Discussion drafting; state/regime distinction clarified by the author on 2026-10-28.

This note is the authoritative terminology reference for the next revision of Plan 4. It supersedes conflicting or less precise terminology in earlier planning notes, but it does not by itself modify the manuscript or `work_notes/plan_4.md`.

Related definitions: [model and rate shifts](model-and-rate-shifts.md); [WM measures and robustness](wm-measures.md); [wording conventions](wording.md).

## WM fidelity

### Operational definition

**WM fidelity** is defined in this model as the difference between the mean excitatory firing rates of the active and background regimes under oscillatory input, or of the corresponding steady states without oscillatory input:

\[
\Delta r_E = \bar r_E^{\mathrm{active}} - \bar r_E^{\mathrm{background}}.
\]

The directly measured quantity may also be called **active–background E-rate separation**, especially in figure axes, captions, and evidence-proximal statements.

### Functional interpretation

In a mean-rate code, active and non-active populations are more distinguishable when the active–background E-rate separation is larger. On this restricted definition, a larger separation represents greater WM fidelity.

This identification must be explained when “fidelity” is first introduced. It becomes more concrete when the background state in the time-averaged system represents a non-active population coexisting with an active population. A future two-population analysis could strengthen this interpretation.

The present analysis does not establish decoding accuracy, trial-to-trial precision, resistance to noise, or resistance of an existing memory to distractors.

### Usage

“WM fidelity” may be used in section headings and high-level interpretations after its operational definition has been given. Use “active–background E-rate separation” when naming the actual plotted or calculated quantity.

Use “contrast” for the firing-rate difference between the active and background states. For the mean-rate measure, prefer the established name “active–background E-rate separation.” Do not use “contrast” to refer to the different effects of alpha/beta and gamma. This terminology clarification was made explicit by the user on 2026-10-10.

## Loading threshold

### Operational definition

**Loading threshold** is the minimum loading input required, under the specified stimulus protocol, to switch the circuit from the background state to the active state without oscillatory input, or from the background regime to the active regime under periodic forcing.

A lower loading threshold means that the background-to-active transition is produced by a weaker loading input. A higher loading threshold means that stronger input is required.

“Loading threshold” is the main term for this result. It should be used in headings, figure descriptions, and statements of what the analysis directly measures.

### Functional interpretation

The threshold can be described in explanatory prose as indicating how easy or difficult the model is to load, but **ease of loading** is not the main technical term.

Do not replace loading threshold with “access to WM.” In the relevant literature, access can refer to retrieval or readout at response time, which is not analyzed here.

## Relationship between fidelity and loading threshold

The reported relationship has the following direction:

> Greater WM fidelity is associated with a lower loading threshold.

Equivalently, under conditions with greater active–background E-rate separation, a weaker input is sufficient to drive the background-to-active transition.

The preferred evidence-proximal formulation, scoped to the selected parameter set, is:

> For the selected parameter set, the analysis demonstrated an inverse relationship between active–background E-rate separation and the loading threshold.

The preferred functional formulation is:

> Greater WM fidelity is accompanied by a lower threshold for loading new content.

This is not intrinsically a tradeoff between fidelity and ease of intentional loading, because greater fidelity and easier intentional loading change in the same favorable direction. It becomes a functional tradeoff only when a higher loading threshold is interpreted as protection against unwanted or distracting inputs.

Because competitive distractor loading is not modeled, use “tradeoff” only with this qualification. Do not say that oscillations “couple” fidelity to the loading threshold. The relationship arises because both quantities vary with the mean-rate shifts induced under different oscillatory conditions.

## Robustness

**Robustness** is not a main result-level term in the present paper.

The current analysis directly quantifies the loading threshold from the background state without forcing or from the background regime under periodic forcing. It does not test whether an existing active memory resists replacement by a competing population loaded by a distractor. Testing that functional form of robustness would require a multi-population model with inter-population competition or lateral inhibition.

Robustness may therefore appear only as a qualified interpretation. For example, a competitive circuit could resist unwanted loading more effectively when the loading threshold is higher, but the present analysis does not demonstrate that consequence.

Even a non-interacting two-population analysis would strengthen the interpretation of fidelity but would not establish competitive distractor robustness.

