# Starting text (v02)

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold and input at the tested alpha frequency raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.
2. Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and input at the tested alpha frequency raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).
3. We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.
4. When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).
5. Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).
2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).
3. In a competitive circuit, the higher loading threshold under the tested alpha input could protect stored content by making it harder for a distractor to activate a competing memory population.
4. In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. This offers a functional precedent for the proposed protection. The mechanism responsible for the theta effect remained unresolved.
5. Our analysis identified the mean-rate basis for the opposite loading effects of gamma and the tested alpha input in our circuit. These effects suggest possible roles for gamma in physiological encoding and for alpha in filtering incoming information. Protection against distractor interference remains a prediction for circuits with competing memory populations.

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

1. At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.
2. Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).
3. In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).
4. Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.
5. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1. Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.
2. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).
3. Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.
4. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.
5. At the tested alpha frequency, we showed that a common mean-rate mechanism accounts for the higher loading threshold under weaker forcing and erasure of existing WM content under stronger forcing in our E/I circuit.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.
2. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).
3. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).
4. In simulations, gamma began after stimulus offset, while stimulus-induced activity was still elevated, and sustained that activity until the gamma input ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).
5. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
2. Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.
3. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.
4. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.
5. A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.

# Evaluation of v02

## General Writing

- <a id="evaluation-4-general-writing-f1"></a>[`3.1:P1 label`](#revision-3-3-1-p1-label) — *3.1:P1 – Gamma lowers the WM loading threshold and input at the tested alpha frequency raises it*

  The label states that the WM loading threshold changes without identifying the threshold estimate or the scope of the brief-stimulus tests.

  The operational loading threshold is the minimum loading input under a specified protocol. Fig. 7 measures the tonic offset for loss of the background regime. Fig. 8 separately shows that gamma enabled loading of a weak stimulus and alpha prevented loading of a strong stimulus in matched comparisons. These results support the directions in the label, with the analytic threshold supplied by a proxy and the transient tests checking loading outcomes at selected input strengths. Statements 2–4 make that distinction, but the label reads as a direct report of a measured protocol-specific minimum.

- <a id="evaluation-4-general-writing-f2"></a>[`3.1:P2.S3`](#revision-3-3-1-p2-s3) — *In a competitive circuit, the higher loading threshold under the tested alpha input could protect stored content by making it harder for a distractor to activate a competing memory population.*

  The sentence leaves the model origin of the higher loading threshold implicit.

  The opening condition can make the higher threshold sound like a premise already established in the competitive circuit. In the original, the threshold increase is explicitly attributed to the present model, and the competitive circuit is where protection is hypothesized. The paragraph ending confirms that protection is a prediction, but the premise and proposed application should be distinguishable at first reading.

- <a id="evaluation-4-general-writing-f3"></a>[`3.2:P1.S2`](#revision-3-3-2-p1-s2) — *Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).*

  The pair of regimes is unnamed when first invoked in the subsection.

  The opening statement names erasure and activation without naming their underlying regimes. The reader reaches ‘both regimes’ after the intervening discussion of physiological and prior-model comparisons and has to use the next sentence to confirm the referents. This weakens the setup of the key analytical distinction between coexistence under weaker forcing and regime loss under stronger forcing.

- <a id="evaluation-4-general-writing-f4"></a>[`3.2:P2.S2`](#revision-3-3-2-p2-s2) — *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*

  The human findings have no explicit link to the scope of the erasure comparison.

  The preceding statement specifies a proposed clearance function, while the paragraph label promises similar erasure effects. The human results concern alpha power after a representation becomes irrelevant and a capacity decrement with parietal stimulation. Their placement leaves the reader to infer how de-prioritization and impaired retention bear on model erasure, including whether either demonstrates loss of an existing memory trace. The observations themselves are accurately stated.

## Discussion Structure

- <a id="evaluation-4-discussion-structure-f1"></a>[`3.1:P2.S3–S5`](#revision-3-3-1-p2-s3) — *In a competitive circuit, the higher loading threshold under the tested alpha input could protect stored content by making it harder for a distractor to activate a competing memory population.*  
  *In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. This offers a functional precedent for the proposed protection. The mechanism responsible for the theta effect remained unresolved.*  
  *Our analysis identified the mean-rate basis for the opposite loading effects of gamma and the tested alpha input in our circuit. These effects suggest possible roles for gamma in physiological encoding and for alpha in filtering incoming information. Protection against distractor interference remains a prediction for circuits with competing memory populations.*

  The protection hypothesis names the tested alpha frequency but leaves the protective amplitude and preservation of ongoing activity implicit.

  A higher loading threshold could impede recruitment of a competitor, but protection also requires that the input spare the already active population. This paragraph gives that second property for the earlier theta model and leaves the reader to recover it for the present circuit from the later erasure subsection. At the same tested alpha frequency, stronger forcing eliminates the active regime. The amplitude condition matters when interpreting the selective-gating precedent and stating the scope of the physiological implication.

- <a id="evaluation-4-discussion-structure-f2"></a>[`3.2:P2.S2`](#revision-3-3-2-p2-s2) — *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*

  The paragraph leaves the inferential role of the two human alpha findings implicit within its comparison with model erasure.

  The paragraph moves from post-trial clearance in primates through human alpha power after an item becomes irrelevant and reduced capacity under alpha-frequency stimulation, then returns to the beta clearance hypothesis. The human results support a narrower comparison with reduced maintenance or suppression of stored information. Neither outcome establishes a transition to background that persists after the input ends, which is the sense of erasure established in 3.2:P1. Without that connection and limit, the two findings read as additional examples of erasure and their different evidential roles remain unclear.

# Instructions for v03

In 3.1:P1's label, characterize the direction of loading effects at the scope supported by the tonic-offset proxy and the brief-stimulus tests. In 3.1:P2, explicitly attribute the selective-gating premise to the present circuit: at the weaker tested alpha forcing, the loading requirement increased and the active regime remained available. Explain how those two properties motivate the prediction of distractor protection in a competitive extension. Keep the prior theta result and physiological comparison in their proper scope. In 3.2:P1 statement 2, name the background and active regimes at their first mention. In 3.2:P2 statement 2, retain both human findings and distinguish what each supports (an association with deprioritizing an item and a stimulation-related capacity reduction) from the persistent return to background established for the model.

May change:

- 3.1:P1 paragraph label.
- 3.1:P2 statements 3–5.
- 3.2:P1 statement 2 and 3.2:P2 statement 2.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

# Revision v03

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

<a id="revision-3-3-1-p1-label"></a>**3.1:P1 – Gamma facilitates WM loading and alpha impedes it under the tested forcing conditions**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

2\. Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and input at the tested alpha frequency raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).

3\. We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.

4\. When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).

5\. Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1\. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

[3.](#evaluation-4-general-writing-f2) <a id="revision-3-3-1-p2-s3"></a>**In our circuit, weaker forcing at the tested alpha frequency raised the loading requirement while the active regime remained stable. If these properties carry over to a competitive extension, an already-loaded item could remain active while a distractor would need stronger input to recruit a competing memory population. This combination could protect the retained item from interference.**  
*In a competitive circuit, the higher loading threshold under the tested alpha input could protect stored content by making it harder for a distractor to activate a competing memory population.*

[4.](#evaluation-4-discussion-structure-f1) <a id="revision-3-3-1-p2-s4"></a>**In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity, providing a functional precedent for selective gating. The mechanism of the theta effect remained unresolved.**  
*In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. This offers a functional precedent for the proposed protection. The mechanism responsible for the theta effect remained unresolved.*

[5.](#evaluation-4-discussion-structure-f1) <a id="revision-3-3-1-p2-s5"></a>**Our harmonic-balance analysis identified the mean-rate shifts that accounted for gamma-facilitated and alpha-impeded loading in our circuit. The physiological associations are consistent with possible roles for gamma in encoding and for alpha in filtering incoming information.**  
*Our analysis identified the mean-rate basis for the opposite loading effects of gamma and the tested alpha input in our circuit. These effects suggest possible roles for gamma in physiological encoding and for alpha in filtering incoming information. Protection against distractor interference remains a prediction for circuits with competing memory populations.*

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

1\. At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.

[2.](#evaluation-4-general-writing-f3) <a id="revision-3-3-2-p1-s2"></a>**The background and active regimes both persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).**  
*Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).*

3\. In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).

4\. Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1\. Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.

[2.](#evaluation-4-general-writing-f4) <a id="revision-3-3-2-p2-s2"></a>**In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed, linking the alpha increase to item deprioritization ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). Alpha-frequency transcranial magnetic stimulation applied during retention over posterior parietal cortex contralateral to the memorized items reduced WM capacity ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)). In our model, erasure was established by a return to background during forcing that persisted after forcing ended.**  
*In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*

3\. Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.

4\. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.

5\. At the tested alpha frequency, we showed that a common mean-rate mechanism accounts for the higher loading threshold under weaker forcing and erasure of existing WM content under stronger forcing in our E/I circuit.

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1\. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.

2\. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).

3\. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).

4\. In simulations, gamma began after stimulus offset, while stimulus-induced activity was still elevated, and sustained that activity until the gamma input ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).

5\. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1\. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).

2\. Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.

3\. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.

4\. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.

5\. A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.

# Evaluation of v03

## General Writing

- <a id="evaluation-5-general-writing-f1"></a>[`3.1:P2.S3`](#revision-4-3-1-p2-s3), [`3.2:P2.S3`](#revision-4-3-2-p2-s3), [`3.2:P2.S5`](#revision-4-3-2-p2-s5) — *In our circuit, weaker forcing at the tested alpha frequency raised the loading requirement while the active regime remained stable. If these properties carry over to a competitive extension, an already-loaded item could remain active while a distractor would need stronger input to recruit a competing memory population. This combination could protect the retained item from interference.*  
  *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.*  
  *At the tested alpha frequency, we showed that a common mean-rate mechanism accounts for the higher loading threshold under weaker forcing and erasure of existing WM content under stronger forcing in our E/I circuit.*

  The statements restate the proxy result as a measured increase in the loading threshold.

  The loading requirement in the competitive hypothesis is motivated by an increase in the tonic offset at which the background regime disappears. The brief-stimulus controls separately show impairment for a matched stimulus that loads without forcing. They establish the direction of the effect for the tested protocol. Wording such as “we showed” that weaker forcing raised “the loading threshold” leaves it unclear whether the analysis determined the protocol-specific minimum or estimated its direction using the offset.

- <a id="evaluation-5-general-writing-f2"></a>[`3.1:P2.S1`](#revision-4-3-1-p2-s1) — *Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

  The introductory comparison leaves the contribution of the primate beta result unclear.

  The comparison invokes the modeled frequency dependence for two observations together. Increased gamma during encoding has a recoverable functional parallel in gamma-facilitated loading. Reduced beta during encoding is a contrast within the recordings, while the companion loading result in P1 concerns alpha forcing. The scope of “consistent with” leaves the reader to infer a beta-loading comparison that the preceding paragraph does not establish.

- <a id="evaluation-5-general-writing-f3"></a>[`3.3:P2.S5`](#revision-4-3-3-p2-s5) — *A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.*

  The proposed test specifies a retention outcome to measure but leaves the predicted direction implicit.

  The original states both parts of a conditional prediction: gamma should sustain activity after a stimulus and leave unstimulated activity at background. The candidate adds the matched no-gamma stimulus control, a timing condition, and an item-decoding outcome. It explicitly asks whether the background response is preserved, but the retention comparison only asks how long information is decodable. The connection between the modeled maintenance effect and the expected longer decodability under gamma is left for the reader to supply.

## Discussion Structure

- <a id="evaluation-5-discussion-structure-f1"></a>[`3.1:P2.S1`](#revision-4-3-1-p2-s1) — *Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

  The opening comparison calls the primate encoding result consistent with the modeled frequency dependence without identifying the level of agreement.

  The direct correspondence is gamma with encoding or recruitment. Reduced beta in primate cortex is a qualitative parallel to the modeled lower-frequency opposition and does not check an effect of input at the tested alpha frequency on the model's loading threshold. The opening supplies the interpretive premise for the subsequent comparisons, so the intended cross-band functional analogy should be recoverable there.

- <a id="evaluation-5-discussion-structure-f2"></a>[`3.2:P2.S2`](#revision-4-3-2-p2-s2) — *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed, linking the alpha increase to item deprioritization ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). Alpha-frequency transcranial magnetic stimulation applied during retention over posterior parietal cortex contralateral to the memorized items reduced WM capacity ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)). In our model, erasure was established by a return to background during forcing that persisted after forcing ended.*

  The human-study comparison leaves the relation between deprioritization, impaired capacity, and modeled erasure implicit.

  The paragraph supplies a model criterion for erasure immediately after the human findings. This improves the premise for comparison but leaves the reader to infer what the evidence shares and where the comparison stops. Alpha enhancement accompanies an item becoming dispensable, and stimulation reduces capacity. Neither endpoint measures a sustained return of item-related activity to background after the manipulation ends, the distinguishing feature of the modeled effect. The paragraph needs that evidential boundary to use the studies as functional parallels.

# Instructions for v04

In 3.1:P2 statement 1, connect the observed gamma increase during encoding to the modeled gamma effect. Keep the accompanying beta decrease as an observation in the same recordings and make clear that the modeled lower-frequency loading effect used alpha. In 3.1:P2 statement 3 and 3.2:P2 statements 3 and 5, distinguish the increase in the tonic offset used to estimate loading requirements from the brief-stimulus comparisons at selected strengths. Use the established proxy where the reasoning needs it and summarize the observed loading effect where that suffices. Preserve the conditional competitive protection argument and the contrast with erasure under stronger forcing. In 3.2:P2 statement 2, explicitly state that the two human endpoints concern item deprioritization or reduced capacity and do not establish that item-related activity stayed at background after forcing, the model's erasure criterion. In 3.3:P2 statement 5, state the predicted direction: with post-stimulus gamma, item information should remain decodable longer than in the matched stimulus-only trial. Keep the proposed timing and the separate prediction that the same gamma input leaves unstimulated activity at background.

May change:

- 3.1:P2 statements 1 and 3.
- 3.2:P2 statements 2, 3 and 5.
- 3.3:P2 statement 5.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

# Revision v04

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma facilitates WM loading and alpha impedes it under the tested forcing conditions**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

2\. Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and input at the tested alpha frequency raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).

3\. We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.

4\. When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).

5\. Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

[1.](#evaluation-5-general-writing-f2) <a id="revision-4-3-1-p2-s1"></a>**Primate prefrontal recordings showed increased gamma during encoding, consistent with gamma-facilitated loading in our circuit. The same recordings showed a decrease in beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)). Our loading comparison used alpha as the lower-frequency input.**  
*Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

[3.](#evaluation-5-general-writing-f1) <a id="revision-4-3-1-p2-s3"></a>**In our circuit, weaker forcing at the tested alpha frequency increased the tonic offset required to eliminate the background regime, our proxy for the loading requirement. The active regime remained stable at this forcing amplitude. In brief-stimulus simulations, alpha impeded loading at the tested stimulus strengths. If the increased input requirement and the stability of the active regime carry over to a competitive extension, a stored item could persist while a distractor would need stronger input to recruit a competing memory population, potentially protecting the item from interference.**  
*In our circuit, weaker forcing at the tested alpha frequency raised the loading requirement while the active regime remained stable. If these properties carry over to a competitive extension, an already-loaded item could remain active while a distractor would need stronger input to recruit a competing memory population. This combination could protect the retained item from interference.*

4\. In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity, providing a functional precedent for selective gating. The mechanism of the theta effect remained unresolved.

5\. Our harmonic-balance analysis identified the mean-rate shifts that accounted for gamma-facilitated and alpha-impeded loading in our circuit. The physiological associations are consistent with possible roles for gamma in encoding and for alpha in filtering incoming information.

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

1\. At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.

2\. The background and active regimes both persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).

3\. In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).

4\. Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1\. Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.

[2.](#evaluation-5-discussion-structure-f2) <a id="revision-4-3-2-p2-s2"></a>**In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed, linking the alpha increase to item deprioritization ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). Alpha-frequency transcranial magnetic stimulation applied during retention over posterior parietal cortex contralateral to the memorized items reduced WM capacity ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)). These endpoints leave open whether item-related activity returned to background and stayed there after forcing ended, the criterion for erasure in our model.**  
*In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed, linking the alpha increase to item deprioritization ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). Alpha-frequency transcranial magnetic stimulation applied during retention over posterior parietal cortex contralateral to the memorized items reduced WM capacity ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)). In our model, erasure was established by a return to background during forcing that persisted after forcing ended.*

[3.](#evaluation-5-general-writing-f1) <a id="revision-4-3-2-p2-s3"></a>**Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing impeded loading in the brief-stimulus tests and left the active regime available, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.**  
*Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.*

4\. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.

[5.](#evaluation-5-general-writing-f1) <a id="revision-4-3-2-p2-s5"></a>**At the tested alpha frequency, a common mean-rate mechanism accounted for both effects in our E/I circuit. Weaker forcing increased the tonic offset needed to eliminate the background regime, and stronger forcing eliminated the active regime and erased existing WM content.**  
*At the tested alpha frequency, we showed that a common mean-rate mechanism accounts for the higher loading threshold under weaker forcing and erasure of existing WM content under stronger forcing in our E/I circuit.*

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1\. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.

2\. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).

3\. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).

4\. In simulations, gamma began after stimulus offset, while stimulus-induced activity was still elevated, and sustained that activity until the gamma input ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).

5\. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1\. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).

2\. Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.

3\. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.

4\. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.

[5.](#evaluation-5-general-writing-f3) <a id="revision-4-3-3-p2-s5"></a>**In a physiological test, we predict that item information will remain decodable from spiking longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials. Gamma would begin after stimulus offset while activity is still elevated. In a separate condition, we predict that the same gamma input will leave activity at background when applied without a preceding stimulus.**  
*A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.*

# Evaluation of v04

## General Writing

- <a id="evaluation-6-general-writing-f1"></a>[`3.1:P2.S3`](#revision-5-3-1-p2-s3) — *In brief-stimulus simulations, alpha impeded loading at the tested stimulus strengths.*

  The plural qualifier suggests that the alpha-induced loading impairment was demonstrated at both tested stimulus strengths.

  The strong stimulus loaded without forcing and failed to load with alpha. The weak stimulus already failed without forcing, so that comparison does not establish an additional alpha-induced loading impairment. The scope matters because the next sentence uses this result to motivate a competitive-circuit prediction.

- <a id="evaluation-6-general-writing-f2"></a>[`3.2:P2.S5`](#revision-5-3-2-p2-s5) — *At the tested alpha frequency, a common mean-rate mechanism accounted for both effects in our E/I circuit. Weaker forcing increased the tonic offset needed to eliminate the background regime, and stronger forcing eliminated the active regime and erased existing WM content.*

  The backward reference has competing antecedents.

  Immediately before this statement, the paragraph describes erasure in two earlier networks. The intended referents are our circuit's response to weaker alpha input and its response to stronger alpha input, supplied in the next sentence. The reader must read ahead to resolve which two effects the shared mechanism explains.

- <a id="evaluation-6-general-writing-f3"></a>[`3.3:P2.S5`](#revision-5-3-3-p2-s5) — *In a physiological test, we predict that item information will remain decodable from spiking longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials. Gamma would begin after stimulus offset while activity is still elevated. In a separate condition, we predict that the same gamma input will leave activity at background when applied without a preceding stimulus.*

  The proposed conditions use different readouts for the conditional-retention comparison.

  The stimulus trials assess how long item identity can be decoded, and the no-stimulus trials assess whether activity stays at background. This preserves a test of the absence of background activation and adds an informative prediction about decoding. The text leaves the corresponding activity readout unspecified in the stimulus trials, so the two predictions do not by themselves test the original comparison of whether the same gamma input sustains elevated activity conditional on prior stimulation.

## Discussion Structure

- <a id="evaluation-6-discussion-structure-f01"></a>[`3.1:P2.S4–S5`](#revision-5-3-1-p2-s4) — *In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity, providing a functional precedent for selective gating. The mechanism of the theta effect remained unresolved.*  
  *Our harmonic-balance analysis identified the mean-rate shifts that accounted for gamma-facilitated and alpha-impeded loading in our circuit. The physiological associations are consistent with possible roles for gamma in encoding and for alpha in filtering incoming information.*

  The theta precedent establishes an unresolved mechanism, but the conclusion leaves its relation to the new mechanistic result implicit.

  The previous paragraph already concludes that mean-rate shifts account for the opposite effects of gamma and alpha on loading. After the theta comparison, the candidate restates that result and returns to physiological associations. The paragraph consequently leaves the reader to infer what the present demonstration adds to the earlier example of selective gating and how it motivates conditional alpha-mediated protection.

- <a id="evaluation-6-discussion-structure-f02"></a>[`3.1:P2.S3`](#revision-5-3-1-p2-s3) — *In brief-stimulus simulations, alpha impeded loading at the tested stimulus strengths.*

  The phrase “at the tested stimulus strengths” generalizes the direct alpha loading result across both brief-stimulus strengths.

  The strong brief stimulus loaded without forcing and failed to load under overlapping alpha forcing. The weak stimulus already failed to load without forcing. The experiment therefore demonstrates blockade for the strong stimulus and provides a separate tonic-offset result that supports the proposed change in the loading requirement.

- <a id="evaluation-6-discussion-structure-f03"></a>[`3.3:P2.S5`](#revision-5-3-3-p2-s5) — *In a physiological test, we predict that item information will remain decodable from spiking longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials. Gamma would begin after stimulus offset while activity is still elevated. In a separate condition, we predict that the same gamma input will leave activity at background when applied without a preceding stimulus.*

  The proposed physiological prediction is broader than the stimulus-only condition that motivated it.

  The prediction applies to stimulus trials in general once activity is still elevated after offset. The model contrast concerns stimulus-evoked activity that would otherwise decay toward background in the lower-tonic-drive circuit. An elevated response after offset can also occur when activity is already self-sustaining. The predicted increase in how long item information remains decodable therefore needs the corresponding physiological condition to make the scope of the test recoverable.

# Instructions for v05

In 3.1:P2 statement 3, state the specific brief-stimulus result: the tested stronger stimulus loaded without forcing but failed to load when overlapped by alpha input. Keep the tonic-offset proxy, preservation of the active regime, and the competitive protection prediction at their distinct scopes. In statements 4–5, connect the earlier theta model's functional example of selective gating to the present work's mechanistic contribution: time-averaged E/I shifts in our circuit increased the tonic-offset proxy under weaker alpha while preserving the active regime, motivating a conditional extension to competitive protection. Leave the earlier theta mechanism unresolved. Keep the supported physiological interpretation without duplicating the paragraph's earlier claims. In 3.2:P2 statement 3, carry the same brief-stimulus scope into the comparison and state directly that we varied the forcing amplitude. In statement 5, name the effects of weaker and stronger alpha input without an ambiguous backward reference. In 3.3:P2 statement 5, restrict the prediction to stimulus conditions in which elevated activity would otherwise decay after offset. Specify a common activity readout across the gamma-from-elevated and gamma-from-background conditions. Retain the matched stimulus-only control and longer item decodability as a complementary prediction for the stimulus trials.

May change:

- 3.1:P2 statements 3–5.
- 3.2:P2 statements 3 and 5.
- 3.3:P2 statement 5.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

# Revision v05

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma facilitates WM loading and alpha impedes it under the tested forcing conditions**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

2\. Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and input at the tested alpha frequency raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).

3\. We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.

4\. When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).

5\. Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1\. Primate prefrontal recordings showed increased gamma during encoding, consistent with gamma-facilitated loading in our circuit. The same recordings showed a decrease in beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)). Our loading comparison used alpha as the lower-frequency input.

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

[3.](#evaluation-6-general-writing-f1) <a id="revision-5-3-1-p2-s3"></a>**In our circuit, weaker forcing at the tested alpha frequency increased the tonic offset needed to eliminate the background regime, our proxy for the loading requirement. At baseline tonic drive, the active regime remained stable under this forcing. In simulations, the stronger of the tested brief stimuli loaded the circuit without forcing and failed to load it when alpha input overlapped its presentation. If the higher loading requirement and the stable active regime carry over to a competitive circuit, a stored item could persist while a distractor would need stronger input to recruit a competing memory population, potentially protecting the item from interference.**  
*In our circuit, weaker forcing at the tested alpha frequency increased the tonic offset required to eliminate the background regime, our proxy for the loading requirement. The active regime remained stable at this forcing amplitude. In brief-stimulus simulations, alpha impeded loading at the tested stimulus strengths. If the increased input requirement and the stability of the active regime carry over to a competitive extension, a stored item could persist while a distractor would need stronger input to recruit a competing memory population, potentially protecting the item from interference.*

[4.](#evaluation-6-discussion-structure-f01) <a id="revision-5-3-1-p2-s4"></a>**The WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110) provides a functional precedent for selective gating. In that model, theta input blocked new loading while preserving existing activity. The mechanism of the theta effect remained unresolved.**  
*In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity, providing a functional precedent for selective gating. The mechanism of the theta effect remained unresolved.*

[5.](#evaluation-6-discussion-structure-f01) <a id="revision-5-3-1-p2-s5"></a>**In our circuit, harmonic balance showed that shifts in the time-averaged E/I curves under weaker alpha raised the tonic-offset proxy while preserving the stable active regime at baseline drive. This mechanism is consistent with a role for alpha in filtering incoming information and motivates testing whether the same properties protect memory in a competitive circuit.**  
*Our harmonic-balance analysis identified the mean-rate shifts that accounted for gamma-facilitated and alpha-impeded loading in our circuit. The physiological associations are consistent with possible roles for gamma in encoding and for alpha in filtering incoming information.*

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

1\. At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.

2\. The background and active regimes both persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).

3\. In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).

4\. Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1\. Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.

2\. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed, linking the alpha increase to item deprioritization ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). Alpha-frequency transcranial magnetic stimulation applied during retention over posterior parietal cortex contralateral to the memorized items reduced WM capacity ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)). These endpoints leave open whether item-related activity returned to background and stayed there after forcing ended, the criterion for erasure in our model.

[3.](#evaluation-6-general-writing-f1) <a id="revision-5-3-2-p2-s3"></a>**Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, we varied the amplitude of sinusoidal forcing at the tested alpha frequency. The weaker input blocked loading when it overlapped the stronger brief stimulus, which loaded the circuit without forcing. The active regime remained stable at that forcing amplitude, motivating the conditional prediction of protection in a competitive circuit. Stronger alpha input erased existing WM content, providing a functional parallel to the proposed clearance.**  
*Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing impeded loading in the brief-stimulus tests and left the active regime available, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.*

4\. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.

[5.](#evaluation-6-general-writing-f2) <a id="revision-5-3-2-p2-s5"></a>**A common mean-rate mechanism accounted for the increase in the tonic offset needed to eliminate the background regime under weaker alpha input and for the loss of the active regime and consequent erasure under stronger input at the same alpha frequency.**  
*At the tested alpha frequency, a common mean-rate mechanism accounted for both effects in our E/I circuit. Weaker forcing increased the tonic offset needed to eliminate the background regime, and stronger forcing eliminated the active regime and erased existing WM content.*

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1\. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.

2\. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).

3\. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).

4\. In simulations, gamma began after stimulus offset, while stimulus-induced activity was still elevated, and sustained that activity until the gamma input ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).

5\. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1\. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).

2\. Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.

3\. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.

4\. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.

[5.](#evaluation-6-general-writing-f3) <a id="revision-5-3-3-p2-s5"></a>**We propose testing stimulus conditions in which elevated activity would otherwise decay back to background after stimulus offset. The test would track the firing rate of the same population over time in two conditions, applying the same gamma input either after stimulus offset while activity is still elevated or from background without a preceding stimulus. We predict that gamma will sustain elevated firing in the first condition and leave firing at background in the second. We also predict that item information will remain decodable from spiking for longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials.**  
*In a physiological test, we predict that item information will remain decodable from spiking longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials. Gamma would begin after stimulus offset while activity is still elevated. In a separate condition, we predict that the same gamma input will leave activity at background when applied without a preceding stimulus.*

# Evaluation of v05

## General Writing

- <a id="evaluation-7-general-writing-f01"></a>`3.1:P2.S5` — *In our circuit, harmonic balance showed that shifts in the time-averaged E/I curves under weaker alpha raised the tonic-offset proxy while preserving the stable active regime at baseline drive. This mechanism is consistent with a role for alpha in filtering incoming information and motivates testing whether the same properties protect memory in a competitive circuit.*

  The closing synthesis drops gamma-facilitated loading from the explanation of the encoding and filtering comparisons.

  The opening two statements establish gamma-related encoding and lower-frequency filtering associations. The final statement returns only to the weaker-alpha result and the protection test. The prior theta comparison therefore leads into a one-sided account where the original completed the paragraph by relating both loading directions to the common mechanism. The shared model mechanism and the qualified physiological interpretation can both be retained.

- <a id="evaluation-7-general-writing-f02"></a>`3.2:P2.S2` — *These endpoints leave open whether item-related activity returned to background and stayed there after forcing ended, the criterion for erasure in our model.*

  The joint reference to ‘These endpoints’ places the model's post-forcing requirement over the two human findings without distinguishing their designs.

  The de Vries result is an alpha-power association after an item became irrelevant. The Sauseng result is a capacity change under retention-interval stimulation. The sentence's single question about whether activity returned to background and stayed there ‘after forcing ended’ reads as though both studies had a forcing interval. The relevant common limit is that neither endpoint measures a lasting return of item-related firing to background, while the post-intervention timing applies specifically to an intervention.

- <a id="evaluation-7-general-writing-f03"></a>`3.2:P2.S3` — *The weaker input blocked loading when it overlapped the stronger brief stimulus, which loaded the circuit without forcing. The active regime remained stable at that forcing amplitude, motivating the conditional prediction of protection in a competitive circuit.*

  The functional comparison replays the control trial and the conditional proposal for competitive protection from 3.1:P2.

  The local purpose is to compare two distinct dimensions, beta burst occurrence in the cited proposal and sinusoidal-input amplitude in the present circuit. The repeated details place comparable emphasis on reconstructing the earlier loading protocol and protection premise, while the statement's new contribution is the functional relation between the weaker and stronger forcing conditions.

- <a id="evaluation-7-general-writing-f04"></a>`3.3:P2.S3` — *in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.*

  The cited mechanism is clear, but the comparison leaves the condition for gamma-supported persistence implicit in Schmidt et al.'s model.

  The preceding model result and the proposed test both turn on prior activation. Merely saying that nonlinear spike synchronization supported persistent activity leaves the reader unable to tell whether the earlier gamma input maintained a stimulus-triggered response or initiated it. The supplied comparison identifies prior stimulation and continuing gamma for this example.

## Discussion Structure

- <a id="evaluation-7-discussion-structure-f1"></a>`3.1:P2.S1–S5` — *Primate prefrontal recordings showed increased gamma during encoding, consistent with gamma-facilitated loading in our circuit. The same recordings showed a decrease in beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)). Our loading comparison used alpha as the lower-frequency input.*  
  *In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).*  
  *In our circuit, weaker forcing at the tested alpha frequency increased the tonic offset needed to eliminate the background regime, our proxy for the loading requirement. At baseline tonic drive, the active regime remained stable under this forcing. In simulations, the stronger of the tested brief stimuli loaded the circuit without forcing and failed to load it when alpha input overlapped its presentation. If the higher loading requirement and the stable active regime carry over to a competitive circuit, a stored item could persist while a distractor would need stronger input to recruit a competing memory population, potentially protecting the item from interference.*  
  *The WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110) provides a functional precedent for selective gating. In that model, theta input blocked new loading while preserving existing activity. The mechanism of the theta effect remained unresolved.*  
  *In our circuit, harmonic balance showed that shifts in the time-averaged E/I curves under weaker alpha raised the tonic-offset proxy while preserving the stable active regime at baseline drive. This mechanism is consistent with a role for alpha in filtering incoming information and motivates testing whether the same properties protect memory in a competitive circuit.*

  The conclusion repeats the weaker-alpha proxy and stability premises from statement 3, then closes only on alpha filtering and the competitive test.

  The opening develops gamma-associated encoding and lower-frequency filtering. The theta comparison supplies a functional precedent with an unresolved mechanism. The conclusion no longer brings the encoding side back into the shared loading account or makes explicit how the alpha mechanism in this circuit develops the selective-gating comparison. The competitive test is already motivated in statement 3.

- <a id="evaluation-7-discussion-structure-f2"></a>`3.2:P2.S3` — *The weaker input blocked loading when it overlapped the stronger brief stimulus, which loaded the circuit without forcing. The active regime remained stable at that forcing amplitude, motivating the conditional prediction of protection in a competitive circuit.*

  The amplitude-versus-burst-rate comparison repeats the loading test, stability result, and competitive-protection inference already developed in 3.1:P2.

  The physiological proposal and the model use different quantities, and the candidate correctly names both. The repeated trial details interrupt the connection from the proposed protective and clearance roles to the weaker-versus-stronger model comparison. That connection needs the distinct functions and control quantities, while the preceding subsection already develops the supporting trials and conditional protection inference.

- <a id="evaluation-7-discussion-structure-f3"></a>`3.3:P2.S5` — *We also predict that item information will remain decodable from spiking for longer in stimulus trials with post-stimulus gamma than in matched stimulus-only trials.*

  The new prediction of longer item decodability assumes a link from sustained mean activity to sustained item-selective spiking.

  The proposed comparison of population firing trajectories directly translates the two simulated conditions. An extended decoding window is a distinct empirical hypothesis that requires the recorded firing to carry item information and gamma to preserve that information while sustaining activity. The current formulation presents it as a second prediction alongside the direct rate prediction without stating that additional premise. The delay-period associations do not establish selective preservation under externally imposed gamma.

# Files

- Starting version v02 — [starting text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v02.md), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v02.json)
- Evaluation 4 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04-prepared.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04/dispatch.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v02-statements-e04-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v02-statements-e04-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-04-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-04-general-writing/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04/general-writing-receipt-1b2032dff4a1.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v02-statements-e04-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v02-statements-e04-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-04-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-04-discussion-structure/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-04/discussion-structure-receipt-750945497d99.json)
- Revision v03 — [revised text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v03.md), [writer instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-03/assignment.md), [assignment JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-03/writer-assignment.json), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-03/context.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-03/dispatch.json), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v03.json)
- Evaluation 5 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05-prepared.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05/dispatch.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v03-statements-e05-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v03-statements-e05-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-05-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-05-general-writing/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05/general-writing-receipt-bde53b37833c.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v03-statements-e05-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v03-statements-e05-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-05-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-05-discussion-structure/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-05/discussion-structure-receipt-b9d8b293798f.json)
- Revision v04 — [revised text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v04.md), [writer instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-04/assignment.md), [assignment JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-04/writer-assignment.json), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-04/context.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-04/dispatch.json), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v04.json)
- Evaluation 6 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06-prepared.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06/dispatch.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v04-statements-e06-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v04-statements-e06-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-06-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-06-general-writing/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06/general-writing-receipt-a7e4af31b6c3.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v04-statements-e06-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v04-statements-e06-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-06-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-06-discussion-structure/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-06/discussion-structure-receipt-fff73b9ae786.json)
- Revision v05 — [revised text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v05.md), [writer instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-05/assignment.md), [assignment JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-05/writer-assignment.json), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-05/context.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-05/dispatch.json), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v05.json)
- Evaluation 7 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07-prepared.json), [dispatch JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07/dispatch.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v05-statements-e07-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v05-statements-e07-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-07-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-07-general-writing/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07/general-writing-receipt-8fa4b0dd21f3.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v05-statements-e07-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v05-statements-e07-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-07-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-07-discussion-structure/context.json), [receipt JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-07/discussion-structure-receipt-01c5f47bf8ec.json)
- Task — [task JSON](../../work/wm-osc-paper-session-05/discussion-section-3/task.json), [iteration policy JSON](../../work/wm-osc-paper-session-05/discussion-section-3/iteration-policy-continuation-01.json), [writer execution record](../../work/wm-osc-paper-session-05/discussion-section-3/execution.md), [evaluation execution record](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-execution.md), [earlier combined review](combined-review.md)
