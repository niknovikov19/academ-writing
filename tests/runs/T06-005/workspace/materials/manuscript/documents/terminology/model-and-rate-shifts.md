# Main Terminology for the Discussion

Status: accepted terminology for the next Plan 4 revision and subsequent Discussion drafting; state/regime distinction clarified by the author on 2026-10-28.

This note is the authoritative terminology reference for the next revision of Plan 4. It supersedes conflicting or less precise terminology in earlier planning notes, but it does not by itself modify the manuscript or `work_notes/plan_4.md`.

Related definitions: [model and rate shifts](model-and-rate-shifts.md); [WM measures and robustness](wm-measures.md); [wording conventions](wording.md).

## Levels that must remain distinct

| Level | Preferred term | Meaning |
| --- | --- | --- |
| Model specification | parameter set | The values of the model parameters. The parameter set used for the combined WM results was deliberately selected or tuned. |
| Fixed point | steady state; state | A time-independent solution of the unforced model, or a fixed point in an explicitly identified time-averaged system. |
| Oscillatory activity | regime | An ongoing oscillatory solution, including the background and active regimes under periodic forcing. |
| Model behavior | response pattern | The collection of frequency- and state-dependent effects observed for a given parameter set. |
| Functional interpretation | WM function | The interpretation of a directly measured model quantity in terms of loading, fidelity, retention, or another cognitive operation. |

The present E/I rate model is deterministic. Its gain function matches the response of neurons in a noise-driven spiking regime; that physiological interpretation does not make the rate equations themselves noise-driven or stochastic.

Use **steady state** or **state** for a fixed point. Use **regime** for ongoing oscillatory activity, including a periodic solution under gamma or AB forcing. When explicitly discussing the zero-frequency component or the time-averaged system, **state** is appropriate for the corresponding point in that representation. A point representing the mean of an oscillatory regime and the full oscillatory regime are distinct objects. Keep **parameter set** for parameter values.

For example: “With gamma input, the circuit supports stable active and background oscillatory regimes.” In the time-averaged description: “The background and active states are represented by distinct points in the plane of mean firing rates.”

## Frequency-dependent mean-rate shifts

### Preferred term

**Frequency-dependent mean-rate shift** refers to a change in the time-averaged population firing rate produced by periodic input, with the magnitude or sign of the change depending on input frequency.

The phenomenon is established in the monostable circuit before WM or bistability is introduced. The monostable analysis is therefore the primary location for the claim that frequency-dependent mean-rate shifts, including sign reversals, arise readily and are not intrinsically a WM phenomenon.

Briefly reiterate this result in the WM discussion if needed, but do not imply that the tuned bistable model introduced the underlying rate-shift mechanism.

### State dependence in the WM model

**State-dependent oscillatory response** means that the circuit exhibits different entrainment or mean-rate shifts when periodic input is applied around the background and active states.

State dependence arises naturally because the background and active states are distinct operating points, with different population gains and, with STP, different effective synaptic weights.

Keep this claim distinct from the tuning claim:

- Frequency-dependent mean-rate shifts can arise before bistability and over many parameter choices.
- State dependence follows naturally because coexisting states are distinct operating points with different effective circuit properties.
- The parameter set used for the WM results was deliberately tuned to obtain the complete reported alpha/beta- and gamma-dependent response pattern across the background and active regimes.

Together, these analyses demonstrate mechanistic compatibility and unification, not the generic or inevitable co-occurrence of every reported WM effect.

