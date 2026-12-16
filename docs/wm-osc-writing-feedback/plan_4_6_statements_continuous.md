# Plan 4.6 — Continuous ordered statement plan

**Status:** Sections 1–2 are developed at statement level. Section 1 is retained as the working basis after the user authorized continuation on 2026-09-14; Section 2 is provisional and awaiting review. The paragraph jobs in Plans 4.2–4.4 are preserved. This file controls statement wording, order, and placement. Later sections remain undeveloped.

## 1. Frequency-dependent mean-rate shifts

### 1.1. Opposite mean-rate effects across frequencies

#### Paragraph 1 — The magnitude and direction of the mean-rate shift depend on input frequency

1. The monostable analysis isolates a basic consequence of periodic forcing: changing its frequency can change the circuit’s time-averaged activity even when the tonic input and the oscillatory input amplitudes to the E and I populations are unchanged.
2. For the selected parameters, lower-frequency input reduced the mean population rates below their unforced values, whereas higher-frequency input raised them above those values (Fig. 1).
3. This reversal arises because the E and I populations follow the input with different amplitudes and relative phases across frequencies, changing the recurrent inputs received by both populations.
4. Gain-function nonlinearities convert these frequency-dependent oscillatory responses into shifts of the mean rates, and recurrent excitation and inhibition determine their net direction.
5. The direction of the mean-rate shift therefore cannot be inferred from either population’s oscillation amplitude alone: through the joint E/I response, frequency can move the circuit toward either lower or higher mean activity.

#### Paragraph 2 — Mean-rate and within-cycle effects can coexist

1. The closest theoretical precedents likewise treat mean-rate change as a nonlinear consequence of periodic forcing, but at different levels of description and through different nonlinearities.
2. At the single-neuron level, nonlinear response terms produce frequency-dependent mean-rate changes and, in mean-driven regimes, reversals of their sign (Voronenko and Lindner, 2017; Franzen et al., 2023).
3. At the recurrent-population level, a model with linearized gain functions instead attributes oscillation-induced mean-rate shifts to nonlinear NMDA currents (Novikov and Gutkin, 2020).
4. The present analysis examines a different route: nonlinear population gain functions convert the joint E/I oscillatory response into mean-rate shifts, while recurrent interactions determine how the E and I contributions combine.
5. A separate but related literature asks how the temporal structure of oscillatory responses controls transmission: cycle-averaged firing-rate resonance can dissociate from spike-timing resonance (Stark et al., 2022), and rhythmic disinhibition or coherent entrainment can gate competing inputs (Akam and Kullmann, 2010; Börgers and Kopell, 2008).
6. These two lines of work therefore concern complementary consequences of oscillatory input: timing-centered mechanisms regulate transmission within each cycle, whereas the present mechanism changes the cycle-averaged population rates that define the circuit’s operating point.

### 1.2. Harmonic balance of oscillatory and mean responses

#### Paragraph 1 — Harmonic balance describes the periodic response and its mean component together

1. Following the connection from entrainment to a displaced operating point requires the oscillatory response and its zero-frequency component to be represented within the same forced solution.
2. Harmonic balance provides this description by expanding the circuit variables into a Fourier series and solving the resulting algebraic equations for the harmonic coefficients.
3. The nonzero-frequency coefficients specify the amplitudes and phases of the entrained oscillations, whereas the zero-frequency firing-rate coefficients specify the mean E and I rates; subtracting the unforced rates gives the corresponding mean-rate shifts.
4. In the monostable circuit, the predicted first-harmonic amplitudes and mean rates agreed with direct simulations, with better agreement as more harmonics were retained (Fig. 1).
5. The harmonic-balance equations also define two nullcline-like curves in the plane of mean E and I rates; their intersections satisfy the complete system and identify the mean rates of the forced responses (Fig. 1C,F).
6. In the bistable WM circuit, the intersections associated with the background and active states and the intervening unstable state shift under periodic input, so the construction tracks the resulting deformation of the state geometry (Figs. 3–4).
7. This geometry shows why the mean-rate shifts matter for WM: by displacing the background, unstable, and active responses, oscillatory input alters the states and transitions analyzed in the following sections.

<!-- Reference identities, source-reading locations, and review history are recorded in plan_4_6_section1_source_review.md. -->

## 2. State-dependent entrainment and mean-rate shifts in WM

### 2.1. State-dependent responses and their circuit basis

#### Paragraph 1 — Circuit responses differ around the background and active states

1. A canonical persistent-activity implementation of WM treats loading as a stimulus-driven transition from a low-activity background state to a coexisting stable state of elevated activity; recurrent E/I circuits with supralinear gain functions can support this bistable organization (Kraynyukova and Tchumatchenko, 2018).
2. Our circuit includes short-term plasticity in the recurrent E-to-E connection, which supports bistability without excessive fine-tuning for the selected non-saturating gain functions; related WM models have used short-term facilitation to sustain multistability and persistent activity (Hansel and Mato, 2013).
3. The background and active states are therefore the two operating points at which we applied the frequency-dependent mechanism established in Section 1; the same periodic input produced different entrainment and mean-rate shifts around them.
4. When periodic input was applied around the active state, both populations exhibited larger oscillatory responses and a pronounced gamma resonance; the responses around the background state were weaker but remained nonzero (Fig. 3).
5. The state difference extended to the mean excitatory rates: alpha/beta input reduced the rate more strongly around the active state, whereas gamma input increased it around both states but produced the larger increase around the active state (Fig. 3).
6. Periodic input therefore did not impose a uniform rate offset on the two states: their differential shifts changed the active–background E-rate separation and provided the basis for the distinct WM consequences developed below.

#### Paragraph 2 — State dependence reflects operating-point differences in gain and effective synaptic weights

1. The lower background-state rates correspond to shallower slopes of both population gain functions and less potentiation of the recurrent E-to-E connection; together, these properties weaken effective self- and cross-coupling relative to the active state.
2. This weaker effective coupling attenuates the joint E/I entrainment and changes the mean-rate shifts generated through the nonlinear gains; the active-state gamma resonance is one prominent expression of the operating-point difference, but resonance amplitude alone does not determine a mean-rate shift.
3. Schmidt et al. (2018) provide a close precedent for the resonance component: in their bistable spiking network, the high-activity focus resonated whereas the low-activity node did not, and nonlinear resonance selectively destabilized the high-activity solution.
4. The comparison shows that coexisting activity states can respond differently to the same periodic input, while separating the mechanisms and outcomes: Schmidt et al. traced state-selective switching to spike synchrony and forcing-induced bifurcations, whereas the present E/I analysis explains graded, state-dependent mean-rate shifts before either state is lost.

### 2.2. Effects of alpha/beta and gamma oscillations: model scope and empirical motivation

#### Paragraph 1 — Frequency-dependent mean-rate shifts arise broadly, but reproducing the full WM pattern required tuning

1. The exact alpha/beta–gamma response pattern in the WM circuit must be distinguished from two more general features of the mechanism.
2. First, the monostable analysis establishes that frequency-dependent increases and decreases of mean activity do not require bistability or a WM interpretation (Fig. 1).
3. Second, because the background and active states are distinct operating points, applying the same E/I mechanism around both states naturally allows the responses to differ, although the form and magnitude of that difference depend on the circuit parameters.
4. We deliberately selected one parameter set to obtain the complete reported pattern: alpha/beta input preferentially reduced active-state activity, whereas gamma input preferentially increased it and produced pronounced active-state resonance (Fig. 3).
5. The combined result therefore demonstrates that one circuit mechanism is sufficient to unify the selected frequency- and state-dependent effects; it does not establish that their complete co-occurrence is inevitable or that this mechanism is unique.

#### Paragraph 2 — Experimental findings motivate the modeled alpha/beta–gamma contrast

1. The deliberately selected contrast was motivated by an empirical asymmetry between gamma and alpha/beta activity rather than by a one-to-one identification of each frequency band with a fixed firing-rate effect.
2. Gamma- and high-gamma-band activity often accompanies greater local population activity, and gamma bursts in prefrontal cortex coincide with higher firing rates and more stimulus information during WM (Mukamel et al., 2005; Lundqvist et al., 2018).
3. Alpha provides a complementary inhibitory precedent: higher alpha power is associated with lower firing rates, and alpha decreases in task-related cortical areas while increasing in areas less engaged by the task (Jensen and Mazaheri, 2010; Haegens et al., 2011; de Pesters et al., 2016).
4. In prefrontal WM recordings, beta bursts are associated with reduced firing and with suppression of gamma, but beta–firing relationships are less uniform across cortical systems; across the cortical hierarchy, the lower-frequency rhythm associated with reduced spiking shifts from posterior alpha toward anterior beta (Lundqvist et al., 2018, 2020).
5. Alpha and beta are therefore grouped by their selected functional role in this model, not treated as physiologically identical rhythms; the gamma side of the modeled contrast has the more direct correspondence to WM-related spiking.
6. These findings motivate, but do not uniquely validate, the tuned contrast whose consequences for state transitions and active–background E-rate separation are examined in the following sections.

<!-- Reference identities, source-reading locations, and scope decisions for Section 2 are recorded in plan_4_6_section2_source_review.md. -->
