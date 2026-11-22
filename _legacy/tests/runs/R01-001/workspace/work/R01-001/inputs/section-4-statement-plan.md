# Discussion Section 4: statement plan

**Status:** Accepted by the author as the basis for prose development, 2026-11-04. Statement wording is retained. The prose draft is [discussion_section_4_prose.md](discussion_section_4_prose.md). Four paragraph jobs are retained; headings and context statements use plain firing-rate language in accordance with the author's latest terminology correction.

**Basis:** [Plan 4.4](plan_4_4_enriched.md), Section 4; [main terminology](main_terminology.md), subject to the author's latest usage clarification; [Results extract](source_extracts/Results_clean_text.md), §§2.3–2.4 and 2.7; [Discussion source](source_extracts/Discussion_upd_4_text.md), §§10.1–10.2; previously checked primary references identified in the annotations.

**Form:** Ordered statements, not polished prose. Numbering identifies argumentative steps rather than final sentence boundaries. Paragraph labels are planning aids, not manuscript subsections. The continuous view controls wording, order and placement; the annotated view repeats it verbatim and records Paragraph job, Register, and per-statement Role / Status / Support.

**Section contract:** Explain how oscillatory input changes the firing-rate difference between maintained WM activity and background activity, define the restricted meaning of fidelity, and relate the result to informative spiking and broader WM evidence. The comparison with the loading threshold belongs in Section 5.

## Continuous view

### 4. Oscillatory control of firing-rate differences between maintained and background activity

**4:P1: Firing-rate differences and WM fidelity**

1. Oscillatory input can change the firing-rate difference between maintained WM activity and background activity while preserving both activity regimes.
2. We measured this difference using the mean excitatory firing rates of the active and background regimes.
3. In a hypothetical circuit with several memory populations, one population would retain an item through elevated activity while the others remained at background; a larger firing-rate difference would make the active population more distinct from the others (Fig. 9C).
4. We use WM fidelity to denote this difference in mean firing rates; decoding accuracy and recall precision also depend on variability and readout properties that were not analyzed here.

**4:P2: Opposite effects of AB and gamma on firing-rate differences**

1. For the selected parameter set, AB input reduced the difference between active and background mean firing rates relative to the unforced circuit, whereas gamma input increased it (Fig. 9D/E).
2. The difference changed because oscillatory input shifted the mean excitatory firing rate by different amounts in the active and background regimes.
3. Increasing AB amplitude progressively reduced this firing-rate difference, while the increase under gamma reached a maximum at an intermediate input amplitude (Fig. 9E).
4. At still greater amplitudes, AB eliminated the active regime and gamma eliminated the background regime, so the difference between the two regimes could no longer be defined.
5. Within the bistable range, oscillatory input could therefore change how distinct maintained activity was from background activity while preserving both regimes.

**4:P3: Oscillations and information in WM-related spiking**

1. Gamma-associated increases in information about retained items provide a physiological comparison for the model's firing-rate effect.
2. During a WM delay, primate prefrontal spiking carried more item information inside gamma bursts than outside them. Firing rates were lower inside beta bursts, but item information did not differ significantly between the inside and outside of beta bursts ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)).
3. Across visual, parietal, and prefrontal areas, the time course of stimulus information in multiunit activity correlated positively with gamma power and negatively with alpha/beta power ([Lundqvist et al., 2020](https://doi.org/10.1162/jocn_a_01600)).
4. The gamma findings parallel the greater distinction between maintained and background activity in our model, but the recordings do not establish whether the observed differences in information arose from a larger difference in mean firing rates. Our model identifies changes in that firing-rate difference as a possible contribution to oscillatory effects on WM coding.

**4:P4: Remembered content and recall precision**

1. Human studies link oscillatory activity both to what is held in WM and to how precisely it is recalled.
2. The spatial distribution of alpha power tracked the remembered location throughout a WM delay ([Foster et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4760461/)). This finding shows that alpha-power patterns contain information about remembered content; it does not imply that higher overall alpha power corresponds to more precise recall.
3. Lower parieto-occipital alpha power during the delay and probe periods was associated with greater color-recall precision ([Chang et al., 2023](https://doi.org/10.1038/s41598-023-41358-0)).
4. Parietal transcranial alternating current stimulation at 35 Hz increased orientation-recall precision relative to 10-Hz and sham stimulation ([Thompson et al., 2021](https://doi.org/10.1007/s00221-021-06051-6)).
5. The lower-alpha association and the gamma-frequency stimulation effect are qualitatively consistent with the modeled decrease and increase in the firing-rate difference, respectively.
6. Our model explains how state-dependent mean-rate shifts can increase the firing-rate difference under gamma and reduce it under AB, regulating WM fidelity in the restricted sense defined here. Whether this difference predicts decoded information or recall precision remains to be tested.

## Annotated view

The numbered statements reproduce the continuous view verbatim. Annotations record support and argumentative roles; they do not supply missing premises or qualifications.

### 4:P1: Firing-rate differences and WM fidelity

**Paragraph job:** Introduce firing-rate differences as a distinct consequence of oscillatory input, define the model's measure and explain its restricted WM interpretation.

**Register:** Model context; measured rate difference; hypothetical population interpretation; operational fidelity definition and evidence boundary.

1. Oscillatory input can change the firing-rate difference between maintained WM activity and background activity while preserving both activity regimes.
   - **Role:** Establish the question beyond loading and retention, using the preceding sections' active/background representation. **Status:** Model-scoped capability. **Support:** Results §§2.4 and 2.7, Figs. 4B/C and 9D/E. Section 2 establishes the representation, and Section 3 develops changes in loading, retention and regime existence. This statement concerns coexistence conditions.
2. We measured this difference using the mean excitatory firing rates of the active and background regimes.
   - **Role:** Identify the actual computed quantity after the scientific context. **Status:** Direct deterministic model measure. **Support:** Results §2.7, pp. 23–25; main_terminology.md. Means of periodic regimes are compared under forcing; corresponding steady-state rates apply without forcing.
3. In a hypothetical circuit with several memory populations, one population would retain an item through elevated activity while the others remained at background; a larger firing-rate difference would make the active population more distinct from the others (Fig. 9C).
   - **Role:** Explain the functional interpretation through the population mapping. **Status:** Hypothetical population interpretation of the measured difference. **Support:** Results §2.7 and Fig. 9C. The multi-population circuit is a sketch, not a completed analysis of coexistence or competition. Distinct means do not establish noisy discrimination.
4. We use WM fidelity to denote this difference in mean firing rates; decoding accuracy and recall precision also depend on variability and readout properties that were not analyzed here.
   - **Role:** Conclude with the operational definition and its specific evidence boundary. **Status:** Restricted model definition; limit on performance interpretation. **Support:** Main terminology, WM fidelity; Discussion source 10.1:P1 and current author guidance. Fidelity is not equated with behavioral precision, information in spikes, or distractor resistance.

### 4:P2: Opposite effects of AB and gamma on firing-rate differences

**Paragraph job:** Explain the frequency- and amplitude-dependent rate difference through state-dependent shifts and the coexistence boundary.

**Register:** Selected-model result; mean-rate mechanism; amplitude dependence; bistability boundary; functional interpretation.

1. For the selected parameter set, AB input reduced the difference between active and background mean firing rates relative to the unforced circuit, whereas gamma input increased it (Fig. 9D/E).
   - **Role:** State the result using P1's measured quantity and an explicit baseline. **Status:** Direct selected-model result. **Support:** Results §2.7, Fig. 9D/E; Discussion 10.1:P1–P2. P1 identifies the excitatory rates. AB is the accepted functional grouping; the lower-band amplitude example is alpha.
2. The difference changed because oscillatory input shifted the mean excitatory firing rate by different amounts in the active and background regimes.
   - **Role:** Explain the rate difference through state-dependent responses rather than a geometric distance. **Status:** Within-model mechanistic interpretation. **Support:** Results §§2.3–2.4, Figs. 3C/F and 4B/C. Under each condition, both regimes receive identical forcing; the established E/I entrainment pattern determines each mean-rate shift.
3. Increasing AB amplitude progressively reduced this firing-rate difference, while the increase under gamma reached a maximum at an intermediate input amplitude (Fig. 9E).
   - **Role:** Develop the amplitude dependence without implying a temporal progression. **Status:** Direct selected-model result. **Support:** Results §2.7, pp. 23 and 25. This is a comparison across fixed amplitudes in the plotted sweeps. Intermediate modifies input amplitude, not frequency or time.
4. At still greater amplitudes, AB eliminated the active regime and gamma eliminated the background regime, so the difference between the two regimes could no longer be defined.
   - **Role:** Identify the existence boundary of the measure. **Status:** Model result and consequence of the definition. **Support:** Results §2.7, omitted monostable portions of Fig. 9D/E; established strong-input results in Section 3.2. No zero difference or perfect fidelity is assigned to monostability.
5. Within the bistable range, oscillatory input could therefore change how distinct maintained activity was from background activity while preserving both regimes.
   - **Role:** Conclude with the functional meaning of differential shifts and their coexistence condition. **Status:** Model-scoped synthesis. **Support:** Statements 1–4. This distinguishes modulation of maintained activity from erasure or activation; it does not claim that the rate difference determines a loading threshold.

### 4:P3: Oscillations and information in WM-related spiking

**Paragraph job:** Relate the model result to physiological information measures and distinguish the observed correspondence from the proposed rate-based explanation.

**Register:** Qualitative model/physiology comparison; local within-burst results; cross-area correlations; proposed mechanism with explicit missing link.

1. Gamma-associated increases in information about retained items provide a physiological comparison for the model's firing-rate effect.
   - **Role:** Introduce information in spikes as the relevant comparison beyond overall firing. **Status:** Qualitative correspondence developed by the cited evidence below. **Support:** Discussion 10.2:P1. The model result concerns differences of mean rates; the following studies concern information about item identity.
2. During a WM delay, primate prefrontal spiking carried more item information inside gamma bursts than outside them. Firing rates were lower inside beta bursts, but item information did not differ significantly between the inside and outside of beta bursts ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)).
   - **Role:** Establish the gamma correspondence and the weaker local beta-information evidence with explicit comparison baselines. **Status:** Primary physiological associations. **Support:** Zotero AXVWH7SI, attachment UT2Z6CXP, Results ‘Information encoding correlate with gamma not beta bursts.’ First-delay gamma PEV comparison p=.02; beta PEV p=.14. Beta firing suppression is significant, but that does not establish a reduction in information.
3. Across visual, parietal, and prefrontal areas, the time course of stimulus information in multiunit activity correlated positively with gamma power and negatively with alpha/beta power ([Lundqvist et al., 2020](https://doi.org/10.1162/jocn_a_01600)).
   - **Role:** Extend the comparison to both bands across cortical areas. **Status:** Primary physiological correlation. **Support:** Zotero R239I7EX, attachment 87EFCR5C, Results on power/spiking correlations and supplementary Fig. S11. The time course includes baseline, sample presentation and delay; this is not a delay-only or imposed-input causal result.
4. The gamma findings parallel the greater distinction between maintained and background activity in our model, but the recordings do not establish whether the observed differences in information arose from a larger difference in mean firing rates. Our model identifies changes in that firing-rate difference as a possible contribution to oscillatory effects on WM coding.
   - **Role:** Conclude on the empirical correspondence and explicitly proposed mechanistic relation. **Status:** Supported qualitative interpretation followed by a model-motivated proposal. **Support:** P1 definition, P2 mechanism and statements 2–3. Information in spikes can vary through selectivity or variability, not only changes in mean levels. No physiological confirmation of the modeled mechanism or completed decoder is claimed.

### 4:P4: Remembered content and recall precision

**Paragraph job:** Relate broader WM evidence to content identity and recall precision, then conclude on the demonstrated model result and its proposed behavioral relevance.

**Register:** Human WM context; content-coding finding and its meaning; behavioral association; stimulation effect; restricted synthesis.

1. Human studies link oscillatory activity both to what is held in WM and to how precisely it is recalled.
   - **Role:** Establish the two related but distinct questions served by the paragraph's evidence. **Status:** Context supported by the primary findings that follow. **Support:** Discussion 10.2:P2–P3; Foster, Chang and Thompson cited below. Content identity and precision are not treated as the same measurement.
2. The spatial distribution of alpha power tracked the remembered location throughout a WM delay ([Foster et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4760461/)). This finding shows that alpha-power patterns contain information about remembered content; it does not imply that higher overall alpha power corresponds to more precise recall.
   - **Role:** Give content decoding a distinct argumentative role before examining scalar power/precision relations. **Status:** Primary content-coding result and the limits of that measurement. **Support:** Primary article abstract: inverted spatial encoding model of total alpha-power topography. First online 2015, issue year 2016. A recorded spatial pattern is not the anatomical distribution of a stored memory.
3. Lower parieto-occipital alpha power during the delay and probe periods was associated with greater color-recall precision ([Chang et al., 2023](https://doi.org/10.1038/s41598-023-41358-0)).
   - **Role:** Address precision with a direct behavioral association, following the content/precision distinction. **Status:** Primary EEG–behavior association. **Support:** Zotero DVZIAJHX, attachment IQZ5EU4I, Fig. 6a and parieto-occipital precision Results. Individual precision κ was related to power with load as a covariate. This is not a demonstrated trial-by-trial mechanism.
4. Parietal transcranial alternating current stimulation at 35 Hz increased orientation-recall precision relative to 10-Hz and sham stimulation ([Thompson et al., 2021](https://doi.org/10.1007/s00221-021-06051-6)).
   - **Role:** Add a gamma-frequency intervention comparison with precision. **Status:** Primary stimulation effect. **Support:** Zotero PCPWCIN4, attachment CXFVFL8R, whole-sample precision Results and stimulation methods. The aggregate precision effect is not identical to mixture-model κ or exploratory subgroup effects. The intervention is not direct input to the modeled E/I circuit and does not establish endogenous gamma entrainment.
5. The lower-alpha association and the gamma-frequency stimulation effect are qualitatively consistent with the modeled decrease and increase in the firing-rate difference, respectively.
   - **Role:** Synthesize the directional correspondence without identifying behavior with the model quantity. **Status:** Qualified comparison across measurement levels. **Support:** P2 and statements 3–4. Alpha is the direct behavioral association; no equivalent behavioral beta effect is inferred. The model has no noisy readout or behavioral fit.
6. Our model explains how state-dependent mean-rate shifts can increase the firing-rate difference under gamma and reduce it under AB, regulating WM fidelity in the restricted sense defined here. Whether this difference predicts decoded information or recall precision remains to be tested.
   - **Role:** Close on the demonstrated state-dependent mean-rate mechanism and separate its restricted fidelity interpretation from untested neural and behavioral predictions. **Status:** Completed model result and restricted functional interpretation; explicitly hypothetical generalization. **Support:** P1 operational definition and P2 result, positioned by P3–P4. Section 5 can use the established restricted fidelity measure alongside the loading threshold; competitive protection is not established.

## Source selection and deferred branches

- Previously verified primary-reference claims are retained without stronger causal interpretation. Lundqvist (2018) supplies the local burst/spiking-information comparison; Lundqvist (2020) supplies the cross-area information/power correlations. Bastos (2018), attachment HRU8MB5L, remains a checked alternative concerning information in bursting, omitted to keep P3 centered on information in spikes.
- Foster (2016) establishes content identity from alpha-power topography, not greater precision from higher overall alpha. Chang (2023) supplies a precision association; Thompson (2021) supplies a stimulation effect. P4 uses these distinctions to organize the evidence rather than infer the anatomical location of stored content.
- Womelsdorf (2012), attachment RE9E6CC4, concerns gamma-phase modulation of sensory selectivity and noise correlations. It remains a checked alternative for a possible phase-dependent branch, rather than direct support for time-averaged WM firing-rate differences.
- Conditional paragraph 2A: parent is Section 4 after P2; purpose is to relate the computed rate difference to noisy discrimination of active/non-active populations under identical forcing. Required evidence is a completed two-population analysis with specified noise and readout. Conclusion depends on the result. Status: proposed, not completed here.
- Conditional paragraph 2B: follows 2A only if phase-resolved output establishes a distinct result. Purpose is to examine within-cycle discriminability alongside the time-averaged rate difference. Required evidence is phase-resolved output and checked phase-coding comparisons. Status: conditional; no result paragraph constructed.
- Current figure numbering is retained. Fig. 9C is a hypothetical population sketch, not a test of competition or distractor resistance.

## Evaluation record

See [section_4_statement_checks.md](section_4_statement_checks.md) for the statement assessments. The author subsequently accepted this basis and requested prose; its separate evaluations are in [section_4_prose_checks.md](section_4_prose_checks.md).

