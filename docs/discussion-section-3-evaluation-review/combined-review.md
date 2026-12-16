# Original text

## Continuous view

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

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.
2. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).
3. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).
4. Simulations confirmed that gamma applied while stimulus-induced activity remained elevated sustained it until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).
5. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).
2. Gamma can have different roles in models of retention: in [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), it was generated during memory reactivation, whereas externally applied gamma sustained stimulus-induced activity in our circuit.
3. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.
4. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.
5. A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.

# Evaluation of the original

## General Writing

- <a id="evaluation-1-general-writing-f01"></a>[`3.1:P1.S2–S3`](#revision-1-3-1-p1-s2) — *Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*  
  *We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

  The bifurcation comparison does not immediately identify the quantity in which the circuit is closer or farther.

  The first sentence gives the unforced baseline but leaves proximity unspecified. “These shifts” then follows a description of relative proximity and introduces shifts of the E/I curves as if they had already been named. “Additional excitation required for activation” can refer to a brief excitatory stimulus, while the quantity here is the tonic offset needed to remove the background regime, introduced in the next statement. Naming the quantity and its connection to the curve shifts at the comparison would make the analytical prediction interpretable before the pulse rationale.

- <a id="evaluation-1-general-writing-f02"></a>[`3.1:P1.S4`](#revision-1-3-1-p1-s4) — *Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

  The result with brief loading stimuli omits the timing condition on oscillatory forcing.

  The phrase “with brief stimuli” describes stimulus duration while leaving the timing of the oscillation unstated. Gamma facilitated and AB impeded loading when applied during stimulus presentation. When applied afterward, they did not produce the corresponding switches in those controls. The timing matters for distinguishing loading here from the post-stimulus retention effect in 3.3.

- <a id="evaluation-1-general-writing-f03"></a>[`3.1:P2.S5`](#revision-1-3-1-p2-s5) — *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

  The object of the mechanistic demonstration is phrased as the proposed encoding and filtering roles.

  “Demonstrated a common mean-rate mechanism for” attaches directly to encoding and filtering. “In our circuit” limits the system and “proposed” marks the roles as hypotheses, but the sentence leaves unclear which effect the demonstration actually explains. The analysis and simulations establish opposite effects on loading in the selected model. The proposed protection of stored content from competing distractors requires a circuit extension, and the physiological studies establish associations.

- <a id="evaluation-1-general-writing-f04"></a>[`3.2:P2.S3`](#revision-1-3-2-p2-s3), [`3.2:P2.S5`](#revision-1-3-2-p2-s5) — *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*  
  *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

  The relation between the beta-burst hypothesis and the model’s amplitude dependence is left implicit.

  The cited proposal distinguishes clearance from protection by how often beta bursts occur in different task phases. The model distinguishes erasure from increased loading threshold by the amplitude of oscillatory forcing. The functional analogy is recoverable, but the paragraph does not explain which part of the comparison is shared. Keeping the two control variables explicit in the link would prevent the observation about burst rate from reading as evidence for a physiological amplitude effect.

- <a id="evaluation-1-general-writing-f05"></a>[`3.3:P1.S4`](#revision-1-3-3-p1-s4) — *Simulations confirmed that gamma applied while stimulus-induced activity remained elevated sustained it until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).*

  The gamma intervention is timed to elevated activity without specifying that the stimulus has already ended.

  The model started gamma after stimulus offset, while the transient activity was still elevated. Stating only that activity was elevated leaves it possible to read the forcing as overlapping the stimulus. The post-offset timing establishes that this intervention maintained an already initiated response rather than helping trigger it.

- <a id="evaluation-1-general-writing-f06"></a>[`3.3:P2.S2`](#revision-1-3-3-p2-s2) — *Gamma can have different roles in models of retention: in [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), it was generated during memory reactivation, whereas externally applied gamma sustained stimulus-induced activity in our circuit.*

  The stated difference in gamma’s role is supported by a temporal description on the Lundqvist side of the comparison.

  “Generated during memory reactivation” specifies when gamma occurred, while the other clause specifies what externally imposed gamma did. The prior-model source supplies the direction of the relation: the reactivation generated gamma. Making that direction explicit would support the claimed distinction between the two roles.

## Discussion Structure

- [`3.1:P2.S5 (with 3.1:P2.S1–S4)`](#revision-1-3-1-p2-s5) — *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

  The closing sentence calls the mean-rate shift a demonstrated mechanism for encoding and filtering.

  The model establishes that gamma and AB change the additional input required to recruit the active regime in opposite directions. Filtering by protecting an existing trace requires the competitive circuit proposed earlier in the paragraph. The physiological comparisons supply associations. The clause 'demonstrated a common mean-rate mechanism for the proposed roles' gives the functional interpretation the evidential force of the loading result even though the opening model scope and the word 'proposed' qualify the sentence.

- <a id="evaluation-1-discussion-structure-f2"></a>[`3.2:P1.S1–S3`](#revision-1-3-2-p1-s1) — *At amplitudes above those used to modulate loading, oscillation-induced mean-rate shifts accounted for WM erasure under AB and activation under gamma in our circuit.*  
  *The weaker inputs used to modulate loading preserved both regimes, whereas strong AB eliminated the active regime and strong gamma eliminated the background regime (Fig. 4D–F). These losses resulted from oscillation-induced shifts in the time-averaged E/I curves.*  
  *Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).*

  The direct-erasure claim broadens the strong alpha example tested in Figures 4 and 5 to strong AB input without specifying the tested frequency or operating point.

  Section 2 establishes AB as the combined label for alpha and beta. The regime-loss and direct-transition illustrations cited here use a selected alpha frequency and a selected gamma frequency at the same fixed tonic drive. Naming the broader band by itself can imply that the simulations tested strong beta as well. This matters in a paragraph that leads directly to physiological beta comparisons and an earlier beta model.

- [`3.2:P2.S3–S5`](#revision-1-3-2-p2-s3) — *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*  
  *Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.*  
  *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

  The paragraph presents the physiological beta proposal and the modeled amplitude-dependent effects without stating the relation between their respective control variables.

  The source hypothesis compares the rate of beta bursts across task phases. The model compares the amplitude of imposed sinusoidal input across conditions. The two accounts distinguish a condition that could favor protection from a condition that could favor removal. Their parallel gives the beta proposal a job in the paragraph and connects erasure to the loading result in 3.1. With the spiking-model comparison interposed and no explicit link, the reader has to infer both the functional analogy and how far it extends.

- <a id="evaluation-1-discussion-structure-f4"></a>[`3.3:P2.S5 (with 3.3:P2.S1)`](#revision-1-3-3-p2-s5) — *A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.*

  The proposed physiological comparison specifies the initial conditions but defines success only as sustained stimulus-induced activity.

  Applying the same gamma input in both conditions probes whether support depends on prior activation. In the modeled circuit, elevated activity represents a memory trace by construction. In physiology, an increase that persists after a stimulus could reflect sustained activation without preserving item information. An item-specific measure would make the stated test address conditional WM retention, while the matched input comparison would retain its purpose.

# Instructions for revision 1

In 3.1:P1, frame the directional shifts through the tonic offset for background-regime loss, clarify why it serves as a loading proxy, and mark that forcing overlapped brief stimulus presentation. In 3.1:P2, distinguish the demonstrated opposite loading effects from the proposed physiological and competitive-circuit implications. In 3.2, identify the strong alpha and gamma examples as the tested frequencies at fixed tonic drive and carry that precision into the linked literature comparison; connect the functional protection/clearance analogy to the explicit distinction between physiological beta-burst rate and modeled forcing amplitude. In 3.3, specify that gamma starts after stimulus offset while activity is elevated; make explicit that reactivation generated gamma in the cited prior model; and give the proposed matched-input comparison an item-information endpoint as well as the background condition.

May change:

- 3.1:P1 statements 2–4 and 3.1:P2 statement 5.
- 3.2:P1 paragraph label and statements 1–4, and 3.2:P2 statements 1, 3 and 5.
- 3.3:P1 statement 4 and 3.3:P2 statements 2 and 5.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

## Clarification during revision 1

Please specify the tested alpha and gamma frequencies by band in the candidate. The fixed evaluator evidence includes the Results extract, whose Figure 4 caption identifies the bands, but gives no numerical marker values.

# Revision 1

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

[2.](#evaluation-1-general-writing-f01) <a id="revision-1-3-1-p1-s2"></a>**Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and AB raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).**  
   *Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

[3.](#evaluation-1-general-writing-f01) **We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.**  
   *We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

[4.](#evaluation-1-general-writing-f02) <a id="revision-1-3-1-p1-s4"></a>**In simulations where oscillatory input overlapped the brief loading stimulus, gamma facilitated loading and AB impeded it relative to the same stimuli without forcing (Fig. 8).**  
   *Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

5\. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1\. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

3\. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.

4\. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.

[5.](#evaluation-1-general-writing-f03) <a id="revision-1-3-1-p2-s5"></a>**In our circuit, the same mean-rate mechanism explained why gamma facilitated loading and AB impeded it. These results suggest possible roles for gamma in physiological encoding and for AB in filtering incoming information, with a potential protective effect when memory populations compete.**  
   *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

[1.](#evaluation-1-discussion-structure-f2) <a id="revision-1-3-2-p1-s1"></a>**At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.**  
   *At amplitudes above those used to modulate loading, oscillation-induced mean-rate shifts accounted for WM erasure under AB and activation under gamma in our circuit.*

[2.](#evaluation-1-discussion-structure-f2) **Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).**  
   *The weaker inputs used to modulate loading preserved both regimes, whereas strong AB eliminated the active regime and strong gamma eliminated the background regime (Fig. 4D–F). These losses resulted from oscillation-induced shifts in the time-averaged E/I curves.*

[3.](#evaluation-1-discussion-structure-f2) **In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).**  
   *Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).*

[4.](#evaluation-1-discussion-structure-f2) **Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.**  
   *After AB ended and bistability was restored, activity remained at background, distinguishing erasure from suppression confined to the forcing interval.*

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

[1.](#evaluation-1-discussion-structure-f2) **Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.**  
   *Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.*

2\. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).

[3.](#evaluation-1-general-writing-f04) <a id="revision-1-3-2-p2-s3"></a>**Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). The model offers a functional analogy in which the outcomes depend on the amplitude of sinusoidal forcing at the tested alpha frequency. The physiological proposal distinguishes the two functions by how often beta bursts occur.**  
   *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*

4\. Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.

[5.](#evaluation-1-general-writing-f04) <a id="revision-1-3-2-p2-s5"></a>**At the tested alpha frequency, we showed that a common mean-rate mechanism accounts for the higher loading threshold under weaker forcing and erasure of existing WM content under stronger forcing in our E/I circuit.**  
   *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1\. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.

2\. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).

3\. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).

[4.](#evaluation-1-general-writing-f05) <a id="revision-1-3-3-p1-s4"></a>**In simulations, gamma began after stimulus offset, while stimulus-induced activity was still elevated, and sustained that activity until the gamma input ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).**  
   *Simulations confirmed that gamma applied while stimulus-induced activity remained elevated sustained it until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).*

5\. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1\. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).

[2.](#evaluation-1-general-writing-f06) <a id="revision-1-3-3-p2-s2"></a>**Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.**  
   *Gamma can have different roles in models of retention: in [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), it was generated during memory reactivation, whereas externally applied gamma sustained stimulus-induced activity in our circuit.*

3\. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.

4\. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.

[5.](#evaluation-1-discussion-structure-f4) <a id="revision-1-3-3-p2-s5"></a>**A physiological test would compare the response to the same gamma input when it begins after stimulus offset during elevated activity and when it begins from background without a preceding stimulus. The test would assess whether information about the presented item remains decodable from spiking during gamma in the first condition and whether activity stays at background in the second.**  
   *A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.*

# Evaluation of revision 1

## General Writing

- <a id="evaluation-2-general-writing-f1"></a>[`3.1:P1 label`](#revision-2-3-1-p1-label), [`3.1:P1.S2`](#revision-2-3-1-p1-s2), [`3.1:P1.S4`](#revision-2-3-1-p1-s4), [`3.1:P2.S3`](#revision-2-3-1-p2-s3), [`3.1:P2.S5`](#revision-2-3-1-p2-s5) — *3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it*  
  *Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and AB raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).*  
  *In simulations where oscillatory input overlapped the brief loading stimulus, gamma facilitated loading and AB impeded it relative to the same stimuli without forcing (Fig. 8).*  
  *The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*  
  *In our circuit, the same mean-rate mechanism explained why gamma facilitated loading and AB impeded it. These results suggest possible roles for gamma in physiological encoding and for AB in filtering incoming information, with a potential protective effect when memory populations compete.*

  The model loading result uses the broader AB band label for the reported low-frequency tests.

  The heading reads as a frequency-band result, and the loading comparison and subsequent hypothesis retain that scope. The named Results identify alpha input in the Figure 7 offset examples and the Figure 8 brief-stimulus comparison. The supplied account does not establish how far the reported loading effect extends into beta. The original used the same broader label.

- [`3.3:P2.S4`](#revision-2-3-3-p2-s4) — *Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.*

  The cross-section synthesis gives erasure a broader frequency scope than the section’s demonstrated result.

  Section 3.2 now limits erasure to the strong input at the tested alpha frequency. Returning to AB in the synthesis can be read as including beta in the present model result, especially after the paragraph cites another model that demonstrated a beta effect. The same broad summary appeared in the original.

- <a id="evaluation-2-general-writing-f3"></a>[`3.2:P2.S3`](#revision-2-3-2-p2-s3) — *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). The model offers a functional analogy in which the outcomes depend on the amplitude of sinusoidal forcing at the tested alpha frequency. The physiological proposal distinguishes the two functions by how often beta bursts occur.*

  The new analogy leaves the status of the weaker-forcing outcome unclear.

  The nearest referents for “the outcomes” are clearance and protection of stored contents. This lets the reader take protection from interference as the directly demonstrated weaker-input outcome of the model. The model instead establishes a higher loading requirement, which motivates the separate conditional protection hypothesis for competing populations. Statement 5 names the demonstrated effects, but the analogy has already invited the stronger mapping.

- [`3.3:P2.S5`](#revision-2-3-3-p2-s5) — *A physiological test would compare the response to the same gamma input when it begins after stimulus offset during elevated activity and when it begins from background without a preceding stimulus. The test would assess whether information about the presented item remains decodable from spiking during gamma in the first condition and whether activity stays at background in the second.*

  The proposed test cannot distinguish gamma-supported retention from stimulus-induced activity that would persist over the same interval anyway.

  Both proposed conditions receive gamma and only one presents an item. The proposed outcome would show that stimulus history matters under gamma. Continued item decodability in the first condition could also reflect ordinary retention after the stimulus, because the proposal omits a matched stimulus trial without the gamma input. The model itself distinguishes stabilization from transient retention by making that comparison. The original proposal had the same missing comparison.

## Discussion Structure

- <a id="evaluation-2-discussion-structure-f1"></a>[`3.3:P2.S4`](#revision-2-3-3-p2-s4) — *Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.*

  The closing synthesis labels the erasure result as an AB effect after 3.2 identifies the tested alpha frequency.

  The synthesis connects the three applications of harmonic balance. The broad frequency label lets readers take erasure to be a demonstrated beta or band-wide effect, although the direct erasure example used the tested alpha input. The phrase carries over from the original conclusion and is now inconsistent with the revised result it summarizes.

- <a id="evaluation-2-discussion-structure-f2"></a>[`3.3:P2.S5`](#revision-2-3-3-p2-s5) — *A physiological test would compare the response to the same gamma input when it begins after stimulus offset during elevated activity and when it begins from background without a preceding stimulus. The test would assess whether information about the presented item remains decodable from spiking during gamma in the first condition and whether activity stays at background in the second.*

  The proposed test varies stimulus history while gamma input is present in both conditions.

  The two conditions can check whether gamma activates a circuit from background and whether item information survives when gamma follows a stimulus. Survival in the stimulus condition could also arise from ordinary stimulus-dependent retention. Assessing whether gamma supports retention requires a matched stimulus condition that establishes how long the activity or item information persists without that gamma input.

- <a id="evaluation-2-discussion-structure-f3"></a>[`3.1:P2.S4–S5`](#revision-2-3-1-p2-s4) — *The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.*  
  *In our circuit, the same mean-rate mechanism explained why gamma facilitated loading and AB impeded it. These results suggest possible roles for gamma in physiological encoding and for AB in filtering incoming information, with a potential protective effect when memory populations compete.*

  The conclusion restates the modeled loading effects and proceeds to physiological possibilities, leaving the point of the theta precedent implicit.

  The preceding statement introduces a selective gating precedent and notes that the mechanism of its theta effect was unresolved. The paragraph’s closing statement should make clear what the present mean-rate analysis adds to that functional comparison. As written, readers must infer the relation while also tracking the distinct and conditional competitive-protection hypothesis.

- <a id="evaluation-2-discussion-structure-f4"></a>[`3.1:P1.S4`](#revision-2-3-1-p1-s4) — *In simulations where oscillatory input overlapped the brief loading stimulus, gamma facilitated loading and AB impeded it relative to the same stimuli without forcing (Fig. 8).*

  The direct simulation claim describes the tested alpha effect as an AB-band finding.

  The broader threshold comparison is framed using the paper’s AB grouping, but the brief-stimulus example in Fig. 8 tests alpha as the low-frequency input. Tying the direct observation to the tested input matters because this statement is the numerical check on the direction of the proxy result under a brief stimulus.

# Instructions for revision 2

Use the tested alpha scope for the loading results reported in 3.1, including the Figure 7 tonic-offset and Figure 8 brief-stimulus comparisons and the model result motivating the protection hypothesis. Retain alpha/beta observations where they describe the cited literature. Make the contribution relative to the theta gating precedent explicit: the present work identifies the mean-rate basis of its own modeled loading modulation, and protection remains a conditional prediction. In 3.2:P2 statement 3, name the higher loading requirement and erasure as the modeled weaker/stronger input effects and distinguish them from the protection hypothesis. Keep the physiological variable (beta-burst rate) distinct from forcing amplitude. In 3.3:P2 statement 4, use the tested alpha scope for the erasure result. In statement 5, retain the item-information endpoint and matched gamma-from-background check. Add a matched stimulus trial without gamma to estimate the effect of gamma on the persistence of item information.

May change:

- 3.1:P1 paragraph label and statements 2, 4 and 5. 3.1:P2 statements 3–5.
- 3.2:P2 statement 3.
- 3.3:P2 statements 4 and 5.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

# Revision 2

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

<a id="revision-2-3-1-p1-label"></a>**3.1:P1 – Gamma lowers the WM loading threshold and input at the tested alpha frequency raises it**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

[2.](#evaluation-2-general-writing-f1) <a id="revision-2-3-1-p1-s2"></a>**Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and input at the tested alpha frequency raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).**  
   *Relative to the unforced circuit, gamma lowered the tonic offset required to eliminate the background regime and AB raised it. Both changes followed from oscillation-induced shifts in the time-averaged E/I curves (Fig. 7).*

3\. We used this offset as a proxy for the loading threshold because a pulse above it, held long enough, would let the circuit settle into the active regime. Activity could then persist after pulse offset restored bistability.

[4.](#evaluation-2-discussion-structure-f4) <a id="revision-2-3-1-p1-s4"></a>**When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).**  
   *In simulations where oscillatory input overlapped the brief loading stimulus, gamma facilitated loading and AB impeded it relative to the same stimuli without forcing (Fig. 8).*

[5.](#evaluation-2-general-writing-f1) **Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.**  
   *Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.*

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1\. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

[3.](#evaluation-2-general-writing-f1) <a id="revision-2-3-1-p2-s3"></a>**In a competitive circuit, the higher loading threshold under the tested alpha input could protect stored content by making it harder for a distractor to activate a competing memory population.**  
   *The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*

[4.](#evaluation-2-discussion-structure-f3) <a id="revision-2-3-1-p2-s4"></a>**In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. This offers a functional precedent for the proposed protection. The mechanism responsible for the theta effect remained unresolved.**  
   *The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.*

[5.](#evaluation-2-discussion-structure-f3) <a id="revision-2-3-1-p2-s5"></a>**Our analysis identified the mean-rate basis for the opposite loading effects of gamma and the tested alpha input in our circuit. These effects suggest possible roles for gamma in physiological encoding and for alpha in filtering incoming information. Protection against distractor interference remains a prediction for circuits with competing memory populations.**  
   *In our circuit, the same mean-rate mechanism explained why gamma facilitated loading and AB impeded it. These results suggest possible roles for gamma in physiological encoding and for AB in filtering incoming information, with a potential protective effect when memory populations compete.*

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong input at the tested alpha frequency erases WM content and strong input at the tested gamma frequency activates the circuit**

1\. At fixed baseline tonic drive, oscillation-induced mean-rate shifts accounted for WM erasure under strong input at the tested alpha frequency and circuit activation under strong input at the tested gamma frequency.

2\. Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).

3\. In simulations at these frequencies, strong alpha input erased the memory when applied during persistent activity, and strong gamma input activated the circuit from background without a separate loading stimulus (Fig. 5H/I).

4\. Activity remained at background after the strong alpha input ended and bistability was restored, so erasure persisted beyond the forcing interval.

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

1\. Erasure at the tested alpha frequency in our circuit has a functional parallel in the proposed role of beta in post-trial WM clearance. In primate prefrontal cortex, beta burst rates increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.

2\. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).

[3.](#evaluation-2-general-writing-f3) <a id="revision-2-3-2-p2-s3"></a>**Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.**  
   *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). The model offers a functional analogy in which the outcomes depend on the amplitude of sinusoidal forcing at the tested alpha frequency. The physiological proposal distinguishes the two functions by how often beta bursts occur.*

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

[4.](#evaluation-2-discussion-structure-f1) <a id="revision-2-3-3-p2-s4"></a>**Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.**  
   *Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.*

[5.](#evaluation-2-discussion-structure-f2) <a id="revision-2-3-3-p2-s5"></a>**A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.**  
   *A physiological test would compare the response to the same gamma input when it begins after stimulus offset during elevated activity and when it begins from background without a preceding stimulus. The test would assess whether information about the presented item remains decodable from spiking during gamma in the first condition and whether activity stays at background in the second.*

# Evaluation of revision 2

## General Writing

- `3.1:P1 label, 3.1:P1.S4` — *3.1:P1 – Gamma lowers the WM loading threshold and input at the tested alpha frequency raises it*  
  *When forcing overlapped brief stimulus presentation in simulations, gamma facilitated loading and input at the tested alpha frequency impeded it relative to the same stimuli without forcing (Fig. 8).*

  The heading presents modulation of the WM loading threshold as the measured result, while the analysis measures a tonic-offset proxy and the brief-stimulus simulations compare outcomes for particular stimulus strengths.

  Statement 3 states the distinction, but the heading reads as a direct protocol-specific threshold claim. Figure 8 compares a weak stimulus that loads with gamma and a strong stimulus that fails to load with alpha against their respective unforced controls. Those outcomes establish facilitation and impediment for the tested cases. They do not locate the brief-stimulus threshold or quantify its change.

- `3.1:P1.S5` — *Our method thus explained how shifts in the time-averaged E/I geometry facilitated loading under gamma and impeded loading at the tested alpha frequency.*

  The conclusion credits the method with explaining the observed brief-stimulus loading effects without maintaining the distinction between the analytical result and its simulation check.

  The inference runs from the time-averaged geometry to a change in the tonic-offset proxy, and from that proxy to a prediction of the direction of loading modulation. The simulations independently check that prediction for the brief-stimulus protocols. The concluding wording compresses those steps into a single attribution to the method, which could be read as directly accounting for the transient response.

- `3.2:P1.S2` — *Both regimes persisted at the weaker forcing amplitudes used to modulate loading (Fig. 4A–C). At the stronger amplitudes, shifts in the time-averaged E/I curves eliminated the active regime under alpha input and the background regime under gamma input (Fig. 4D–F).*

  “Both regimes” asks the reader to recover the background and active regimes before they are named in this paragraph.

  The opener names erasure and activation as outcomes. The weak-forcing sentence requires the reader to infer that the regimes are the active and background solutions, then confirm that reading from the later clause. The names matter at this point because coexistence at weak forcing is the premise for the contrast with regime loss at strong forcing.

- `3.2:P2.S3` — *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)). This proposal distinguishes the two functions by how often beta bursts occur. In our circuit, the comparison varies the amplitude of sinusoidal forcing at the tested alpha frequency. Weaker forcing raised the loading threshold, motivating a conditional prediction of protection in competitive circuits. Stronger forcing erased existing WM content, providing a functional parallel to the proposed clearance.*

  The statement assigns the change in forcing amplitude to the comparison itself.

  The contrast is between a physiological proposal indexed by burst rate and a manipulation of sinusoidal-input amplitude in the model. Making the comparison the actor obscures which quantity was varied in the analysis, just where the paragraph distinguishes the two quantities.

## Discussion Structure

- `3.2:P2.S2 (after 3.2:P2.S1)` — *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*

  The two human findings are placed in an argument about erasure without establishing what each shows about stored content.

  The posterior alpha increase accompanied a change in item relevance, and contralateral stimulation impaired capacity during retention. These are relevant parallels to deprioritization and impaired retention. The model's erasure result has the stronger criterion that activity stays at background after forcing ends. Without an explicit link at the transition into the proposed clearance account, the two human results can read as evidence of that stronger outcome.

- `3.3:P2.S2` — *Memory reactivation generated gamma in the model of [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029). In our circuit, externally applied gamma sustained stimulus-induced activity.*

  The statement assigns gamma generation directly to memory reactivation in Lundqvist et al.'s model.

  The supplied comparison establishes that gamma was generated during reactivation, with synaptic augmentation allowing reactivation. Its relevance is that gamma accompanied reactivation in the earlier model and was supplied as a sustaining input in the present model. Treating reactivation itself as the generator adds a causal attribution that the comparison does not need.

- `3.3:P2.S4–S5` — *Our analysis placed gamma-supported retention alongside gamma-facilitated loading and erasure at the tested alpha frequency within a common harmonic-balance account of E/I mean-rate shifts.*  
  *A physiological test would compare how long item information remains decodable from spiking in matched stimulus trials with and without gamma. In the gamma trials, the input would begin after stimulus offset while activity is still elevated. A separate condition would test whether activity stays at background when the same gamma input is applied without a preceding stimulus.*

  The proposed test follows a synthesis of the E/I mechanism without identifying the conditional-retention prediction as its target.

  The matched trials would ask whether externally supplied gamma extends stimulus-dependent item decodability, and the separate background condition would ask whether that input recruits activity on its own. Those contrasts translate the model's conditional retention result to physiology. They cannot distinguish E/I mean-rate stabilization from the alternative supporting mechanisms just discussed. The earlier statement named the proposed supporting role as the target of the test.

# Files

- Original — [manuscript](../../materials/wm-osc-paper/project/work_notes/plan_4_4_section_3_statements_4.md), [input snapshot](../../work/wm-osc-paper-session-05/discussion-section-3/original.md), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate.json), [snapshot JSON](../../work/wm-osc-paper-session-05/discussion-section-3/input-candidate.json)
- Evaluation 1 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-01-prepared.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v00-statements-e01-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v00-statements-e01-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-general-writing/context.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v00-statements-e01-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v00-statements-e01-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-01-discussion-structure/context.json)
- Revision 1 — [revised text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v01.md), [writer instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-01/assignment.md), [assignment JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-01/writer-assignment.json), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-01/context.json), [sources JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-01/sources.json), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v01.json)
- Evaluation 2 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-02/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-02-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-02-prepared.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v01-statements-e02-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v01-statements-e02-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-02-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-02-general-writing/context.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v01-statements-e02-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v01-statements-e02-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-02-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-02-discussion-structure/context.json)
- Revision 2 — [revised text](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/writer/section-3-statements-v02.md), [writer instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-02/assignment.md), [assignment JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-02/writer-assignment.json), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-02/context.json), [sources JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/writing-02/sources.json), [candidate JSON](../../work/wm-osc-paper-session-05/discussion-section-3/candidate-v02.json)
- Evaluation 3 — [round summary](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-03/author-evaluation.md), [input JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-03-input.json), [prepared JSON](../../work/wm-osc-paper-session-05/discussion-section-3/evaluation-03-prepared.json)
  - General Writing — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v02-statements-e03-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v02-statements-e03-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-03-general-writing/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-03-general-writing/context.json)
  - Discussion Structure — [full review](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v02-statements-e03-review.md), [review JSON](../../work/wm-osc-paper-session-05/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v02-statements-e03-review.json), [evaluator instructions](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-03-discussion-structure/assignment.md), [context JSON](../../work/wm-osc-paper-session-05/discussion-section-3/contexts/evaluation-03-discussion-structure/context.json)
- Task — [task JSON](../../work/wm-osc-paper-session-05/discussion-section-3/task.json), [repair limit JSON](../../work/wm-osc-paper-session-05/discussion-section-3/iteration-policy.json), [writer execution record](../../work/wm-osc-paper-session-05/discussion-section-3/execution.md)
