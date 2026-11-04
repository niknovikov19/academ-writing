# Plan 4.4 — Evidence-enriched Discussion paragraph plan

Status: working evidence layer built under the accepted and locked paragraph structure in `work_notes/plan_4_3_paragraphs.md`. This file is the compact default for statement planning and drafting. It preserves the accepted paragraph jobs and content boundaries while adding source passages, figure support, suggested references, and local verification flags. The complete candidate-reference pools are maintained separately in `work_notes/plan_4_4_reference_map.md`.

## How to use this plan

- **Discussion source** identifies reusable material in the current `paper/Discussion_upd_4.docx`. The paragraph labels were checked against that file. A source assignment permits selective reuse, splitting, or paraphrase; it does not imply that the source paragraph should be retained wholesale.
- **Figure support** uses the numbering in the current `paper/Results_clean.pdf`. If analytic Figure 2 is removed as planned, current Figures 3-9 are expected to become Figures 2-8.
- **Suggested references** are the compact working subset. They are not all required; the final selection must follow the claims actually retained in the paragraph. Use `work_notes/plan_4_4_reference_map.md` if coverage appears incomplete.
- **Checks before drafting** records evidence or bibliographic issues that should be resolved when the corresponding subsection is developed. These flags do not block statement planning unless stated otherwise.
- The two optional Section 4 paragraphs remain conditional on new analyses and must not be drafted as completed results without new output.

## Governing paper-level logic

**frequency-dependent mean-rate shifts → state-dependent entrainment and mean-rate shifts in the WM circuit → oscillation-induced changes in stable and unstable state positions → loading, retention, state transitions, and firing-rate separation → inverse relationship between WM fidelity and loading threshold**

*Summary of results*

### Opening paragraph — Mean-rate shifts depend on input frequency and, in the WM circuit, on the current state

- Establish frequency-dependent mean-rate shifts as the central phenomenon and their additional dependence on the background or active state in the WM circuit.
- Summarize the consequences for stable and unstable state positions, loading threshold, retention, transitions, and active–background firing-rate separation.
- Present harmonic balance as the framework connecting entrained oscillatory activity to changes in time-averaged activity and circuit states.

**Discussion source:** `2.1:P1` for the frequency-dependent mean-rate result; `3:P3` for the bistable consequences; `7.1:P1-P2`, `8.1:P1`, `9.1:P1`, and `10.1:P1-P3` as a result-specific source reservoir; `1:P1` and `3:P2` for the brief harmonic-balance framing.

**Figure support:** Current Figures 1 and 3-9 collectively. Do not enumerate them in the paragraph.

**Suggested references:** None. Keep the opening centered on the paper's own results.

**Checks before drafting:** Do not import the obsolete robustness/fidelity wording from `3:P3` or `10.1:P1-P3`. Use the accepted definitions and evidence boundaries below.

## 1. Frequency-dependent mean-rate shifts

### 1.1. Opposite mean-rate effects across frequencies

#### Paragraph 1 — The magnitude and direction of the mean-rate shift depend on input frequency

- Establish the phenomenon in the monostable circuit, before WM or bistability is introduced.
- With the input pathway and other stimulus properties fixed, changing frequency can switch the mean-rate effect from suppression to excitation.
- Separate entrainment amplitude from the mean-rate shift: circuit nonlinearities convert frequency-dependent excitatory and inhibitory oscillations into a nonzero mean component, so larger entrainment does not by itself determine the direction of the shift.

**Discussion source:** `2.1:P1` as the main result source; `2.2:P1` only for the qualitative distinction between resonant amplitude and mean-shift direction and for the E/I input-allocation observation; `1:P3` for the externally imposed sinusoid and nonlinear conversion to a mean component.

**Figure support:** Current Figure 1, especially the frequency responses, mean-rate curves, representative simulations, and response-curve plots. The E/I input-allocation result is assumed to move to the Supplementary Information.

**Suggested references:** None for the direct result; theoretical positioning belongs in Paragraph 2.

**Checks before drafting:** Remove all dependence on the analytic approximation planned for deletion. Mention E/I input allocation only briefly and only if the Supplementary result is retained. A Supplementary parameter sweep supporting broad availability remains optional.

#### Paragraph 2 — Mean-rate and within-cycle effects can coexist

- Position the analysis relative to theoretical precedents for oscillation-induced changes in average activity in excitatory populations and recurrent excitatory–inhibitory circuits.
- Identify the present focus as the mean-rate consequence of frequency-dependent excitatory–inhibitory entrainment in a recurrent circuit.
- Distinguish the oscillation-induced mean-rate mechanism from mechanisms based on spike timing, synchrony, phase-dependent communication, or rhythmic windows of excitability. The mean-rate mechanism can operate alongside these within-cycle mechanisms.

**Discussion source:** `2.4:P1-P3` for the conceptual distinction, direct precedents, and recurrent-network comparisons; `2.4:P5` for alternative nonlinear routes and non-uniqueness; `7.3:P2` as a shorter source for gamma-mediated transmission; the unnumbered Masuda note in `10.7` as an optional rate-code bridge. Omit `2.4:P4`, following the accepted decision not to force an alpha-rectification example into this paragraph.

**Figure support:** No figure is needed; this is a theory-positioning paragraph.

**Suggested references:** Voronenko and Lindner (2017); Franzen et al. (2023); Novikov and Gutkin (2020, NMDA-based recurrent E/I precedent); Stark et al. (2022); Akam and Kullmann (2010); and at most one network example, preferably Börgers and Kopell (2008) or Sherfey et al. (2019).

**Checks before drafting:** Confirm that the Novikov and Gutkin (2020) citation is the published NMDA paper rather than the separate WM/preprint source. Keep the paragraph comparative rather than model-by-model.

### 1.2. Harmonic balance of oscillatory and mean responses

#### Paragraph 1 — Harmonic balance describes the periodic response and its mean component together

- Explain that harmonic balance estimates the oscillatory harmonics and the zero-frequency component within the same solution under periodic input.
- Introduce the time-averaged excitatory and inhibitory response curves, whose intersections identify the mean rates of the periodic solutions.
- Establish agreement with direct simulation in the monostable circuit and extend the same construction to the periodic solutions around the background, unstable, and active states of the bistable WM circuit.

**Discussion source:** `1:P1` for the harmonic expansion and zero-frequency component; `2.1:P1` for agreement with simulation; `3:P1-P3` for the response curves, their intersections, and their extension to the bistable circuit; `7.1:P2` as an optional example of a stationary prediction tested with transient simulation.

**Figure support:** Current Figure 1 for harmonic-balance/simulation correspondence and current Figures 3-4 for the extension to time-averaged WM-state geometry.

**Suggested references:** None. This paragraph explains the present method and results.

**Checks before drafting:** Describe what harmonic balance estimates; do not assign it causal agency. Use `state` or `steady state` for the formal mean solutions and `regime` only when referring to nonstationary entrained activity.

## 2. State-dependent entrainment and mean-rate shifts in WM

### 2.1. State-dependent responses and their circuit basis

#### Paragraph 1 — Circuit responses differ around the background and active states

- Introduce the background and active states of the recurrent excitatory–inhibitory circuit, with excitatory-to-excitatory STP supporting bistability for the selected parameter set.
- Describe the stronger excitatory and inhibitory entrainment and pronounced gamma resonance around the active state, compared with the weaker but nonzero response around the background state.
- Summarize the corresponding mean-rate effects: the gamma-induced mean-rate increase is larger around the active state than around the background state, and the alpha/beta-induced decrease is also larger around the active state.
- Establish that these differential shifts alter active–background firing-rate separation.

**Discussion source:** `4:P2` and `4:P6` for the compact E/I+STP model context; `3:P3` for differential state shifts; `6:P2` for the active-state mean-rate effects; `8.3:P4` for active-state-selective resonance; `10.1:P1` and `10.1:P3` for the separation consequence.

**Figure support:** Current Figure 3B, C, E, and F and the arrows between C and F; current Figure 4B-C for the corresponding displacements in the phase plane.

**Suggested references:** Kraynyukova and Tchumatchenko (2018) for bistable persistent activity in a supralinear E/I network; Hansel and Mato (2013) if the role of short-term facilitation in sustaining multistability and persistent activity is retained.

**Checks before drafting:** State that the circuit exhibits different responses when input is applied around the two states. Do not make the states grammatical actors that respond or produce effects. Defer the term `WM fidelity` to Section 4.

#### Paragraph 2 — State dependence reflects operating-point differences in gain and effective synaptic weights

- Explain state dependence through differences in population gain, recurrent excitatory–inhibitory interactions, and STP-dependent effective weights between the two operating points.
- Treat state-dependent resonance as one prominent feature of the broader state-dependent response rather than a complete explanation of the mean-rate shifts.
- Relate this account to previous models of active-state-selective resonance and distinguish resonance from the broader excitatory–inhibitory response and its mean effect.

**Discussion source:** `8.3:P3-P4` as the main source for active-state-selective resonance and the E/I basis of resonance; `9.2:P1` for the role of state-dependent resonance in gamma-supported retention; `2.4:P2` for the Stark et al. comparison; `2.4:P5` for broader nonlinear mechanisms; `3:P3` for the connection from state-dependent entrainment to differential mean shifts.

**Figure support:** Current Figure 3B and E for the state-dependent frequency response and current Figure 3C and F for the associated mean-rate shifts.

**Suggested references:** Schmidt et al. (2018) for the active-state-selective resonance comparison. Reserve Dipoppa and Gutkin (2013) for the later loading, maintenance, and clearance discussion. Novikov and Gutkin (2020) is a non-WM mean-rate-shift precedent already used in Section 1, and Novikov et al. (2021) is relevant to gamma-supported retention rather than this paragraph.

**Checks before drafting:** Keep the Schmidt comparison restricted to state-selective resonance and distinguish its spike-synchrony/forced-bifurcation mechanism from the present E/I mean-rate mechanism. Present the background and active states as distinct operating points; do not say that the states occupy operating points.

### 2.2. Effects of AB and gamma oscillations: model scope and empirical motivation

#### Paragraph 1 — Frequency-dependent mean-rate shifts arise broadly, but reproducing the full WM pattern required tuning

- Frequency-dependent increases and decreases of mean activity around a single state are broadly available and are not specific to WM.
- State dependence is expected because coexisting background and active states are distinct operating points with different effective circuit properties.
- Obtaining the complete reported alpha/beta–gamma response pattern across both states with one parameter set required deliberate tuning.
- The combined WM results demonstrate that one circuit mechanism is sufficient to reproduce the selected pattern; they do not establish that the pattern is inevitable or that the mechanism is unique.

**Discussion source:** `2.3:P1` for the explicit parameter-selection statement; `1:P3-P4` for the fixed-input and monostable-to-WM progression; `4:P2` and `4:P6` for the minimal E/I+STP circuit; `3:P3` and `5:P4` for the range of effects brought together by the selected parameter set.

**Figure support:** Current Figures 3-9 collectively document the selected WM response pattern. The parameter-selection basis should also be checked against the Methods.

**Suggested references:** None. These are claims about the present analyses and their inferential scope.

**Checks before drafting:** Do not use the deleted analytic approximation as evidence of broad availability. If no Supplementary sweep is added, support the first claim through the retained monostable analyses and calibrate its wording to the evidence actually shown. State that the model exhibits the response pattern for the selected parameter set; the parameter set is not an actor.

#### Paragraph 2 — Experimental findings motivate the modeled alpha/beta–gamma contrast

- Experimental WM findings motivate the selected functional contrast between alpha/beta and gamma oscillations.
- Alpha and beta form a functional grouping in this model but are not treated as physiologically identical rhythms.
- The empirical correspondence is more direct for gamma; support for the alpha/beta effects relies on a broader synthesis across frequencies, regions, and tasks.

**Discussion source:** `2.3:P1-P4` for the selected contrast and firing-rate evidence; `5:P1-P4` for WM temporal and functional context; `6:P1` for informative spiking during gamma bursts, suppression during beta bursts, and the anterior-beta/posterior-alpha gradient; the unnumbered Roux and Uhlhaas note in `10.7` as an optional compact review source.

**Figure support:** No single figure is primary. This paragraph explains the empirical motivation for the conditions used across current Figures 3-9.

**Suggested references:** Haegens et al. (2011); Jensen and Mazaheri (2010); Lundqvist et al. (2018, 2020); Bastos et al. (2020) if the cortical alpha/beta gradient is stated; and one broad gamma/firing source, preferably Mukamel et al. (2005) or de Pesters et al. (2016).

**Checks before drafting:** Keep the general empirical framing short. Do not make alpha and beta physiologically interchangeable, and do not imply that the empirical literature uniquely motivates the modeled mechanism.

## 3. Oscillatory control of WM loading, retention, and transitions

### 3.1. Phase-plane geometry and WM loading threshold

#### Paragraph 1 — Changes in the loading threshold are predicted by phase-plane geometry under periodic input

- Show how oscillatory input changes the locations of the stable background and active states, the intervening unstable state, and the tonic-drive interval that supports bistability.
- Define the loading threshold as the minimum input required under the specified protocol to drive the background-to-active transition.
- Connect the relative positions of the background and unstable states to the predicted threshold, and use finite-stimulus simulations to establish the same directional effects for transient loading.

**Discussion source:** `3:P3` for the phase-plane logic; `7.1:P1-P2` for the loading result, tonic-offset threshold, and finite-stimulus confirmation; `6:P2` for the stable-state displacements; `10.1:P2` only for the distinction between loading threshold and state separation.

**Figure support:** Current Figure 4A-C for the forced-state geometry; current Figure 7 for the tonic-offset threshold; current Figure 8 for finite-duration loading tests.

**Suggested references:** None. This paragraph defines and establishes the directly measured result.

**Checks before drafting:** Treat the tonic-offset analysis as a predictor of the transient loading result, not as mathematically identical to a brief stimulus. Give the loading-threshold definition its own complete sentence.

#### Paragraph 2 — Oscillatory input can facilitate or impede loading by changing the mean rates of the background and unstable states

- Relate the modeled threshold changes to published WM results that are most directly comparable to the loading-threshold analysis and to broader accounts of oscillatory gating.
- Emphasize the specific dynamical route established here: oscillatory mean-rate shifts change the positions of the background and unstable states and thereby alter the loading threshold.
- In a competitive multi-population circuit, a higher loading threshold for non-active populations could protect existing content from distractor-driven replacement.
- The analysis demonstrates the threshold change in the single-module model, whereas the protection consequence remains a broader functional interpretation.

**Discussion source:** `7.1:P1-P2` for the direct result; `7.2:P1-P6` for experimental gate-in and protection evidence; `7.3:P1` for the closest WM-model comparison; `7.3:P2` and `2.4:P3` for broader oscillatory gating; `7.4:P1` for the updating-versus-preservation framing. Use `10.1:P2-P3` and the Section `11` notes only to formulate the qualified multi-population interpretation, not as direct loading evidence.

**Figure support:** Current Figures 7-8 for the measured threshold and transient loading effects; current Figure 9A-B for the frequency- and amplitude-dependent threshold; current Figure 9C only for the explicitly hypothetical multi-population interpretation.

**Suggested references:** Dipoppa and Gutkin (2013) as the closest WM-model precedent; Akam and Kullmann (2010) or Börgers and Kopell (2008) for broader oscillatory gating; Lundqvist et al. (2016, 2018) for primate gate-in dynamics; Mainy et al. (year to verify) for human gamma at encoding; and Bonnefond and Jensen (2012) or Myers et al. (2014) for alpha-related distractor protection.

**Checks before drafting:** Keep direct model evidence, empirical functional correspondence, and competitive-circuit interpretation distinct. Do not call the threshold result retrieval access or demonstrated distractor robustness.

### 3.2. Erasure and activation under strong oscillatory input

#### Paragraph 1 — As oscillation amplitude increases, gradual changes in state positions can culminate in erasure or activation

- Present small shifts of the stable and unstable states and the loss of a stable state under stronger input as amplitude-dependent changes in the same phase-plane geometry.
- Strong alpha/beta input eliminates the active state and produces erasure, whereas strong gamma input eliminates the background state and drives the circuit into an active regime.
- Treat rate modulation and categorical switching as manifestations of the same frequency-dependent mean-rate mechanism at different input amplitudes.

**Discussion source:** `3:P3` for the phase-plane scaffold; `8.1:P1` for strong-AB elimination of the active state and erasure; `7.1:P3` for strong-gamma elimination of the background state and activation; `8.4:P1` for the amplitude-continuum interpretation.

**Figure support:** Current Figure 4D-F for loss of a stable state and current Figure 5H-I for simulated erasure and activation.

**Suggested references:** None. Related models and experiments belong in Paragraph 2.

**Checks before drafting:** Describe strong-gamma activation as a dynamical result in the single-module model, not as normal stimulus encoding or a general biological operation.

#### Paragraph 2 — Related models and experimental interpretations invoke different mechanisms

- Compare the modeled outcomes with previous accounts of oscillatory erasure, clearance, and protection.
- Distinguish the present mechanism, which acts through shifts in time-averaged state positions, from explanations based on synchronization, fast rhythmic dynamics, or transitions between dynamical regimes.
- Experimental studies have proposed that moderate beta stabilizes WM whereas stronger beta promotes clearance. This amplitude-dependent interpretation offers a functional parallel rather than direct evidence for the present mechanism.

**Discussion source:** `7.3:P1` for the Dipoppa-Gutkin comparison; `8.3:P1-P4` for the closest erasure models and their mechanisms; `8.4:P1-P2` for the moderate-beta/stronger-beta interpretation; `8.2:P1-P2` for brief post-trial beta and posterior-alpha evidence; `7.4:P1` for the updating-versus-preservation frame.

**Figure support:** Current Figures 4D-F and 5H-I establish the present outcomes; the cited studies provide comparison rather than figure support.

**Suggested references:** Dipoppa and Gutkin (2013); Schmidt et al. (2018); Schmidt et al. (2019); Lundqvist et al. (2018); and one concise posterior-alpha comparison, preferably de Vries et al. (2020) or Schneider et al. (2019).

**Checks before drafting:** Say that Schmidt et al. (2019) `proposed` or `suggested` the moderate-beta/stronger-beta interpretation. Exclude the motor-beta and generic post-task-rebound side path. Do not imply that experiments establish the modeled state-loss mechanism.

### 3.3. Gamma-supported metastable retention

#### Paragraph 1 — Gamma conditionally stabilizes stimulus-recruited activity

- Describe the metastable condition in which a stimulus recruits elevated activity that subsequently decays slowly.
- Explain that gamma applied after recruitment makes the high-activity regime stable, allowing it to persist indefinitely under continued gamma input, while the same gamma input does not activate the circuit from the background state.
- Distinguish conditional maintenance from gamma-facilitated loading and from activation caused by stronger gamma input.

**Discussion source:** `9.1:P1` for the metastable setup and gamma-supported retention; the final part of `9.2:P1` for the state-dependent condition; `4:P5` only if a brief STP/activity-silent context clause is needed.

**Figure support:** Current Figure 6A-F, especially the slow decay without gamma, persistence under continued gamma, and absence of gamma-only activation from background.

**Suggested references:** None. The paragraph reports the present result.

**Checks before drafting:** The activity does not `otherwise` decay in a counterfactual sense: under the stated metastable condition it decays slowly without gamma. Continued gamma makes the recruited regime stable for as long as the input remains.

#### Paragraph 2 — Gamma-supported retention fits within metastable accounts of WM

- Relate conditional gamma support to activity-silent and metastable accounts in which information can persist without continuously elevated firing and can later be reactivated.
- Distinguish models in which gamma accompanies reactivation from models in which externally imposed gamma supports retention; the latter more closely match the manipulation used here.
- Present gamma-supported retention as a theoretically grounded possibility because direct causal experimental evidence remains limited.

**Discussion source:** `9.2:P1` as the main model-comparison source; `4:P5` for STP/activity-silent context; `2.4:P5` for broader nonlinear and attractor mechanisms. Treat the items under `9.3` as unresolved research prompts, not reusable prose.

**Figure support:** Current Figure 6 supplies the present model evidence.

**Suggested references:** Mongillo et al. (2008); Lundqvist et al. (2011); the exact Novikov and Gutkin paper on externally applied gamma-supported retention; Schmidt et al. (2018); optionally Stokes et al. (2015) for an experimental/activity-silent bridge.

**Checks before drafting:** Resolve the exact Novikov citation and the incomplete Tsodyks/Lundqvist notes before use. Preserve the distinction between gamma as a correlate or consequence of reactivation and gamma as an externally applied supporting input.

## 4. Oscillatory control of firing-rate separation between active and background states

### Paragraph 1 — WM fidelity is defined as active–background firing-rate separation

- Define active–background firing-rate separation as the difference between the mean excitatory firing rates of the active and background states.
- Explain why larger separation can represent greater WM fidelity within a mean-rate code. This interpretation is clearest in a multi-population setting in which one population is in the active state and another is in the background state.
- The measured separation does not by itself establish decoding accuracy, trial-to-trial precision, or resistance to noise.

**Discussion source:** `10.1:P1` for the measured difference and its proposed interpretation; `3:P3` only for the earlier distinctiveness framing. Rewrite rather than reuse the direct fidelity equivalence in `10.1:P1`.

**Figure support:** Current Figure 3C/F introduces the separation, and current Figure 9D/E quantifies it across frequency and amplitude. Current Figure 9C provides only a hypothetical multi-population interpretation.

**Suggested references:** None. This is the operational definition used in the present model.

**Checks before drafting:** Give the separation and fidelity interpretation their own explicit logical steps. Do not conflate separation with decoding performance or define fidelity and loading threshold in one coordinated sentence.

### Paragraph 2 — Firing-rate separation decreases with alpha/beta input and increases with gamma input

- Report the frequency- and amplitude-dependent changes in separation, with alpha/beta decreasing it and gamma increasing it for the selected parameter set.
- Explain that firing-rate separation changes because oscillations shift the mean firing rates of the background and active states by different amounts.
- Identify loss of bistability at stronger input as the limit beyond which the circuit no longer has both states whose firing-rate difference defines the separation.

**Discussion source:** `10.1:P1-P3` for the opposite separation effects, frequency/amplitude dependence, and loss-of-bistability limit; `6:P2` for the active-state shifts; `3:P3` for the general differential-displacement mechanism.

**Figure support:** Current Figure 3C/F for the initial comparison; current Figure 9D/E for the systematic frequency and amplitude sweeps; current Figure 4B-C for the underlying differential state shifts.

**Suggested references:** None. This paragraph reports and explains the present model result.

**Checks before drafting:** Use `active–background firing-rate separation` in evidence-proximal statements. Do not say that states respond or that their displacements produce effects; state that oscillatory input shifts the circuit's mean rates around the two states by different amounts.

### Conditional paragraph 2A — A two-population analysis could test whether mean firing-rate separation predicts discriminability

- A non-interacting two-population analysis could test whether changes in mean separation produce corresponding changes in noisy discrimination between active and non-active populations.
- A correspondence between separation and discriminability would strengthen the fidelity interpretation by linking the mean-rate difference to performance under noise.

**Discussion source:** No direct source paragraph exists because the analysis has not been completed. `10.1:P1-P3` supplies the deterministic setup and cautious interpretation; `1:P3` and `3:P3` can supply the same-input/state-dependent premise if needed.

**Figure support:** New two-population output, placement to be decided only if the analysis is completed.

**Suggested references:** None until the result and the exact discrimination measure are known.

**Checks before drafting:** Conditional. Do not turn this into a comparison of classifiers or noise models, and do not interpret a non-interacting model as evidence of competitive distractor robustness.

### Conditional paragraph 2B — A phase-resolved analysis could identify when discriminability is greatest within each cycle

- Different periodic responses around the active and background states can make the instantaneous active–background firing-rate difference vary across the oscillation cycle.
- An informative phase dependence would show that within-cycle modulation and the time-averaged fidelity effect arise from the same state-dependent entrainment.
- This phase-resolved result would remain secondary to the paper's main focus on mean-rate shifts.

**Discussion source:** No direct source paragraph exists for the proposed analysis. The unnumbered alpha-gamma coupling note after `7.2:P6`, `10.2:P3`, and the Bahramisharif and Womelsdorf notes in `10.8` provide possible literature context only.

**Figure support:** Phase-resolved output from the proposed two-population analysis.

**Suggested references:** Siegel et al. (2009) and Womelsdorf et al. (2012) if their exact relevance is verified; add Bahramisharif et al. (2018) only if it supplies a distinct WM-content/phase comparison.

**Checks before drafting:** Conditional. Verify Siegel et al. (2009) from the primary source; it is not present in the current Discussion source. Cross-frequency coupling or phase-specific sensory coding is not equivalent to phase-dependent active–background discriminability.

### Paragraph 3 — Oscillation-related changes in informative WM spiking most closely match the modeled fidelity effect

- Studies relating oscillations to informative spiking or active neural representations during WM provide the most direct empirical comparison with the model's rate-based fidelity measure.
- Gamma-related increases in informative activity correspond most closely to greater modeled separation.
- Alpha/beta findings more often concern reduced or absent informative activity; they do not directly measure compression of active–background firing-rate separation.

**Discussion source:** `10.2:P1` as the main evidence chain; `6:P1` for beta-related suppression of informative spiking and the anterior-beta/posterior-alpha gradient; `7.2:P2` for informative encoding sites; the Lundqvist and Pesaran notes in `10.8` as concise source reminders.

**Figure support:** Current Figures 3C/F and 9D/E define the modeled comparison; the paragraph itself is literature positioning.

**Suggested references:** Lundqvist et al. (2018); Bastos et al. (2018); Lundqvist et al. (2020); optionally Pesaran et al. (2002) if a separate spatially content-specific gamma claim is retained.

**Checks before drafting:** Keep the gamma correspondence stronger than the alpha/beta correspondence. Do not treat informative spiking, gamma power, and deterministic state separation as identical measures.

### Paragraph 4 — Coding and behavioral findings provide broader but less direct support for the fidelity interpretation

- Human WM findings on content decoding, recall precision, prioritization, and behavioral performance provide indirect support rather than measurements equivalent to firing-rate separation.
- Non-WM findings on selectivity, gain, and noise correlations provide mechanistic or coding-related context rather than direct WM evidence.
- Together, these evidence tiers make oscillatory regulation of representational quality plausible while preserving the differences among neural separation, decoded information, and behavior.

**Discussion source:** `10.2:P2-P3` as the main human-WM and non-WM source; `5:P2-P3` as a broader WM source pool; the Roux and Roux-Uhlhaas notes in `10.7`; the selected human-gamma, human-alpha, and Womelsdorf notes in `10.8` for claim-specific sharpening.

**Figure support:** No additional figure is needed. The modeled quantity remains that shown in current Figures 3C/F and 9D/E.

**Suggested references:** van Ede (2018) and de Vries et al. (2020) for posterior alpha and prioritization; Chang et al. (2023) for recall precision; one content-coding study, either Foster et al. (2015) or Fukuda et al. (2016); one human gamma-content study, preferably Kaiser et al. (2008) or Bahramisharif et al. (2018); Thompson et al. (2021) only if its causal gamma-tACS claim is verified; Womelsdorf et al. (2012) for non-WM coding context.

**Checks before drafting:** Select approximately five or six references according to the retained claims. Keep human WM evidence and non-WM mechanistic context in separate statements.

## 5. Inverse relationship between WM fidelity and loading threshold

### 5.1. Functional interpretation

#### Paragraph 1 — Greater WM fidelity accompanies a lower loading threshold

- Across oscillatory conditions for the selected parameter set, greater active–background firing-rate separation is associated with a lower loading threshold.
- Both quantities vary as consequences of oscillation-induced changes in mean firing rates; the analysis does not establish a direct coupling between them.
- The inverse relationship becomes a functional tradeoff only if a higher loading threshold is interpreted as protection against unwanted loading.

**Discussion source:** `10.1:P1-P3` for the separation side and the earlier synthesis; `7.1:P2` for the loading-threshold side; `3:P3` for the common state-geometry basis. Recast the obsolete readable-versus-robust tradeoff language in measured terms.

**Figure support:** Current Figure 9A-B for loading threshold and 9D-E for active–background separation; current Figure 9C only for the hypothetical competitive interpretation.

**Suggested references:** None. This paragraph synthesizes two quantities measured in the present model.

**Checks before drafting:** State the direction explicitly: greater fidelity accompanies a lower loading threshold. Use `inverse relationship`, not `coupling`. Do not present the relationship as an inherent tradeoff between fidelity and intentional loading.

#### Paragraph 2 — A fidelity–protection tradeoff requires a competitive multi-population interpretation

- In a competitive multi-population circuit, a higher threshold for loading a non-active population could reduce the chance that distractor input recruits it and suppresses the currently active population, creating a possible fidelity–protection tradeoff.
- Relate this interpretation cautiously to distinctions between prioritized representations and representations shielded from interference.
- The inference remains conditional because the present single-module model does not include lateral competition or test distractor-driven replacement.

**Discussion source:** The Section `11` notes on Lorenc, Zhang and Lewis-Peacock, Myers/Zokaei, van Ede, and de Vries; `7.2:P4-P6` for alpha-related protection and selective deprioritization; `10.2:P2` for the precision side; `10.1:P3` only as the model-side transition.

**Figure support:** Current Figure 9C illustrates the hypothetical multi-population interpretation but does not test it.

**Suggested references:** Lorenc et al. (2021); van Ede et al. (2018); de Vries et al. (2020); Zhang and Lewis-Peacock (2023) as a qualification; optionally Myers et al. (2015) together with Zokaei et al. (2014) if the TMS-susceptibility example is retained.

**Checks before drafting:** Retain this paragraph only if the interpretation can be stated without obscuring the direct inverse relationship. Label protection as conditional and competition-dependent; a non-interacting two-population analysis would not establish it.

### 5.2. Scope and broader implications

#### Paragraph 1 — The direct results concern mean-rate effects of externally driven oscillations in a single WM circuit

- Delimit the direct claim to one deliberately selected parameter set of a bistable excitatory–inhibitory circuit with STP and externally imposed oscillations.
- Distinguish the periodic solutions characterized with harmonic balance from the transient loading and switching dynamics examined in simulation.
- The model does not generate the oscillations endogenously or include inter-population competition, and the analysis does not address effects based on spike timing, synchrony, or communication. These features and mechanisms can coexist with the modeled mean-rate route.

**Discussion source:** `1:P1` and `1:P3-P5` for the method, external input, and model scope; `4:P2` and `4:P6` for the single E/I+STP circuit; `2.3:P1` for deliberate parameter selection; `7.1:P2` for stationary prediction versus transient simulation; `2.4:P1`, `2.4:P3`, and `2.4:P5` for mechanisms outside the direct claim; `9.2:P1` as an optional example separating imposed gamma from gamma accompanying reactivation.

**Figure support:** Current Figure 1 establishes the harmonic-balance/simulation relation; current Figures 7-8 exemplify the distinction between periodic-state analysis and transient loading simulations. Do not turn this scope paragraph into a figure inventory.

**Suggested references:** At most one or two citations already introduced in Section 1.1 Paragraph 2 if a concrete example of a complementary timing- or communication-based mechanism is retained; no new literature set is needed.

**Checks before drafting:** Do not repeat the full tuning caveat, fidelity definition, or competition qualification. Replace the vague language of a `route from input to control` with the directly delimited model scope.

#### Paragraph 2 — Frequency- and state-dependent mean-rate shifts link oscillatory input to several WM consequences

- Identify the common dynamical basis of the preceding results: periodic input changes mean firing rates in a frequency- and state-dependent manner, producing different displacements of the background, unstable, and active solutions.
- Differences among these displacements account for the changes in loading, retention, state transitions, and active–background firing-rate separation within the model.
- Harmonic balance provides a common description of the periodic response and its zero-frequency mean component.

**Discussion source:** `2.1:P1` for frequency-dependent E/I entrainment and mean shifts; `2.4:P1` for the distinction from within-cycle mechanisms; `3:P2-P3` for the forced-state geometry; `7.1:P1-P2`, `8.1:P1`, `9.1:P1`, and `10.1:P1-P3` as the result reservoir; `7.4:P1` for the updating-versus-preservation frame; `1:P1` and `1:P3` for the final harmonic-balance clause.

**Figure support:** Current Figures 1 and 3-9 collectively. Do not enumerate them in the final paragraph.

**Suggested references:** None. End on the contribution of the present paper rather than on a literature claim or future program.

**Checks before drafting:** Preserve the sequence from oscillatory input to mean-rate shifts to state displacements to WM consequences. Do not assign agency to solutions, states, or parameter sets, and do not overstate harmonic balance as the physical source of the effects.
