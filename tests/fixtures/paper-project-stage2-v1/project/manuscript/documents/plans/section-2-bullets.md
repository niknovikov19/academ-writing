# Discussion Section 2 — extended revision of the locked three-paragraph plan

Date: 2026-10-11.

Status: revised copy for author review. The three-paragraph plan in `plan_4_4_section_2_revision.md` was accepted and locked by the user on 2026-10-11. This copy preserves that grouping, the absence of subsections, and P1's content; it develops the user's requested phase-plane explanation and modeling references in P2 and expands the experimental references in P3. The added material remains a review candidate. Paragraph bullets are a content workspace, not a continuous statement plan or publication prose.

Basis: a copy of the locked `plan_4_4_section_2_revision.md`, extended for the user's requested P2/P3 additions. P3 has subsequently been revised to include Jensen–Mazaheri, distinguish WM evidence from broader physiological context, preserve the accepted causal framing, and assess strengths as well as limits. Reference selection follows `plan_4_4_enriched.md` and its wider reference map; current evidence and user corrections take precedence over older placement rules.

## Section role and argument

Section 1 explains frequency-dependent mean-rate shifts and provides a way to characterize the mean positions of periodically forced solutions. Section 2 explains what kind of WM model those solutions belong to, why periodic input reshapes its time-averaged configuration of stable and unstable solutions, how the method permits that configuration to be analyzed, and why the particular alpha/beta and gamma firing-rate effects were chosen.

The section establishes the model and the scope of the physiological comparison. It does not develop the loading/retention argument of Section 3 or the firing-rate-separation and fidelity argument of Section 4. Those are distinct consequences of changes in the modeled states; neither is equivalent to increased or decreased firing around the active state.

**Entry:** Section 1 has already identified solutions associated with the background, unstable, and active states. Start by explaining their WM meaning, not by introducing experimental oscillation findings without a model bridge.

**Exit:** the reader understands the persistent-activity model, expected state dependence, the broader forced-state configuration accessible to the analysis, and the deliberately selected, physiologically motivated firing-rate pattern. The later sections can then develop the specific loading, retention, and active–background E-rate-separation consequences.

## Proposed paragraph plan

## 2. State-dependent mean-rate shifts in a working-memory model

The labels below identify paragraph jobs for planning; they are not manuscript subsection headings.

### 2:P1 — What the WM model represents and how the circuit implements it

**Purpose:** explain the nature of the WM model in one short paragraph. Its state representation and circuit implementation are parts of the same explanation, not separate themes.

**Content:**

- Identify the model as a minimal recurrent excitatory–inhibitory population-rate circuit representing WM through persistent activity. In the bistable condition, low-activity background and high-activity active states coexist under the same baseline input.
- Explain the modeling correspondence: the background state lacks an active mnemonic trace; a transient loading stimulus can recruit the active state; activity that persists after the stimulus ends represents retention. Give this explanation without reproducing the stimulus protocol or simulation sequence.
- Position the representation within attractor-based WM modeling. Use [Amit and Brunel (1997)](https://webhome.phy.duke.edu/~nb170/pdfs/amit97CC.pdf) and [Brunel and Wang (2001)](https://webhome.phy.duke.edu/~nb170/pdfs/brunel01JCNS.pdf) as precedents for coexisting background and persistent mnemonic activity, not as identical implementations of this single circuit.
- State the essential implementation: rectified quadratic (power-law) gain, slow NMDA synapses, and E–E short-term plasticity. Explain STP directly: the strength of recurrent excitation changes with recent activity and supports bistability in the present implementation.
- Relate the power-law E/I circuit to [Kraynyukova and Tchumatchenko (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5879648/), who demonstrated bistability and persistent activity without synaptic plasticity. Use [Hansel and Mato (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618646/) for the more specific precedent of recurrent short-term facilitation supporting bistability and persistent WM activity. Attach these references to the corresponding modeling choices rather than giving a separate account of each study.

**Register and modality:** explicit correspondence between dynamical states and modeled WM operations, followed by circuit specification and attributed modeling precedents. This describes the present persistent-activity model; it does not assert that all physiological WM requires sustained firing or STP.

**Premise → operation → consequence:** the solutions inherited from Section 1 need a WM interpretation → explain their meaning and the circuit that implements them → the reader knows what is being modulated and why gain and synaptic strength can differ between its states.

**Sources:** Discussion `4:P1-P2`, `4:P5-P6`, subject to newer corrections; Results Section 2.3, PDF page 13. Reference support previously checked: Amit–Brunel, PDF pages 2–3; Brunel–Wang, Figures 4–5 and accompanying stable-state analysis; Kraynyukova–Tchumatchenko, model definition and bistability analysis; Hansel–Mato, recurrent-synapse specification and facilitation-induced bistability.

**Figure support:** current Figure 3A/D.

**Boundary:** no general WM introduction, alternative-memory-theory survey, gain-realism debate, fine-tuning narrative, parameter list, or activity-silent-storage detour. Do not transfer multi-item competition, balanced-network dynamics, or irregular-spiking results from the cited models to this one.

### 2:P2 — Oscillatory input reshapes the time-averaged phase-plane configuration

**Purpose:** explain how state-dependent entrainment changes the relative positions and coexistence of solutions, and how harmonic balance makes that configuration available for analysis. Briefly identify the relevance to oscillatory WM control.

**Content:**

- Extend the Section 1 argument to the two operating points explained in P1. Population gains and STP-dependent effective recurrent weights differ between the background and active states, so the same periodic input need not produce the same E/I entrainment or mean-rate shift. This state dependence is expected a priori, not an unexpected discovery.
- Use the stronger entrainment and more pronounced resonance around the active state in Figure 3 as an illustration of the selected circuit response; the background response is weaker but nonzero. Resonance amplitude alone does not determine mean-shift direction: the full recurrent E/I response remains essential.
- Explain the broader dynamical effect in the plane of time-averaged E/I firing rates. The forcing-dependent mean-rate balance conditions change the nullcline-like curves and the configuration of their intersections, rather than merely displacing an isolated active-state point.
- Follow the intervening unstable solution as the dynamical reference for the transition threshold. Stable and unstable solutions need not shift equally, so their relative positions and the proximity of either stable solution to the unstable solution can change. This geometric proximity is not itself the input amplitude required to cause a transition but they are related. With changes in forcing conditions, pairs of intersections can appear or disappear at saddle-node-like bifurcations, altering which solutions coexist and the tonic-input interval supporting bistability.
- State what the method contributes at this level: harmonic balance jointly estimates entrainment and mean rates and permits the corresponding mean-rate positions of background, unstable, and active periodic solutions to be followed. The nullcline-like construction makes changes in their relative positions, coexistence, and proximity to bifurcation boundaries explicit. It is not limited to calculating the firing-rate change around one stable state.
- Relate this account briefly to oscillatory WM-control models: [Dipoppa and Gutkin (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3732977/) and [Schmidt et al. (2018)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1006430) analyze how periodic drive controls transitions or persistence. [Novikov, Zakharov, Moiseeva, and Gutkin (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8096914/) provide a related E/I population-model precedent for oscillatory stabilization of metastable activity. The shared modeling idea is control of a memory circuit by periodic input; their mechanisms and analyses are not identical to the present account. No need to list all the effects they explored. The main point is that they also explored osc effects on WM models (bistable or metastable).
- Give only the brief WM interpretation needed here: changes in solution existence and arrangement can alter whether persistent activity is possible, the what influence can cause transitions between background and active state, and how distinct the two states are. This is the dynamical basis for considering oscillatory control of loading, retention, and switching. Keep the specific functional results and comparisons for Section 3, and the separation/fidelity argument for Section 4.

**Register and modality:** primarily dynamical-system language, with one brief WM interpretation through P1's explicit model correspondence. State dependence is expected; the illustrated geometric changes and analytical capability are present-model results. The cited studies are modeling precedents, not experimental validation of this mechanism. Particular alpha/beta and gamma firing-rate directions remain unspecified until their motivation in P3.

**Premise → operation → consequence:** P1 supplies the bistable memory circuit and Section 1 supplies the joint entrainment–mean-rate construction → examine the forced configuration of stable and unstable solutions, not just one firing rate → identify which dynamical properties oscillatory input can change and which of them the method can analyze.

**Sources:** `main_terminology.md`; Results Sections 2.3–2.4, PDF pages 13 and 15–18; Discussion `3:P3`, the circuit-response material in `8.3:P3-P4`, `7.3:P1`, and `9.2:P1`; the neighboring Section 1 proposal. Reference assignments were consulted in Plan 4.4 `2.1:P2`, `3.1:P2`, `3.2:P2`, and `3.3:P2`, with the user's current request overriding the old decision to exclude Dipoppa from Section 2.

**Reference roles and checks:** Dipoppa–Gutkin: frequency-dependent transitions and gating in a bistable spiking memory circuit (Results and Discussion). Schmidt et al.: state-selective resonance and forced-state bifurcation/transition analysis (Figures 2–3 and the switching analysis); do not imply that they omit unstable states or bifurcation analysis. Novikov et al. (2021): resonant stabilization of metastable activity in an E/I rate circuit (single-circuit Results and Discussion). This is the paper with Zakharov and Moiseeva, not the non-WM Novikov–Gutkin (2020) synaptic-nonlinearity paper. Detailed synchronization and stabilization comparisons remain in Section 3.

**Figure support:** Figure 3B/E for state-dependent entrainment; Figure 4A–F for the relative positions of stable/unstable solutions, changing coexistence, and bistability boundaries. Use these as evidence for the general geometric account, not as a panel-by-panel account of the selected alpha/gamma outcomes.

**Boundary:** the time-averaged plane is a projection and the curves are nullcline-like constructions, not a complete reconstruction of the instantaneous vector field or basin boundaries. A stable–unstable mean-rate distance is not the finite-stimulus loading threshold. Harmonic balance characterizes periodic solutions; transient loading/switching and their thresholds require the separate analyses in Section 3. Do not duplicate the quantitative separation result, fidelity interpretation, or detailed functional literature here.

### 2:P3 — Why we modeled increased firing under gamma input and decreased firing under alpha/beta input

**Purpose:** explain why this firing-rate pattern was worth modeling, then assess what reproducing it contributes and what it does not establish.

**Proposed narrative:** start with the closest WM evidence; place it briefly within broader physiological observations and interpretations; explain the modeling choice and distinguish the readily occurring frequency-dependent sign change from tuning its frequency; assess the value and limits of bringing several WM effects together through the same mechanism. This is one argument about the physiological relevance and scope of the model, not a sequence of summaries of individual papers. The sequence is a proposal for developing the bullets, not a new continuous statement plan.

**Content:**

- We explored a WM model with external osc input. It is supposed to imitate control signals from other brain areas or broad oscillatory context the modeled circuit is embeded to.
- Our choice of specific freq bands of interest and their to-be-reproduced effects is motivated by experimental findings.
- Start from WM recordings, now that P1 and P2 have established the memory circuit and the properties periodic input can change. Use [Lundqvist et al. (2018)](https://www.nature.com/articles/s41467-017-02791-8) for increased spiking during gamma bursts and reduced spiking during beta bursts, and [Lundqvist et al. (2020)](https://doi.org/10.1162/jocn_a_01600) for gamma-positive and alpha/beta-negative spiking relations across the cortical areas studied in a WM task. These are the closest empirical motivation for the chosen active-state firing-rate directions.
- State explicitly that related observations extend beyond WM domain ([Haegens et al. (2011)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228466/),  [Mukamel et al. (2005)](https://doi.org/10.1126/science.1110913) ). No detail needed.
- Use [Jensen and Mazaheri (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2990626/) to supply the broader functional interpretation: they propose alpha-related inhibition of task-irrelevant regions and associate gamma activity with active processing. Their synthesis draws on WM and other tasks. It explains the physiological interest in suppressive versus enhancing effects. 
- Explain that these observations motivated selecting a model realization with increased mean firing (of E population) under imposed gamma input and decreased mean firing under imposed alpha/beta input around the active state. The circuit reproduces these directions with the selected parameters. Define “excitation” and “inhibition” here by those mean-rate increases and decreases (of the excitatory population).
- We considered alpha and beta as a single inhibitory AB band (Lundqvist et al., 2020).
- We deliberately did not explore theta.

- Separate two claims about parameter selection. The qualitative pattern of lower-frequency suppression and higher-frequency enhancement arose readily in model exploration and is already illustrated before the WM extension; it was not created solely by tuning the complete WM demonstration. The frequency at which the effect changes sign depends on circuit parameters. Deliberate tuning placed that transition in the desired range and selected the complete reported response pattern across the background and active states. “A sign change occurs readily” and “the selected effects occur in the desired physiological bands” are different claims.
- State the positive contribution at the proper scale: one simple model reproduces several oscillation-related WM effects through the studied entrainment and mean-rate-shift mechanism. The value is that the firing-rate effects and the later loading, retention, and active–background separation effects can be explained within the same model framework, rather than requiring an unrelated mechanism for each. Keep this as a concise scope statement; the evidence and functional interpretations belong in Sections 3 and 4. Do not imply that every effect uses unchanged conditions: the metastable-retention example modifies the tonic input.
- Keep the physiological qualification close to the comparison. Alpha and beta are a functional grouping in this model, not physiologically identical rhythms or universally suppressive inputs. The gamma correspondence is more direct; alpha/beta effects depend more on region and task context. Field-power changes are not the same quantity as the amplitude of the sinusoidal input imposed on the model.
- Retain the accepted causal framing explicitly: the experimental associations motivate the firing-rate pattern we chose to model; our analysis demonstrates a mechanism capable of producing that pattern, but does not establish that this mechanism caused the recorded associations.
- Assess the limits together with the strengths. The readily occurring sign reversal does not establish that the complete collection of WM effects occurs for arbitrary parameter choices, or that its transition frequency is fixed by the names of physiological frequency bands. Reproducing several effects in one simple model establishes mechanistic compatibility and unification, not a unique physiological explanation. Its functional consequences must be assessed through the later analyses, not deduced from active-state firing directions alone.

**Register and modality:** WM-specific empirical associations → broader physiological observations and an attributed functional hypothesis → explicit modeling choice → author-observed qualitative availability versus deliberately selected band placement and complete response pattern → model contribution with causal and generality limits. The readily occurring frequency-dependent effect is not intrinsically a WM result. No causal deduction from recordings, unexpected-discovery narrative, or tuning-difficulty argument.

**Premise → operation → consequence:** P2 leaves particular signs and frequencies unspecified → explain why WM observations and broader physiological context make this firing-rate pattern a useful modeling target, then assess its realization → establish the value of a common simple-model mechanism without equating selected band correspondence with generic occurrence or physiological causal validation.

**Sources:** Discussion `2.1:P1`, `2.3:P1-P4`, `5:P4`, and `6:P1-P2`; Results Sections 2.1 and 2.3–2.7; `main_terminology.md`; experimental/reference pool in Plan 4.4 `2.2:P2`. The user's current clarification supplies the distinction between a readily occurring low-frequency decrease/high-frequency increase and deliberate tuning of its transition frequency. Four experimental references are retained: Lundqvist (2018, 2020), Haegens (2011), and Mukamel (2005). Jensen and Mazaheri (2010) is included for interpretation, not counted as an additional experiment. Bastos (2020) remains optional only if a distinct cortical-gradient claim is added; that claim is not needed here.

**Reference roles and checks:** Lundqvist: closest WM oscillation–spiking evidence; reduced beta-associated firing is not a demonstrated reduction in every information measure. Haegens: broader sensorimotor alpha–spiking evidence, Results “Alpha-Power Correlates with Spike-Firing Rate” and Figure 4; the inverse relation is region dependent, with S1 showing a different pattern. Mukamel: non-WM auditory context, Figure 4 and accompanying Results/Discussion; positive firing–LFP correspondence in the 40–130 Hz range does not isolate a narrowband oscillation. Jensen–Mazaheri: hypothesis/review, especially “Alpha Oscillations Reflect Functional Inhibition,” “Pulsed Inhibition,” and “Gamma Activity Reflects Neuronal Processing”; includes WM examples but supports the broader interpretation, not direct validation of the present mechanism. The broken Zotero attachment was bypassed using the public article and [publisher full text](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2010.00186/full); the library was not modified.

**Generality evidence boundary:** current Figure 1 establishes a sign reversal in the retained monostable example; Figure 3 establishes the selected WM realization. The claim that the qualitative pattern arose readily reflects the author's model exploration and accepted terminology, not a newly completed parameter sweep. Do not turn it into a quantified parameter-space prevalence, mathematical genericity, or proof that the full WM pattern is inevitable. The analytic approximation planned for removal is not its evidential basis; a Supplementary sweep remains a possible way to document breadth.

**Figure support:** Figure 1B/E for the pre-WM frequency-dependent mean-rate change; Figure 3C for the selected active-state directions. Figures 4–9 support the common-model contribution at section scale, but no panel inventory or detailed functional result belongs in this paragraph.

**Boundary:** keep the two evidence groups and the review compact. No species/region literature tour, second introduction to WM oscillations, or duplication of the later functional analyses. The content bullets need not each become a sentence. Informative-spiking, decoding, behavioral evidence, and the operational fidelity definition belong in Section 4.

## Evaluation and status

- **Scientific meaning:** expected state dependence and readily occurring frequency-dependent sign changes remain distinct from tuned physiological band placement and the complete selected WM response pattern. Endogenous associations remain distinct from imposed-input effects. The common-model contribution does not imply unchanged tonic input in the metastable example. STP is scoped to this implementation; resonance alone does not determine mean-shift direction. Specific separation results and fidelity interpretation are not substituted for loading or retention evidence.
- **Discussion function:** P1 establishes the model interpretation needed after Section 1; P2 explains the state-dependent geometric changes and the analytical value of following stable and unstable solutions; P3 establishes physiological motivation and model scope. The modeling references locate P2 within oscillatory WM-control work, while the experimental references support the firing-rate motivation rather than forming a literature review.

