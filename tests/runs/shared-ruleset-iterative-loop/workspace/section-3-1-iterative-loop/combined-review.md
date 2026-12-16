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

### Flow and expression findings for v00

<a id="v00-f01"></a>

[`3.1:P1 statement 3, line 23`](#v01-p1-s3) *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

The proxy justification ends at “a sufficiently long pulse above that offset could initiate persistent activity.”

Eliminating the background regime can explain activation during the pulse. The rationale for treating this offset as a loading proxy also depends on reaching the active regime during the pulse and on activity being able to persist when the pulse ends and bistability returns.

<a id="v00-f02"></a>

[`3.1:P1 statements 3–4, lines 23–24`](#v01-p1-s4) *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

*4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

“Simulations with brief stimuli confirmed” makes the newly introduced test the subject and leaves its relation to the long-pulse estimate implicit.

The preceding statement explains a proxy based on settled responses to sustained input. The next step asks whether the predicted directions of loading modulation carry over to brief stimuli. The current order and wording leave the reader to supply that link and distinguish the test of effect direction from a test of the estimated threshold.

<a id="v00-f03"></a>

[`3.1:P2 statement 3, line 31`](#v01-p2-s3) *3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*

“Could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population” leaves the effect of activating that competing population implicit.

The higher threshold addresses distractor recruitment. The protection inference also depends on the conditional premise that, in the proposed competitive circuit, recruitment of a distractor population could disrupt the population carrying the existing memory.

<a id="v00-f04"></a>

[`3.1:P2 statements 4–5, lines 32–33`](#v01-p2-s5) *4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.*

*5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

“By contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information” jumps from the earlier model's selective blockade to the broader encoding and filtering roles.

The comparison turns on the earlier model leaving the theta blockade mechanism unresolved and the present model explaining opposite loading effects through mean-rate shifts. The sentence attaches the demonstration directly to encoding and filtering, leaving the directional loading effects implicit as the link to those proposed functions.

### Writer directions for v01

In P1 S3, explain why the sustained-input offset works as a loading proxy by including settlement into the active regime during the pulse and possible persistence after offset as bistability returns. In P1 S4, carry forward the predicted directions of modulation and state that the brief-stimulus simulations tested those directions under the tested protocols. In P2 S3, make explicit how recruitment of a competing population could interfere with the one maintaining the memory, keeping the protection claim hypothetical. In P2 S5, connect the contrast with the prior theta model to the opposite loading effects explained by mean-rate shifts in the present circuit, then frame encoding and filtering as proposed functions.

P1 S3 and S4, and P2 S3 and S5.

Keep the section heading and paragraph labels, the two paragraph groupings, and statement level. Preserve the wording of statements outside the listed passages. Work only in the Continuous view.

## v01

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).

<a id="v01-p1-s3"></a>

**[3.](#v00-f01) We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.**  
*3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy, since a sufficiently long pulse above that offset could initiate persistent activity.*

<a id="v01-p1-s4"></a>

**[4.](#v00-f02) The proxy therefore predicted that gamma would facilitate loading and AB would impede it. Simulations with brief stimuli tested and supported both predictions under the protocols shown in Fig. 8.**  
*4. Simulations with brief stimuli confirmed that gamma facilitated loading and AB impeded it (Fig. 8).*

5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).

2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

<a id="v01-p2-s3"></a>

**[3.](#v00-f03) In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.**  
*3. The higher loading threshold produced by AB in our model could protect stored content from distractor interference in a competitive circuit by preventing distractors from activating another memory population.*

4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.

<a id="v01-p2-s5"></a>

**[5.](#v00-f04) In our circuit, by contrast, oscillation-induced mean-rate shifts explained why gamma facilitated loading and AB impeded it. These opposite effects suggest that gamma could facilitate WM encoding and AB could help filter incoming information.**  
*5. In our circuit, by contrast, we demonstrated a common mean-rate mechanism for the proposed roles of gamma in WM encoding and AB in filtering incoming information.*

### Flow and expression findings for v01

<a id="v01-f1"></a>

[`3.1:P1, statement 4, second sentence (line 8)`](#v02-p1-s4) *4. The proxy therefore predicted that gamma would facilitate loading and AB would impede it. Simulations with brief stimuli tested and supported both predictions under the protocols shown in Fig. 8.*

“Simulations with brief stimuli tested and supported both predictions under the protocols shown in Fig. 8.”

The newly introduced simulations occupy the subject position immediately after the two predictions. The sentence then reports aggregate support. The reader has to turn to the figure to see what happened in the brief-stimulus comparison that supports each prediction, even though the preceding steps already establish what the geometry predicts. The matched-control outcomes are the empirical premise for treating both predicted directions as demonstrated in statement 5.

<a id="v01-f2"></a>

[`3.1:P2, statement 1 (line 13)`](#v02-p2-s1) *1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

“Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding.”

The opening modifier signals why the evidence belongs here, but the main clause makes the newly introduced recordings its subject. The immediately preceding synthesis has established the opposing gamma and AB effects on loading, so the comparison can carry the reader from those effects into the encoding evidence more directly. The empirical finding remains an association.

### Writer directions for v02

In P1 S4, carry the threshold predictions directly into the evidence and state the two brief-stimulus outcomes against their respective unforced controls. Preserve the weak and strong stimulus distinction, identify alpha as the tested AB forcing, and keep the result bounded to the Fig. 8 protocols. In P2 S1, make the modeled gamma/AB loading contrast the point of departure for the primate encoding comparison. Preserve the observed gamma increase and beta decrease during encoding and present the comparison as an association.

P1 S4 and P2 S1.

Keep the section heading and paragraph labels, the two paragraph groupings, and statement level. Preserve the wording of statements outside the listed passages. Work only in the Continuous view.

## v02

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).

3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.

<a id="v02-p1-s4"></a>

**[4.](#v01-f1) In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.**  
*4. The proxy therefore predicted that gamma would facilitate loading and AB would impede it. Simulations with brief stimuli tested and supported both predictions under the protocols shown in Fig. 8.*

5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

<a id="v02-p2-s1"></a>

**[1.](#v01-f2) The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).**  
*1. Consistent with the modeled frequency dependence of loading, primate prefrontal recordings showed increased gamma and reduced beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

3. In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.

4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.

5. In our circuit, by contrast, oscillation-induced mean-rate shifts explained why gamma facilitated loading and AB impeded it. These opposite effects suggest that gamma could facilitate WM encoding and AB could help filter incoming information.

### Flow and expression findings for v02

<a id="v02-f1"></a>

[`P1 statement 2, line 6, second sentence`](#v03-p1-s2) *2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

“These shifts in the time-averaged E/I curves” refers back to a sentence about shifts in proximity to a bifurcation.

The preceding sentence describes the circuit as closer to or farther from regime loss. The demonstrative presents the underlying movements of the curves as if they had just been described. This makes the change in curve geometry and the resulting change in proximity harder to distinguish.

<a id="v02-f2"></a>

[`P2 statement 1, line 13`](#v03-p2-s1) *1. The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

“With gamma facilitating loading and AB impeding it” repeats the immediately preceding result.

The opening already names the opposite model effects and P1 closes by identifying their directions. Repeating them delays the new primate evidence without resolving ambiguity about the comparison.

<a id="v02-f3"></a>

[`P1 statements 3–4, lines 7–8`](#v03-p1-s4) *3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.*

*4. In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.*

“As predicted from the lower threshold” and “as predicted from the higher threshold” omit the premise connecting the tonic-offset proxy to the brief-stimulus predictions.

The rationale establishes how a sufficiently long pulse can load the circuit. The next step requires the expectation that the qualitative effects observed through that proxy also apply to brief loading stimuli. Calling the predictor a threshold without naming that relationship leaves the reader to infer whether the proxy gives a finite-stimulus threshold or only its expected direction of modulation.

### Writer directions for v03

In P1 S2, make clear that the mean-rate shifts change the time-averaged E/I curves and thereby change proximity to loss of the background regime. Preserve the comparison with the unforced condition and both effects on the excitation required for activation. In P1 S4, state explicitly that the tonic-offset proxy predicts the direction of modulation for brief stimuli, then retain both Fig. 8 outcomes and their unforced controls. In P2 S1, use the modeled loading contrast to lead into the primate encoding association without restating the two directions already given at the end of P1.

P1 S2 and S4, and P2 S1.

Keep the section heading and paragraph labels, the two paragraph groupings, and statement level. Preserve the wording of statements outside the listed passages. Work only in the Continuous view.

## v03

### 3.1. Frequency-dependent modulation of the WM loading threshold

**3.1:P1 – Gamma lowers the WM loading threshold, whereas AB raises it**

1. In our circuit, oscillation-induced mean-rate shifts provided a mechanism for frequency-dependent control of WM loading.

<a id="v03-p1-s2"></a>

**[2.](#v02-f1) The mean-rate shifts changed the time-averaged E/I curves and thereby altered how close the circuit was to the bifurcation at which increasing tonic excitation eliminates the background regime. Relative to the unforced condition, gamma brought the circuit closer to this bifurcation, reducing the additional excitation required for activation, whereas AB moved it farther away, increasing the excitation required (Fig. 7).**  
*2. Relative to the unforced condition, gamma brought the circuit closer to the bifurcation at which the background regime was lost, whereas AB moved it farther away. These shifts in the time-averaged E/I curves reduced the additional excitation required for activation under gamma and increased it under AB (Fig. 7).*

3. We used the tonic offset needed to eliminate the background regime as a loading-threshold proxy. A pulse above that offset removes the background regime and, if sustained long enough, allows activity to settle into the active regime. Activity can then persist after pulse offset restores bistability.

<a id="v03-p1-s4"></a>

**[4.](#v02-f3) The tonic-offset proxy predicted that gamma would facilitate loading of brief stimuli and AB would impede it. In the simulations with brief stimuli (Fig. 8), gamma enabled loading of a weak stimulus that failed to load without forcing, and alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing.**  
*4. In the brief-stimulus protocols of Fig. 8, gamma enabled loading of a weak stimulus that failed to load without forcing, as predicted from the lower threshold. Alpha, the tested AB forcing, blocked loading of a strong stimulus that loaded without forcing, as predicted from the higher threshold.*

5. Our method thus explained gamma-facilitated and AB-impeded loading through oscillation-induced shifts in the time-averaged E/I geometry.

**3.1:P2 – Loading-threshold modulation as a possible mechanism for WM gating and protection**

<a id="v03-p2-s1"></a>

**[1.](#v02-f2) Consistent with the gamma–AB contrast in modeled loading, primate prefrontal recordings showed increased gamma and decreased beta during encoding ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).**  
*1. The opposite loading effects in our model, with gamma facilitating loading and AB impeding it, are consistent with the increase in gamma and decrease in beta associated with encoding in primate prefrontal recordings ([Lundqvist et al., 2016](https://doi.org/10.1016/j.neuron.2016.02.028)).*

2. In humans, gamma was likewise associated with instructed encoding ([Mainy et al., 2007](https://doi.org/10.1002/hbm.20264)), whereas alpha activity was associated with protection against anticipated distraction ([Bonnefond and Jensen, 2012](https://pubmed.ncbi.nlm.nih.gov/23041197/)) and alpha/beta bursts were associated with reduced processing of incoming stimuli ([Liljefors et al., 2024](https://doi.org/10.1038/s41467-024-53257-7)).

3. In a competitive circuit, the higher loading threshold under AB could protect stored content by making it harder for a distractor to recruit a competing memory population. If recruited, that population could disrupt the persistent activity of the population maintaining the memory.

4. The proposed protection under AB has a functional precedent in the WM model of [Dipoppa and Gutkin (2013)](https://doi.org/10.1073/pnas.1303270110): theta input blocked new loading while preserving existing activity, but the mechanism of the theta effect was not established.

5. In our circuit, by contrast, oscillation-induced mean-rate shifts explained why gamma facilitated loading and AB impeded it. These opposite effects suggest that gamma could facilitate WM encoding and AB could help filter incoming information.

### Flow and expression findings for v03

The completed review identified no required repairs.

## Stop reason

The final independent evaluation found v03 satisfactory, with all four groups scoring 2/2 and no open findings. The run used all three authorized repairs and returns v03 for author review.

## Run records

- [Original v00 excerpt](input.md)
- [Task](task.json)
- [Writer execution](execution.md)
- [Iteration policy](iteration-policy.json)
- [Evaluation 1 assignment](contexts/evaluation-01-flow-and-expression/assignment.md)
- [Evaluation 1 prepared record](evaluation-01-prepared.json)
- [Full review of v00](outputs/evaluators/flow-and-expression/v00-statements-e01-review.md)
- [Manuscript v01](outputs/writer/section-3-1-statements-v01.md)
- [Writer assignment 1](contexts/writer-01/assignment.md)
- [Candidate v01](candidate-v01.json)
- [Evaluation 2 assignment](contexts/evaluation-02-flow-and-expression/assignment.md)
- [Evaluation 2 prepared record](evaluation-02-prepared.json)
- [Full review of v01](outputs/evaluators/flow-and-expression/v01-statements-e02-review.md)
- [Manuscript v02](outputs/writer/section-3-1-statements-v02.md)
- [Writer assignment 2](contexts/writer-02/assignment.md)
- [Candidate v02](candidate-v02.json)
- [Evaluation 3 assignment](contexts/evaluation-03-flow-and-expression/assignment.md)
- [Evaluation 3 prepared record](evaluation-03-prepared.json)
- [Full review of v02](outputs/evaluators/flow-and-expression/v02-statements-e03-review.md)
- [Manuscript v03](outputs/writer/section-3-1-statements-v03.md)
- [Writer assignment 3](contexts/writer-03/assignment.md)
- [Candidate v03](candidate-v03.json)
- [Evaluation 4 assignment](contexts/evaluation-04-flow-and-expression/assignment.md)
- [Evaluation 4 prepared record](evaluation-04-prepared.json)
- [Full review of v03](outputs/evaluators/flow-and-expression/v03-statements-e04-review.md)
