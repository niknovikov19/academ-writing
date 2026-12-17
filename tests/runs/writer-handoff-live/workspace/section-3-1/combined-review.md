# Discussion Section 3.1 combined review

## Starting text v02

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).
3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.
4. In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.
5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
3. In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.
4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.
5. In our circuit, by contrast, oscillation-induced mean-rate shifts explained why gamma facilitated loading and AB impeded it. These opposite effects suggest that gamma could facilitate WM encoding and AB could help filter incoming information.

## Flow and expression findings for v02

<a id="finding-f1"></a>
[`3.1:P1.S2`](#p1-s2)

*These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

“These shifts in the time-averaged E/I curves” has no clear local antecedent.

The preceding sentence states how close the circuit is to the bifurcation under gamma and AB. It has yet to state how forcing shifts the curves. The demonstrative makes the reader infer the geometric cause while also tracking the change in proximity that it produces.

<a id="finding-f2"></a>
[`3.1:P2.S1`](#p2-s1)

*The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

“with gamma facilitating loading and AB impeding it” repeats the loading directions from the immediately preceding statement.

P1 ends with “gamma-facilitated and AB-impeded loading,” and P2 already refers back to those opposite effects. Repeating the two directions in the intervening qualification delays the comparison with the recording results without narrowing its scope.

<a id="finding-f3"></a>
[`3.1:P1.S3-S4`](#p1-s4)

*We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.*
*In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.*

“as predicted from the lower threshold” and “as predicted from the higher threshold” skip the inference from a long-pulse proxy to brief-stimulus loading.

Statement 3 explains why the fixed tonic offset is informative for a pulse held long enough for the circuit to settle. Statement 4 treats the threshold as a prediction for brief pulses without stating that the simulations check whether the same direction of modulation carries over to transient loading. That step matters because the operating threshold depends on the protocol.

<a id="finding-f4"></a>
[`3.1:P2.S3`](#p2-s3)

*In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.*

“the higher loading threshold under AB could protect stored content” omits the condition that the AB input must allow existing activity to persist.

The statement explains how a higher threshold could stop a distractor from recruiting a competitor. For that selective blockade to protect the stored content, the forcing must also preserve the active memory population. The following theta precedent states both sides of the effect, but the proposed AB extension leaves the maintenance condition implicit.

## Writer instructions for v03

The [assigned repair](contexts/writer-01/assignment.md#requested-work) included all four findings. The writer could edit P1 statements 2 through 4 and P2 statements 1 and 3. The assignment preserved the subsection heading, paragraph labels, two-paragraph grouping, and other statements.

## Revised text v03

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

<a id="p1-s2"></a>
**[2.](#finding-f1) Relative to the unforced condition, shifts in the time-averaged E/I curves brought the circuit closer to loss of the background regime under gamma and moved it farther away under AB. Less additional tonic excitation was therefore needed to reach that bifurcation under gamma, and more was needed under AB (Fig. 7).**  
*2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.

<a id="p1-s4"></a>
**[4.](#finding-f3) Because the loading threshold depends on the stimulus protocol, we used simulations to test whether the direction of each effect inferred from the tonic-offset proxy held for brief stimuli (Fig. 8). Gamma enabled loading of a weak stimulus that failed to load without forcing. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing.**  
*4. In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.*

5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**


<a id="p2-s1"></a>
**[1.](#finding-f2) The opposite loading effects in our model are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).**  
*1. The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

<a id="p2-s3"></a>
**[3.](#finding-f4) In a competitive circuit, if AB allows activity in the population maintaining the memory to persist, the higher loading threshold could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, the competing population could disrupt that persistent activity.**  
*3. In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.*

4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.
5. In our circuit, by contrast, oscillation-induced mean-rate shifts explained why gamma facilitated loading and AB impeded it. These opposite effects suggest that gamma could facilitate WM encoding and AB could help filter incoming information.

## Flow and expression findings for v03

`3.1:P1.S2`

*Relative to the unforced condition, shifts in the time-averaged E/I curves brought the circuit closer to loss of the background regime under gamma and moved it farther away under AB. Less additional tonic excitation was therefore needed to reach that bifurcation under gamma, and more was needed under AB (Fig. 7).*

“Brought the circuit closer to loss of the background regime” leaves the control variable implicit, and “to reach that bifurcation” refers back to a bifurcation the statement has yet to name.

The first sentence describes proximity just after introducing the geometry of the time-averaged E/I curves. The second then treats the tonic offset needed to reach the bifurcation as a consequence of that proximity. This requires the reader to infer that proximity means the additional tonic excitation needed for the background regime to disappear. Section 2 discusses distances between states in the rate plane as well as tonic-input values at which states disappear, so specifying the latter distinction matters here. The comparison explicitly identified the bifurcation with background-regime loss before describing the excitation requirement.

The revision used the single authorized repair. Candidate v03 is ready for author review with the remaining finding above.

## Manuscripts and records

- [Starting text v02](inputs/section-3-1-statements-v02.md)
- [Revised candidate v03](outputs/writer/section-3-1-statements-v03.md)
- [v02 full review](outputs/evaluators/flow-and-expression/section-3-1-statements-v02-statements-e01-review.md)
- [v03 full review](outputs/evaluators/flow-and-expression/section-3-1-statements-v03-statements-e02-review.md)
- [Evaluator assignment for v02](contexts/evaluation-01-flow-and-expression-evidence/assignment.md)
- [Evaluator assignment for v03](contexts/evaluation-02-flow-and-expression/assignment.md)
- [Writer assignment](contexts/writer-01/assignment.md) and [execution record](execution.md)
- [Task record](task.json), [v02 binding](candidate.json), and [v03 binding](candidate-v03.json)
- [v02 review JSON](outputs/evaluators/flow-and-expression/section-3-1-statements-v02-statements-e01-review.json) and [v03 review JSON](outputs/evaluators/flow-and-expression/section-3-1-statements-v03-statements-e02-review.json)
