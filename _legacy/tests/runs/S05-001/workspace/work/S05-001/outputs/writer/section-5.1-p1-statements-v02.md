# Discussion Section 5: statement plan

**Status:** Authorized by the author as the basis for prose development, 2026-11-04 ("develop prose and save to md file"). Statement wording is retained. Four paragraph jobs and their order follow Plan 4.4. The prose draft is [discussion_section_5_prose.md](discussion_section_5_prose.md); its separate evaluations are in [section_5_prose_checks.md](section_5_prose_checks.md).

**Basis:** [Plan 4.2](plan_4_2_large_scale.md), Section 5; [Plan 4.4](plan_4_4_enriched.md), Section 5; [main terminology](main_terminology.md); [Results extract](source_extracts/Results_clean_text.md), §§2.1 and 2.3–2.7; [Discussion source](source_extracts/Discussion_upd_4_text.md), §§1, 2.4, 3, 7.1, 10.1 and 11. Neighboring material: [Section 3 statements](plan_4_4_section_3_statements_4.md) and [Section 4 prose](discussion_section_4_prose.md).

**Form:** Ordered statements, not polished prose. Numbering identifies argumentative steps rather than final sentence boundaries. Paragraph labels are planning aids, not manuscript subsections. The continuous view controls wording, order and placement; the annotated view repeats it verbatim and adds Paragraph job, Register, and per-statement Role / Status / Support.

**Section contract:** Synthesize the observed relationship between model-defined fidelity and the loading threshold; develop its possible protection cost only under competition; delimit the demonstrated mechanism; close on the common E/I mean-rate account and harmonic-balance framework. Retain the gamma-amplitude boundary rather than imply a universal monotonic inverse relation.

## Continuous view

### 5. Inverse relationship between WM fidelity and loading threshold

#### 5.1. Functional interpretation

**5.1:P1: Greater fidelity and a lower loading threshold**

1. For the selected parameter set, when the background and active regimes coexisted, gamma input increased WM fidelity and lowered the estimated loading threshold relative to the unforced circuit, and AB input decreased fidelity and raised the threshold estimate relative to the same baseline (Fig. 9A,B,D,E).
2. We used the minimum tonic input offset needed to eliminate the background regime as the loading-threshold estimate. Separate simulations with brief stimuli supported the predicted loading effects when forcing was present during stimulus presentation. Gamma facilitated loading, and the alpha input used to represent AB impeded it (Fig. 8).
3. WM fidelity and the estimated loading threshold both changed as oscillatory input shifted the curves in the plane of time-averaged E/I firing rates. The shifts moved the active and background intersections by different amounts along the excitatory firing-rate axis, changing the difference between the mean excitatory firing rates of the two regimes. They also changed how much tonic excitation had to be added to reach the bifurcation where the background intersection and the corresponding regime disappeared.
4. In the amplitude sweep at a fixed gamma frequency, fidelity peaked at an intermediate amplitude within the coexistence range. The estimated loading threshold decreased throughout that range, including beyond the fidelity peak (Fig. 9B,E).
5. Relative to the unforced circuit, greater modeled WM fidelity under gamma was compatible with the easier loading of intended input implied by the lower estimated loading threshold. A tradeoff between fidelity and protection from distraction could arise if a higher loading threshold helped prevent unwanted input from being loaded.

**5.1:P2: A conditional tradeoff between fidelity and protection**

1. In a hypothetical competitive WM circuit, distractor input could activate a non-active memory population that then inhibits the population maintaining the retained item.
2. If the single-circuit effects persisted under competition, AB could impede this activation by raising the loading threshold. The accompanying decrease in the firing-rate difference would impose a fidelity cost while both activity regimes still coexisted.
3. A related functional distinction separates prioritized representations that interact with current sensory input from prospectively relevant representations shielded from that interaction ([de Vries et al., 2020](https://doi.org/10.1016/j.tics.2019.11.006)).
4. In sensory WM, alpha attenuation has been proposed to support detailed representations while increasing their susceptibility to interference from similar sensory input ([van Ede, 2018](https://doi.org/10.1111/ejn.13759)).
5. Prioritization need not increase distractor susceptibility. Across five behavioral experiments, recall was more precise for prioritized items, but responses for prioritized and unprioritized items were biased toward visual distractors to the same degree ([Zhang and Lewis-Peacock, 2023](https://doi.org/10.1037/xge0001309)).
6. Our single-circuit analysis supplies the fidelity and loading effects underlying this possible tradeoff; whether AB prevents distractor-driven replacement while reducing fidelity remains to be tested in a circuit with competing memory populations.

#### 5.2. Scope and broader implications

**5.2:P1: Scope of the mean-rate mechanism**

1. The demonstrated mechanism concerns the response of a local WM circuit to externally imposed rhythmic input.
2. The combined WM response pattern was obtained with deliberately selected parameters in an E/I circuit with STP; conditional retention used a reduced-tonic-input variant of the same circuit.
3. Harmonic balance characterized settled periodic responses and their mean-rate geometry, whereas simulations examined transient loading and switching.
4. The analysis leaves endogenous rhythm generation and interactions between memory circuits unresolved; spike-timing and synchrony mechanisms could coexist with the modeled mean-rate effects.

**5.2:P2: A common circuit account of oscillatory WM modulation**

1. Frequency- and state-dependent E/I entrainment provided a common circuit basis for the oscillatory modulation of WM in our model.
2. Through nonlinear population gain and recurrent interactions, periodic input shifted mean firing rates differently around the background, unstable, and active states, changing their positions and coexistence in the time-averaged system.
3. These changes accounted for modulation of loading and retention, oscillation-induced erasure and activation, and the firing-rate difference between maintained and background activity.
4. Harmonic balance provided a unified analytical description of this mechanism by calculating the periodic response and its mean component through the same self-consistent equations.

## Annotated view

The numbered statements reproduce the continuous view verbatim. Annotations document support; they do not supply missing conditions or logical links.

### 5.1:P1: Greater fidelity and a lower loading threshold

**Paragraph job:** Synthesize the two measured effects, explain their common mean-rate basis, and distinguish the band-dependent association from a universal monotonic relationship or a functional cost.

**Register:** Selected-model synthesis; loading proxy; common geometry; amplitude boundary; intentional-loading implication.

1. For the selected parameter set, when the background and active regimes coexisted, gamma input increased WM fidelity and lowered the estimated loading threshold relative to the unforced circuit, and AB input decreased fidelity and raised the threshold estimate relative to the same baseline (Fig. 9A,B,D,E).
   - **Role:** Establish the joint result after Sections 3 and 4 have developed its components. **Status:** Selected-model synthesis. **Support:** Results §2.7, pp. 23–25; Fig. 9A,B,D,E. Fidelity retains Section 4's operational meaning. Coexistence excludes monostable conditions, where the rate difference is undefined.
2. We used the minimum tonic input offset needed to eliminate the background regime as the loading-threshold estimate. Separate simulations with brief stimuli supported the predicted loading effects when forcing was present during stimulus presentation. Gamma facilitated loading, and the alpha input used to represent AB impeded it (Fig. 8).
   - **Role:** Keep the estimate used in the joint comparison distinct from transient stimulus thresholds. **Status:** Analytical proxy and separate simulation evidence. **Support:** Results §2.6, pp. 19 and 22–23; Section 3.1 statements. Harmonic balance characterizes periodic solutions, not pulse responses.
3. WM fidelity and the estimated loading threshold both changed as oscillatory input shifted the curves in the plane of time-averaged E/I firing rates. The shifts moved the active and background intersections by different amounts along the excitatory firing-rate axis, changing the difference between the mean excitatory firing rates of the two regimes. They also changed how much tonic excitation had to be added to reach the bifurcation where the background intersection and the corresponding regime disappeared.
   - **Role:** Explain the common origin of the two quantities without treating either as the cause of the other. **Status:** Within-model mechanistic synthesis. **Support:** Results §§2.4, 2.6–2.7; Discussion 3:P3 and 7.1:P2. The relevant geometry is the established plane of mean E/I firing rates.
4. In the amplitude sweep at a fixed gamma frequency, fidelity peaked at an intermediate amplitude within the coexistence range. The estimated loading threshold decreased throughout that range, including beyond the fidelity peak (Fig. 9B,E).
   - **Role:** Bound the inverse relationship using the already reported gamma amplitude dependence. **Status:** Direct result comparison; supported synthesis. **Support:** Results §2.7. Gamma's threshold proxy decreases monotonically; its rate difference peaks within the coexistence range. This prevents a stronger universal or one-to-one relationship from being inferred.
5. Relative to the unforced circuit, greater modeled WM fidelity under gamma was compatible with the easier loading of intended input implied by the lower estimated loading threshold. A tradeoff between fidelity and protection from distraction could arise if a higher loading threshold helped prevent unwanted input from being loaded.
   - **Role:** Conclude on the meaning of the joint result and prepare the distinct question of unwanted loading. **Status:** Functional interpretation at the restricted model scope. **Support:** Statements 1–4; main terminology, relationship between fidelity and loading threshold. The conclusion compares the gamma condition with the unforced circuit, not successive amplitudes.

### 5.1:P2: A conditional tradeoff between fidelity and protection

**Paragraph job:** Develop the competitive-population premise for a possible fidelity–protection tradeoff, position it relative to sensory-WM proposals and behavioral evidence, and identify the untested model link.

**Register:** Hypothetical competition; conditional AB interpretation; representational framework; alpha-related proposal; primary behavioral qualification; model implication and test boundary.

1. In a hypothetical competitive WM circuit, distractor input could activate a non-active memory population that then inhibits the population maintaining the retained item.
   - **Role:** Establish the missing premise that makes easier loading potentially costly. **Status:** Hypothesis for a competitive extension. **Support:** Results §2.7 and hypothetical Fig. 9C; Discussion §11; main terminology, robustness. Competition is not implemented in the present single circuit.
2. If the single-circuit effects persisted under competition, AB could impede this activation by raising the loading threshold. The accompanying decrease in the firing-rate difference would impose a fidelity cost while both activity regimes still coexisted.
   - **Role:** Derive the possible fidelity–protection tradeoff from the measured pair of effects and the explicit competition premise. **Status:** Conditional functional interpretation. **Support:** P1 plus statement 1. AB is the proposed protective influence; the threshold is its modeled effect. Strong AB that erases maintained activity is excluded. The persistence of these single-circuit effects after introducing inter-population inhibition is an explicit assumption, not a completed result.
3. A related functional distinction separates prioritized representations that interact with current sensory input from prospectively relevant representations shielded from that interaction ([de Vries et al., 2020](https://doi.org/10.1016/j.tics.2019.11.006)).
   - **Role:** Place the hypothesis in a representational framework without equating priority with model fidelity. **Status:** Prior theoretical framework. **Support:** Zotero Z5A4T899, indexed attachment WR6SLANZ, opening account of current and prospective representations. Shielding is defined by interaction with the current task, not necessarily protection of a memory from replacement.
4. In sensory WM, alpha attenuation has been proposed to support detailed representations while increasing their susceptibility to interference from similar sensory input ([van Ede, 2018](https://doi.org/10.1111/ejn.13759)).
   - **Role:** Identify the closer alpha-related fidelity/interference proposal within that framework. **Status:** Attributed hypothesis, not an established oscillatory mechanism. **Support:** Zotero TK4WRCMD, attachment 2F5PTC9Y, implications preceding Conclusion. The source explicitly presents sensory resolution versus similar-input interference as an implication; it also notes counterevidence and possible spatially selective inhibition.
5. Prioritization need not increase distractor susceptibility. Across five behavioral experiments, recall was more precise for prioritized items, but responses for prioritized and unprioritized items were biased toward visual distractors to the same degree ([Zhang and Lewis-Peacock, 2023](https://doi.org/10.1037/xge0001309)).
   - **Role:** Qualify the proposed cost using a direct test separating recall quality from distraction bias. **Status:** Primary behavioral result and its interpretive boundary. **Support:** Zotero QL2B6GTE, attachment 8PA8UHKM, Abstract. Retro-cues manipulated test likelihood and/or reward. Equal bias is the measured comparison; absence of every form of interference is not asserted.
6. Our single-circuit analysis supplies the fidelity and loading effects underlying this possible tradeoff; whether AB prevents distractor-driven replacement while reducing fidelity remains to be tested in a circuit with competing memory populations.
   - **Role:** Conclude on the model's contribution to the conditional hypothesis and the specific missing test. **Status:** Model-supported hypothesis with an explicit untested consequence. **Support:** Statements 1–5; no multi-population competition or distractor-replacement analysis is completed. A non-interacting two-population or noisy-decoder analysis would not establish this consequence.

### 5.2:P1: Scope of the mean-rate mechanism

**Paragraph job:** Delimit the physical system and analytical scope without repeating the full tuning, fidelity or protection discussions; identify complementary mechanisms.

**Register:** Local externally forced circuit; parameter-selection scope and tonic variant; periodic analysis versus transient simulation; complementary mechanisms.

1. The demonstrated mechanism concerns the response of a local WM circuit to externally imposed rhythmic input.
   - **Role:** Establish the physical scope of the result before the closing synthesis. **Status:** Model scope. **Support:** Discussion 1:P3; Results §§2.1 and 2.3. The input represents rhythmic network influences as a modeling assumption.
2. The combined WM response pattern was obtained with deliberately selected parameters in an E/I circuit with STP; conditional retention used a reduced-tonic-input variant of the same circuit.
   - **Role:** Delimit parameter generality while retaining the metastable result. **Status:** Model specification and completed variant. **Support:** Results §§2.3–2.5; Discussion 2.3:P1 and 4:P2; current project constraints. The variant is monostable without gamma and bistable under the selected gamma input; it is not a second unrelated circuit.
3. Harmonic balance characterized settled periodic responses and their mean-rate geometry, whereas simulations examined transient loading and switching.
   - **Role:** Distinguish what the method describes from the transient evidence. **Status:** Analytical and simulation scope. **Support:** Results §§2.1 and 2.6; current Sections 1.2 and 3. Simulations also confirm settled regimes; the statement identifies their distinct transient role without denying other uses.
4. The analysis leaves endogenous rhythm generation and interactions between memory circuits unresolved; spike-timing and synchrony mechanisms could coexist with the modeled mean-rate effects.
   - **Role:** Conclude with the complementary scope of the mechanism. **Status:** Evidence boundary and compatibility statement. **Support:** Discussion 1:P3 and 2.4:P1/P3; Plan 4.4, 5.2:P1. No detailed external mechanism or new literature claim is introduced, so no new reference set is needed.

### 5.2:P2: A common circuit account of oscillatory WM modulation

**Paragraph job:** Close the Discussion on the physical chain from E/I entrainment through mean-rate shifts and state geometry to WM consequences, ending with the analytical contribution.

**Register:** Model-scoped common mechanism; nonlinear conversion and state dependence; WM consequence synthesis; analytical framework.

1. Frequency- and state-dependent E/I entrainment provided a common circuit basis for the oscillatory modulation of WM in our model.
   - **Role:** Return from the conditional protection hypothesis to the demonstrated contribution. **Status:** Model-scoped synthesis. **Support:** Results §§2.1 and 2.3–2.7; established Sections 1–4. No claim of a unique physiological mechanism or generic co-occurrence over parameter space.
2. Through nonlinear population gain and recurrent interactions, periodic input shifted mean firing rates differently around the background, unstable, and active states, changing their positions and coexistence in the time-averaged system.
   - **Role:** Make the physical and dynamical chain explicit. **Status:** Within-model mechanism. **Support:** Results §§2.1, 2.3–2.5; Discussion 2.1:P1 and 3:P2–P3. States here explicitly denote points in the time-averaged representation, not entire periodic regimes. Changes can include creation or loss of solutions.
3. These changes accounted for modulation of loading and retention, oscillation-induced erasure and activation, and the firing-rate difference between maintained and background activity.
   - **Role:** Explain how the shared dynamical mechanism unifies the two functional branches. **Status:** Supported synthesis of completed results. **Support:** Results §§2.4–2.7. Retention includes the reduced-tonic-input variant. The rate difference retains its restricted fidelity meaning; competitive protection is deliberately absent from the demonstrated-result list.
4. Harmonic balance provided a unified analytical description of this mechanism by calculating the periodic response and its mean component through the same self-consistent equations.
   - **Role:** End on what the analytical framework contributes to the common circuit account. **Status:** Methodological contribution. **Support:** Results §2.1; Discussion 1:P1 and 1:P3; current Section 1.2. The equations are solved numerically with harmonic truncation; the method describes rather than physically produces the effects.

## Source-selection and development notes

- The four paragraph jobs remain unchanged. The gamma-amplitude qualification is recovered from Results §2.7 and makes the existing synthesis more precise: the gamma-related increase and AB-related decrease relative to the unforced circuit support the band-dependent inverse association, while gamma's nonmonotonic fidelity curve prevents a universal monotonic interpretation across amplitudes.
- The three references in 5.1:P2 perform different roles: de Vries supplies the prioritized/prospective representational distinction, van Ede supplies the alpha-related sensory-resolution/interference hypothesis, and Zhang–Lewis-Peacock supplies a primary behavioral qualification. None establishes the model's firing-rate mechanism or competitive replacement.
- Lorenc et al. (2021), DOI 10.1016/j.tics.2020.12.004, was checked in Zotero item QWQYX5QH, attachment A9P4FCSB, section ‘Attentional Prioritization Influences Distractibility.’ The review distinguishes improved resistance when fully valid cues allow other items to be discarded from greater susceptibility under graded priorities when several items remain relevant. It is not cited in the statements because its heterogeneous-outcome role is served more directly and compactly by Zhang–Lewis-Peacock. Its account also prevents treating higher priority as inherently less protected.
- De Vries discusses both protecting a memory from perception and preventing a memory from interfering with the current perceptual task. The statement uses only the interaction/shielding framework, without making the two directions of interference equivalent. Van Ede's alpha-related cost remains an attributed proposal.
- Myers/Zokaei TMS susceptibility and generic capacity–precision/resource tradeoffs are omitted: the selected paragraph already contains an oscillatory hypothesis and a direct behavioral test of prioritization versus distraction bias. TMS disruption would require a distinct physiological comparison and would lengthen this synthesis.
- The scope paragraph includes the reduced-tonic-input retention variant, so ‘one selected circuit’ does not erase that completed result. It does not repeat the full tuning rationale, fidelity definition or competitive-protection explanation.
- No new simulations, decoder, phase-resolved analysis or competitive model are reported. Current figure numbering is retained. Fig. 9C remains a hypothetical sketch rather than evidence of protection.

## Evaluation record

See [section_5_statement_checks.md](section_5_statement_checks.md).

