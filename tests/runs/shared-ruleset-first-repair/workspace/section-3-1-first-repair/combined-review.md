# Combined review

## v00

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

## Flow and expression

<a id="f1"></a>
[`3.1:P2.S1`](#p2-s1) *1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

“primate prefrontal recordings showed increased gamma and reduced beta during encoding” introduces the recordings as the main-clause subject.

The introductory comparison establishes frequency-dependent loading as the point the reader is following. The main clause switches its focus to the newly introduced recordings, even though the relevant continuity is the frequency pattern and its association with encoding.

<a id="f2"></a>
[`3.1:P1.S3–S4`](#p1-s3) *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.* *4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

“Simulations with brief stimuli confirmed” makes the newly introduced simulations the subject and compresses the shift from the tonic-offset proxy to a transient test.

The preceding statement concerns a long-pulse rationale for the proxy. The new step tests whether the direction of the predicted loading effects carries over to short stimuli. Leaving that test implicit makes the scope of the confirmation less clear.

<a id="f3"></a>
[`3.1:P1.S3`](#p1-s3) *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

“since a sufficiently long pulse above that offset could initiate persistent activity” gives the endpoint of the proxy rationale without its intervening dynamics.

Background loss during stimulation explains why the circuit leaves the background regime, but the proxy also depends on the circuit reaching the active regime while the pulse is on and being able to stay there after the pulse ends. The distinction matters because a pulse can activate the circuit temporarily without successfully loading WM.

<a id="f4"></a>
[`3.1:P2.S2–S3`](#p2-s2) *2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).* *3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*

“could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population” moves from empirical filtering to a competitive hypothesis with the key relation left implicit.

The reader must infer how a failure to load the competing representation protects the active one. The conditional argument depends on an activated competitor being able to disrupt or displace the stored representation. Making that dependence clear would explain how the preceding filtering observations motivate this model-based proposal.

<a id="f5"></a>
[`3.1:P2.S5`](#p2-s5) *5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

“we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information” compresses the step from model results to functional interpretation.

The result explains opposite loading effects in the modeled circuit. The encoding and filtering interpretation depends on linking easier loading to admitting relevant input and harder loading to excluding competing input. Attaching the demonstration directly to both proposed roles blurs which part is established and which part is inferred.

## Writer directions

In 3.1:P1 statement 3, clarify why the tonic offset estimates the loading threshold. Make the sequence explicit: an above-offset pulse eliminates the background regime, a sufficiently long pulse lets activity settle into the active regime, and activity can persist there when the pulse ends and bistability returns. Keep this as the rationale for the tonic-offset proxy and preserve the distinction from the brief-stimulus simulations.

- Only statement 3 in 3.1:P1.
- Preserve the section heading, both paragraph labels, all other text inside the assigned unit, and the numbered statement structure exactly as in the input.

## v01

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).
3. **[We used the tonic offset at which the background regime disappears as a proxy for the loading threshold. A pulse above that offset eliminates the background regime and, if it lasts long enough, allows activity to settle into the active regime. Activity can then persist there after the pulse ends and bistability returns.](#f3)** <a id="p1-s3"></a>
   *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*
4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).
5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)). <a id="p2-s1"></a>
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)). <a id="p2-s2"></a>
3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.
4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.
5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information. <a id="p2-s5"></a>


v01 awaits re-evaluation. The baseline review above applies to v00.

## Records

- [v00 Continuous-view snapshot](continuous-snapshot.md)
- [v01 manuscript](outputs/writer/section-3-1-statements-v01.md)
- [Full baseline evaluator review](../../../shared-ruleset-baseline-evaluation/workspace/section-3-1-statements/outputs/evaluators/flow-and-expression/section-3-1-statements-original-statements-e01-review.md)
- [Baseline evaluator assignment](../../../shared-ruleset-baseline-evaluation/workspace/section-3-1-statements/contexts/evaluation-01-flow-and-expression/assignment.md)
- [Writer assignment](contexts/writing-01/assignment.md)
- [External baseline provenance](baseline-provenance.json)
- [v00 binding](v00-candidate.json)
- [v01 binding](v01-candidate.json)
- [Current task](task.json)
- [Writer execution](execution.md)
