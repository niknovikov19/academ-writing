## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
2. Relative to the unforced condition, shifts in the time-averaged E/I curves under gamma reduced the tonic excitatory offset needed to reach the bifurcation at which the background regime disappeared. Shifts under AB increased the offset needed to reach that bifurcation (Fig. 7).
3. Harmonic balance describes settled responses, so we used the tonic offset at which the background regime disappeared as a proxy for the loading threshold. A pulse held above that offset long enough allows activity to settle into the active regime. Activity can persist after the pulse ends because the restored bistable circuit still supports the active regime.
4. In simulations with brief stimuli, gamma enabled loading by a stimulus that failed on its own, and AB blocked loading by a stimulus that succeeded on its own (Fig. 8).
5. The brief-stimulus results support the directions of the loading effects inferred from the time-averaged E/I geometry. The threshold for brief stimuli depends on the stimulus protocol.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
3. In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. The mechanism underlying this selective theta effect remained unresolved.
4. The earlier theta result provides a functional precedent for the proposed protective role of AB. In a competitive circuit, the higher loading threshold produced by AB could protect stored content by preventing a distractor from activating a competing memory population.
5. In our circuit, we demonstrated a common mean-rate mechanism by which gamma facilitated loading and AB impeded it. The modeled effects suggest possible roles for gamma in physiological encoding and AB in filtering incoming information.

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit**

1. At amplitudes above those used to modulate loading, oscillation-induced mean-rate shifts accounted for WM erasure under AB and activation under gamma in our circuit.
2. The weaker inputs used to modulate loading preserved both regimes (Fig. 4A–C). Strong AB eliminated the active regime and strong gamma eliminated the background regime through oscillation-induced shifts in the time-averaged E/I curves (Fig. 4D–F).
3. Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).
4. After AB ended and bistability was restored, activity remained at background, distinguishing erasure from suppression confined to the forcing interval.
5. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1. Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.
2. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).
3. [Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that beta protects stored contents at the lower burst rates observed during retention and clears WM at the higher rates observed after trials. Raising the loading threshold under weaker AB and erasing stored content under stronger AB parallel those proposed functions. The physiological comparison concerns how often beta bursts occur across task phases. In our model, we varied the amplitude of the imposed sinusoidal AB input.
4. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). In Schmidt et al.'s model, synchronization of spikes under beta input destabilized persistent activity.
5. In our E/I circuit, weak AB raised the loading threshold through shifts in mean firing rates. Strong AB shifted the mean rates far enough to eliminate the active regime at a bifurcation, producing erasure through the same mechanism.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.
2. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).
3. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).
4. In simulations, gamma started after stimulus offset while stimulus-induced activity was still elevated and sustained that activity until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).
5. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
2. Gamma can have different roles in models of retention: in [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), it was generated during memory reactivation, whereas externally applied gamma sustained stimulus-induced activity in our circuit.
3. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.
4. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.
5. A physiological test would apply the same gamma input after stimulus offset while activity is still elevated and from background without a preceding stimulus. The proposed supporting role predicts that activity will stay elevated longer with post-stimulus gamma than with a matched stimulus alone, and that activity will stay at background when gamma starts there.
