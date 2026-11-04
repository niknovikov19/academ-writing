## 3.2. Oscillation-induced WM erasure and activation

### 3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit

**Purpose:** Explain erasure and activation as stronger-amplitude consequences of the mean-rate mechanism that modulates loading. Develop the dynamical argument within the WM representation established in Section 2.

**Narrative core:** At stronger amplitudes, oscillatory input can itself drive erasure or activation. AB eliminates the active regime, whereas gamma eliminates the background regime. Both effects arise through the same mean-rate mechanism that modulates loading.

**Intended conclusion:** Erasure and activation are stronger-amplitude manifestations of the same mean-rate mechanism that modulates loading. In the model, strong AB eliminates the active regime and strong gamma eliminates the background regime.

**Content:**

- At the stronger AB amplitude, harmonic balance predicts only the background oscillatory regime. In simulations, applying this input to an active circuit drives activity back to background. This transition represents WM erasure. At the stronger gamma amplitude, the analysis predicts only the active oscillatory regime; applying this input to a circuit at background activates it without a separate loading stimulus.
- At each tested frequency, the amplitude comparison distinguishes modulation of loading from a transition induced by oscillatory input alone. At the weaker AB amplitude, the loading threshold is higher and the active regime remains stable. At the stronger AB amplitude, the active regime ceases to exist. At the weaker gamma amplitude, a stimulus is needed for activation; at the stronger amplitude, gamma alone activates the circuit.
- These predictions follow from the intersections of the nullcline-like curves in the time-averaged firing-rate plane at each input frequency and amplitude. Numerical simulations agree with these predictions and illustrate the transition trajectories. After erasure, the circuit remains at background when AB ends, even though the active state exists again under the restored input conditions.
- In the erasure and activation simulations, we kept tonic input to the WM circuit fixed and added zero-mean sinusoidal input. The analysis and simulations show how E/I entrainment and the resulting mean-rate shifts alter the loading threshold and the conditions under which the background and active oscillatory regimes exist.
- **Development note, representation:** The WM meanings of the active-to-background and background-to-active transitions are fixed by the model representation in Section 2. Harmonic balance and simulations describe the same circuit at analytical and numerical levels; either description can use dynamical or WM-functional language. Keep the erasure/activation interpretation in the analytical argument itself.
- **Development note, numerical check:** The oscillatory input itself changes the available regimes at fixed baseline tonic drive. There is no added loading offset or loading pulse during this forcing. The analytical prediction and numerical check concern the same input conditions; simulations confirm the predicted behavior and illustrate trajectories. The special proxy-to-transient test belongs to 3.1.

**Register and modality:** analytically predicted regime loss at fixed tonic drive in the selected circuit, with numerical confirmation. Erasure and activation use the model representation established in Section 2. Gamma-only activation concerns a single circuit.

**Premise → operation → consequence:** Weaker oscillatory input modulates loading through mean-rate shifts → stronger input eliminates the active or background regime → under the established WM representation, the resulting transitions mean erasure or activation.

**Sources:** Discussion `8.1:P1`, `7.1:P3`, and the dynamical content of `3:P3`; Results Section 2.4. See the [retained passages](plan_4_4_section_3_sources.md#32p1) and [source checks](plan_4_4_section_3_sources.md#source-checks-and-reference-selection-for-32-and-33).

**Reference roles and checks:** No external citation is needed for the model result. Comparisons and physiological interpretations belong in P2.

**Figure support:** Figure 4D–F for the predicted loss of an oscillatory regime; Figure 5H–I for erasure and activation. Figure 4A–C and Figure 8 supply the weaker-input comparison already developed in 3.1.

**Boundary:** Keep loss of the active oscillatory regime distinct from reduced firing during retention or prevention of loading. Do not interpret gamma-only activation as evidence that oscillations specify which item is stored. The mean-rate construction predicts which oscillatory regimes exist from their time-averaged representation; simulations provide a numerical check and illustrate the transitions.

### 3.2:P2 – Similar WM erasure effects can arise through different mechanisms

**Purpose:** Establish how our erasure mechanism relates to earlier models and to physiological suppression and clearance findings. Use dynamical descriptions for the mechanistic comparison between models and WM-functional or firing-rate descriptions for the experimental comparison.

**Narrative core:** Earlier models demonstrate oscillatory erasure through spike synchronization. Our E/I account relates erasure to the mean-rate mechanism that also impedes loading. The amplitude-dependent AB effects provide a possible circuit basis for beta’s proposed protective and clearing roles.

**Intended conclusion:** Our mean-rate explanation complements the earlier synchronization-based erasure accounts by linking erasure and loading control within one E/I circuit framework. The amplitude-dependent result offers a possible circuit basis for the proposed protection–clearance distinction in beta.

**Content:**

- Earlier models demonstrate oscillatory WM erasure through spike synchronization. In the excitatory memory networks of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110) and [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), sufficiently strong oscillatory forcing disrupts persistent activity. Schmidt et al. analyze instabilities of the driven activity, including chaotic responses.
- Our E/I analysis relates erasure to the same mean-rate mechanism that modulates loading. Under weaker AB input, the mean E firing rate in the active regime is lower than in the unforced active state, and the active regime remains stable. At the stronger AB amplitude, harmonic balance predicts only the background regime. In simulations, applying this stronger input to an active circuit drives activity back to background.
- Primate recordings provide a functional comparison involving both beta and gamma. [Lundqvist et al. (2018)](https://doi.org/10.1038/s41467-017-02791-8) found that, after the trial, sites whose spiking had carried item information showed higher beta burst rates and lower gamma burst rates than non-informative sites. Item information in spiking also declined after the trial. They proposed a role for post-trial beta in clearing or reallocating WM contents. This proposed role motivates the comparison with AB-induced erasure in our circuit.
- Human posterior-alpha findings concern suppression of stored information. [Schneider et al. (2019)](https://doi.org/10.1016/j.bbr.2018.10.020) found increased alpha associated with inhibition of a stored item after a cue marked it as irrelevant or instructed participants to forget it. This supplies a comparison for suppression of an existing representation; complete erasure remains a stronger outcome than this experiment establishes.
- [Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that intermediate beta during retention protects WM from interference, whereas stronger post-trial beta contributes to clearance. Our amplitude-dependent AB effects suggest a possible circuit basis for that proposed distinction: weaker AB raises the loading threshold, which could impede competing distractor loading, whereas stronger AB terminates persistent activity.
- **Development note, comparison level:** Use synchronization and regime instability to compare the earlier models with our mean-rate account. Describe the primate findings through their measured burst rates and item-informative spiking, and the human findings through suppression of stored information. The proposed protection–clearance distinction supplies the functional interpretation of these comparisons.

**Register and modality:** prior modeling results; empirical beta/gamma and alpha associations; attributed protection/clearance hypotheses. The beta-strength interpretation comes from a review comparing different task phases; the model tests oscillatory amplitude directly.

**Premise → operation → consequence:** P1 establishes our erasure result → compare mechanisms with earlier models and functional outcomes with physiological suppression and clearance → specify the E/I mean-rate contribution and the proposed biological parallel.

**Sources:** Discussion `8.3:P1-P4`, `8.2:P1-P2`, and `8.4:P1-P2`; Results Section 2.4. Primary passages and reference choices are recorded in the [source audit](plan_4_4_section_3_sources.md#source-checks-and-reference-selection-for-32-and-33).

**Reference roles and checks:** Dipoppa–Gutkin (2013) and Schmidt (2018) are the closest erasure-model comparisons; Lundqvist (2018) supplies joint primate beta/gamma clearance evidence; Schneider (2019) supplies human alpha suppression of stored information; Schmidt (2019) supplies the explicitly proposed strength-dependent interpretation. No matching human gamma-only activation result was verified in the checked source pool. Encoding-related gamma is not substituted for that missing comparison.

**Figure support:** Figures 4D–F and 5H–I establish the current model result. The physiological studies supply comparisons, not evidence for the modeled bifurcation.

**Boundary:** Keep the paragraph centered on erasure, its mechanism, and its possible physiological role. Do not add a motor-beta rebound review. Do not present alpha-related deprioritization as proof of erasure, or describe the proposed beta-strength distinction as an established physiological rule.

