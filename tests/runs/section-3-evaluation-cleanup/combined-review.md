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

- <a id="evaluation-1-general-writing-f01"></a>[`3.1:P1.S2`](#revision-1-3-1-p1-s2) — *Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

  The comparison leaves the dimension of “closer” and “farther away” implicit, then calls the relevant quantity “additional excitation.”

  The figure establishes the added tonic input needed to reach background-regime loss. The geometry wording also makes a distance in the firing-rate plane plausible. Readers get the name of the control parameter only in the following statement, where they have to infer that it is the same quantity.

- <a id="evaluation-1-general-writing-f02"></a>[`3.1:P1.S3`](#revision-1-3-1-p1-s3) — *We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

  The rationale for the loading-threshold proxy leaves the end of the pulse implicit.

  The statement explains why a large, long pulse can start elevated activity. Its argument also depends on activity remaining active once the pulse ends and the background option returns. Without that step, the explanation leaves the difference between transient forcing and successful WM loading implicit.

- <a id="evaluation-1-general-writing-f03"></a>[`3.1:P2.S5`](#revision-1-3-1-p2-s5) — *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

  “Demonstrated a common mean-rate mechanism for the proposed roles” blurs the result and its functional interpretation.

  The main clause attributes a demonstrated mechanism to encoding and filtering. The model demonstrates opposite changes in loading under gamma and AB. The preceding material supports a physiological analogy and a competitive-circuit hypothesis. The same wording also leaves the basis of “by contrast” unclear because the preceding study established selective loading blockade under theta.

- <a id="evaluation-1-general-writing-f04"></a>[`3.2:P1.S2`](#revision-1-3-2-p1-s2) — *The weaker inputs used to modulate loading preserved both regimes, whereas strong AB eliminated the active regime and strong gamma eliminated the background regime (Fig. 4D–F). These losses resulted from oscillation-induced shifts in the time-averaged E/I curves.*

  The figure citation follows a weak-versus-strong comparison and identifies only the strong-input panels.

  The cited panels document the loss of one regime under strong forcing. The weaker-input coexistence premise has separate figure support and is needed for the paragraph’s distinction between threshold modulation and transitions induced by forcing alone.

- <a id="evaluation-1-general-writing-f05"></a>[`3.2:P2.S3–S5`](#revision-1-3-2-p2-s3) — *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*  
  *Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.*  
  *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

  The paragraph introduces a distinction between high and low physiological beta-burst rates without explaining how it bears on the weaker-versus-stronger model result.

  The intended connection is a functional analogy across two different control quantities. In the cited proposal, the quantity is how often beta bursts occur. In the model, the quantity is the amplitude of oscillatory input. Readers must supply both the correspondence between the proposed functions and the model effects and its quantitative limit.

- <a id="evaluation-1-general-writing-f06"></a>[`3.3:P1.S4`](#revision-1-3-3-p1-s4) — *Simulations confirmed that gamma applied while stimulus-induced activity remained elevated sustained it until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).*

  “While stimulus-induced activity remained elevated” gives the activation condition and leaves the timing relative to stimulus offset open.

  The clause can be read as permitting gamma during stimulation. The demonstration tests whether gamma can sustain already elevated activity after the loading stimulus ends. This distinction matters in a section that has just discussed gamma facilitation during loading.

- <a id="evaluation-1-general-writing-f07"></a>[`3.3:P2.S5`](#revision-1-3-3-p2-s5) — *A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.*

  “Activity starting from background” attaches the starting condition to activity and obscures what is held constant in the proposed test.

  Both arms apply the same gamma input. The preceding result contrasts a circuit with residual stimulus-induced elevation and a circuit starting at background without a preceding stimulus. Defining the two starting conditions explicitly makes the predicted outcome in each arm recoverable from the test statement itself.

## Discussion Structure

- <a id="evaluation-1-discussion-structure-f1"></a>[`3.1:P1.S2–S5`](#revision-1-3-1-p1-s2) — *Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*  
  *We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*  
  *Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*  
  *Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.*

  The tonic-offset estimate and the brief-stimulus evidence are named, but the conclusion leaves the limit of the analytical explanation implicit.

  Calling the offset a proxy helps, yet the paragraph does not say that harmonic balance describes settled responses. The brief-stimulus trials support the direction of the change for the tested protocols. They do not identify a protocol-independent threshold or let the method explain the transient dynamics.

- <a id="evaluation-1-discussion-structure-f2"></a>[`3.1:P2.S3–S5`](#revision-1-3-1-p2-s3) — *The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*  
  *The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.*  
  *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

  The paragraph moves from a competitive-protection hypothesis to a prior theta result and closes by claiming a demonstrated mechanism for encoding and filtering.

  The prior model supplies a functional precedent for blocking new loading while existing activity persists. The present circuit demonstrates opposite effects on loading, and its threshold result motivates the competitive-protection hypothesis. Treating the theta result as a precedent for that hypothesis and then naming filtering as a demonstrated mechanistic target obscures the basis of the comparison and collapses the paragraph's progression from result to possible function.

- <a id="evaluation-1-discussion-structure-f3"></a>[`3.2:P2.S1–S5`](#revision-1-3-2-p2-s1) — *Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.*  
  *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*  
  *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*  
  *Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.*  
  *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

  The physiological comparison leaves its link to the model's amplitude dependence unstated.

  The paragraph gives three different kinds of evidence before moving to computational precedents. The post-trial observations and stimulation effect motivate the erasure comparison, while the burst-rate proposal motivates the analogy to weaker AB impeding loading and stronger AB erasing activity. The proposal varies burst occurrence across task phases and the simulations vary forcing amplitude. Without stating the functional analogy and its limit, the paragraph leaves readers to infer which evidence supports which step and whether the two measures are being equated.

- <a id="evaluation-1-discussion-structure-f4"></a>[`3.2:P2.S4–S5`](#revision-1-3-2-p2-s4) — *Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.*  
  *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

  The mechanistic comparison is left implicit at the close of the paragraph.

  The heading promises that similar erasure effects can arise through different mechanisms. The paragraph names synchronization in an earlier model and then names the common mean-rate mechanism in the present circuit. Its conclusion links the two present AB findings, but leaves the mechanistic comparison resting on juxtaposition. The point of comparison is the different explanation for loss of persistent activity. The network types alone do not supply the distinction.

- <a id="evaluation-1-discussion-structure-f5"></a>[`3.3:P2.S5`](#revision-1-3-3-p2-s5) — *A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.*

  The proposed physiological comparison omits the baseline needed to judge whether gamma sustains stimulus-induced activity.

  Comparing the same gamma input with and without a preceding stimulus could show that the response depends on the starting condition. A stimulus-only comparison is needed to show that gamma prolongs the activity beyond its normal decay. The model makes use of this baseline. The omission narrows what the proposed physiological test could establish.

# Instructions for revision 1

In 3.1:P1, name the tonic offset at the comparison, explain why activity can persist after the pulse ends, and distinguish the settled-response proxy from what the brief loading trials establish. In 3.1:P2, connect the prior theta result to the protection proposal and distinguish the demonstrated loading modulation from possible physiological and competitive functions. In 3.2:P1, give the weak-input premise a matching figure reference. In 3.2:P2, explain the functional analogy while distinguishing physiological beta-burst rate from model forcing amplitude. Make clear how the earlier synchronization mechanism differs from the present model's explanation of erasure. In 3.3:P1, clarify that gamma starts after stimulus offset. In 3.3:P2, state the two starting conditions for the same gamma input and include a stimulus-only comparison for judging whether gamma prolongs activity.

Development level: statements.

May change:

- 3.1:P1 statements 2-5 and 3.1:P2 statements 3-5.
- 3.2:P1 statement 2 and 3.2:P2 statements 3-5.
- 3.3:P1 statement 4 and 3.3:P2 statement 5.

Must stay:

- Retain the existing subsection and paragraph grouping, unassigned labels, numbered statement-plan format, and other statements. Keep the scope and attribution of the scientific claims.

Return the complete Continuous view of Discussion Section 3, including its view heading and all six paragraphs.

# Revision 1

## Continuous view

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1\. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

[2.](#evaluation-1-general-writing-f01) <a id="revision-1-3-1-p1-s2"></a>**Relative to the unforced condition, shifts in the time-averaged E/I curves under gamma reduced the tonic excitatory offset needed to reach the bifurcation at which the background regime disappeared. Shifts under AB increased the offset needed to reach that bifurcation (Fig. 7).**  
   *Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

[3.](#evaluation-1-general-writing-f02) <a id="revision-1-3-1-p1-s3"></a>**Harmonic balance describes settled responses, so we used the tonic offset at which the background regime disappeared as a proxy for the loading threshold. A pulse held above that offset long enough allows activity to settle into the active regime. Activity can persist after the pulse ends because the restored bistable circuit still supports the active regime.**  
   *We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

[4.](#evaluation-1-discussion-structure-f1) **In simulations with brief stimuli, gamma enabled loading by a stimulus that failed on its own, and AB blocked loading by a stimulus that succeeded on its own (Fig. 8).**  
   *Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

[5.](#evaluation-1-discussion-structure-f1) **The brief-stimulus results support the directions of the loading effects inferred from the time-averaged E/I geometry. The threshold for brief stimuli depends on the stimulus protocol.**  
   *Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.*

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1\. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).

2\. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

[3.](#evaluation-1-discussion-structure-f2) <a id="revision-1-3-1-p2-s3"></a>**In the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110), theta input blocked new loading while preserving existing activity. The mechanism underlying this selective theta effect remained unresolved.**  
   *The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*

[4.](#evaluation-1-discussion-structure-f2) **The earlier theta result provides a functional precedent for the proposed protective role of AB. In a competitive circuit, the higher loading threshold produced by AB could protect stored content by preventing a distractor from activating a competing memory population.**  
   *The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.*

[5.](#evaluation-1-general-writing-f03) <a id="revision-1-3-1-p2-s5"></a>**In our circuit, we demonstrated a common mean-rate mechanism by which gamma facilitated loading and AB impeded it. The modeled effects suggest possible roles for gamma in physiological encoding and AB in filtering incoming information.**  
   *In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

### 3.2. Oscillation-induced WM erasure and activation

**3.2:P1 – Strong AB input erases WM content, whereas strong gamma input activates the circuit**

1\. At amplitudes above those used to modulate loading, oscillation-induced mean-rate shifts accounted for WM erasure under AB and activation under gamma in our circuit.

[2.](#evaluation-1-general-writing-f04) <a id="revision-1-3-2-p1-s2"></a>**The weaker inputs used to modulate loading preserved both regimes (Fig. 4A–C). Strong AB eliminated the active regime and strong gamma eliminated the background regime through oscillation-induced shifts in the time-averaged E/I curves (Fig. 4D–F).**  
   *The weaker inputs used to modulate loading preserved both regimes, whereas strong AB eliminated the active regime and strong gamma eliminated the background regime (Fig. 4D–F). These losses resulted from oscillation-induced shifts in the time-averaged E/I curves.*

3\. Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).

4\. After AB ended and bistability was restored, activity remained at background, distinguishing erasure from suppression confined to the forcing interval.

5\. Our method thus distinguished modulation of the additional excitation required for loading from erasure or activation driven by oscillatory input alone.

**3.2:P2 – Similar WM erasure effects can arise through different mechanisms**

<a id="revision-1-3-2-p2-s1"></a>1\. Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.

2\. In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).

[3.](#evaluation-1-general-writing-f05) <a id="revision-1-3-2-p2-s3"></a>**[Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that beta protects stored contents at the lower burst rates observed during retention and clears WM at the higher rates observed after trials. Raising the loading threshold under weaker AB and erasing stored content under stronger AB parallel those proposed functions. The physiological comparison concerns how often beta bursts occur across task phases. In our model, we varied the amplitude of the imposed sinusoidal AB input.**  
   *Beta bursting has been proposed to clear WM at the high burst rates observed after WM trials and to protect stored contents from interference at the lower rates observed during retention ([Schmidt et al., 2019](https://doi.org/10.1523/JNEUROSCI.1163-19.2019)).*

[4.](#evaluation-1-discussion-structure-f4) <a id="revision-1-3-2-p2-s4"></a>**Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). In Schmidt et al.'s model, synchronization of spikes under beta input destabilized persistent activity.**  
   *Earlier models demonstrated WM erasure in mean-driven excitatory networks under alpha input ([Dipoppa and Gutkin, 2013](https://doi.org/10.1073/pnas.1303270110)) or beta input ([Schmidt et al., 2018](https://doi.org/10.1371/journal.pcbi.1006430)). Beta input synchronized spikes and thereby destabilized persistent activity in Schmidt et al.'s model.*

[5.](#evaluation-1-discussion-structure-f4) **In our E/I circuit, weak AB raised the loading threshold through shifts in mean firing rates. Strong AB shifted the mean rates far enough to eliminate the active regime at a bifurcation, producing erasure through the same mechanism.**  
   *In our E/I circuit, we demonstrated a common mean-rate mechanism for raising the loading threshold under weaker AB and erasing existing WM content under stronger AB.*

### 3.3. Gamma-supported WM retention

**3.3:P1 – Gamma sustains stimulus-induced activity in a metastable circuit**

1\. WM retention may depend on continued input when stimulus-induced activity cannot sustain itself.

2\. In a variant of our circuit with reduced tonic input, the background state was the only stable state without oscillatory input, and stimulus-induced activity slowly decayed back to background after stimulus offset (Fig. 6B/D).

3\. Gamma-induced mean-rate shifts extended the bistable range to this tonic-input value, creating a stable active regime while preserving the background regime (Fig. 6A/B).

[4.](#evaluation-1-general-writing-f06) <a id="revision-1-3-3-p1-s4"></a>**In simulations, gamma started after stimulus offset while stimulus-induced activity was still elevated and sustained that activity until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).**  
   *Simulations confirmed that gamma applied while stimulus-induced activity remained elevated sustained it until gamma ended. The same gamma input applied without a preceding stimulus left the circuit in the background regime (Fig. 6E/F).*

5\. Our method thus explained how gamma could sustain stimulus-induced WM activity without activating the circuit from background.

**3.3:P2 – Gamma-associated retention and its possible supporting mechanisms**

1\. Consistent with a role for gamma in retention, primate prefrontal recordings showed gamma bursts during the delay at sites with item-informative spiking ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)), and human recordings showed gamma enhancement during somatosensory retention ([Haegens et al., 2010](https://doi.org/10.1002/hbm.20842)).

2\. Gamma can have different roles in models of retention: in [Lundqvist et al. (2011)](https://doi.org/10.1162/jocn_a_00029), it was generated during memory reactivation, whereas externally applied gamma sustained stimulus-induced activity in our circuit.

3\. Earlier models also demonstrated gamma-supported persistence under external forcing. In the E/I rate model of [Novikov et al. (2021)](https://doi.org/10.3389/fncir.2021.647944), gamma increased mean excitation and stabilized metastable activity; in the excitatory network of [Schmidt et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006430), nonlinear spike synchronization supported persistent activity.

4\. Our analysis placed gamma-supported retention alongside gamma-facilitated loading and AB-induced erasure within a common harmonic-balance account of E/I mean-rate shifts.

[5.](#evaluation-1-discussion-structure-f5) <a id="revision-1-3-3-p2-s5"></a>**A physiological test would apply the same gamma input after stimulus offset while activity is still elevated and from background without a preceding stimulus. The proposed supporting role predicts that activity will stay elevated longer with post-stimulus gamma than with a matched stimulus alone, and that activity will stay at background when gamma starts there.**  
   *A physiological test of the proposed supporting role would compare the effects of the same gamma input on stimulus-induced activity and on activity starting from background, asking whether it sustains the former while leaving the latter at background.*

# Evaluation of revision 1

## General Writing

- `3.1:P1.S4` — *In simulations with brief stimuli, gamma enabled loading by a stimulus that failed on its own, and AB blocked loading by a stimulus that succeeded on its own (Fig. 8).*

  The brief-stimulus results omit when the oscillatory input was applied.

  The contrast with stimulus-only controls establishes the direction of each effect for stimuli presented during forcing. Fig. 8 also tests forcing started after stimulus presentation, when the two inputs did not produce those loading effects. The general protocol qualifier in statement 5 leaves this condition on the simulation result implicit.

- `3.2:P2.S3` — *[Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that beta protects stored contents at the lower burst rates observed during retention and clears WM at the higher rates observed after trials. Raising the loading threshold under weaker AB and erasing stored content under stronger AB parallel those proposed functions. The physiological comparison concerns how often beta bursts occur across task phases. In our model, we varied the amplitude of the imposed sinusoidal AB input.*

  The physiological hypothesis loses its qualification that beta protects against interference.

  The candidate replaces protection from interference with unqualified protection during retention. This blurs the specific parallel with the model, where raising the loading threshold could make it harder for incoming input to interfere with stored contents. The distinction between physiological burst incidence and modeled forcing amplitude is clear.

- `3.3:P2.S5` — *A physiological test would apply the same gamma input after stimulus offset while activity is still elevated and from background without a preceding stimulus. The proposed supporting role predicts that activity will stay elevated longer with post-stimulus gamma than with a matched stimulus alone, and that activity will stay at background when gamma starts there.*

  The two test conditions use different constructions, leaving the second starting condition awkwardly attached to the input application.

  The first phrase specifies the circuit’s activity when gamma begins. In the second, “from background” attaches directly to “apply the same gamma input” and can read as the origin of the input. The following prediction recovers the intended activity comparison, but the description of the test should express both starting conditions directly.

## Discussion Structure

- `3.1:P1.S4–S5` — *In simulations with brief stimuli, gamma enabled loading by a stimulus that failed on its own, and AB blocked loading by a stimulus that succeeded on its own (Fig. 8).*  
  *The brief-stimulus results support the directions of the loading effects inferred from the time-averaged E/I geometry. The threshold for brief stimuli depends on the stimulus protocol.*

  The brief-stimulus result does not identify when the oscillatory input was present relative to the loading stimulus.

  The paragraph limits its threshold claim by stimulus protocol, but the reported facilitation and blockade also depend on the timing of the oscillatory input. The simulations used here as support for the geometry applied the stimulus during forcing. Applying the loading-modulation inputs after stimulus presentation yielded no corresponding switches. This timing matters when the following subsections interpret forcing applied after loading or in the absence of a stimulus.

- `3.2:P1.S2–S4`, `3.2:P2.S3`, `3.2:P2.S5` — *The weaker inputs used to modulate loading preserved both regimes (Fig. 4A–C). Strong AB eliminated the active regime and strong gamma eliminated the background regime through oscillation-induced shifts in the time-averaged E/I curves (Fig. 4D–F).*  
  *Simulations confirmed that AB applied during persistent activity erased the memory and that gamma applied from background activated the circuit without a separate loading stimulus (Fig. 5H/I).*  
  *After AB ended and bistability was restored, activity remained at background, distinguishing erasure from suppression confined to the forcing interval.*  
  *[Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that beta protects stored contents at the lower burst rates observed during retention and clears WM at the higher rates observed after trials. Raising the loading threshold under weaker AB and erasing stored content under stronger AB parallel those proposed functions. The physiological comparison concerns how often beta bursts occur across task phases. In our model, we varied the amplitude of the imposed sinusoidal AB input.*  
  *In our E/I circuit, weak AB raised the loading threshold through shifts in mean firing rates. Strong AB shifted the mean rates far enough to eliminate the active regime at a bifurcation, producing erasure through the same mechanism.*

  The reported strong-AB simulation does not identify the specific AB-band input illustrated in the cited panels.

  The cited erasure case is a strong alpha input at a selected frequency and amplitude. In the model discussion, AB is an established name for the grouped bands. At the point where the model case is compared with a proposal about physiological beta, the specific alpha example is needed to locate the analogy. The comparison distinguishes amplitude from burst rate but otherwise leaves the scope of the frequency evidence implicit.

- `3.2:P2.S1–S3` — *Consistent with AB-induced erasure in our model, beta burst rates in primate prefrontal cortex increased after WM trials while item information in spiking declined ([Lundqvist et al., 2018](https://doi.org/10.1038/s41467-017-02791-8)). In the post-trial period, the rate of beta bursts was higher and the rate of gamma bursts was lower at sites whose spiking had carried item information than at non-informative sites.*  
  *In humans, posterior alpha power increased over regions corresponding to a WM item once that item was no longer needed ([de Vries et al., 2018](https://doi.org/10.1093/cercor/bhy223)). During retention, alpha-frequency transcranial magnetic stimulation reduced WM capacity when applied over posterior parietal cortex contralateral to the memorized items ([Sauseng et al., 2009](https://doi.org/10.1016/j.cub.2009.08.062)).*  
  *[Schmidt et al. (2019)](https://doi.org/10.1523/JNEUROSCI.1163-19.2019) proposed that beta protects stored contents at the lower burst rates observed during retention and clears WM at the higher rates observed after trials. Raising the loading threshold under weaker AB and erasing stored content under stronger AB parallel those proposed functions. The physiological comparison concerns how often beta bursts occur across task phases. In our model, we varied the amplitude of the imposed sinusoidal AB input.*

  The human evidence is listed under the erasure comparison without explaining what part of the comparison it supports.

  Alpha enhancement when an item could be dropped and a capacity reduction after alpha-frequency stimulation speak to de-prioritization or impairment of retention. The candidate reports these outcomes accurately, but the paragraph moves to the beta clearance hypothesis without connecting them to the model's stronger criterion of persistent loss after forcing. This leaves the physiological paragraph without a clear distinction between evidence relevant to disengagement or impairment and the modeled erasure it is meant to contextualize.

# Files

- [Replay summary](README.md) · [Original request](request.md)
- Reviewed texts · [Original snapshot](workspace/discussion-section-3/original.md) · [Revision 1](workspace/discussion-section-3/outputs/writer/section-3-statements-v01.md)
- Round 1 on the original · [Combined evaluator report](workspace/discussion-section-3/evaluation-01/author-evaluation.md) · [Input JSON](workspace/discussion-section-3/evaluation-01-input.json) · [Prepared JSON](workspace/discussion-section-3/evaluation-01-prepared.json) · [Dispatch JSON](workspace/discussion-section-3/evaluation-01/dispatch.json)
- Round 1 General Writing · [Full review](workspace/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v00-statements-e01-review.md) · [Review JSON](workspace/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v00-statements-e01-review.json) · [Assignment](workspace/discussion-section-3/contexts/evaluation-01-general-writing/assignment.md) · [Context JSON](workspace/discussion-section-3/contexts/evaluation-01-general-writing/context.json)
- Round 1 Discussion Structure · [Full review](workspace/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v00-statements-e01-review.md) · [Review JSON](workspace/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v00-statements-e01-review.json) · [Assignment](workspace/discussion-section-3/contexts/evaluation-01-discussion-structure/assignment.md) · [Context JSON](workspace/discussion-section-3/contexts/evaluation-01-discussion-structure/context.json)
- Round 2 on revision 1 · [Combined evaluator report](workspace/discussion-section-3/evaluation-02/author-evaluation.md) · [Input JSON](workspace/discussion-section-3/evaluation-02-input.json) · [Prepared JSON](workspace/discussion-section-3/evaluation-02-prepared.json) · [Dispatch JSON](workspace/discussion-section-3/evaluation-02/dispatch.json)
- Round 2 General Writing · [Full review](workspace/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v01-statements-e02-review.md) · [Review JSON](workspace/discussion-section-3/outputs/evaluators/general-writing/discussion-section-3-v01-statements-e02-review.json) · [Assignment](workspace/discussion-section-3/contexts/evaluation-02-general-writing/assignment.md) · [Context JSON](workspace/discussion-section-3/contexts/evaluation-02-general-writing/context.json)
- Round 2 Discussion Structure · [Full review](workspace/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v01-statements-e02-review.md) · [Review JSON](workspace/discussion-section-3/outputs/evaluators/discussion-structure/discussion-section-3-v01-statements-e02-review.json) · [Assignment](workspace/discussion-section-3/contexts/evaluation-02-discussion-structure/assignment.md) · [Context JSON](workspace/discussion-section-3/contexts/evaluation-02-discussion-structure/context.json)
- Revision 1 writer · [Assignment](workspace/discussion-section-3/contexts/writing-01/assignment.md) · [Assignment JSON](workspace/discussion-section-3/contexts/writing-01/writer-assignment.json) · [Context JSON](workspace/discussion-section-3/contexts/writing-01/context.json) · [Dispatch JSON](workspace/discussion-section-3/contexts/writing-01/dispatch.json) · [Writer report](workspace/discussion-section-3/contexts/writing-01/completion.md) · [Repair record](workspace/discussion-section-3/execution.md)
- Test records · [Task JSON](workspace/discussion-section-3/task.json) · [Iteration policy JSON](workspace/discussion-section-3/iteration-policy.json) · [Original candidate JSON](workspace/discussion-section-3/candidate-v00.json) · [Revised candidate JSON](workspace/discussion-section-3/candidate-v01.json)
