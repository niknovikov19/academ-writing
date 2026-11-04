# Results_clean figure index

> Derived retrieval aid; not a manuscript authority. Figure numbers, panels, captions, and results must be checked against `paper/Results_clean.pdf` when exact wording or visual evidence matters. Figure numbering below is current as of 2026-09-13.

Caption text is continuously reflowed for search and lightly normalized where PDF extraction split mathematical symbols or words. It preserves the source claims and panel assignments, including apparent source errors, but not exact typography.

## Numbering and page overview

Current analytic Figure 2 is planned for removal but remains present in the source PDF. If that removal is implemented, current Figures 3-9 are expected to become Figures 2-8; this renumbering has not yet occurred.

| Current figure | Figure and caption page | Main Results development | Other cross-reference pages | Expected number after planned removal of Figure 2 |
| --- | ---: | --- | --- | ---: |
| 1 | 12 | 9-10 | 15, 17 | 1 |
| 2 | 14 | 11, 13 | none | removed |
| 3 | 16 | 13, 15 | none | 2 |
| 4 | 18 | 15, 17 | 19-22 | 3 |
| 5 | 20 | 17, 19 | none | 4 |
| 6 | 21 | 19 | 23 | 5 |
| 7 | 22 | 19, 22-23 | none | 6 |
| 8 | 24 | 23 | none | 7 |
| 9 | 26 | 23, 25 | none | 8 |

The page ranges identify where the Results text develops or refers to each figure. They do not imply that every panel is discussed on every listed page.

## Current Figure 1 - Harmonic-balance prediction of oscillation-induced mean-rate shifts

**Caption (extracted):** Figure 1: Prediction of oscillation-induced firing rate shift with harmonic balance method. A, D - amplitudes of entrained firing rate oscillations in (E)xcitatory and (I)nhibitory populations, respectively. Solid black line - total amplitude (min-to-max) of simulated firing rate signal, dashed black line - amplitude of its 1-st harmonic. Blue, red, yellow lines - amplitude of 1-st harmonic predicted via harmonic balance method with taking into account one, two, or three harmonics, respectively. B, E - time-averaged firing rates of E and I populations, respectively. Legend is the same as in A, D. Horizontal dotted line - firing rates without external forcing. C, F - re-curves (blue) and ri-curves (red), which are roughly equivalent to nullclines (see main text). Solid curves - system without forcing; dotted curves in C and F - systems with alpha and gamma forcing, respectively. Intersection of re- and ri-curves corresponds to time-averaged activity level. G, H - numerical simulation of system with alpha (G) and gamma (H) input. Blue - firing rate dynamics of E population, red - of I population. Dashed black line - firing rate of E population without forcing, solid black line - time-averaged firing rate with forcing. Panels B, C, G show inhibitory effect of alpha input; panels B, F, H - excitatory effect of gamma input.

| Panels | Source content |
| --- | --- |
| A, D | Entrained firing-rate amplitudes in the excitatory and inhibitory populations; simulations are compared with one-, two-, and three-harmonic predictions. |
| B, E | Time-averaged excitatory and inhibitory firing rates as functions of input frequency. |
| C, F | Time-averaged response curves for alpha and gamma forcing; their intersections identify the mean activity of the periodic solution. |
| G, H | Simulations under alpha and gamma input, with the corresponding time-averaged excitatory rate. |

**Principal result supported:** Harmonic balance predicts both the entrained oscillatory response and the nonzero mean-rate shift. With the input pathway fixed, alpha-range input suppresses the mean excitatory rate whereas gamma-range input increases it in the selected monostable circuit.

**Current Discussion-plan use:** Establishes frequency-dependent mean-rate shifts and harmonic-balance/simulation agreement. The E/I input-allocation result is expected to receive little main-text emphasis and may move to the Supplementary Information.

## Current Figure 2 - Analytic approximation planned for removal

**Caption (extracted):** Figure 2: Analytic approximation of oscillation-induced firing rate shift. The shift induced by input of frequency f can be approximated as R(x) = C + L(x)/Q(x), where x = (2 pi f)^2, C is constant, L(x) is linear function, Q(x) is quadratic function. Solid blue curves in A-C: R(x), black curves: C + 1/Q(x), red lines: C + L(x), horizontal dashed lines: C. In D-F, the same functions are plotted versus f instead of x. Dashed blue curves - predictions based on harmonic balance with one harmonic. Plots are built for three values of qi (proportion of oscillatory input coming into inhibitory population): A, D: qi = 0.3; B, E: qi = 0.42; C, F: qi = 0.55. As qi increases, both C and the slope of L(x) get smaller. Since C = R(infinity), high frequencies have an excitatory or inhibitory effect when C > 0 or C < 0. When the slope of L(x) is positive or negative, the minimum of R(x) has lower or higher frequency than the maximum. Thus, in D, E low frequencies are inhibitory and high frequencies are excitatory. In F, low frequencies are excitatory and high frequencies are inhibitory.

| Panels | Source content |
| --- | --- |
| A-C | Analytic decomposition plotted against x for three fractions of oscillatory input delivered to the inhibitory population. |
| D-F | The same functions plotted against frequency. |

**Principal result supported:** The analytic approximation relates the direction and frequency profile of the mean-rate shift to the fraction of input delivered to the inhibitory population.

**Planned status:** Remove this analytic branch and Figure 2 from the Results and Discussion. Do not use it as evidence in new Discussion text while the current PDF still contains it.

## Current Figure 3 - Working-memory states and state-dependent responses

**Caption (extracted):** Figure 3: Working memory model. A - (re-ri) phase plane with re-curve (blue) and ri-curve (red), equivalent to nullclines (see main text). Left and right intersections - background and active states, respectively; middle intersection is unstable. D - numerical simulation. Blue and red traces - firing rate dynamics of excitatory and inhibitory populations, respectively. Simulation begins from the background state, then a stimulus (excitatory impulse) is presented, switching the system to the active state (corresponds to loading and retention of the stimulus in WM). Activity levels correspond to fixed points in A. B - amplitude of forced firing rate oscillations of excitatory population (1-st harmonic) in the active (solid curve) and background (dotted curve) states. E - same as B, but for inhibitory population. C - time-averaged firing rate of excitatory population in the active state. Solid curve - with input oscillations, dashed line - without oscillations. F - same as C, but in the background state; dotted curve corresponds to the system with oscillations. Vertical arrows between C and F show inter-state firing rate difference under alpha and gamma input, and in the absence of forcing (C and F have same vertical scale, with 10-Hz interval skipped between them). Forced oscillations are stronger in the active state, with prominent gamma-band resonance (B, E). Low-frequency (alpha) input has inhibitory effect in the active state, and high-frequency (gamma) input has excitatory effect (C). In the background state, low-frequency input has no effect, and high-frequency input has weak excitatory effect (F). Compared to the system without forcing, inter-state difference is smaller under alpha input and larger under gamma input (vertical arrows between C and F).

| Panels | Source content |
| --- | --- |
| A | Background, unstable, and active fixed points in the unforced phase plane. |
| D | Stimulus-driven transition from the background state to persistent activity in the active state. |
| B, E | Frequency-dependent excitatory and inhibitory entrainment around the background and active states. |
| C, F | Time-averaged excitatory rates around the active and background states and their separation under alpha, gamma, and no forcing. |

**Principal result supported:** The circuit responds differently when oscillatory input is applied around the background and active states. These state-dependent mean-rate shifts decrease active-background firing-rate separation under alpha input and increase it under gamma input for the selected parameter set.

## Current Figure 4 - Periodic-input changes in WM-state geometry

**Caption (extracted):** Figure 4: Effects of oscillations on stimulus retention in WM model. A, D - bistability regions on the (he0-f) plane. Systems with low tonic excitation have only the background state; with high excitation - only the active state. For the original system without oscillatory forcing, the bistability region is enclosed by dashed lines; for the system with forcing (A - weak, D - strong), it is enclosed by solid lines and shaded in grey. From the bistability region of the original system, we selected two points with the same he0 and frequencies from the alpha and gamma bands, respectively. Under weak forcing, they remain in the bistability region (circle and triangle in A); under strong forcing, they fall outside this region (square and diamond in D). B, C, E, F - phase plane with re-curves (blue) and ri-curves (red), roughly equivalent to nullclines. Solid curves - system without forcing; dotted curves - with forcing (B, C - weak; E, F - strong; B, E - alpha; C, F - gamma). Forcing parameters correspond to selected points in A, D. Weak alpha or gamma provides inhibition or excitation of the system in the active state (B, C). Strong alpha destroys the active state, erasing WM content (E); strong gamma destroys the background state, activating the system (F). Alpha input decreases the distance between two states (B), gamma input increases it (C).

| Panels | Source content |
| --- | --- |
| A, D | Bistability regions under weak and strong periodic input. |
| B, C | Phase-plane changes under weak alpha and gamma input. |
| E, F | Loss of the active state under strong alpha and loss of the background state under strong gamma. |

**Principal result supported:** Periodic input shifts the stable and unstable solutions and the bistability interval. Weak input changes mean rates and distances between states; stronger input can eliminate a stable state and cause erasure or activation.

## Current Figure 5 - Simulated retention, erasure, and activation

**Caption (extracted):** Figure 5: Simulations of WM model with oscillations. Plots represent firing rate dynamics of excitatory (blue) and inhibitory (red) populations. Left column - no stimulus presentation, system is in the background state. Right column - system is switched to the active state by stimulus presentation, oscillations are started after switching. A, B - no oscillations; C, D - weak alpha input; E, F - weak gamma input; G, H - strong alpha; I, J - strong gamma. Parameters of oscillations correspond to points in Fig. 4A, D (marked by the same symbols). Dashed lines - active state without input oscillations; solid black curves - time-averaged excitatory activity. In the active state, gamma provides additional excitation (F, J), and alpha provides inhibition (D, H). For strong alpha, inhibition is enough to switch the system to the background state, i.e. erase WM content (H). Strong gamma input switches the system to the active state even without stimulus presentation (I).

| Panels | Source content |
| --- | --- |
| A, B | Background and stimulus-loaded active activity without oscillatory input. |
| C, D | Weak alpha input in the background and active states. |
| E, F | Weak gamma input in the background and active states. |
| G, H | Strong alpha input; panel H shows erasure. |
| I, J | Strong gamma input; panel I shows activation without a stimulus. |

**Principal result supported:** Direct simulations confirm the state-dependent mean-rate effects and the categorical transitions predicted by the phase-plane analysis: strong alpha erases active-state activity, whereas strong gamma activates the circuit from the background state.

## Current Figure 6 - Gamma-supported metastable retention

**Caption (extracted):** Figure 6: Oscillation-induced bistability. A - bistability regions on the (he0-f) plane; legend is the same as in Fig. 4D. We selected a point (denoted by an asterisk) that is outside the bistability region without oscillatory forcing but within it when gamma is applied. B - phase plane; legend is the same as in Fig. 4C. Forcing parameters correspond to the selected point in A. The original system is monostable (solid curves), while the forced system is bistable (dotted curves). C-F - simulations. C - background state; D - stimulus induces temporarily metastable activity, which drops to the background; F - stimulus is retained while gamma input is on; E - gamma does not activate the system in the absence of stimulus.

| Panels | Source content |
| --- | --- |
| A | The selected tonic-input/frequency condition is monostable without forcing and bistable under gamma input. |
| B | Gamma-induced creation of the active solution in the phase plane. |
| C, D | Background activity and slowly decaying stimulus-recruited activity without gamma support. |
| E, F | Gamma does not activate the background circuit by itself, but continued gamma stabilizes activity after stimulus recruitment. |

**Principal result supported:** Under the metastable condition, stimulus-recruited activity decays slowly without gamma. Continued gamma makes the recruited high-activity regime stable for as long as the input remains, without activating the circuit from the background state.

## Current Figure 7 - Loading threshold under periodic input

**Caption (extracted):** Figure 7: Effect of oscillations on stimulus loading. A, D - bistability regions on the (delta he0-f) plane, where delta he0 is a tonic offset from baseline input that mimics stimulus presentation. The diagram is the same as in 4A, with a reinterpreted vertical axis. Baseline is represented by a black dashed line. In A, we chose an offset that is enough to destroy the background state in the original system but not in a system with alpha input (black circle). In D, we chose an offset that spares the background state in the original system but destroys it under gamma input (grey triangle). B, C, E, F - phase plane with re-curves (blue) and ri-curves (red); legend is the same as in Fig. 4. Alpha input restores the background state destroyed by the strong offset (B); gamma destroys the background state spared by the weak offset (F).

| Panels | Source content |
| --- | --- |
| A, D | Bistability as a function of tonic loading offset and frequency; selected strong- and weak-offset conditions. |
| B, C | Strong-offset phase planes with alpha and gamma input. |
| E, F | Weak-offset phase planes with alpha and gamma input. |

**Principal result supported:** Alpha input raises the minimum tonic offset required to eliminate the background state, whereas gamma input lowers it. This tonic-offset threshold predicts the direction of the transient loading effects tested in Figure 8.

## Current Figure 8 - Finite-duration loading tests

**Caption (extracted):** Figure 8: Effects of weak oscillations on stimulus loading into WM. Left column - weak stimulus (not enough to load), right column - strong stimulus (enough to load). A, B - no input oscillations; C-F - oscillations delivered before stimulus presentation; G-J - after presentation. C, D, G, H - alpha input; E, F, I, J - gamma input. Gamma promotes loading of weak stimulus (C), and alpha prevents loading of strong stimulus (F). However, gamma does not activate the system by itself (I), and alpha does not turn it off (J).

| Panels | Source content |
| --- | --- |
| A, B | Weak and strong stimuli without oscillatory input. |
| C, D | Alpha input begins before the weak or strong stimulus. |
| E, F | Gamma input begins before the weak or strong stimulus. |
| G, H | Alpha input begins after the weak or strong stimulus. |
| I, J | Gamma input begins after the weak or strong stimulus. |

**Principal result supported:** The simulations show that alpha prevents loading of the strong stimulus when present during stimulus presentation (panel D), while gamma promotes loading of the weak stimulus (panel E). Starting the oscillatory input after stimulus presentation does not reproduce these loading effects.

**Source discrepancy requiring correction:** The Results body on PDF page 23 and the labels printed inside the figure identify panels D and E for alpha-prevented and gamma-promoted loading, respectively. The caption instead identifies panels C and F. The panel assignments in the caption are inconsistent with the figure and main text.

## Current Figure 9 - Loading threshold and active-background firing-rate separation

**Caption (extracted):** Figure 9: Trade-off between retention fidelity and robustness to distractors. A, B - robustness of the background state, measured as minimal tonic offset required to activate the system. D, E - retention fidelity, measured as difference between the active and background states. A, D - dependence on the frequency of weak (blue) or strong (red) oscillatory input. B, E - dependence on alpha (green) or gamma (magenta) input amplitude. Horizontal dashed lines - robustness or fidelity without oscillations. Alpha oscillations increase robustness, i.e. make it harder to load information into WM; gamma oscillations decrease robustness, making the loading easier (A, B). Dashed lines in A, B correspond to regions of monostability. C - hypothetical role of oscillations in working memory. Gamma makes WM-related activity more distinct from the background but increases the chance that WM content is replaced by irrelevant information. Alpha makes WM-related activity more similar to the background but decreases the chance of replacement.

| Panels | Source content |
| --- | --- |
| A, B | Loading threshold as a function of input frequency and amplitude; dashed segments indicate monostable conditions. |
| C | Hypothetical multi-population interpretation involving active and non-active populations and possible distractor-driven replacement. |
| D, E | Active-background mean excitatory firing-rate separation as a function of input frequency and amplitude. |

**Principal result supported:** Across the selected oscillatory conditions, alpha raises the loading threshold and decreases active-background firing-rate separation, whereas gamma lowers the loading threshold and increases the separation. Thus, greater separation is associated with a lower loading threshold for this parameter set.

**Interpretive boundary:** Panels A and B directly quantify loading threshold, not competitive distractor robustness. Panel C is explicitly hypothetical because the model does not include interacting populations or distractor-driven replacement. The accepted Discussion terminology therefore treats robustness only as a conditional interpretation.
