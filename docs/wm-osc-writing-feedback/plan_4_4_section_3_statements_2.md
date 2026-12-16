# Discussion Section 3: statement plan

**Status:** Second statement-plan copy, 2026-10-28. The author-accepted P1 is preserved. P2 retains statements 1–2. Its tail now develops the AB protection hypothesis directly from the filtering evidence, introduces theta-driven selective blockade as a functional precedent for that hypothesis, and closes by contrasting the unresolved theta mechanism with the common mean-rate mechanism demonstrated in our circuit. P2 remains for review. The later four paragraphs are unchanged; both views contain 35 matching statements.

**Locked baseline:** [Original Section 3 statement plan](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_statements.md). Its contents are preserved and the file is read-only. Baseline SHA-256: `58BCED66F341AC5C302DB2F0EFE0D153B610DE29FCA284CB39A6227DAACBD212`.

**Basis:** [Section 3 paragraph bullets](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_bullets.md), the author's subsequent clarifications, and [Section 3 source passages and audit](/D:/WORK/Salvador/repo/wm_osc_paper/work_notes/plan_4_4_section_3_sources.md). Reference selection and original source quotations are preserved; the Dipoppa–Gutkin comparison follows the author's corrected theta-only reading. Sections 1 and 2 supply the format and established entry context.

**Form:** Ordered statements, not polished manuscript prose. Numbering identifies steps within each paragraph and does not prescribe final sentence boundaries. Paragraph labels are planning aids, not additional manuscript subsection headings.

**Section contract:** Apply the established harmonic-balance framework to WM loading, direct erasure/activation, and conditional retention. Each P1 develops our model result and its WM meaning; each P2 positions that result relative to prior work. Active–background E-rate separation and fidelity remain in Section 4, and the fidelity–protection comparison remains in Section 5.

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).
3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.
4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).
5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.
4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.
5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.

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

**Paragraph job:** Establish a mean-rate mechanism for frequency-dependent control of WM loading, with our method explaining the opposite gamma/AB effects through time-averaged E/I geometry and simulations demonstrating those effects with brief stimuli.

**Register:** Model-scoped mechanistic contribution; geometric explanation of the opposite gamma/AB effects; loading estimate and its rationale; transient-stimulus evidence; synthesis of the WM and analytical contributions.

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
   - **Role:** State the scientific contribution within the common-mechanism argument established in Section 2. **Status:** Model-based mechanistic interpretation of the loading results. **Support:** Results Section 2.6 and Discussion source 7.1:P1–P2. The circuit was deliberately selected; this statement does not claim genericity, a unique physiological mechanism, or an independent empirical prediction. The following statements develop the explanation and its evidence.
2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).
   - **Role:** Explain the opposite loading effects through their shared relation to background-regime loss, before introducing the analytical proxy. **Status:** Harmonic-balance result and its geometric interpretation. **Support:** Results Section 2.6, pp. 19 and 22–23, Fig. 7. Both comparisons are with the unforced circuit. The additional excitation is a tonic offset; proximity is to the bifurcation as that offset is varied, not a numerical distance between mean firing rates. Comparing fixed offsets is distinct from a temporal ramp. The E/I curves are the established nullcline-like constructions in the time-averaged firing-rate plane.
3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.
   - **Role:** Identify the analytical quantity explicitly and give the rationale for using it to estimate loading. **Status:** Authors' model-specific estimate motivated by a long loading pulse. **Support:** Results Section 2.6, p. 19, and source 7.1:P2. A sufficiently large, long pulse removes the background regime, permits settling into the active regime, and can leave activity active after pulse offset restores bistability. Our method characterizes settled periodic responses. The transient threshold remains protocol-dependent; no equality with the tonic-offset estimate is asserted. The author's terminology correction excludes "critical" from this loading description.
4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).
   - **Role:** State the transient-stimulus result that supports the loading interpretation of the geometric analysis. **Status:** Direct simulation results for the tested protocols. **Support:** Results Section 2.6, p. 23, and Fig. 8. The weak-stimulus and strong-stimulus controls establish facilitation and impediment relative to the same stimulus without oscillations. The comparison supports the modulation's direction, not an exact finite-stimulus threshold estimate. Detailed control trials and persistence after successful loading remain in the sources. Figure-level citation avoids the unresolved caption/body panel mismatch.
5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.
   - **Role:** Conclude on the demonstrated loading effects and the explanation supplied by our method. **Status:** Supported synthesis within the selected circuit. **Support:** Statements 2–4 and Results Section 2.6. The method resolves the mean-rate geometry and tonic-offset dependence; the loading interpretation uses the stated proxy and the separate simulation evidence. It does not analyze transient stimuli. The conclusion stays at the WM-loading scope without attributing transient analysis to harmonic balance.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

**Paragraph job:** Position our loading result relative to empirical encoding and filtering. Develop the conditional AB protection hypothesis, establish the earlier theta model as its functional precedent, and contrast the unresolved mechanism there with our common mean-rate mechanism for the gamma/AB functions.

**Register:** Empirical encoding/filtering comparisons; AB protection hypothesis requiring competition; functionally analogous theta result with an unresolved mechanism; mechanistic contribution in our circuit.

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
   - **Role:** Establish the comparison with P1's frequency-dependent loading result before giving the joint gamma/beta encoding observation. **Status:** Qualitative functional consistency with an empirical association. **Support:** Accepted P1 and Lundqvist 2016, indexed attachment LRYYZR7X. The introductory clause supplies the model context; the main clause remains the experimental finding, parallel to the human evidence in statement 2. It does not repeat the directions of our modeled loading effects or equate the physiological measurements with a measured loading threshold.
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
   - **Role:** Develop a complementary human comparison in which gamma-related encoding is contrasted with alpha/beta-related filtering and protection. **Status:** Empirical associations with functional interpretation. **Support:** Mainy, indexed attachment CLNYWGMD, BEFORE/AFTER cue manipulation and encoding Results; Bonnefond–Jensen primary abstract, available in Zotero item JQWZSZYQ, increased alpha before anticipated distractors and an association between pre-distractor alpha power and performance; Liljefors primary Results, bursts associated with reduced frequency-tagged stimulus processing. Mainy's timing details and the filtering studies' band/region differences remain in the source reservoir. "Likewise" carries forward the preceding gamma/encoding association. "Whereas" marks the contrast between the encoding and filtering roles, not a disagreement between studies. Each measured activity has its own explicit association and attached citation. No uniform physiological AB mechanism or experimental loading-threshold measurement is asserted.
3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.
   - **Role:** Develop the protective implication of AB immediately after the human filtering comparison, keeping the proposed outcome and its model origin explicit. **Status:** Hypothesis for a competitive extension. **Support:** Accepted P1, Results Section 2.6, approved protection bullets, and Fig. 9C's hypothetical competitive sketch. Failure of a distractor to activate another memory population could reduce interference with stored content. The single circuit does not test competitive replacement. This proposal prepares the functional comparison in statement 4 rather than interrupting a prior-model/mechanism comparison.
4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.
   - **Role:** Give the proposed AB protection a named functional precedent and establish the limitation against which statement 5 positions our contribution. **Status:** Prior model result and unresolved mechanism of its theta effect. **Support:** Discussion 7.3:P1, indexed attachment RI6HUQGC, and the author's correction. The comparison concerns selective blockade of new loading while existing activity persists; theta in the earlier model and AB in ours are different frequency assignments. Beta–gamma loading is omitted. The mechanism left unexplained is explicitly the earlier theta effect, not our AB result.
5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.
   - **Role:** Close the model comparison on the mechanistic contribution, returning to both functional roles established in statements 1–2. **Status:** Completed, model-scoped mechanistic demonstration. **Support:** Accepted P1 and Results Section 2.6. "By contrast" compares the unresolved mechanism of the earlier theta effect with the explicit mean-rate mechanism in our own circuit. It does not compare the signs of theta and AB effects or imply that we explained their theta mechanism. The common mechanism concerns the demonstrated loading modulation; the physiological functions remain proposals and competitive protection remains conditional.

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
   - **Role:** Establish why the new setting is needed before presenting its unforced and forced configurations. **Status:** Prior result in the bistable circuit and authors' choice of the lower-tonic-input variant. **Support:** Results Sections 2.5–2.6 and the approved retention bullets. Section 2.6 establishes persistence after gamma-facilitated loading; this detail is no longer repeated in 3.1:P1. This is a comparison between fixed model configurations, not a temporal reduction of tonic drive during one trial. The supporting role and stable background response are developed in statements 2–5 and synthesized in 6.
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
- Section 3.1:P1 develops the mean-rate mechanism for oscillatory control of WM loading. Our method supplies the time-averaged E/I geometry and tonic-offset estimate; the long-pulse rationale motivates the proxy, and separate simulations establish the corresponding loading effects with brief stimuli. The offset estimate remains distinct from a protocol-dependent finite-stimulus threshold. Detailed timing controls and parameter-selection history remain in the source material and annotations.
- Section 3.2 keeps baseline tonic input fixed while applying zero-mean oscillatory forcing. Stronger and weaker forcing are compared conditions. Its simulations check the analytical predictions under the same input conditions.
- Section 3.3 uses a distinct lower-tonic-input variant. Its elevated transient is not silent storage. Continued gamma supports the active regime, while the same input from background leaves that regime unactivated.
- The literature paragraphs preserve the selected reference set. Related studies are combined by their contribution to the argument rather than reproduced as one statement per paper. The explicit synchronization-instability comparison in 3.2 centers on Schmidt (2018); Dipoppa–Gutkin remains a direct erasure and gating precedent.
- Reference passages were checked through Zotero's local API. Bonnefond–Jensen is confined to the primary abstract's anticipatory alpha/performance association. Liljefors was checked in the [publisher's primary text](https://www.nature.com/articles/s41467-024-53257-7) because its local attachment lacked indexed full text. Original source blocks are preserved.
- Following the author's correction, the Dipoppa–Gutkin loading comparison uses the demonstrated theta-induced blockade while existing activity persists. Their beta–gamma discussion is not treated as a demonstrated loading effect. The earlier model provides a functional precedent with an unresolved mechanism; our analysis concerns the AB mechanism in our own circuit.
- No matched human gamma-only activation experiment or matched physiological test of conditional gamma support was verified in the checked source pool. These remain source gaps rather than reasons to add collateral encoding or behavioral-stimulation comparisons.
- Figure numbers remain those of the current Results. The Figure 8 caption/body panel discrepancy remains unresolved; this plan uses figure-level citations for its loading outcomes.
- Section 3.1:P1 is author-accepted and preserved. The revised P2 wording and order remain for review; the other four paragraphs await their own review. This artifact remains at statement level.

## Evaluation record

**Scope:** This revision evaluates P2.3–5 as a connected argument, with the accepted P1 and retained P2.1–2 supplying context. It exchanges the protection hypothesis and prior-model comparison, names their functional relation, and replaces the concluding inferential connector with a scoped mechanistic contrast. The accepted P1 and later four paragraphs are unchanged. Both statement views contain 35 entries.

### Accepted 3.1:P1

**Scientific meaning:** The analytical quantity is the tonic offset needed to eliminate the background regime. Its use for loading is motivated by a sufficiently long pulse and supported qualitatively by brief-stimulus simulations; it is not presented as a universal definition or an exact finite-stimulus threshold. The gamma/AB comparison concerns the selected circuit and the tested protocols. Our method analyzes settled periodic responses and supplies the geometric explanation; simulations establish the effects with transient stimuli. The conclusion does not attribute transient analysis to the method.

**Discussion function:** The paragraph develops a circuit mechanism for frequency-dependent control of WM loading, taking up Section 2's common-mechanism contribution. The E/I geometry explains the loading effects before the tonic-offset proxy is introduced. The simulation result states the corresponding loading modulation without replaying the control trials. The conclusion combines the modeled loading effect with the explanation furnished by our method. Neither a procedural aim nor proxy validation supplies the paragraph's contribution.

**Tense and expression:** Past tense identifies the contribution, analytical results, and simulations. The long-pulse rationale uses conditional wording. The offset is named explicitly, without "critical" or an unclear demonstrative. The finite-stimulus result retains the direction of each loading effect. "Our method" identifies the authors' analytical contribution; harmonic balance remains available where the specific mathematical construction is the topic.

### Argument and statement positions

| Position | Function | Contribution to the paragraph |
| --- | --- | --- |
| 3.1:P1.1 | Context and contribution | Takes up the common mean-rate mechanism from Section 2 and identifies its application to oscillatory control of loading. |
| 3.1:P1.2 | Mechanistic explanation | Connects the gamma/AB changes in time-averaged geometry to the excitation required to eliminate the background regime. |
| 3.1:P1.3 | Loading estimate | Explicitly names the tonic offset used as our proxy and gives its long-pulse rationale. |
| 3.1:P1.4 | Demonstration with transient input | States gamma-facilitated and AB-impeded loading with brief stimuli. |
| 3.1:P1.5 | Conclusion | Identifies our method's explanation of the opposite loading effects through time-averaged E/I geometry. |

**Connections:** Section 2 establishes the WM representation and concludes on the common mean-rate mechanism; P1 develops its loading consequence. Its gamma/AB result gives 3.1:P2.1 a direct antecedent for the literature comparison. The later 3.2:P1 opening supplies its own weaker-input coexistence premise, so a full timing-control recap is unnecessary here. Section 3.3:P1's persistence premise is supported directly by Results Section 2.6 after its removal from the local loading summary.

### Revised 3.1:P2

**Scientific meaning:** Protection remains a hypothesis for a competitive extension, grounded in our AB-induced threshold increase. The theta result is a functional precedent: new loading is blocked while existing activity persists. Its mechanism was not established. The final contrast concerns an explicit mechanistic account in our own circuit, not opposite theta/AB functional effects or an identification of the earlier theta mechanism. The common mean-rate mechanism concerns demonstrated loading modulation; physiological roles remain proposed and competitive protection remains untested.

**Argument:** The human filtering evidence prepares our protection hypothesis. That hypothesis prepares the prior-model comparison, which names the proposed AB protection as the function being compared. The unresolved mechanism of the earlier theta effect then prepares the contrast with the mechanism demonstrated in our circuit. The conclusion covers both gamma and AB functions introduced by the retained opening.

| Position | Function | Connection |
| --- | --- | --- |
| 3.1:P2.1–2 | Experimental context | Retained encoding/filtering comparisons; unchanged detail level and references. |
| 3.1:P2.3 | Conditional protective mechanism | Immediately develops the filtering evidence and supplies the AB hypothesis compared next. |
| 3.1:P2.4 | Functional precedent and mechanistic gap | Explicitly connects theta-induced blockade to the proposed AB protection and identifies the unresolved theta mechanism. |
| 3.1:P2.5 | Scoped mechanistic contrast | Contrasts that gap with the common mean-rate mechanism demonstrated in our circuit, concluding on both gamma and AB functions. |

**Grammar and connections:** Statement 3 names the protective outcome directly. Statement 4 names the proposed AB protection rather than using an uncertain demonstrative. Its mechanistic gap is explicitly assigned to the earlier theta effect. "By contrast" refers to the difference in mechanistic explanation, not a difference in the signs of the effects. The authors' completed contribution uses past tense; the competitive extension remains conditional. Harmonic balance is not credited with transient analysis.

**Complete-span check:** The accepted P1 establishes the geometric explanation of loading modulation. P2.1–2 introduce its empirical context, and the tail progresses from functional implication through precedent to mechanistic contribution. The conclusion covers the full loading account rather than protection alone. The continuous statements carry these relations without relying on annotations. The accepted P1, P2.1–2, later paragraphs, and source passages are unchanged.

**Review status:** P1 is author-accepted. P2 remains a five-statement review candidate.

