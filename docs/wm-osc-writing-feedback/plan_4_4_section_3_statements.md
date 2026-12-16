# Discussion Section 3: statement plan

**Status:** Revised statement plan for author review, 2026-10-28. Narrative binding, statement positions, and content selection have been repaired following the author's requested evaluation loop. The six paragraph groups and reference selection are retained; statement wording and internal order remain for review.

**Basis:** [Section 3 paragraph bullets](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_bullets.md), the author's subsequent clarifications recorded there, and [Section 3 source passages and audit](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_sources.md). The source inventory and original source quotations are unchanged. Sections 1 and 2 supply the format and established entry context.

**Form:** Ordered statements, not polished manuscript prose. Numbering identifies steps within each paragraph and does not prescribe final sentence boundaries. Paragraph labels are planning aids, not additional manuscript subsection headings.

**Section contract:** Apply the established harmonic-balance framework to WM loading, direct erasure/activation, and conditional retention. Each P1 develops our model result and its WM meaning; each P2 positions that result relative to prior work. Active–background E-rate separation and fidelity remain in Section 4, and the fidelity–protection comparison remains in Section 5.

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. Oscillation-dependent changes in critical tonic-input values provide a basis for estimating the excitation required to load WM.
2. The loading threshold is the minimum stimulus amplitude required to initiate persistent activity from background under a specified stimulus protocol.
3. Because harmonic balance describes settled periodic responses, we used the critical additional tonic excitation at which the background regime disappears as a proxy for this threshold.
4. An offset above this critical value, held long enough for activity to settle into the active regime, represents a long loading pulse; persistent activity can continue after offset removal restores bistability.
5. Oscillation-induced mean-rate shifts lower this critical offset under gamma and raise it under AB relative to the unforced circuit (Fig. 7).
6. Brief-stimulus simulations showed the corresponding loading effects: gamma enabled loading by an otherwise ineffective stimulus, whereas AB prevented loading by an otherwise effective stimulus (Fig. 8). After successful loading under gamma, activity persisted after both the stimulus and gamma ended.
7. At the tested amplitudes of oscillatory input, loading modulation required overlap with the stimulus; gamma applied after an ineffective stimulus did not activate the circuit, and AB applied after loading did not erase the memory (Fig. 8).
8. Agreement with the brief-stimulus results supports the critical-offset proxy as a qualitative account of gamma-facilitated and AB-impeded loading under the tested protocols.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. These opposite loading effects are consistent with increased gamma and reduced beta during encoding at primate prefrontal sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
2. In human intracranial recordings, the timing of gamma activity followed the availability of both the item and the instruction to memorize it, linking gamma to instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)).
3. Complementary human evidence links alpha to anticipated distraction and AB to filtering of incoming stimuli: pre-distractor alpha power predicted performance ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)), and alpha/beta bursts were associated with reduced stimulus processing, with effects differing by band and region ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
4. In an earlier oscillatory gating model, beta–gamma permitted loading, whereas theta blocked new loading while preserving previously established activity ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)).
5. Our harmonic-balance analysis specifies how E/I entrainment and mean-rate shifts can change the loading threshold, providing a circuit mechanism for oscillatory control of loading.
6. We therefore suggest that, in a circuit with competing memory populations, AB could protect stored content by impeding distractor loading into a non-active population. This protective effect requires testing in a competitive circuit.

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit**

1. At baseline tonic input, the weaker oscillatory input considered above preserves both the background and active regimes.
2. At stronger amplitudes, oscillation-induced mean-rate shifts can eliminate one regime, allowing oscillatory input alone to erase WM content or activate the circuit.
3. For these comparisons, we held baseline tonic input fixed and added zero-mean sinusoidal input.
4. Under strong AB input, harmonic balance predicts only the background oscillatory regime, so applying this input during persistent activity erases the memory (Fig. 4D/E).
5. Under strong gamma input, only the active oscillatory regime remains, allowing gamma alone to activate a circuit initially at background (Fig. 4D/F).
6. Simulations confirm both predicted transitions (Fig. 5H/I); after erasure, activity remains at background when AB ends and bistability is restored.
7. The harmonic-balance account therefore extends from changes in loading threshold to direct switching through loss of an oscillatory regime.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1. Earlier excitatory-network models also reproduce oscillatory WM erasure ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110); [Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)).
2. [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430) relate erasure to synchronization-driven instabilities of the active regime; our E/I analysis relates erasure to the mean-rate shifts that also raise the loading threshold.
3. After the trial, primate prefrontal sites whose spiking had carried item information showed higher beta and lower gamma burst rates than non-informative sites, while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). The authors proposed a role for post-trial beta in clearing or reallocating WM contents.
4. Human posterior-alpha increases also accompanied inhibition of stored items made irrelevant by a cue ([Schneider et al., 2019](https://doi.org/10.1016/j.bbr.2018.10.020)). This comparison concerns suppression of existing content; complete erasure is a stronger outcome than that experiment establishes.
5. In a review, [Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that intermediate beta during retention protects WM from interference, whereas stronger post-trial beta contributes to clearance.
6. Our amplitude-dependent AB effects suggest a possible circuit basis for this distinction: weaker AB raises the loading threshold and could impede competing distractor loading, whereas stronger AB eliminates the active regime.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity but does not activate the circuit by itself**

1. After successful loading in the bistable circuit, activity persists when gamma ends; we used a lower-tonic-input variant to examine retention that depends on continued gamma.
2. Without oscillatory input, this variant has only a stable background state, and stimulus-induced elevated firing decays slowly after stimulus offset (Fig. 6B/D).
3. Gamma-induced mean-rate shifts extend the bistable range to this tonic-input value, so stable active and background oscillatory regimes coexist during forcing (Fig. 6A/B).
4. Consistent with this analysis, gamma applied after stimulus offset while activity remains elevated sustains that activity throughout the simulated gamma interval; activity decays when gamma ends (Fig. 6F).
5. The same gamma input applied from background without a preceding stimulus leaves the circuit in the background regime (Fig. 6E).
6. The coexistence identified by harmonic balance therefore supports conditional retention: a stimulus initiates the activity, and continued gamma sustains it while the background regime remains stable.

**3.3:P2 – Gamma can accompany memory reactivation or provide ongoing support for retention**

1. Gamma is generated during memory reactivation in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), whereas external gamma sustains activity initiated by a stimulus in our circuit.
2. The supporting role of externally applied gamma has a direct E/I rate-model precedent: gamma increases mean excitation and stabilizes initially metastable activity in [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944).
3. Gamma-supported persistence also occurs in an excitatory network through nonlinear spike synchronization ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)), providing a different circuit mechanism for the same supporting function.
4. Physiological recordings associate gamma with retention: gamma bursts occur during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings show gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
5. Our analysis places gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.
6. A physiological test of this proposed supporting role would apply the same gamma input after stimulus-induced activation and from background, asking whether it sustains elevated activity in the first condition and leaves activity at background in the second.

## Annotated view

The numbered statements reproduce the continuous view verbatim. Each annotation records the statement's function, evidence level, and source support.

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

**Paragraph job:** Apply Section 2's critical-input analysis to the loading question, justify the tonic-offset proxy, and establish its qualitative applicability to brief-stimulus loading.

**Register:** Inherited critical-input premise and loading definition; proxy rationale; opposite gamma/AB effects; transient test and timing controls; qualified loading conclusion.

1. Oscillation-dependent changes in critical tonic-input values provide a basis for estimating the excitation required to load WM.
   - **Role:** Carry Section 2's critical-input analysis into the local loading question before defining the threshold and its proxy. **Status:** Authors' analytical rationale, not a new general method claim. **Support:** Section 2:P2.5–6, Results Section 2.6, and the approved loading-proxy rationale. The next statements identify the particular critical value used for loading; the full stable/unstable-state inventory is not repeated.
2. The loading threshold is the minimum stimulus amplitude required to initiate persistent activity from background under a specified stimulus protocol.
   - **Role:** Define the quantity before introducing its proxy. **Status:** Operational definition. **Support:** Main terminology and the approved 3.1:P1 bullets. Under forcing, loading is a background-to-active regime transition; without forcing, the corresponding objects are fixed points. Stimulus duration and timing are part of the protocol.
3. Because harmonic balance describes settled periodic responses, we used the critical additional tonic excitation at which the background regime disappears as a proxy for this threshold.
   - **Role:** Explain why the analytical loading account uses a tonic offset. **Status:** Authors' modeling and analytical choice. **Support:** Results Section 2.6, p. 19, and source passage 7.1:P2. The bifurcation is located by comparing solutions at different fixed offsets, not by interpreting a parameter sweep as a temporal trajectory.
4. An offset above this critical value, held long enough for activity to settle into the active regime, represents a long loading pulse; persistent activity can continue after offset removal restores bistability.
   - **Role:** Supply the physical rationale connecting the critical offset to loading. **Status:** Long-pulse interpretation motivating the proxy. **Support:** Results Section 2.6, p. 19, and the source audit's loading-proxy rationale. The offset is applied and removed in this explanatory protocol. This is distinct from comparing the settled solutions at fixed offsets in statement 3.
5. Oscillation-induced mean-rate shifts lower this critical offset under gamma and raise it under AB relative to the unforced circuit (Fig. 7).
   - **Role:** Explain the opposite loading effects through the analyzed mean-rate mechanism. **Status:** Present-model harmonic-balance result. **Support:** Results Section 2.6 and Fig. 7. The intersections of the nullcline-like E/I curves identify the relevant solutions in the time-averaged firing-rate plane. Mean-rate distance from an unstable state is not equated with an external-input threshold.
6. Brief-stimulus simulations showed the corresponding loading effects: gamma enabled loading by an otherwise ineffective stimulus, whereas AB prevented loading by an otherwise effective stimulus (Fig. 8). After successful loading under gamma, activity persisted after both the stimulus and gamma ended.
   - **Role:** Test whether the tonic-offset account transfers qualitatively to transient loading. **Status:** Direct numerical result for the tested finite-duration protocols. **Support:** Results Section 2.6, p. 23, and Fig. 8. Use the figure-level citation because the caption and body disagree on panel labels; the body and figure identify D for prevented loading and E for facilitated loading. Persistence after gamma ends distinguishes this bistable example from Section 3.3.
7. At the tested amplitudes of oscillatory input, loading modulation required overlap with the stimulus; gamma applied after an ineffective stimulus did not activate the circuit, and AB applied after loading did not erase the memory (Fig. 8).
   - **Role:** After the brief-stimulus comparison, establish why the effects concern loading modulation and prepare the distinction from direct switching in 3.2. **Status:** Timing-control result restricted to the tested amplitudes and protocols. **Support:** Results Section 2.6, p. 23, and Fig. 8G–J. Both controls and the overlap condition remain; their separate trial descriptions are compressed.
8. Agreement with the brief-stimulus results supports the critical-offset proxy as a qualitative account of gamma-facilitated and AB-impeded loading under the tested protocols.
   - **Role:** Conclude on what the harmonic-balance loading account establishes. **Status:** Supported methodological and model interpretation. **Support:** Statements 3–7 and Results Section 2.6. Agreement concerns the directions of modulation; no numerical equality between the critical offset and a finite-stimulus threshold is asserted.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

**Paragraph job:** Position the loading result relative to encoding and filtering evidence and earlier gating models, then develop the conditional protection interpretation.

**Register:** Empirical associations organized by their relation to loading; functional modeling precedent; present E/I mechanism; hypothesis requiring competition.

1. These opposite loading effects are consistent with increased gamma and reduced beta during encoding at primate prefrontal sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
   - **Role:** Connect P1's loading result to the closest joint oscillation/spiking comparison. **Status:** Functional correspondence with an empirical association. **Support:** Lundqvist 2016, indexed primary attachment LRYYZR7X, encoding-related gamma modulation, stronger beta suppression at gamma-modulated sites, and informative-spiking Results. This preserves the joint gamma/beta comparison rather than assigning one band to each species.
2. In human intracranial recordings, the timing of gamma activity followed the availability of both the item and the instruction to memorize it, linking gamma to instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)).
   - **Role:** Extend the encoding comparison to human evidence that distinguishes memorization from sensory presentation alone. **Status:** Attributed experimental result and its encoding interpretation. **Support:** Mainy, indexed attachment CLNYWGMD, BEFORE/AFTER cue manipulation and Results. The issue year is 2007. This is not a measurement of the model's loading threshold.
3. Complementary human evidence links alpha to anticipated distraction and AB to filtering of incoming stimuli: pre-distractor alpha power predicted performance ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)), and alpha/beta bursts were associated with reduced stimulus processing, with effects differing by band and region ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
   - **Role:** Supply the suppression/filtering side of the functional comparison. **Status:** Empirical associations, not a causal test of the modeled threshold mechanism. **Support:** Bonnefond–Jensen primary abstract, available in Zotero item JQWZSZYQ; Liljefors primary Results, burst-triggered frequency-tagged processing and regional comparisons. Liljefors attachment 7VUKULUF lacked indexed full text, so the publisher text was read. Band and region differences bound the physiological AB grouping.
4. In an earlier oscillatory gating model, beta–gamma permitted loading, whereas theta blocked new loading while preserving previously established activity ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)).
   - **Role:** Establish the direct functional model precedent and its different frequency assignment. **Status:** Prior computational result. **Support:** Indexed primary attachment RI6HUQGC, oscillation-dependent persistent activity and selective-gating Results. Selective maintenance resembles the proposed protective function of AB here; the comparison does not identify the detailed mechanisms.
5. Our harmonic-balance analysis specifies how E/I entrainment and mean-rate shifts can change the loading threshold, providing a circuit mechanism for oscillatory control of loading.
   - **Role:** State what the present analysis contributes relative to the functional comparisons. **Status:** Demonstrated analytical account in the selected E/I model. **Support:** P1, Results Section 2.6, and the established Section 1–2 framework. This does not claim that oscillatory gating itself is new or repeat the proxy derivation.
6. We therefore suggest that, in a circuit with competing memory populations, AB could protect stored content by impeding distractor loading into a non-active population. This protective effect requires testing in a competitive circuit.
   - **Role:** Conclude with the specific protection hypothesis motivated by the threshold result and literature comparisons. **Status:** Conditional extension beyond the demonstrated loading effect. **Support:** Approved Section 3 bullets, the competitive-circuit interpretation retained in Plan 4.4, and the source audit. Figure 9C is hypothetical. The present single circuit does not test replacement of an existing memory; the fidelity–protection comparison remains in Section 5.

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit**

**Paragraph job:** Distinguish loading modulation with both regimes preserved from direct erasure or activation through regime loss, and explain both with the same E/I mean-rate mechanism.

**Register:** Inherited weaker-input coexistence at baseline; stronger-amplitude consequence and specified protocol; analytical erasure/activation predictions; numerical confirmation; local explanatory conclusion.

1. At baseline tonic input, the weaker oscillatory input considered above preserves both the background and active regimes.
   - **Role:** Supply the prerequisite for the stronger-amplitude comparison before introducing regime loss. **Status:** Present-model coexistence result at baseline tonic input. **Support:** Results Section 2.4 and Fig. 4A–C; approved 3.2:P1 amplitude-comparison bullet. The statement concerns oscillatory forcing without an added loading offset or pulse. During an added loading input, the background regime can disappear as described in 3.1.
2. At stronger amplitudes, oscillation-induced mean-rate shifts can eliminate one regime, allowing oscillatory input alone to erase WM content or activate the circuit.
   - **Role:** Advance from the preserved-regime premise to the stronger-amplitude question answered by the following analytical predictions. **Status:** Present-model capability. **Support:** Results Section 2.4 and source passages 8.1:P1 and 7.1:P3. Weaker and stronger amplitudes are separate conditions, not a ramp during one trial. Regime loss concerns the available solutions; the resulting transitions represent the WM operations.
3. For these comparisons, we held baseline tonic input fixed and added zero-mean sinusoidal input.
   - **Role:** Specify the controlled input protocol before presenting the AB and gamma predictions. **Status:** Stimulation protocol, not an inferred finding. **Support:** Approved 3.2:P1 bullets and Results Section 2.4. There is no added loading pulse or offset during forcing; a stimulus had already activated the circuit before the erasure trial's oscillatory input began.
4. Under strong AB input, harmonic balance predicts only the background oscillatory regime, so applying this input during persistent activity erases the memory (Fig. 4D/E).
   - **Role:** Connect the analytical regime-loss result directly to its WM consequence. **Status:** Harmonic-balance prediction interpreted within the established WM representation. **Support:** Results Section 2.4 and Fig. 4D/E; source 8.1:P1. The active-to-background transition represents erasure; the two descriptions are not separate causal events.
5. Under strong gamma input, only the active oscillatory regime remains, allowing gamma alone to activate a circuit initially at background (Fig. 4D/F).
   - **Role:** Give the parallel activation consequence. **Status:** Present-model analytical prediction. **Support:** Results Section 2.4 and Fig. 4D/F; source 7.1:P3. Activation concerns the single memory circuit and does not show that gamma specifies a stored item's identity.
6. Simulations confirm both predicted transitions (Fig. 5H/I); after erasure, activity remains at background when AB ends and bistability is restored.
   - **Role:** Record the numerical check and distinguish erasure from temporary suppression during forcing. **Status:** Direct numerical confirmation and time course. **Support:** Results Section 2.4, Fig. 5H/I, source 8.1:P1, and approved 3.2:P1 bullets. This is the routine check of the analyzed input conditions, not the proxy-to-transient test used in 3.1.
7. The harmonic-balance account therefore extends from changes in loading threshold to direct switching through loss of an oscillatory regime.
   - **Role:** Conclude the local argument by relating the stronger-amplitude result back to loading modulation. **Status:** Supported synthesis within the selected E/I circuit. **Support:** The coexistence premise in statement 1, analytical predictions in 4–5, numerical confirmation in 6, and Results Sections 2.4 and 2.6. This is the local application to switching, not a repetition of Section 1.2's general phase-plane-extension claim.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

**Paragraph job:** Distinguish the E/I mean-rate erasure account from earlier mechanisms and relate it to suppression, clearance, and the proposed beta-strength distinction.

**Register:** Prior computational erasure and mechanistic comparison; measured burst/spiking and alpha associations; attributed biological interpretation; conditional circuit explanation.

1. Earlier excitatory-network models also reproduce oscillatory WM erasure ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110); [Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)).
   - **Role:** Establish erasure as an existing computational result before identifying the present mechanistic contribution. **Status:** Prior model capability. **Support:** Primary attachments RI6HUQGC and GJ5T6THG, oscillatory clearance Results. Dipoppa–Gutkin use alpha for erasure; Schmidt's single-network example uses beta. The present work does not introduce oscillatory erasure itself.
2. [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430) relate erasure to synchronization-driven instabilities of the active regime; our E/I analysis relates erasure to the mean-rate shifts that also raise the loading threshold.
   - **Role:** Make an exact mechanistic comparison tied to P1's result. **Status:** Attributed prior mechanism and present-model interpretation. **Support:** [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), primary clearance analysis and Fig. 3; Results Sections 2.4 and 2.6. The continuous view concentrates the synchronization comparison on Schmidt's explicit analysis rather than expanding both model histories. It does not imply that prior work lacked bifurcation analysis.
3. After the trial, primate prefrontal sites whose spiking had carried item information showed higher beta and lower gamma burst rates than non-informative sites, while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). The authors proposed a role for post-trial beta in clearing or reallocating WM contents.
   - **Role:** Relate modeled erasure to a physiological clearance interpretation using the actual measured comparison. **Status:** Empirical between-site burst-rate comparison, a temporal decline in spiking information, and the authors' interpretation. **Support:** Indexed primary attachment UT2Z6CXP, post-trial reallocation Results and Discussion. Both burst rates increased overall after the trial; lower gamma here is specifically relative to non-informative sites, not a general post-trial gamma decrease.
4. Human posterior-alpha increases also accompanied inhibition of stored items made irrelevant by a cue ([Schneider et al., 2019](https://doi.org/10.1016/j.bbr.2018.10.020)). This comparison concerns suppression of existing content; complete erasure is a stronger outcome than that experiment establishes.
   - **Role:** Extend the suppression comparison to a primary human study while preserving its evidential limit. **Status:** Experimental association and bounded functional comparison. **Support:** Indexed attachment RRGIKGT6, remember/forget-cue methods and Discussion conclusion. Target selection and distractor inhibition were separable; alpha-related inhibition does not establish the modeled loss of the active regime.
5. In a review, [Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that intermediate beta during retention protects WM from interference, whereas stronger post-trial beta contributes to clearance.
   - **Role:** Introduce the specific biological hypothesis that the model's amplitude dependence can help explain. **Status:** Explicit proposal in a review, not an experimentally established beta-amplitude rule. **Support:** Indexed attachment FU2DZ8RR, WM section and Fig. 1. The authors compare task phases; they do not manipulate beta amplitude at a fixed task phase.
6. Our amplitude-dependent AB effects suggest a possible circuit basis for this distinction: weaker AB raises the loading threshold and could impede competing distractor loading, whereas stronger AB eliminates the active regime.
   - **Role:** Conclude by linking the mechanistic comparison and physiological hypothesis to the modeled amplitude effects. **Status:** Present-model results supporting a conditional biological interpretation. **Support:** P1, Section 3.1, and the source audit. Protection requires competition; the model directly varies forcing amplitude, and no quantitative equivalence between this amplitude and recorded beta power is asserted. No unverified human gamma-only activation comparison is substituted for the missing matched evidence.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity but does not activate the circuit by itself**

**Paragraph job:** Explain gamma-supported conditional retention through the coexistence of active and background regimes in the lower-tonic-input circuit.

**Register:** Explicit model variant and decaying activity; gamma-induced bistability; numerical illustration of the specified retention scenario; conditional WM conclusion.

1. After successful loading in the bistable circuit, activity persists when gamma ends; we used a lower-tonic-input variant to examine retention that depends on continued gamma.
   - **Role:** Establish why the new setting is needed before presenting its unforced and forced configurations. **Status:** Prior result in the bistable circuit and authors' choice of the lower-tonic-input variant. **Support:** Section 3.1:P1.6, Results Sections 2.5–2.6, and the approved retention bullets. This is a comparison between fixed model configurations, not a temporal reduction of tonic drive during one trial. The supporting role and stable background response are developed in statements 2–5 and synthesized in 6.
2. Without oscillatory input, this variant has only a stable background state, and stimulus-induced elevated firing decays slowly after stimulus offset (Fig. 6B/D).
   - **Role:** Establish the unforced metastable condition that gamma supports. **Status:** State-existence result and numerical transient. **Support:** Results Section 2.5, pp. 17–19, and Fig. 6B/D. The prolonged elevated transient represents temporary retention. It is neither a stable active state nor demonstrated activity-silent storage.
3. Gamma-induced mean-rate shifts extend the bistable range to this tonic-input value, so stable active and background oscillatory regimes coexist during forcing (Fig. 6A/B).
   - **Role:** Explain the dynamical basis of retention at the lower tonic input. **Status:** Present-model harmonic-balance result. **Support:** Results Section 2.5 and Fig. 6A/B. The time-averaged curves have three intersections under gamma, including the intervening unstable solution; the active and background regimes are the stable alternatives relevant here.
4. Consistent with this analysis, gamma applied after stimulus offset while activity remains elevated sustains that activity throughout the simulated gamma interval; activity decays when gamma ends (Fig. 6F).
   - **Role:** Illustrate conditional retention and its dependence on continued forcing. **Status:** Numerical confirmation of the specified retention scenario. **Support:** Results Section 2.5 and Fig. 6F. Stable active activity is supported as long as gamma continues; the plotted simulation illustrates a finite interval rather than measuring indefinite retention.
5. The same gamma input applied from background without a preceding stimulus leaves the circuit in the background regime (Fig. 6E).
   - **Role:** Establish the parallel background response needed to interpret gamma as supporting prior activation. **Status:** Numerical confirmation under the alternative initial condition. **Support:** Results Section 2.5 and Fig. 6E. This concerns the same gamma input within the lower-tonic-input variant, not the stronger gamma activation condition of Section 3.2.
6. The coexistence identified by harmonic balance therefore supports conditional retention: a stimulus initiates the activity, and continued gamma sustains it while the background regime remains stable.
   - **Role:** Conclude on gamma's supporting role in this WM setting. **Status:** Model-based functional synthesis. **Support:** Statements 2–5 and the established WM representation. Unlike successful loading in Section 3.1, retention here requires continued gamma. Prior activation and ongoing gamma define the scenario; they are not presented as unexpected discoveries from numerical confirmation.

**3.3:P2 – Gamma can accompany memory reactivation or provide ongoing support for retention**

**Paragraph job:** Position conditional retention relative to earlier models and recordings, identify the common-framework contribution, and state the specific physiological test.

**Register:** Different causal roles of gamma in models; direct E/I mean-rate precedent and synchronization mechanism; retention associations; common-framework contribution and proposed physiological test.

1. Gamma is generated during memory reactivation in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), whereas external gamma sustains activity initiated by a stimulus in our circuit.
   - **Role:** Establish the causal-role comparison directly from P1 before introducing earlier models of external support. **Status:** Attributed prior model behavior and the present model's imposed-input role. **Support:** Indexed primary attachment MZEJ3QW6, reactivation Results; Results Section 2.5. Synaptic augmentation enables the earlier model's reactivation but is not needed to establish the gamma-role distinction here; its mechanism remains in the source reservoir.
2. The supporting role of externally applied gamma has a direct E/I rate-model precedent: gamma increases mean excitation and stabilizes initially metastable activity in [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944).
   - **Role:** Establish the closest prior mechanism and bound the present contribution. **Status:** Prior computational result and mean-rate explanation. **Support:** Indexed primary attachment I5682GRZ, single-circuit Results and Discussion. The paper is by Novikov, Zakharov, Moiseeva, and Gutkin, not Novikov–Gutkin (2020). A mean-rate account of gamma stabilization is already explicit there.
3. Gamma-supported persistence also occurs in an excitatory network through nonlinear spike synchronization ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)), providing a different circuit mechanism for the same supporting function.
   - **Role:** Distinguish common function from identical dynamics. **Status:** Prior model result and mechanistic comparison. **Support:** Indexed primary attachment GJ5T6THG, gamma-induced memory states and Fig. 7. The unforced system is below its bistable range; sustained activity requires the transient stimulus and ongoing gamma.
4. Physiological recordings associate gamma with retention: gamma bursts occur during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings show gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
   - **Role:** Relate the supporting models to complementary physiological retention evidence without presenting it as a matched intervention. **Status:** Empirical associations. **Support:** Indexed primary attachments LRYYZR7X, delay-period gamma and spiking Results, and CWM3GV44, sustained retention-interval gamma Results. The closer primate comparison includes informative spiking; the human MEG result includes high-frequency gamma at 100–150 Hz, so no exact frequency or circuit equivalence is inferred.
5. Our analysis places gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.
   - **Role:** Identify the contribution after establishing the direct precedents. **Status:** Supported synthesis of the present model analyses. **Support:** Results Sections 2.4–2.6 and Sections 3.1–3.3 above. The common framework includes the lower-tonic-input retention variant. Neither gamma-supported retention nor its mean-rate explanation is claimed as a first result.
6. A physiological test of this proposed supporting role would apply the same gamma input after stimulus-induced activation and from background, asking whether it sustains elevated activity in the first condition and leaves activity at background in the second.
   - **Role:** Conclude with the experimentally unresolved conditional-retention question. **Status:** Proposed physiological test motivated by the model. **Support:** Approved 3.3:P2 bullets and the source audit's interpretation checks. No matched experiment was verified in the checked pool. The test concerns gamma's conditional supporting role; it would not by itself identify the complete E/I mean-rate mechanism.

## Source and scope notes

- The continuous view controls wording, order, and paragraph placement. The annotated view repeats every numbered statement verbatim and adds its role, scientific status, and support.
- [Results extract](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/source_extracts/Results_clean_text.md) is the default evidence retrieval source under the source-extract README. Results Sections 2.4–2.6 and current Figures 4–8 support the model claims. [Section 3 source passages and audit](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_sources.md) retains the original Discussion passages, primary-reference identities, and earlier verification notes.
- [Section 2 statements](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_2_statements.md) establishes the memory representation, state-dependent geometry, physiological motivation, and deliberately selected response pattern. This section applies that framework without treating the WM meaning of dynamics as a separate effect discovered by simulation.
- [main terminology](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/main_terminology.md) governs state/regime, loading threshold, and protection. State refers to a fixed point or an explicitly time-averaged point; regime refers to ongoing oscillatory activity.
- Section 3.1 distinguishes the critical tonic offset from a protocol-dependent finite-stimulus threshold. The long-pulse rationale motivates the proxy, and brief-stimulus simulations test its qualitative application. Parameter-selection history stays in annotations.
- Section 3.2 keeps baseline tonic input fixed while applying zero-mean oscillatory forcing. Stronger and weaker forcing are compared conditions. Its simulations check the analytical predictions under the same input conditions.
- Section 3.3 uses a distinct lower-tonic-input variant. Its elevated transient is not silent storage. Continued gamma supports the active regime, while the same input from background leaves that regime unactivated.
- The literature paragraphs preserve the selected reference set. Related studies are combined by their contribution to the argument rather than reproduced as one statement per paper. The explicit synchronization-instability comparison in 3.2 centers on Schmidt (2018); Dipoppa–Gutkin remains a direct erasure and gating precedent.
- Reference passages were checked through Zotero's local API. Bonnefond–Jensen is confined to the primary abstract's anticipatory alpha/performance association. Liljefors was checked in the [publisher's primary text](https://www.nature.com/articles/s41467-024-53257-7) because its local attachment lacked indexed full text. Original source blocks are preserved.
- No matched human gamma-only activation experiment or matched physiological test of conditional gamma support was verified in the checked source pool. These remain source gaps rather than reasons to add collateral encoding or behavioral-stimulation comparisons.
- Figure numbers remain those of the current Results. The Figure 8 caption/body panel discrepancy remains unresolved; this plan uses figure-level citations for its loading outcomes.
- Statement wording and internal order remain for author review. This artifact remains at statement level.

## Evaluation record

**Repair loop:** The first repair restored the Section 2 entry premise, made weaker-input coexistence explicit before stronger switching, and foregrounded gamma's causal role in the retention comparison. It removed incidental chaos and augmentation detail while retaining the references. Re-evaluation identified an additional problem: the revised retention opening repeated its conclusion. The second repair uses that opening to establish why the lower-tonic-input variant is needed. A subsequent pass clarified that the loading timing controls concern the tested amplitudes of oscillatory input, avoiding an ambiguous reference after the stimulus-strength comparison.

**Final evaluation status:** Complete. After the repairs, the final uninterrupted read found no additional scientific, Discussion-function, structural, statement-position, content-selection, or style issue within the requested scope. This is an evaluation result, not author acceptance.

- **Scientific meaning:** The analytical loading quantity is the critical tonic offset, used as a proxy for the protocol-dependent stimulus threshold. Weaker-input coexistence is stated at baseline tonic input, not during an added loading pulse. Fixed amplitude and model-variant comparisons remain distinct from within-trial dynamics. The empirical burst-rate comparison, suppression/erasure distinction, proposed beta-strength interpretation, competitive-protection condition, and prior E/I mean-rate retention account are retained.
- **Discussion function and content selection:** The critical-offset rationale, finite-stimulus comparison, timing controls, persistence after erasure, and two conditional-retention responses carry necessary argumentative roles. Chaos details and the augmentation mechanism do not change the particular comparisons and remain in the source reservoir. Each P1 concludes on its local analytical account; the general phase-plane contribution is not restated as a new result.
- **Narrative binding:** The loading opening takes up Section 2's critical-input argument. The switching opening contrasts preserved coexistence with regime loss. The retention opening contrasts self-sustained activity in the original bistable circuit with a setting requiring continued gamma. The final paragraph distinguishes generated gamma from external support, establishes the direct precedents, and closes with the common framework and its specific physiological question.
- **Form and claim status:** Paragraph grouping and reference choices are unchanged. The annotated statements reproduce the continuous view exactly; annotations supply support rather than missing premises. Scientific qualifications belong in the continuous statements. Author acceptance and prose development remain separate stages.
- **Style:** The final pass checked actor–action relations, comparison baselines, qualifier attachment, connectors, antecedents, and state/regime terminology. The timing condition names oscillatory-input amplitudes explicitly. No additional grammatical or stylistic issue was identified.

### C-C-C and statement-position check

C-C-C is applied by function. Individual statements perform their assigned roles within these progressions; they need not each contain a complete context–content–conclusion sequence.

| Unit | Entry context | Development | Conclusion or implication |
| --- | --- | --- | --- |
| Section 3 | Sections 1–2 establish the mean-rate framework, WM representation, and critical-input changes. | Loading modulation → stronger-input regime loss → gamma-supported coexistence at lower tonic input. | 3.3:P2.5 synthesizes the common account; .6 gives the unresolved physiological implication. |
| Subsection 3.1 | Critical-input changes motivate the loading estimate. | P1 justifies and tests the proxy; P2 compares encoding, filtering, and earlier gating. | Conditional competitive protection in P2.6. |
| Subsection 3.2 | Both regimes coexist under weaker forcing at baseline. | P1 develops direct switching; P2 distinguishes mechanisms and relates suppression/clearance evidence. | Possible circuit basis of the proposed beta-strength distinction in P2.6. |
| Subsection 3.3 | Self-sustained retention motivates a distinct lower-input setting for gamma-dependent retention. | P1 explains conditional support; P2 distinguishes causal roles and places it among prior models and recordings. | Common-framework contribution and the specific physiological test in P2.5–6. |
| 3.1:P1 | .1 inherited critical-input premise; .2 threshold definition. | .3 proxy; .4 long-pulse rationale; .5 opposite mean-rate effects; .6 transient test; .7 timing specificity. | .8 qualified applicability of the proxy. |
| 3.1:P2 | .1 relates the loading result to joint oscillation/spiking evidence. | .2 human encoding; .3 human filtering; .4 functional model precedent; .5 E/I mechanism contributed here. | .6 protection hypothesis and competitive-circuit requirement. |
| 3.2:P1 | .1 weaker-input coexistence; .2 stronger-input question; .3 controlled protocol. | .4 AB erasure; .5 gamma activation; .6 numerical check and persistence of erasure. | .7 extension from loading modulation to switching through regime loss. |
| 3.2:P2 | .1 prior computational erasure. | .2 mechanistic difference; .3 primate clearance comparison; .4 human suppression and its limit; .5 attributed beta-strength hypothesis. | .6 possible amplitude-dependent circuit explanation. |
| 3.3:P1 | .1 why the lower-input variant is needed. | .2 unforced decay; .3 gamma-supported coexistence; .4 supported retention time course; .5 background response under the same input. | .6 conditional retention with continued support. |
| 3.3:P2 | .1 generated gamma versus external support. | .2 direct E/I mean-rate precedent; .3 synchronization alternative; .4 physiological retention associations. | .5 common account; .6 test of conditional support. |

