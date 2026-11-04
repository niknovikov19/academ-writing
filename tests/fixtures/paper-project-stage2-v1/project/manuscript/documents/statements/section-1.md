# Discussion Section 1 statement plan — continuous view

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
