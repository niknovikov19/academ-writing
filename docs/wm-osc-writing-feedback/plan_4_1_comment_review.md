# Plan 4 Comment Review and Revision Backbone

Source reviewed: `work_notes/Plan_4_1.docx`

Review date: 2026-09-12

Status: working record for the next detailed plan revision. The replies below preserve the review of every Word comment and incorporate the follow-up decisions made after that review.

## Accepted follow-up decisions

1. The E/I input-allocation result can be assumed to appear in the Supplementary Information, but it should receive little emphasis in the main text.

2. The generality claim needs three levels. Frequency-dependent rate shifts, including excitation or inhibition of a single state, should be presented as a fairly generic phenomenon that occurs over a broad parameter range. State dependence is expected because the states differ in their operating points, population gains, and, with STP, effective weights. By contrast, reproducing the full set of reported WM effects with one parameter set required fine-tuning. Parameter sweeps may be added to the Supplementary Information, but they are not yet a commitment.

3. “Fidelity” is retained as a model-level and WM-function-level term. In this model it is defined directly as the difference between the mean excitatory rates of the active and background states. This identification is not self-evident and must be explained explicitly. It becomes fully functional when the background state is interpreted as a non-active population coexisting with an active population, which may be supported by a future two-population analysis. “Robustness” should remain an interpretation-level term only. The present model directly measures the sensitivity of the background state to loading, not resistance of an existing memory to distractor-driven replacement. The latter would require competing populations and lateral inhibition, which are outside the paper’s scope. A parallel term for the ease or difficulty of loading remains to be chosen.

4. The reference to “beta” in Comment 24 was intended to mean gamma.

5. The experimental literature in the fidelity section should be organized by proximity to the modeled evidence, not by species.

6. In the beta-stabilization context, Schmidt should either be described as “suggesting” the interpretation or omitted. The paper should not say that Schmidt directly “shows” it.

## Comment-by-comment review

### C0

> Is it about our results?

Yes. The opening should be explicitly scoped to this paper’s results rather than written as a general fact. A suitable formulation is: “In the circuits analyzed here, changing the frequency of the same periodic input reversed its mean-rate effect; in the WM model, the current state further altered that effect.”

Proceed by making the empirical subject of the first sentence unambiguous and reserving broader generalization for the later mechanistic discussion.

### C1

> “HB connects” – unclear modality. Periodic resp and avg consequences are effects (inherently connected), HB is just our method that helps finding both together.

Agreed. Harmonic balance does not create the connection between oscillatory responses and their average consequences. It provides a single calculation in which both can be estimated. A more accurate formulation is: “HB jointly estimates the oscillatory harmonics and the zero-frequency component, allowing the entrained response and its mean shift to be analyzed within the same solution.”

Proceed by describing HB as an analytical method, not as the physical cause of the relation.

### C2

> Choose tense

Use present tense for figures, results, and interpretations: “Figure 1 shows,” “the input raises,” and “the response depends.” Use past tense for actions and choices: “we selected,” “we simulated,” and “we tuned.” In the flagged sentence, keep “shows.”

### C3

> Not among main figs/results, but we can put it to Supplementary.

The result is useful because it shows that the sign and magnitude of the mean shift depend on how the oscillatory input is distributed across E and I populations, but it is not central enough for the main result sequence.

Decision: assume that this result will appear in the Supplementary Information. Mention it only briefly in the main text, if needed to qualify the mechanism. Do not restore the deleted analytic decomposition merely to support this point.

### C4

> This P2 is now only about comp/theory. Should be properly formulated. Also, what should we do with experimental support?

Agreed. The paragraph should have a clearly defined theory-positioning role. It should distinguish direct precedents for oscillation-induced mean-rate shifts from related network studies of phase locking, synchrony, or gating, and then state the specific gap addressed here.

Experimental support should not be forced into this theory paragraph. It can be introduced later, close to the corresponding WM claims in Sections 3.2, 4, and 5. This keeps theoretical novelty and experimental relevance distinct.

### C5

> Lindner and Franzen are exceptions because they build a theory of osc-infuced mean shoft, but for now - they did it for E pops only.

This is an important correction. Lindner and Franzen should be named as direct theoretical precedents for oscillation-induced mean shifts, with the limitation that their analysis concerns excitatory populations. The current language that previous theory “usually” addresses only locking, synchrony, or gating obscures these exceptions.

Proceed by stating the direct precedent first and then contrasting it with the present recurrent E/I analysis.

### C6

> Let’s decide it

Decision: omit the optional alpha-rectification example from this paragraph. The paragraph does not need an artificial alpha/gamma symmetry, and the example would distract from its main theoretical function.

### C7

> Novikov and Gutkin, 2020 about NMDA should be included

Agreed. Include Novikov and Gutkin (2020) in the early theory paragraph as a direct precedent involving recurrent E/I circuitry and synaptic nonlinearities, rather than mentioning it only in a later WM context. The relevant published paper is [Novikov and Gutkin, 2020](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.101.052408).

Proceed by distinguishing this paper from the authors’ separate preprint or WM-focused work so that each citation supports the exact claim attached to it.

### C8

> “HB links..” – unclear, see above

Agreed for the same reason as C1. Replace causal “links” language with a description of what the method quantifies. A suitable subsection title is: “Harmonic balance quantifies oscillatory responses and time-averaged forced states.”

### C9

> I don’t understand this statement. What consequences? What does tractable mean?

The statement is too vague. The intended consequences are displacement of the time-averaged states, changes in the intervening unstable threshold, and, at stronger forcing, loss of a state. “Tractable” does not identify what is actually calculated.

Proceed by naming those outputs directly. The heading and topic sentence should state that HB estimates forced-state positions and their changes, not merely that it makes consequences “tractable.”

### C10

> Are we describing the bistable case in 2.2:P1 or later?

Mention bistability briefly in Section 2.2 as the bridge from the method to the WM application, but leave detailed interpretation for the later WM sections. One sentence can explain that intersections of the E and I response curves locate the background, unstable, and active forced regimes.

This early mention gives the reader the necessary map without pre-empting the functional results.

### C11

> Do we mention WM in this parag enough to link Figs 3-4?

Not quite. Add one explicit bridge sentence explaining that the same HB construction will be applied to the background, unstable, and active states of the bistable WM circuit in Figures 3 and 4. One sentence is enough; the paragraph should remain methodological.

### C12

> Sections 4 and 5 are about functional WM consequences of state-dependent osc effects. 3 is about the effects themselves. 5 naturally follows from 3, but 4 doesn’t have such low-level pair.

The asymmetry is real, but it does not require moving all of Section 4 into Section 3. Section 3 can remain about stable-state entrainment and mean-rate shifts. Section 4.1 can then introduce the missing low-level basis for access and switching: movement of the unstable threshold and the boundaries at which states disappear.

Proceed by making the transition from Section 3 explicit. It should announce two downstream consequences of state-dependent rate shifts: altered transition geometry and altered active-background separation.

### C13

> And rate shifts

Agreed. Rename the section to “WM state determines oscillatory entrainment and mean-rate shifts.” Both effects are central and neither should be implied only indirectly.

### C14

> Maybe the WM model deserves at least a brief mentioning? Particularly, Tchumachenko is interesting, because they’ve shown possibility of a WM model with concave gains. We did even better by including STP (also well-known in WM models).

Include a compact model reminder at the start of Section 3: persistent activity is represented as bistability in a recurrent E/I circuit, and E-to-E short-term plasticity supports a broad bistable regime with the chosen rectified power-law gain. Tchumatchenko and colleagues are relevant because they demonstrate bistable persistent activity in supralinear E/I networks; see [the published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC5879648/).

Avoid saying that the present model “did better.” State the additional ingredient and its function neutrally. Detailed justification of every component belongs elsewhere.

### C15

> In our model, with our params

Agreed. Scope the statement to the analyzed regime: “For the parameter regime studied, the active state showed larger E and I response amplitudes and a pronounced gamma resonance.” This avoids presenting a parameter-dependent result as universal.

### C16

> But we show effects of weak input involving the bkg state

Agreed. “Comparatively insensitive” is too strong. Weak forcing produces a smaller response in the background state, not an absence of response: alpha/beta causes little mean-rate change, whereas gamma produces a smaller positive shift than in the active state.

Proceed by describing this quantitative asymmetry directly and reserving strong-gamma transitions for the later switching section.

### C17

> Sidenote: 8.3:P4 is a good conceptual synthesis of several studies. Worth including somewhere.

Agreed. Reuse the conceptual synthesis, but not necessarily its existing wording, in the revised mechanistic paragraph of Section 3.1. It can connect operating point, gain, recurrent E/I interactions, and STP to the state-dependent response. Reserve erasure-specific outcomes for Section 4.3.

### C18

> Don’t fully understand why P2 is needed, what it adds to P1. Or is it a step from our results to modeling refs? If yes, the core messages should be formulated better.

P2 is useful only if it has a distinct job. P1 should report the state-dependent response. P2 should explain why the states differ, distinguish resonance from the joint E/I mechanism that produces the mean shift, and position that explanation relative to previous modeling.

Proceed by giving P2 a clear topic sentence that states this explanatory role. If it merely restates P1 with citations, merge or delete it.

### C19

> Agree. But talking about a single state, we found osc-dependent shift (and even the sign reversal) to be quite typical. And the state-dependent resonance should be a generic phenomenon (different mean rate, different pop gain, with STP – different weights)

Agreed, with an explicit separation of claim levels. Frequency-dependent mean-rate shifts, including sign reversals within a single state, should be conveyed as fairly generic and present over a broad parameter range. State dependence is expected when states have different mean rates, population gains, and effective synaptic weights under STP. The exact combined pattern used to explain all reported WM effects with the same parameter set required fine-tuning.

Proceed by placing these three claims in separate sentences so that the tuning caveat does not undercut the broader mechanism. A Supplementary parameter sweep could document the broad single-state phenomenon, but the paper should not depend on a sweep that has not yet been committed to.

### C20

> Suggested text is about discussing our choice of WM model. It splits into many statements: we tuned for bistability for this reason, we used STP for that reason etc.. The core msg in the current formulation is good and important, but it doesn’t click well with nested component justification.

Agreed. Do not combine component-by-component model justification with the claim about the selected response regime. Put the compact model reminder at the beginning of Section 3. Keep Section 3.2 focused on the tuning decision and its inferential consequence: the model demonstrates sufficiency and unification, not inevitable emergence of the full WM pattern.

### C21

> How it is related here? WM=bistability is a core fact. If mentioning – very briefly and as early as possible.

Agreed. Introduce WM as bistability at the beginning of the WM branch, ideally in the first paragraph of Section 3, and remove it from the later list of caveats or model components. It is structural context, not a late qualification.

### C22

> What does it mean?

The wording is opaque. The intended point is that experimental WM findings motivate the functional alpha/beta–gamma contrast selected for the model; it does not mean that alpha and beta are physiologically interchangeable.

A clearer heading is: “Experimental WM findings motivate the functional alpha/beta–gamma contrast used in the model.” The text should say what shared proposed function justifies grouping alpha and beta in this context.

### C23

> I don’t understand why this section belongs to this placement. In particular, how does it connect to 3.1:P1, 3.1, and 4? I agree that before going to functional sections, we should overview AB/gamma effects in WM and explain our tuning choice. But it needs clear and precise framing.

The placement is defensible after the state-dependent result and before the functional sections, but only if the section is reframed as an interpretive hinge. It should explain what the selected response regime establishes, how closely the alpha/beta and gamma directions track experimental WM observations, and why the regime was chosen before the paper turns to loading, switching, and fidelity.

Rename it “What the selected response regime establishes and why it was chosen.” End it with a forward link to the functional consequences in Sections 4 and 5.

### C24

> We should define “robustness”. Now two meanings mix: robustness of a state (proximity to threshold; effect level) and robustness of WM retention (how easily WM content can be erased/replace; functional level). From the latter, we explicitly test only loading (assuming that an object is in WM, alpha state makes loading of another object/distractor harder).
>
> But Fig. 4A encapsulates a larger story – technically, it says that bistability requires stronger tonic input under alpha and weaker – under beta. But the meaning of it should be accurately explained.

This is the key terminology problem. The second occurrence of “beta” was intended to mean gamma.

Separate the directly measured quantities from their possible WM interpretations:

- Figure 4A directly describes how oscillations shift the tonic-drive interval supporting bistability and the locations of state-loss boundaries.
- The loading analysis directly measures the oscillation-dependent critical stimulus or input needed to leave the background state.
- Strong alpha/beta can erase the active state in the single-module model.
- The paper does not directly test distractor-driven replacement of an existing memory by another population. That would require competing populations and lateral inhibition.

“Robustness” should therefore be retained only as an interpretation-level term, with explicit qualifications, and should not label the directly measured background-state loading effect. The plan should instead use a term about loading itself. Current candidates are “loading accessibility,” “ease of loading,” “loading threshold,” or, when describing the opposite direction, “resistance to loading.” “Loading threshold” is the least interpretive and the safest default until a more functional parallel term is chosen.

### C25

> Why we mention phase plane only now?

The phase-plane construction should already be introduced in Section 2.2 and then used in Section 4.1. The problem is not the timing of the method but the current paragraph label. Rename the paragraph “Oscillation-induced threshold shifts predict and control stimulus loading.”

### C26

> Is it ok not to include modeling refs? Even if WM models don’t show enough osc control of loading (although, Dipoppa’s theta does), there are numerous non-WM theoretical papers about osc gating (Akam/Kulmann, Kopell, Borgers etc..)

The modeling literature should be represented compactly. Cite Dipoppa’s theta-dependent loading result as the closest WM precedent in the loading paragraph. Add a short connection to broader oscillatory-gating theories such as Akam and Kullmann or Börgers and Kopell. The fuller comparison among theoretical mechanisms belongs in the earlier theory-positioning section.

### C27

> We should decide the level at which we formulate the headings – dynamical-system properties or WM functions (I’d prefer the latter when possible)

Agreed. Use WM-function headings when the modeled quantity and its functional identification are direct enough; use dynamical-system language where the functional interpretation requires an unmodeled mechanism.

“Fidelity” can appear in headings because it is defined and measured as active–background mean E-rate separation, provided the identification is explained explicitly. “Robustness” should not appear as a parallel direct outcome because competitive distractor resistance is not modeled. For the other side of the contrast, use “loading threshold” or another explicitly loading-centered term until the terminology is settled.

### C28

> What’s justification for this?

The strong-gamma result is directly supported by the reported model behavior in Figure 4F and Figure 5I. It should be retained as an amplitude-dependent transition caused by loss of the background state. Describe it precisely as a “spontaneous transition to the active regime in the single-module model,” not as meaningful WM loading or as a general biological claim.

### C29

> Do they really show it?

Not directly. Schmidt et al. (2019) discuss an interpretation in which intermediate-delay beta may protect WM contents and late strong beta may clear them, but they do not provide a controlled causal demonstration of beta-amplitude-dependent stabilization. The paper can say that they “suggested” or “proposed” this interpretation, or it can omit Schmidt from the beta-stabilization sentence. It should not say that they “showed” it. For source checking, see [Schmidt et al. 2019](https://eprints.whiterose.ac.uk/149578/1/Schmidt_JNeuro_Beta.pdf).

Also keep distinct the related Schmidt et al. (2018) model, which directly addresses beta-mediated clearance and gamma-mediated stabilization rather than weak-beta protection; see [Schmidt et al. 2018](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1006430).

### C30

> Maybe ok, but Section 4 made this split by bands, not species

Agreed. Organizing the fidelity evidence by species would not match the conceptual structure and would foreground a distinction that is not doing explanatory work. Organize it by evidence proximity:

1. Direct evidence relating oscillations to informative WM spiking or active neural representations.
2. Complementary evidence from content decoding, precision, and behavior.

Within each group, species can be identified as study context without becoming the organizing principle.

### C31

> What is branches?

“Branches” is vague and should be removed. The intended synthesis is that the same oscillatory manipulation changes both active–background separation and the input needed to load the background state.

A provisional heading is: “Oscillations couple WM fidelity to the loading threshold.” This is preferable to the earlier wording “trade off active–background separation against resistance to loading,” because “resistance” risks importing an unmodeled competition-based meaning. The final parallel term for ease or difficulty of loading remains unresolved.

### C32

> Isolates route from input? Input to control?

The route language is unnecessary and unclear. Replace it with a direct statement: “The minimal model isolates how externally imposed oscillations produce state-dependent E/I entrainment, mean-rate shifts, and altered WM-state geometry.”

The model does not rule out other routes by which endogenous rhythms, timing, synchrony, or circuit interactions influence WM; those mechanisms are simply outside its scope.

## Recommended revised backbone

### 1. Overall conclusion

- Open with the paper’s own result: changing input frequency reverses the mean-rate effect in the analyzed circuits, and WM state further modifies that effect.
- State HB’s contribution precisely: it jointly estimates oscillatory harmonics and the zero-frequency mean shift.
- Present the functional result as oscillatory control of WM-state geometry, loading, switching, and active–background separation.

### 2. Frequency-dependent mean-rate shifts

- Lead with the monostable recurrent E/I result: input frequency can change both the magnitude and sign of the time-averaged rate shift.
- Position the result against direct mean-shift precedents, including Lindner, Franzen, and Novikov and Gutkin, before contrasting it with timing-, synchrony-, and gating-centered theory.
- Explain concretely what HB returns: the entrained harmonics, the zero-frequency component, and the displaced forced state.
- Include only a short note that E/I input allocation changes the effect; place the supporting result in the Supplementary Information.
- End with a brief bridge showing that the same construction can locate the background, unstable, and active forced regimes of the bistable WM model.

### 3. WM state determines entrainment and mean-rate shifts

- Begin with a compact model-context sentence: WM is represented by bistability in a recurrent E/I circuit, with E-to-E STP supporting the chosen bistable regime.
- Report the state-dependent response for the analyzed parameters: the active state has larger E and I oscillatory responses and a pronounced gamma resonance; the background state responds more weakly but is not insensitive.
- Follow with a distinct mechanistic paragraph explaining state dependence through operating point, population gain, recurrent E/I interactions, and STP-dependent effective weights.
- Separate three generality claims: frequency-dependent shifts are fairly generic; state dependence is expected; the complete alpha/beta–gamma WM pattern obtained with one parameter set required fine-tuning.
- Reframe the next subsection as “What the selected response regime establishes and why it was chosen.” Use it to explain sufficiency and unification, not inevitability.
- Summarize the experimental alpha/beta–gamma motivation here, then transition to the functional analyses.

### 4. Oscillatory control of WM access, retention, and transitions

- First explain the dynamical basis: oscillations shift the stable states, the intervening unstable threshold, and the tonic-drive interval supporting bistability.
- Then analyze loading using the directly measured loading threshold or critical stimulus strength. Avoid calling this “robustness.”
- Relate loading compactly to the closest WM and oscillatory-gating theories, including Dipoppa and broader gating work.
- Describe strong-input transitions precisely: strong alpha/beta can eliminate the active state, whereas strong gamma can eliminate the background state and produce an active-regime transition in the single-module model.
- Keep any metastable-retention result conditional on the planned analysis and do not let it carry the main argument.

### 5. Oscillatory control of WM fidelity

- Define fidelity before using it: in the model, it is the inter-state difference in mean excitatory firing rate between active and background states.
- Explain why this difference can represent functional fidelity when the background state is interpreted as non-active populations coexisting with an active population.
- Be explicit that a two-population analysis would strengthen this identification but, without inter-population competition, would still not directly test distractor robustness.
- Organize experimental evidence by proximity to the modeled measure: first oscillations and informative WM spiking or active representations, then complementary decoding, precision, and behavioral evidence.

### 6. Coupling between fidelity and loading

- State the direct synthesis in measured terms: the same oscillatory manipulation changes both active–background separation and the threshold for loading the background state.
- Use a provisional formulation such as “fidelity–loading-threshold tradeoff” or “coupling between WM fidelity and loading accessibility.”
- Keep “robustness” at the interpretation level only, explicitly noting that resistance of an existing memory to competitive distractor replacement is not tested.
- Close with the scope of the minimal model: externally imposed oscillations alter state-dependent E/I entrainment, mean rates, and WM-state geometry; endogenous rhythm generation, population competition, and timing-based mechanisms remain outside scope.

## Decisions and questions for the next planning pass

1. Choose the functional term parallel to “fidelity.” The safest descriptive term is “loading threshold.” “Loading accessibility” is more functional but needs definition; “ease of loading” is clear in prose but may be weak as a heading; “resistance to loading” risks being confused with retention robustness.

2. Decide where to define fidelity. The definition should appear at its first use in the Results or early Discussion, not only in a caveat. It should state the measured quantity and explain the active-population/non-active-population interpretation.

3. Decide whether the two-population, non-interacting analysis will be completed. If included, specify what it validates: the interpretation of active–background separation across coexisting populations. It still cannot validate competitive distractor robustness.

4. Decide whether to include a parameter sweep in the Supplementary Information. Its narrow purpose would be to support the broadness of frequency-dependent mean shifts or sign reversals in a single state, not to claim that the full combined WM effect is generic.

5. Set the exact wording of the generality claim. A working version is: “Frequency-dependent mean-rate shifts, including sign reversals, occurred over a broad parameter range, whereas the particular state-dependent alpha/beta–gamma pattern analyzed here was selected by tuning a single parameter regime.” The first clause should be used only if supported by shown or clearly described evidence.

6. Decide whether Schmidt is needed in the beta-stabilization discussion. If retained, use “suggested” or “proposed”; if the sentence is already supported without it, omission may be cleaner.

7. When revising the detailed plan, keep visible headings at the WM-function level where the mapping is direct: “loading,” “transitions,” and “fidelity.” Use dynamical-system terms inside the sections to specify the actual measured mechanisms and boundaries.
