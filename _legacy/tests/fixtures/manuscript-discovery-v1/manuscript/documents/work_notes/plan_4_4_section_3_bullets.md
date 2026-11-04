# Discussion Section 3 – paragraph bullets

Date: 2026-10-28.

Status: the author approved the six paragraph groups and existing factual bullets on 2026-10-28. Revised purposes, narrative cores, intended conclusions, and added development notes follow the author’s clarified P1/P2 division and remain for review. The accepted factual bullets, paragraph labels, and reference selection are retained.

Basis: Section 3 of [Plan_4_4_with_Discussion_sources_2.docx](Plan_4_4_with_Discussion_sources_2.docx), with the author's subsequent corrections to 3.1:P2. Full source excerpts are retained in [Section 3 source passages](plan_4_4_section_3_sources.md). Paragraph bullets are a content workspace, not a continuous statement plan or publication prose.

## Section role and argument

**Paragraph division:** P1 develops the WM consequences of our harmonic-balance results within the model representation established in Section 2. P2 establishes how those results relate to the literature. Both analytical predictions and numerical trajectories can be described in dynamical-system or WM-functional terms.

**Large-scale context:** Section 1.2 establishes the harmonic-balance construction and its time-averaged phase-plane representation. Section 2 establishes the WM representation and state-dependent effects of oscillatory input. Section 3 applies that framework to loading, erasure/activation, and conditional retention. Each narrative core should state the contribution of its paragraph within this progression.

**Role of numerical confirmation:** In 3.1, brief-stimulus simulations qualitatively test the transfer from a critical tonic-offset proxy to transient loading. In 3.2 and 3.3, simulations check the analytically described response to oscillatory input and illustrate its dynamics. The correspondence between circuit activity and WM operations is fixed by the model representation.

**Comparison levels in P2:** use WM-functional language for encoding, filtering, erasure, and retention; use firing rates, bursting, or other physiological quantities when those are the measured comparison; use dynamical-system language when comparing mechanisms across models. Each comparison should establish a relation to our result.

Section 2 establishes the WM model, state-dependent responses, and the time-averaged configuration of stable and unstable solutions. Section 3 develops how oscillatory input facilitates or impedes loading, can thereby support protection from unwanted input, produces erasure or activation at stronger amplitudes, and sustains activity initiated by a stimulus in the lower-tonic-input model variant.

**Entry:** the reader knows the background and active regimes and their time-averaged representation. Begin with gamma-facilitated and AB-impeded loading, explaining the opposite threshold changes through the time-averaged state geometry.

**Exit:** the reader understands how periodic input can lower or raise the WM loading threshold, produce erasure or activation at stronger amplitudes, and sustain stimulus-induced activity under metastable conditions. Section 3.1 develops the possible protection against unwanted loading associated with a higher threshold. Active–background E-rate separation and fidelity belong to Section 4; their inverse relationship with loading threshold and the conditional fidelity–protection tradeoff belong to Section 5.

## Proposed paragraph plan

The labels below identify paragraph jobs for planning; they are not manuscript subsection headings. Each Narrative core gives the paragraph’s context, central contribution, and implication in a short segment. Read the six cores together as a thin narrative skeleton; the Content lists retain the detailed evidence and logical explanations. These additions do not convert the lists into a full statement plan or manuscript prose.

## 3.1. Frequency-dependent modulation of the WM loading threshold

### 3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it

**Purpose:** Explain how the harmonic-balance description of time-averaged E/I geometry accounts for gamma-facilitated and AB-impeded loading in the selected circuit. Motivate the critical tonic offset as a loading-threshold proxy and explain how brief-stimulus simulations support its use for transient loading.

**Narrative core:** In our circuit, gamma reduces the additional tonic excitation needed to eliminate the background regime, whereas AB increases it. The critical offset calculated with harmonic balance serves as our proxy for the WM loading threshold. Brief-stimulus simulations support this account of gamma-facilitated and AB-impeded loading.

**Intended conclusion:** Harmonic balance helps us account for gamma-facilitated and AB-impeded loading by quantifying the additional tonic excitation needed to eliminate the background regime. Qualitative agreement with brief-stimulus simulations supports using this tonic-input account to interpret transient loading under the tested conditions.

**Content:**

- For the selected bistable parameter set, gamma lowers the WM loading threshold and AB raises it, relative to the circuit without oscillatory input. A weaker stimulus is therefore sufficient for loading under gamma, whereas loading under AB requires a stronger stimulus.
- The loading threshold is the minimum stimulus amplitude needed to initiate persistent activity from background under a specified stimulus protocol. Harmonic balance describes periodic responses after transients have decayed. To estimate loading effects with this method, we determine the additional tonic excitation at which the background state in the time-averaged system ceases to exist. This critical tonic offset approximates the threshold for a long stimulus; simulations test whether the same qualitative gamma/AB effects hold for finite-duration stimuli.
- Oscillation-induced mean-rate shifts alter this critical tonic offset: less additional excitation is needed under gamma and more under AB. The positions of the background and unstable states in the time-averaged firing-rate plane help explain these effects. Firing-rate distance describes the separation of solutions; the critical offset measures the additional external input needed to eliminate the background state.
- In the finite-duration simulations, gamma enables loading by a stimulus that is ineffective on its own. AB prevents loading by a stimulus that is effective on its own. After successful loading, activity remains elevated after both the stimulus and gamma end. Retention in this bistable circuit thus persists without continued gamma, unlike the condition considered in Section 3.3.
- The timing controls distinguish these loading effects from direct activation or erasure. At the tested amplitudes, gamma applied after an ineffective stimulus leaves the circuit in the background regime; AB applied after successful loading leaves the circuit in the active regime. Gamma facilitates loading and AB prevents it when the oscillatory input overlaps the stimulus. Stronger gamma can activate the circuit on its own, and stronger AB can terminate persistent activity, as considered in Section 3.2.
- **Development note, proxy rationale:** Results Section 2.6 motivates the estimate by treating a positive tonic offset as a long loading pulse. Under a given oscillatory input, an offset above the critical value at the bifurcation removes the background regime; holding that offset long enough allows activity to settle into the active regime. Removing the offset restores the original bistable input conditions, under which activity can remain active. This is the rationale for using the critical tonic offset as a proxy for the stimulus amplitude needed for loading.
- **Development note, parameter comparison and transient test:** Locate the bifurcation by comparing solutions at different fixed tonic offsets. The actual loading protocol has a finite stimulus duration, and its threshold depends on that protocol. The simulations test whether gamma-facilitated and AB-impeded loading also occur with brief stimuli; the critical offset and finite-stimulus threshold remain distinct quantities.
- **Development note, model construction and claim scope:** Harmonic balance guided parameter selection as part of constructing the model account. Its description of the mean-rate geometry and critical tonic offsets belongs to that same construction. Frame the selected circuit as reproducing oscillatory effects on loading, consistent with the conclusion of Section 2. The additional check concerns the qualitative applicability of the tonic-offset proxy to brief-stimulus loading.
- **Development note, paragraph scope:** Section 1.2 establishes the harmonic-balance construction and its time-averaged phase-plane representation; Section 2 establishes their use in the WM model. This paragraph applies that framework to the loading proxy and the opposite gamma/AB loading effects. The additional role of the brief-stimulus simulations is to test whether this tonic-input account applies qualitatively to transient loading.

**Register and modality:** a deliberately constructed account of loading in the selected bistable circuit, with harmonic balance guiding parameter selection and supplying the tonic-offset description. Brief-stimulus simulations support the qualitative use of that description for transient loading. The critical tonic offset and the protocol-dependent finite-stimulus threshold remain distinct.

**Premise → operation → consequence:** Harmonic balance describes the selected circuit's time-averaged geometry → use the critical tonic offset as a loading-threshold proxy → brief-stimulus simulations support a qualitative account of gamma-facilitated and AB-impeded loading.

**Sources:** Discussion `7.1:P1-P2`; Results Section 2.6, especially the critical-offset argument and the stimulus-timing comparison. See the [retained source passages](plan_4_4_section_3_sources.md#31p1) and [current source checks](plan_4_4_section_3_sources.md#reference-selection-audit-for-31p2).

**Reference roles and checks:** No external reference is needed for the directly demonstrated loading result. Section 2 supplies the state-configuration premise; P2 positions the result relative to experiments and prior models.

**Figure support:** Current Figure 7 for the critical tonic-offset estimate and Figure 8 for finite-stimulus loading and timing controls. Figure 4A–C supplies the previously established state geometry. Figure 8's panel-label discrepancy remains recorded in working state.

**Boundary:** Do not repeat the complete stable/unstable-state inventory from Section 2 or treat mean-rate distance as an input threshold. The directional finite-stimulus comparison does not establish numerical equality with the tonic-offset estimate.

### 3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection

**Purpose:** Establish how our loading result relates to experimental encoding and input filtering and to earlier oscillatory gating models. Identify the E/I mean-rate mechanism supplied by our analysis and the conditional protection hypothesis it motivates for competitive circuits.

**Narrative core:** Experimental findings link gamma to encoding and AB to suppression of incoming information. Earlier gating models provide a functional precedent for oscillatory control of loading. Our E/I circuit provides a mean-rate mechanism for loading control; protection is a further hypothesis for competitive circuits.

**Intended conclusion:** The comparison places our loading-threshold mechanism alongside experimental encoding and filtering findings and earlier gating models. Together with the modeled threshold increase, these comparisons motivate a possible protective role for AB in a competitive circuit.

**Content:**

- The higher loading threshold under AB suggests a possible mechanism for protecting stored information. In a circuit with competing memory populations, AB could hinder distractor loading into a non-active population and thereby reduce interference with an active population. Testing this protection mechanism requires a circuit with inter-population competition.
- Primate recordings provide a joint gamma/beta comparison. [Lundqvist et al. (2016)](https://doi.org/10.1016/j.neuron.2016.02.028) found increased gamma and reduced beta during encoding, with gamma bursts at sites where spiking carried stimulus information. The association of encoding with increased gamma and reduced beta is consistent with our modeled facilitation under gamma and impeded loading under AB. Simultaneous spiking and field recordings make this the closest physiological comparison.
- Human studies provide complementary evidence for gamma-related encoding and AB-related suppression. [Mainy et al. (2007)](https://doi.org/10.1002/hbm.20264) linked the timing of gamma activity to the availability of both the item and the instruction to memorize it, distinguishing instructed encoding from stimulus presentation alone. [Bonnefond and Jensen (2012)](https://pubmed.ncbi.nlm.nih.gov/23041197/) found increased alpha before anticipated distractors during retention, with pre-distractor alpha power predicting performance. [Liljefors et al. (2024)](https://doi.org/10.1038/s41467-024-53257-7) linked alpha and beta bursts to reduced processing of incoming stimuli, with differences between bands and regions. These associations motivate the encoding and protection interpretations of the modeled threshold changes.
- [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110) demonstrated selective loading blockade under theta input: new stimuli fail to initiate persistent activity while established activity persists. This function resembles the proposed protective role of weaker AB in our model, although the mechanism underlying their selective theta effect was not established. Omit their beta–gamma loading discussion from the comparison because it did not demonstrate that effect, as clarified by the author.
- Our E/I analysis specifies how entrainment and mean-rate shifts can produce frequency- and amplitude-dependent changes in the loading threshold. Harmonic balance estimates those changes through the critical tonic offset, and finite-duration simulations test their consequences for loading. The resulting mechanism could support protection in a competitive circuit by raising the input required to load a distractor.
- **Development note, comparison level:** Relate human encoding and filtering findings to the WM functions they measure. Use the primate spiking/field recordings for the closer physiological comparison. Compare the earlier gating model by the operations it permits or prevents, keeping its different frequency assignment explicit.
- **Development note, paragraph role:** Make the comparisons establish what our loading result adds to existing gating accounts. The protection hypothesis follows from that comparison and requires competition between memory populations; the detailed loading derivation belongs in P1.

**Register and modality:** model-based interpretation and comparison with empirical associations and a prior model. Loading-threshold changes are demonstrated here; protection against competitive replacement is a hypothesis for a competitive circuit.

**Premise → operation → consequence:** P1 links our harmonic-balance result to loading → compare that loading effect with encoding, filtering, and earlier gating models → identify the E/I mean-rate account contributed here and its conditional extension to protection.

**Sources:** Discussion `7.1:P1-P2`, `7.2:P2-P4`, and `7.3:P1`; Results Section 2.6. Section 2 P3 supplies the evidence hierarchy: joint primate oscillation/spiking evidence first, then complementary human evidence for gamma and AB. The competitive-circuit interpretation is retained from Plan 4.4 Section 3.1 P2. Primary passages, reference-selection reasons, and recent alternatives are recorded in the [source audit](plan_4_4_section_3_sources.md#reference-selection-audit-for-31p2).

**Reference roles and checks:** Lundqvist (2016) supplies the closest joint primate gamma/beta encoding comparison. Mainy (2007) supplies human gamma tied to instructed encoding; Bonnefond–Jensen (2012) supplies human alpha and anticipated distraction; Liljefors (2024) supplies recent human alpha/beta filtering evidence and a boundary on AB grouping. Dipoppa–Gutkin (2013) supplies the closest functional model precedent. Haegens (2010), which reports both gamma enhancement and AB suppression during human encoding, and McGill–Kieffaber (2024), which reports human gamma during sequence encoding, remain checked alternatives. Human evidence is available for both sides, but none of the selected experiments measures the modeled loading threshold.

**Figure support:** Figures 7–8 establish the loading effects; Figure 9A–B summarizes the critical-offset estimate. Figure 9C illustrates only the hypothetical competitive-circuit protection interpretation.

**Boundary:** Each citation must explain a correspondence, difference, or contribution of our model. Leave the fidelity–protection comparison to Section 5. Do not add general oscillatory transmission theory, a species-by-species survey, or further encoding examples without a distinct argumentative need.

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

## 3.3. Gamma-supported WM retention

### 3.3:P1 – Gamma sustains stimulus-induced activity but does not activate the circuit by itself

**Purpose:** Explain gamma-supported retention in the lower-tonic-input variant through the coexistence of stable active and background regimes identified by harmonic balance. Develop the distinction between sustaining stimulus-initiated activity and activating the circuit from background.

**Narrative core:** In the lower-tonic-input circuit, stimulus-induced activity decays. Gamma-induced mean-rate shifts create a stable active regime alongside a stable background regime. The modeled retention is conditional: a stimulus initiates the activity, and continued gamma sustains it.

**Intended conclusion:** Gamma can sustain stimulus-initiated memory activity in the lower-tonic-input circuit while the background regime remains stable.

**Content:**

- This example uses a model variant with lower tonic excitation than in Sections 3.1–3.2. At this fixed tonic input, the background state is the only stable state in the absence of oscillatory input. A stimulus produces elevated activity that decays slowly back to background after stimulus offset. This prolonged transient represents temporary retention and defines the metastable condition considered here.
- With gamma input, the circuit supports stable active and background oscillatory regimes. Gamma-induced mean-rate shifts thus make this lower-tonic-input circuit bistable. This extension of the bistable range provides a basis for gamma-supported retention at the lower tonic input.
- In simulations, gamma begins after stimulus offset, while activity is still elevated, and sustains that activity for the duration of the gamma input. After gamma ends, activity decays back to background. The stable active regime can persist for as long as gamma remains present; the simulations illustrate that persistence over the simulated interval.
- The same gamma input applied from the background state without a preceding stimulus leaves the circuit in the background regime. Retention under these conditions requires both stimulus-induced activation and continued gamma support. This differs from Section 3.1, where activity persists after gamma ends, and Section 3.2, where stronger gamma activates the circuit on its own.
- **Development note, paragraph role:** Explain gamma-supported bistability as the dynamical basis of retention in this model variant. Prior stimulus activation and continued gamma specify the retention scenario. Numerical trajectories confirm the expected behavior and illustrate the time course. The paragraph’s conclusion concerns gamma’s supporting role in this setting.
- **Development note, confirmation:** Gamma is applied while stimulus-induced activity remains elevated. Its stabilizing effect, persistence during continued forcing, and the background response are features of the analyzed model setting. Keep simulation agreement as a check on that description, rather than presenting the stimulus and gamma conditions as newly discovered requirements.

**Register and modality:** conditional gamma-supported retention in the lower-tonic-input variant. Prior stimulus activation and continued gamma define the retention scenario; numerical trajectories confirm the analytical description and illustrate its time course.

**Premise → operation → consequence:** Stimulus-induced activity is transient at the fixed lower tonic input → gamma-induced mean-rate shifts support stable active and background oscillatory regimes → this is the dynamical setting for retention supported by gamma after stimulus activation.

**Sources:** Discussion `9.1:P1` and the verified model description in `9.2:P1`; Results Section 2.5. See the [retained passages](plan_4_4_section_3_sources.md#33p1).

**Reference roles and checks:** No external citation is needed for this result. P2 compares it with earlier models and the experimental evidence.

**Figure support:** Figure 6A–B for gamma-induced bistability; Figure 6D for slow decay without gamma; Figure 6E for the absence of gamma-only activation; Figure 6F for activity sustained during continued gamma input.

**Boundary:** Do not describe the transient activity as a stable active state before gamma is applied. Do not call this activity-silent storage: the modeled transient has elevated firing. Keep the lower tonic input explicit and retain both the stimulus requirement and the requirement for continued gamma.

### 3.3:P2 – Gamma can accompany memory reactivation or provide ongoing support for retention

**Purpose:** Position our retention result relative to models of gamma-associated reactivation and gamma-supported persistence. Identify what the common E/I framework adds and relate the modeled supporting role to the physiological retention evidence at the level each source supports.

**Narrative core:** Earlier models include gamma generated during reactivation and external gamma that sustains retention. We relate gamma-supported retention to loading and erasure through one E/I mean-rate framework. Whether physiological gamma supplies this conditional support for retention remains an experimental question.

**Intended conclusion:** Gamma-supported retention has established modeling precedents, including an E/I mean-rate account. We analyze gamma-supported retention alongside loading and erasure in a common harmonic-balance framework. Whether physiological gamma provides the modeled conditional support remains an experimental question.

**Content:**

- Gamma can arise within a memory circuit during reactivation, or arrive as an external input that supports retention. In [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), synaptic augmentation permits recently active memory populations to reactivate, with gamma generated during those episodes. We apply gamma externally to test its ability to sustain stimulus-induced activity.
- Earlier models already establish this supporting role for external gamma through different circuit mechanisms. [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944) provide the closest E/I rate-model precedent: gamma increases mean excitation and stabilizes initially metastable activity. [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430) obtain gamma-supported persistence in an excitatory network through nonlinear synchronization.
- Recordings relate gamma to neural activity during retention. In primates, gamma bursts accompany delay-period reactivation at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)). Human recordings show gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)). These observations provide physiological context for the models' prediction that gamma can support retention.
- Our analysis places gamma-dependent retention alongside gamma-facilitated loading and AB-induced erasure within one E/I mean-rate framework. The conditional-retention result yields a specific physiological prediction: gamma input sustains stimulus-induced memory activity, whereas the same input applied from the background state leaves the population in the background regime. A physiological test would compare the persistence of memory-related activity under gamma after a stimulus with the response to the same gamma input applied from background.
- **Development note, comparison level:** Distinguish gamma generated during reactivation from externally supplied gamma by its causal role in the compared models. Novikov et al. (2021) already provide an E/I mean-rate explanation of stabilization; our comparative conclusion concerns the common harmonic-balance treatment of retention, loading, and erasure.
- **Development note, experimental relation:** Use the human and primate recordings to discuss gamma during retention, with item-informative spiking providing the closer physiological comparison. Keep the open question specific: whether the same gamma input sustains previously activated memory activity and leaves a circuit started from background in the background regime.

**Register and modality:** established model mechanisms and primate/human gamma associations during retention.

**Premise → operation → consequence:** P1 links our harmonic-balance result to conditional retention → compare the role of gamma and the supporting mechanisms in earlier models, then relate them to retention recordings → identify the contribution of the common framework and the physiological supporting role still to be tested.

**Sources:** Discussion `9.2:P1`, subject to the corrected Novikov citation and the distinction between elevated transient activity and activity-silent storage; Results Section 2.5. Primary passages and source limits are recorded in the [source audit](plan_4_4_section_3_sources.md#source-checks-and-reference-selection-for-32-and-33).

**Reference roles and checks:** Lundqvist (2011) distinguishes gamma accompanying reactivation from externally supplied gamma; Novikov, Zakharov, Moiseeva, and Gutkin (2021) is the resolved E/I retention precedent; Schmidt (2018) supplies a different stabilization mechanism. Lundqvist (2016) and Haegens (2010) give parallel primate/human retention context. General synaptic-memory and activity-silent references are unnecessary unless those mechanisms become part of the argument.

**Figure support:** Figure 6 establishes the present conditional-retention result. The cited studies provide theoretical or physiological comparisons, not validation of this figure's mechanism.

**Boundary:** No matched experiment testing whether continued gamma sustains already activated WM activity, while the same input fails to activate the circuit from background, was verified in the checked sources. Do not identify slowly decaying elevated activity with silent synaptic storage.
