# Discussion Section 1 — statement plan

**Status:** Revised draft for author review, 2026-10-05. The three paragraph jobs and grouping are retained; the statement wording and internal order remain proposed.  
**Basis:** Section 1 of `Plan_4_4_with_Discussion_sources_2.docx`, interpreted with tracked insertions and deletions as current text, and the user's narrative and scientific clarifications of 2026-10-05.  
**Scope:** The a priori interaction of oscillatory and mean activity, its illustration in the monostable E/I circuit, theoretical positioning, and the harmonic-balance and geometric bridge to WM.

## Continuous view

### 1.1. Opposite mean-rate effects across frequencies

**P1 — Nonlinear gain and E/I recurrence make oscillatory and mean activity mutually dependent**

1. With nonlinear population gain, periodic input can change the mean firing rate because averaging the nonlinear output over a cycle need not give the output at the mean input.
2. The mean operating point also affects population gain and thus entrainment; in a recurrent E/I circuit, both the oscillatory and mean components depend on feedback through the two populations.
3. The resulting mean-rate effect is non-intuitive because local gain-induced mean changes combine through recurrent excitation and inhibition, whose balance depends on the frequency-dependent amplitudes and phases of E/I entrainment.
4. Resonance in oscillatory amplitude consequently does not by itself specify whether the mean excitatory rate increases or decreases.
5. We used the monostable E/I model to illustrate this interaction: with input amplitude and E/I allocation fixed, changing frequency produced a negative mean excitatory-rate shift in the alpha range and a positive shift in the gamma range (Fig. 1).
6. Resolving this anticipated interaction requires a joint account of the periodic response and shifted mean operating point, motivating our harmonic-balance formulation.

**P2 — Direct theoretical precedents delimit the contribution of the present recurrent E/I analysis**

1. Direct single-neuron precedents include the analytical weakly nonlinear response of a noisy integrate-and-fire neuron derived by Voronenko and Lindner (2017) and the nonlinear responses of a noisy theta neuron computed by Franzen et al. (2023), both of which quantify frequency-dependent mean-rate shifts.
2. Their reported suppressive responses occurred in mean-driven regimes; the low-noise sign reversals involve near-regular firing, which is less representative of the irregular activity commonly observed in awake cortical neurons (Voronenko and Lindner, 2017; Franzen et al., 2023; Softky and Koch, 1993).
3. Our earlier recurrent E/I model demonstrated stable mean-rate shifts through nonlinear NMDA synapses with linear population transfer functions, using time-scale separation and time averaging (Novikov and Gutkin, 2020).
4. Stark et al. (2022) provide another direct attempt to explain the frequency dependence of mean firing rates, including E/I examples with feedforward inhibition, while explicitly distinguishing cycle-averaged firing-rate resonance from spike-timing resonance.
5. Their numerical case studies identify interacting cellular and synaptic filters that generate resonance, and the resulting filter decomposition supplies a conceptual explanation rather than a construction for jointly solving the mean and harmonics of a recurrent population response (Stark et al., 2022).
6. Other network studies embed changes in mean output in accounts of signal routing through feedforward inhibition and coherence-dependent stimulus competition, making those effects part of a different explanatory target (Akam and Kullmann, 2010; Börgers and Kopell, 2008).
7. The present recurrent population model produces both positive and negative mean excitatory-rate shifts with convex, rectified quadratic gain, providing a circuit-level account of suppression without requiring regular single-neuron spiking.
8. We developed a harmonic-balance construction that jointly calculates periodic harmonics and mean rates through self-consistent algebraic equations, making frequency-dependent mean-rate shifts an explicit object of analysis in this nonlinear recurrent setup.

### 1.2. Harmonic balance of oscillatory and mean responses

**P1 — Harmonic balance resolves the joint response and extends phase-plane analysis to periodically forced circuits**

1. To resolve the mutual dependence of mean activity and entrainment, we developed a harmonic-balance formulation that jointly estimates the mean rates and entrained harmonics of a periodically forced circuit.
2. The formulation expands the dynamical variables into Fourier harmonics and solves coupled algebraic balance conditions numerically. The zero-frequency firing-rate coefficients give the mean rates, whose differences from the unforced values are the mean-rate shifts.
3. In the monostable circuit, the estimated fundamental oscillatory amplitudes and mean rates agreed with direct simulation, with closer agreement when additional harmonics were retained (Fig. 1).
4. The algebraic construction also extends phase-plane analysis to periodically forced circuits through nullcline-like E/I curves whose intersections identify the mean-rate positions of periodic solutions.
5. Comparing these curves with their unforced counterparts makes the frequency-dependent reshaping of mean-state geometry visible, allowing periodic forcing to be analyzed in terms of changes in solution positions and coexistence.
6. In the bistable WM circuit, the same representation identifies forced solutions associated with the background, unstable, and active states, providing a common geometric framework for interpreting state-dependent mean-rate shifts and changes in the available WM states (Figs. 3–4).

## Annotated view

The numbered statements reproduce the continuous view verbatim. Each annotation distinguishes scientific status from the statement's local argumentative role and records its support.

### 1.1. Opposite mean-rate effects across frequencies

**P1 — Nonlinear gain and E/I recurrence make oscillatory and mean activity mutually dependent**

1. With nonlinear population gain, periodic input can change the mean firing rate because averaging the nonlinear output over a cycle need not give the output at the mean input.
   - **Status:** General mathematical premise, understood before the present illustration. **Role:** Establish the expected mean-rate effect. **Support:** Revised DOCX `1.1:P1` Content and Source `1:P3`; [Results, p. 9](source_extracts/Results_clean_text.md). This is a property of nonlinear gain, not an inference from Fig. 1.
2. The mean operating point also affects population gain and thus entrainment; in a recurrent E/I circuit, both the oscillatory and mean components depend on feedback through the two populations.
   - **Status:** General model-based premise. **Role:** Establish mutual dependence and the recurrent self-consistency problem. **Support:** Revised DOCX `1.1:P1` Content and Source `2.1:P1`; [Results, pp. 9–10](source_extracts/Results_clean_text.md). The operating point refers to the mean population activity and associated mean inputs.
3. The resulting mean-rate effect is non-intuitive because local gain-induced mean changes combine through recurrent excitation and inhibition, whose balance depends on the frequency-dependent amplitudes and phases of E/I entrainment.
   - **Status:** Mechanistic reasoning about the recurrent model. **Role:** Explain why the anticipated effect warrants analysis. **Support:** Revised DOCX Source `2.1:P1`; Source `2.2:P1` for its qualitative E/I explanation only. No product formula or parameter-space claim from the analytic-approximation branch is used.
4. Resonance in oscillatory amplitude consequently does not by itself specify whether the mean excitatory rate increases or decreases.
   - **Status:** Conceptual consequence of the preceding mechanism. **Role:** Distinguish oscillatory response amplitude from the direction of its mean effect. **Support:** Revised DOCX `1.1:P1` Content and qualitative Source `2.2:P1`; [main terminology](main_terminology.md). Its basis is the nonlinear recurrent structure established in statements 1–3.
5. We used the monostable E/I model to illustrate this interaction: with input amplitude and E/I allocation fixed, changing frequency produced a negative mean excitatory-rate shift in the alpha range and a positive shift in the gamma range (Fig. 1).
   - **Status:** Present-model result under specified conditions. **Role:** Illustrate the preceding a priori mechanism and its frequency dependence. **Support:** Revised DOCX Source `2.1:P1`; [Results, pp. 9–10 and Fig. 1](source_extracts/Results_clean_text.md). The figure illustrates the interaction; it is not presented as the origin of the premise that mean and oscillatory activity are intertwined.
6. Resolving this anticipated interaction requires a joint account of the periodic response and shifted mean operating point, motivating our harmonic-balance formulation.
   - **Status:** Authors' methodological rationale. **Role:** Close the paragraph on the problem addressed in Section 1.2. **Support:** User clarification of 2026-10-05; revised DOCX concluding Content bullet; [Results, p. 9](source_extracts/Results_clean_text.md). The motivation follows from the expected mutual dependence, not from an unexpected encounter with the Fig. 1 result.

**P2 — Direct theoretical precedents delimit the contribution of the present recurrent E/I analysis**

1. Direct single-neuron precedents include the analytical weakly nonlinear response of a noisy integrate-and-fire neuron derived by Voronenko and Lindner (2017) and the nonlinear responses of a noisy theta neuron computed by Franzen et al. (2023), both of which quantify frequency-dependent mean-rate shifts.
   - **Status:** Attributed prior findings and methods. **Role:** Establish what was already treated formally. **Support:** Revised DOCX Source `2.4:P2`; [Voronenko and Lindner, §3.3](https://amor.cms.hu-berlin.de/~lindnebe/PDF/Voronenko_NJP_2017.pdf); [Franzen et al., §4.2](https://link.springer.com/article/10.1007/s10827-022-00836-6). Analytical derivation and numerical computation remain distinct.
2. Their reported suppressive responses occurred in mean-driven regimes; the low-noise sign reversals involve near-regular firing, which is less representative of the irregular activity commonly observed in awake cortical neurons (Voronenko and Lindner, 2017; Franzen et al., 2023; Softky and Koch, 1993).
   - **Status:** Prior-model findings followed by a qualified biological comparison. **Role:** Explain the relevance and limits of the single-neuron sign-change precedent. **Support:** [Voronenko and Lindner, Fig. 3 and §3.3](https://amor.cms.hu-berlin.de/~lindnebe/PDF/Voronenko_NJP_2017.pdf); [Franzen et al., Fig. 13 and §4.2](https://link.springer.com/article/10.1007/s10827-022-00836-6); [Softky and Koch, abstract and opening](https://www.dam.brown.edu/people/elie/NEUR_1680/Softky_Koch_93.pdf). The cortical comparison concerns the regular-spiking examples, not a universal exclusion of mean-driven cortical activity.
3. Our earlier recurrent E/I model demonstrated stable mean-rate shifts through nonlinear NMDA synapses with linear population transfer functions, using time-scale separation and time averaging (Novikov and Gutkin, 2020).
   - **Status:** Attributed result and analytical approach from prior work. **Role:** Establish an existing recurrent-circuit treatment and identify its source of nonlinearity. **Support:** Revised DOCX Source `2.4:P5`; [Novikov and Gutkin (2020)](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.101.052408). Recurrence and mathematical treatment are not claimed as new in themselves.
4. Stark et al. (2022) provide another direct attempt to explain the frequency dependence of mean firing rates, including E/I examples with feedforward inhibition, while explicitly distinguishing cycle-averaged firing-rate resonance from spike-timing resonance.
   - **Status:** Attributed prior contribution. **Role:** Position Stark as a main direct precedent, including its E/I relevance. **Support:** [Stark et al., Results and Figs. 7–8](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010364). The two-cell examples isolate feedforward inhibition; they do not implement the recurrent E/I configuration considered here.
5. Their numerical case studies identify interacting cellular and synaptic filters that generate resonance, and the resulting filter decomposition supplies a conceptual explanation rather than a construction for jointly solving the mean and harmonics of a recurrent population response (Stark et al., 2022).
   - **Status:** Comparison grounded in the prior study's stated framework. **Role:** Identify the methodological difference needed to assess our addition. **Support:** [Stark et al., Discussion: General framework for nonlinear decomposition of resonance](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010364). The comparison distinguishes the kinds of mathematical account; it does not imply that their numerical models lack rigor.
6. Other network studies embed changes in mean output in accounts of signal routing through feedforward inhibition and coherence-dependent stimulus competition, making those effects part of a different explanatory target (Akam and Kullmann, 2010; Börgers and Kopell, 2008).
   - **Status:** Authors' synthesis of related prior findings. **Role:** Delimit complementary network accounts after the direct precedents. **Support:** Revised DOCX Source `2.4:P3` and `7.3:P2`; [Akam and Kullmann (2010)](https://www.sciencedirect.com/science/article/pii/S0896627310004770); [Börgers and Kopell (2008), Introduction and §3](https://labs.ni.gsu.edu/ashilnikov/acnw/Borgers%20Kopel%20-%20Gamma%20oscillations%20and%20stimulus%20selection%20-%20NECO%202008.pdf). This pairing replaces the earlier grouping of Akam–Kullmann with Stark.
7. The present recurrent population model produces both positive and negative mean excitatory-rate shifts with convex, rectified quadratic gain, providing a circuit-level account of suppression without requiring regular single-neuron spiking.
   - **Status:** Present-model result interpreted through the model's setup. **Role:** State the setup and mechanistic distinction relative to the single-neuron and feedforward examples. **Support:** Revised DOCX Source `2.1:P1` and qualitative `2.2:P1`; [Results, pp. 9–10](source_extracts/Results_clean_text.md). The rate model does not simulate individual spike trains or independently verify their irregularity.
8. We developed a harmonic-balance construction that jointly calculates periodic harmonics and mean rates through self-consistent algebraic equations, making frequency-dependent mean-rate shifts an explicit object of analysis in this nonlinear recurrent setup.
   - **Status:** Completed methodological contribution. **Role:** Conclude with the explicit addition in mathematical treatment and hand off to Section 1.2. **Support:** Revised DOCX Source `1:P1` and `2.1:P1`; [Results, pp. 9–10](source_extracts/Results_clean_text.md). The contribution is the self-consistent algebraic treatment of this nonlinear recurrent setup, not discovery of mean-rate shifts or invention of harmonic balance itself.

### 1.2. Harmonic balance of oscillatory and mean responses

**P1 — Harmonic balance resolves the joint response and extends phase-plane analysis to periodically forced circuits**

1. To resolve the mutual dependence of mean activity and entrainment, we developed a harmonic-balance formulation that jointly estimates the mean rates and entrained harmonics of a periodically forced circuit.
   - **Status:** Authors' completed methodological action. **Role:** Answer the problem established a priori in `1.1:P1`. **Support:** User clarification of 2026-10-05; revised DOCX Source `1:P1`; [Results, p. 9](source_extracts/Results_clean_text.md).
2. The formulation expands the dynamical variables into Fourier harmonics and solves coupled algebraic balance conditions numerically. The zero-frequency firing-rate coefficients give the mean rates, whose differences from the unforced values are the mean-rate shifts.
   - **Status:** Description of the implemented method. **Role:** Explain how the joint solution is obtained with a short recap. **Support:** Revised DOCX Source `1:P1`; [Results, pp. 9–10](source_extracts/Results_clean_text.md); [main terminology](main_terminology.md). Solving the truncated algebraic system estimates the periodic response without directly simulating the differential equations.
3. In the monostable circuit, the estimated fundamental oscillatory amplitudes and mean rates agreed with direct simulation, with closer agreement when additional harmonics were retained (Fig. 1).
   - **Status:** Present validation result. **Role:** Support confidence in applying the construction under the analyzed conditions. **Support:** Revised DOCX Source `2.1:P1`; [Results, pp. 9–10 and Fig. 1](source_extracts/Results_clean_text.md). This reports observed agreement, not a general convergence proof.
4. The algebraic construction also extends phase-plane analysis to periodically forced circuits through nullcline-like E/I curves whose intersections identify the mean-rate positions of periodic solutions.
   - **Status:** Demonstrated methodological capability. **Role:** Explain the geometric achievement beyond numerical prediction. **Support:** Revised DOCX Source `3:P1–P2`; [Results, p. 10 and Fig. 1C/F](source_extracts/Results_clean_text.md). These are projected curves in the plane of time-averaged E/I firing rates, not ordinary two-dimensional nullclines.
5. Comparing these curves with their unforced counterparts makes the frequency-dependent reshaping of mean-state geometry visible, allowing periodic forcing to be analyzed in terms of changes in solution positions and coexistence.
   - **Status:** Interpretation of what the representation enables. **Role:** State the scientific value of the geometric construction. **Support:** Revised DOCX Source `3:P2`; [Results, p. 10 and pp. 15–16](source_extracts/Results_clean_text.md); [Figs. 1 and 4 index](source_extracts/Results_clean_figure_index.md). The intersections, rather than all points on either curve, identify complete periodic solutions.
6. In the bistable WM circuit, the same representation identifies forced solutions associated with the background, unstable, and active states, providing a common geometric framework for interpreting state-dependent mean-rate shifts and changes in the available WM states (Figs. 3–4).
   - **Status:** Present application and its methodological significance. **Role:** Conclude the section on what the achievement makes possible and prepare Section 2. **Support:** Revised DOCX `1.2:P1` Content and figure support; [Results, pp. 13–16](source_extracts/Results_clean_text.md); [Figs. 3–4 index](source_extracts/Results_clean_figure_index.md). Detailed state dependence and functional consequences remain in their planned sections.

## Source and scope notes

- Fig. 1 illustrates an interaction anticipated from nonlinear gain and recurrent feedback. The general premise and the method's motivation do not depend on discovering the plotted sign reversal.
- Stark is a main direct precedent. Its explicitly analyzed two-cell E/I cases isolate feedforward inhibition, and its filter decomposition is described as conceptual. No claim that it is the only prior E/I study is made without a broader literature census.
- The cortical qualification concerns the low-noise, near-regular mean-driven examples used to demonstrate single-neuron sign reversals. It does not assert that cortical neurons can never operate in a mean-driven regime. Softky and Koch (1993) supply the empirical irregular-firing comparison.
- The mathematical addition is specified through the joint algebraic solution, retained harmonics, simulation checks, and extension of phase-plane analysis. It is not presented as a proof of universal convergence or as a general superiority claim over spiking models.
- Source `2.2:P1` is used only for its qualitative E/I mechanism. The product decomposition and broad parameter-space claim from the analytic-approximation branch are not developed here. Deleted source paragraphs from the revised DOCX remain excluded.
