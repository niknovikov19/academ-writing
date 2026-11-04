# Discussion Section 3 statement copy 3 — continuous view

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

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit**

1. At amplitudes above those used to modulate loading, oscillation-induced mean-rate shifts accounted for WM erasure under AB and activation under gamma in our circuit.
2. The weaker inputs used to modulate loading preserved both regimes, whereas strong AB eliminated the active regime and strong gamma eliminated the background regime (Fig. 4D–F). These losses resulted from oscillation-induced shifts in the time-averaged E/I curves.
3. Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).
4. After AB ended and bistability was restored, activity remained at background, distinguishing erasure from suppression confined to the forcing interval.
5. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1. Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.
2. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).
3. Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).
4. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.
5. In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity but does not activate the circuit by itself**

1. After successful loading in the bistable circuit, activity persists when gamma ends; we used a lower-tonic-input variant to examine retention that depends on continued gamma.
2. Without oscillatory input, this variant has only a stable background state, and stimulus-induced elevated firing decays slowly after stimulus offset (Fig. 6B/D).
3. Gamma-induced mean-rate shifts extend the bistable range to this tonic-input value, so stable active and background oscillatory regimes coexist during forcing (Fig. 6A/B).
4. Consistent with this analysis, gamma applied after stimulus offset while activity remains elevated sustains that activity throughout the simulated gamma interval; activity decays when gamma ends (Fig. 6F).
5. The same gamma input applied from background without a preceding stimulus leaves the circuit in the background regime (Fig. 6E).
6. The coexistence identified by harmonic balance therefore supports conditional retention: a stimulus initiates the activity, and continued gamma sustains it while the background regime remains stable.

**3.3:P2 – Gamma can accompany memory reactivation or provide ongoing support for retention**

1. Gamma is generated during memory reactivation in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), whereas external gamma sustains activity initiated by a stimulus in our circuit.
2. The supporting role of externally applied gamma has a direct E/I rate-model precedent: gamma increases mean excitation and stabilizes initially metastable activity in [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944).
3. Gamma-supported persistence also occurs in an excitatory network through nonlinear spike synchronization ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)), providing a different circuit mechanism for the same supporting function.
4. Physiological recordings associate gamma with retention: gamma bursts occur during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings show gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
5. Our analysis places gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.
6. A physiological test of this proposed supporting role would apply the same gamma input after stimulus-induced activation and from background, asking whether it sustains elevated activity in the first condition and leaves activity at background in the second.
