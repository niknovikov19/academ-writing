# Plan Session 2 — Full Shared Conversation Archive

- Source: https://chatgpt.com/share/6a8b836b-0b10-83ea-8d34-825e64966fd9
- Archived: 2026-08-23
- Accessible scope: 22 rendered conversation turns (11 user turns and 11 ChatGPT turns), in original order.
- Normalization: UI-only processing-time and expand/collapse labels were removed; rendered message wording and order were otherwise preserved.

---

## Turn 1 — User

I am writing a paper. It goes for years, and I want to finish it already. the results are attached to the project (Results_clean.pdf). Current version of Discussion (Discussion_upd_1.docx) also attached. Also, attached are pdfs with writing tips (Mensch and numbered files).

the paper is inherently double-themed: about a method for analyzing oscillation-induced rate shift and about an oscillatory working memory (WM) model. there is no time for major revision, but WM should have more emphasis. thus, I will remove analytic approximation from results and discussion.

Probllems: (1) Discussion is very long with likely too many refs; it often swings too far sideways (2) Some Discussion section are unfinished, and I haven't fully worked through experimental literature for some of them. (3) Discussion is somewhat review-like; I tried to structure the sections in a parallel way, but the logical flow is poor. (4) Introduction is rudimentary.

My main problem is that my work with literature is very inefficient. I spend too much time searching for papers, reading them, and describing them. I go to every detail and discrepancy unit I clarly understand everything. my paper is computational and quite abstract, but I manically collect all possible experimental evidence to justify myself. the subject itself is understudied (osc-induced rate shift), and the same in WM tasks is super rare, so I have to tie together refs from different fields - primates, humans, non-WM tasks, WM models, oscillatory models etc.. I am writing it for 2 years already (not full-time, but still).

Please read the attached materials to get into the project. note that some sections of Discussion contain auxiliary material - usually, ref lists for adding to other sections.

I want to create a complete version of the paperer by the end of the year. I will work on weekends, so it's about 30 days in total. I can work about 3 hour pear day. The version may be not ideal, but with everything on its place. For unfinished sections - at least bullet points, but not raw lists of references.

I want you to help me plan my work. Don't jump to the first plan tht comed to your mind - let's discuss it and build up gradually. Let's start from talking about large-scale organization - crude plan of the paper with assesement of what should be moved/revised/reframed/written/shortened/expanded. Base your reasoning on the writing tips pdf attached to the project. if you need additional info - just ask me. keep in mind the context - forever-stuck project that I want to move forward in limited time.

## Turn 2 — ChatGPT

I think the main structural decision should come before any more literature work.

The paper currently reads as two partly independent papers: a method paper about oscillation-induced mean-rate shifts, followed by a WM paper using that method. The writing guides argue strongly against that kind of split emphasis: Mensh & Kording explicitly say that a paper with a methodological and a biological contribution needs a bridge that turns them into one contribution rather than two parallel ones. Mensh and Kording, 2017 - Ten s… Your case has a natural bridge:

Oscillations can reshape the time-averaged attractor landscape of a working-memory circuit, thereby controlling the stability, accessibility, and separation of WM states; harmonic balance provides a way to expose and analyze this mechanism.

I would treat that as a provisional organizing statement, not wording for the paper. It makes WM the question and harmonic balance the enabling method.

This also agrees with the writing guide's recommendation that the Discussion begin from one direct overall conclusion and contextualize only the results that are essential to it, rather than contextualizing every result individually. 5 Putting results in context

1. What I think has happened to the current paper

The underlying Results actually have a fairly simple arc once the analytic approximation is removed:

Show that harmonic balance can recover oscillation-induced mean-rate shifts.

Apply it to a bistable WM circuit.

Alpha and gamma shift the attractor landscape in opposite directions.

Those shifts affect retention/state stability.

Gamma can stabilize a near-threshold active state.

The same shifts affect whether new information gets loaded.

Loading susceptibility and separation of the active/background states move in opposite directions, giving the final tradeoff. The current Results already culminate in that tradeoff. Results_clean

That is a coherent story.

The Discussion has accumulated a much more complicated architecture around it. It presently contains:

a method discussion;

an analytic-approximation discussion;

phase-plane methodology;

justification of the particular WM model;

a mini-review of gamma/alpha/beta in WM;

separate sections on excitation/inhibition, loading, erasure, metastable retention, fidelity;

repeated blocks of our result → experiments → other models → broader perspective;

and, toward the end, a large research notebook containing candidate papers, old drafts, rejected references, questions to yourself, and material awaiting reassignment. Discussion_upd_1

So the main problem is not polishing. It is sorting manuscript material from research-process material.

Your instinct to remove the analytic approximation is therefore good. It removes an entire secondary intellectual branch without damaging the WM argument.

2. I would organize the whole paper around three conceptual levels

Rather than around every individual effect.

Level A — oscillations shift mean activity

This is the methodological foundation.

A periodically driven E-I circuit does not merely oscillate around an invariant mean. Nonlinearity plus recurrent E-I interactions can produce a frequency-dependent shift of the mean state. Harmonic balance quantifies that shift.

This needs to be established, but it does not need to be half the paper.

Level B — mean shifts reshape a WM attractor landscape

This is the central mechanistic result.

Once the same phenomenon occurs in a bistable WM circuit, it changes:

positions of the background and active states;

proximity to bifurcations;

stability/existence of states;

thresholds for transition between them.

This is where the method and WM become one story.

Level C — those attractor changes imply WM control operations

Then the seemingly numerous WM results become consequences of the same mechanism:

gamma versus alpha/beta changes activity in opposite directions;

gamma facilitates loading whereas low-frequency inhibition protects against loading;

sufficiently strong low-frequency input can eliminate the active state;

gamma can stabilize an otherwise metastable active state;

gamma increases active/background separation while making updating easier;

alpha/beta does the converse.

The final fidelity/protection result is therefore not another independent phenomenon. It is the synthesis of the previous ones.

That hierarchy should govern the Introduction, Results, and Discussion.

3. Results: I would make only moderate changes

I would not rebuild the Results from scratch. They are much closer to finished than the Discussion.

The major change is exactly the one you proposed: remove the analytic-approximation section and its corresponding Methods material/figure/discussion. Then clean the seams it leaves behind.

I would also change the framing and headings so that they state conclusions instead of procedural topics. Mensh & Kording explicitly recommend turning Results into a sequence of declarative claims that cumulatively support the central contribution. Mensh and Kording, 2017 - Ten s…

A crude architecture could be:

Current material	Proposed role
2.1 harmonic-balance demonstration	Harmonic balance predicts oscillation-induced shifts in mean activity
2.2 analytic approximation	Remove
2.3 WM model	Oscillations reshape the attractor landscape of a bistable WM circuit
2.4 retention	Alpha and gamma oppositely alter WM-state stability
2.5 metastable system	Gamma can stabilize a metastable WM state
2.6 loading	Alpha inhibits and gamma facilitates WM loading
2.7 tradeoff	Oscillatory control produces a tradeoff between state separation and resistance to new input

I would leave the actual order almost unchanged. The metastable section is a side excursion into a modified model, but conceptually it follows naturally from the state-stability section, so moving figures around probably buys too little for the effort.

The first Results section should shrink in importance, not disappear

You still need Fig. 1 / the monostable demonstration because otherwise readers have to trust a fairly unusual method immediately when it enters the WM model.

But it should feel like:

Here is the tool → it works → now use it for WM.

At present, the Results introduction gives the method, harmonic expansion, phase-plane construction, etc. a lot of narrative weight before reaching WM. I would compress that transitional material.

4. Introduction: this needs rebuilding more than editing

The current Introduction has a good intellectual observation buried inside it:

oscillation mechanisms are usually discussed in terms of timing/excitability/coherence, whereas many neural representations and WM models are formulated in terms of time-averaged firing-rate states.

That is probably the actual gap of the paper.

But currently the Introduction begins as a broad essay on neural oscillations and then moves through several adjacent questions:

generic mechanisms of oscillatory function;

representations as firing-rate patterns;

alpha/gamma correlations with mean activity;

oscillatory bursts;

causal stimulation;

mechanisms by which mean activity causes oscillations.

The last item in particular moves in the opposite causal direction from the paper and does not help establish the gap.

The writing guides recommend progressively narrowing the Introduction toward the precise missing piece, rather than reviewing the field broadly. Mensh and Kording, 2017 - Ten s…

I would aim for approximately four paragraphs.

Intro paragraph 1 — WM problem, not “oscillations are ubiquitous”

Start with the functional problem.

WM has to balance maintenance of existing representations with updating by relevant input and protection from irrelevant input. Gamma and alpha/beta activity change systematically across these operations.

This establishes WM as the subject of the paper immediately.

Intro paragraph 2 — conceptual gap

Oscillations are commonly interpreted through phase-dependent excitability, synchronization, communication, etc.

But WM states in attractor/rate models are characterized primarily by sustained mean firing-rate patterns and transitions between them.

Therefore an underdeveloped question is:

how does oscillatory input alter the mean-rate attractor structure itself?

This can reuse the strongest idea in the current Intro without the long catalogue of oscillatory mechanisms.

Intro paragraph 3 — methodological obstacle / opportunity

Periodic forcing makes the relevant "equilibria" nonstationary, so ordinary fixed-point/nullcline analysis does not directly tell you how the time-averaged state is displaced.

Introduce harmonic balance here as the tool that bridges oscillatory dynamics to mean activity.

No lengthy method explanation.

Intro paragraph 4 — what this paper does

Very compact roadmap:

develop/test harmonic-balance analysis of oscillation-induced mean-rate shifts;

apply it to a bistable WM model with STP;

show opposite low-frequency/gamma effects on state stability, loading and retention;

derive the fidelity/protection or separation/protection tradeoff.

That would probably do more to increase the perceived WM emphasis than adding another twenty WM references anywhere else.

5. Discussion: I would dismantle the current section structure

This is where the largest gain is available.

The current attempt at parallel structure—

Our results → experimental support → comparison with models → broader perspective

—is understandable, but it is creating exactly the kind of zig-zag that Mensh & Kording warn against: the same topics are repeatedly left and returned to, and each section has to reintroduce the result before moving sideways into several literatures. Mensh and Kording, 2017 - Ten s…

I would reduce the Discussion to about five conceptual blocks.

Discussion 1 — Main finding and overall mechanism

Perhaps 2 paragraphs.

Start with the WM conclusion, not with "we developed a method."

Something conceptually like:

Frequency-dependent oscillation-induced shifts of mean activity reshape the WM attractor landscape, allowing the same oscillatory input to alter maintenance, loading, erasure and the distinction between active and background representations.

Then explain that harmonic balance made those changes accessible.

This replaces the current method-heavy Overview.

Discussion 2 — Oscillation-induced mean-rate shifts

This would contain what is genuinely methodologically novel.

Keep:

oscillations can change the mean, not only temporal modulation;

frequency determines sign/magnitude through E-I circuit response and nonlinearities;

harmonic balance captures this;

phase-plane-like curves make the resulting mean-state changes interpretable.

Move into here the useful material currently under:

“Oscillation-induced activity shifts...”

“Phase-plane analysis...”

Remove:

the analytic-approximation subsection;

most detailed comparisons with gamma routing/competition models;

long taxonomy of every mechanism by which oscillations have changed mean activity in previous models.

The current comparison section is intellectually interesting, but much of it answers:

"In what other conceivable way can oscillations affect a rate?"

rather than:

"What does the reader need to understand about our contribution?"

Those are different questions.

I would expect this whole method-discussion block to be perhaps 500–700 words, not >1,400 plus analytics.

6. Discussion 3 — Gamma versus alpha/beta controls WM state stability and updating

This should become the largest WM section.

Merge material now spread across:

“Gamma and AB in WM tasks”

“Gamma is related to excitation and AB to inhibition”

“AB prevents and gamma promotes stimulus loading”

much of “AB causes WM erasure”

Start by establishing only the empirical premise you actually need:

gamma is broadly associated with active/informative spiking during WM, whereas posterior alpha and prefrontal beta often accompany suppression, protection, or reduced processing.

You already have enough literature for this. The current draft even notes that the section has “many refs” and then keeps searching for more. Discussion_upd_1

I would stop.

Then build the mechanistic argument:

opposite mean-rate shifts → opposite displacement of attractor boundaries → opposite susceptibility to incoming input.

That naturally gives:

gamma facilitates loading;

weak AB protects the current state;

stronger AB crosses the other boundary and erases the active state.

This is a much stronger logical progression than making loading and erasure two literature reviews.

Loading literature

The present loading section contains a lot of good evidence, but much too much of it.

You probably need only:

one primate paragraph: gamma up / beta down during stimulus encoding and informative spiking;

one human paragraph: alpha suppression for relevant input / alpha enhancement for ignored or anticipated distractors;

possibly one causal alpha-stimulation result.

That is enough to establish plausibility.

You do not need to reconcile every prospective/retrospective alpha distinction.

That is exactly where your literature habit is consuming months.

Erasure

Keep it, but shrink it considerably.

The model comparison with Dipoppa/Gutkin and Schmidt is unusually relevant because those papers actually produce oscillation-driven WM erasure. Keep that.

The excursion from WM erasure → post-task rebounds → motor beta rebound → intentional forgetting is much weaker and can mostly go.

It is the kind of "one more supporting literature" expansion that makes the Discussion review-like.

7. Discussion 4 — Gamma-supported metastable retention

This result deserves a section, but probably a small one.

The current related-model material is already enough to establish that:

activity-silent / metastable WM models exist;

gamma can accompany reactivation;

some previous models, including your own work and Schmidt et al., contain gamma-supported retention.

The experimental subsection is unfinished. I would not make finishing an exhaustive experimental subsection a requirement for finishing the paper.

If you cannot find direct evidence for:

exogenous/endogenous gamma causally stabilizes an otherwise metastable WM representation

then say the direct evidence is limited.

A computational paper is allowed to make a mechanistic prediction.

That is better than five weekends trying to assemble indirect evidence from tACS, activity-silent memory, reactivation, gamma bursts, cueing, etc.

8. Discussion 5 — The fidelity/robustness tradeoff should become the climax

This is potentially the strongest specifically-WM idea in the paper, and currently it is the least finished.

At present it is followed by enormous blocks of literature notes: WM precision models, oscillatory precision, rejected papers, old drafts, papers to move elsewhere, etc. Discussion_upd_1

I would delete all of that from the manuscript file now and preserve it in a separate notes document.

The final argument can be much simpler:

Gamma increases separation between active and background states.

The same gamma-induced shift moves the background state closer to being overwritten.

Alpha/beta does the converse.

Therefore the circuit cannot maximize both representational prominence and protection from incoming information with the same global oscillatory bias.

This resembles existing WM ideas in which prioritization/sensory recruitment improves access or resolution while increasing susceptibility to interference.

Here, you need a few highly relevant papers, not an inventory of everything ever published about WM precision.

I would especially prefer literature directly describing the tradeoff to literature that separately shows "gamma improves X" and "alpha changes Y." The former supports your conceptual conclusion far more efficiently.

9. One terminology issue is important: “fidelity”

I would reconsider how strongly the paper equates

active-state firing rate − background firing rate

with WM fidelity.

Your model has one WM-active population rather than a population code whose estimation error can actually be measured. So what you directly calculate is something like:

state separation;

representational contrast;

readout separation;

distinguishability from background.

“Fidelity” is an interpretation of that measure.

This distinction could save you an enormous amount of literature work. You do not have to prove that every paper on behavioral WM precision maps onto your scalar firing-rate difference.

The current Discussion already contains a large pile of references trying to bridge precisely that gap. Discussion_upd_1

I would instead make the claim narrower and then take one logical step to possible fidelity/readout consequences—the writing guide explicitly recommends limiting Discussion speculation to about one step beyond the results. 5 Putting results in context

10. What I would remove from the active manuscript immediately

Not delete permanently—move into Discussion_literature_notes or similar.

Everything with headings/labels such as:

“Irrelevant”

“Old drafts”

“To previous sections”

“WM precision”

“Osc. precision”

TODO lists

candidate-paper inventories

summaries whose destination is uncertain

comments such as “what is the point of this paragraph?”

duplicate versions of paragraphs

“It does / It doesn’t” notes.

Those things are valuable research notes. They are disastrous as the working surface on which you try to finish a paper.

Right now the 17-page Discussion file visually and cognitively tells you that you have a 17-page Discussion to solve. You don't. A substantial fraction is a literature database.

11. My provisional target architecture

Not yet a work schedule—just the paper skeleton.

Introduction

WM requires controlled maintenance, updating, and protection.

Gamma and alpha/beta accompany these operations, but their mechanistic relation to mean-rate WM states is unclear.

Oscillations are usually understood temporally; their effects on time-averaged attractor structure are less developed.

Here: harmonic balance + bistable WM model + main findings.

Results

Harmonic balance predicts oscillation-induced mean-rate shifts.

Oscillatory input reshapes the WM attractor landscape.

Alpha and gamma oppositely alter WM-state stability.

Gamma can stabilize metastable retention.

Alpha inhibits and gamma facilitates loading.

Oscillatory control creates a separation/protection tradeoff.

Discussion

Overall conclusion.

Oscillation-induced mean-rate shifts and harmonic balance.

Gamma versus alpha/beta as control of WM stability, loading, protection, and erasure.

Gamma-supported metastable retention.

Representational separation versus robustness to incoming information.

Short scope/limitations + broad final conclusion.

That gives the paper one spine:

oscillations → mean-rate shift → attractor reshaping → WM function.

The method and WM no longer compete for attention.

12. A few current sections would therefore undergo quite different treatments
Current Discussion section	What I would do
Overview	Rewrite completely, WM-first
Oscillation-induced activity shifts	Shorten heavily; retain core methodological distinction
Analytics/effect reversal	Delete with analytic approximation
Experimental justification of gamma/AB signs	Move to WM section and shorten
Comparison with other models of oscillatory rate effects	Cut drastically
Phase-plane analysis	Merge with method/WM mechanism
Gain function/STP	Mostly remove from Discussion; short model-scope paragraph if needed
Gamma and AB in WM tasks	Merge with excitation/inhibition context
Gamma excitation / AB inhibition	Keep, concise
Loading	Keep as core WM material; cut literature ~50%+
Erasure	Keep; reduce broad side excursions
Metastable retention	Keep small; don't demand exhaustive experiments
Fidelity	Reframe around state separation/readoutability
Tradeoff	Expand into finished conceptual endpoint
Literature-note subsections	Remove from manuscript entirely

So the Discussion probably does not need gentle shortening from 7,000 words to 6,000. It needs recomposition into something like 3,000–4,000 manuscript words from the useful pieces already present.

That is a much more tractable job.

There is one issue I need clarified before I would lock this architecture.

In the Results/Methods, the WM parameter-selection description says that parameters were chosen to obtain properties including alpha decreasing inter-state separation, gamma increasing it, alpha raising the offset needed to destroy the background state, and gamma lowering it. Results_clean

Were those qualitative effects explicitly targets used while tuning/selecting the WM parameter set, or are those bullets mainly a post-hoc description of the selected regime?

This matters quite a lot. If they were tuning targets, I would frame much of the WM paper as a constructive mechanistic explanation / demonstration of how experimentally motivated oscillatory effects can arise, rather than as independent “predictions.” If they emerged after selecting the model on more general grounds, we can use stronger predictive language.

I think that is the next thing to settle before we move from this crude architecture to an actual 30-day work plan.

Источники
Источники

## Turn 3 — User

about tuned vs emerged - the model is fine-tuned. i don't want to claim emergen effects. the main point is that a model that simple was capable of reproducing so many effects. and that's beaause all of these understudied rate-shifting effects of oscillations. the richness is related to the fact that same anatomical input entrains the system differently depending on the osc freq delivered through it, and that the osc-response properties are different in baseline and active WM states. it is about state-dependent resonance leading and related state-dependent freq-dependent rate-shift response. several people familiar with my work pointed out that state-dependent resonance is a very interesting theoretical concept that deserve more emphasis in the paper. (Figure 3 BCEF shows relevant plots).

you pointed out correctly to fidelity terminology question. yess, I chose it to consistently refer to the inter-state separation, emphasizing its functional aspect. gamma-burst-related increase of inter-state firing rate difference was directly shown in the Miller/Bastos series of papers - a rare case of direct finding of this level. it parallels with increased gamma-related decodeability, so I would treat them together. a potential downside is that for beta bursts, these studies mostly show the lack of difference, while our model shows a decrease of separation - it should be somehow justified. it is possible to retune the model but i absolutely don't have time for is as it will require rebuilding of all figures. but the whole body of aplha/beta literature makes this decrease not absurd.

so WM fidelity/contrast/precision/information/decodeability is a very important concept in my paper, directly related to inter-state separation, and the proposed osc control of it is a direct consequence of differential osc impact in different states. there exists modeling literature about osc and contrast (Borgers/Kopell etc..) that should be cited, but it is not about WM and it doesn't study the effect thoroughly. Experimentally, primate studies of WM+osc are rare, so Miller/Bastos are unique. thus I stretch the exp support in two directions: WM+osc in humans (without dierect firing rate measurements), osc+rate/contrast/information (which does exist both with direct rate measurements and in humans, e.g. with tACS). Although stretched, I think that's my job as a theoretitian in an undeveloped field to knit the scattered exp evidence together.

However, you are correct that systeematically identifying fidelity with state separation may look as oerstretch and put too much cognitive load on the reader. I was suggested several times to add 1 more analysis: take two identical E-I (with the same params as the one used before), uncoupled, switch one of the to active state, add strong noise, and measure the "contrast"/fidelity/information directly, maybe even by training a decoder on the rate difference. although it's additional work, it doesn't need full retuning, so it's a mechanical work that I can do even in workdays sometimes. given that the paper is already overdue by 2 years, maybe it's worth trying.

Either with or without additional results, WM fidelity and related concepts, incl. state-dependent resonance, deverse one of main places in the paper. the way you put it - one last section about the traeoff - somewhat burries the concept, as it appears only in comparison within tradeoff discussion, not by itself.

and one importang strategic consideration. in distant future, if I have this option, I'd like to develop this osc-rate-shift theory and the harmonic balance framework towards detailed study of osc effects on fidelity/contrast. two connected populations would be the next step, followed (if I am lucky) by ring models - with harmonic-balance method extended to multi-pop scenarios. I would abandon the WM part because it's so understudied by itself, and I want to break free from the situation where I study a super-narro indtersection of two topics, each of which is itself understudied. so everything that I can do realistically in relation to WM - I prefer to do in this paper. that's the reason I decided to exclude the analytic approximation - it could become a part of a future research, while new WM results won't come.

that's a lot of info but it is crucial for choosing the right strategy. please reflect on it carefully and tell me what options, directions, decitions, strategies etc do you see and how choose the way to proceed

## Turn 4 — ChatGPT

Yes. With this information, I would change the strategy fairly substantially.

The paper should not be organized as “a harmonic-balance method, followed by a WM application, ending in a loading/fidelity tradeoff.” That still gives the two themes equal and somewhat separate lives.

I think there is a better single theoretical spine:

The response of a recurrent circuit to oscillatory input depends on its current state. State-dependent resonance therefore produces state- and frequency-dependent shifts of mean activity. In a bistable WM circuit, this single mechanism can support several qualitatively different control operations and modulate the neural contrast of the retained representation. Harmonic balance is the tool that exposes this mechanism.

That framing accommodates almost everything you just told me.

1. There are really three possible identities for this paper
A. Method paper with a WM application

This is close to the current version:

harmonic balance → oscillation-induced rate shifts → application to WM → several WM phenomena.

Advantages: clean mathematically; easiest to defend because the method is concrete.

Disadvantages: exactly the problem you want to correct. WM looks like an elaborate demonstration. State-dependent resonance and fidelity become secondary observations.

I would reject this.

B. WM paper about oscillatory control

Something like:

alpha/beta and gamma can control maintenance, loading, erasure and fidelity of WM through frequency-dependent changes in mean activity.

This gives WM maximal prominence.

But it creates another problem: it encourages the reader to judge the paper mainly as a detailed model of experimental WM physiology. That makes the sparsity and heterogeneity of the experimental literature much more dangerous, and it encourages precisely the endless literature-defense exercise that has trapped you.

Also, because the qualitative WM regime was intentionally selected, you have to be careful not to make the paper sound as if it independently predicted the alpha/gamma phenomenology. The Methods explicitly say that the WM parameters were selected to obtain the alpha/gamma differences in active-state rate, inter-state separation, and loading threshold. Results_clean

I would not go all the way to B either.

C. A theoretical mechanism paper instantiated in WM

This now seems strongest:

state-dependent resonance converts oscillatory frequency into state-dependent mean-rate control; WM provides a biologically meaningful system in which this mechanism produces a rich set of functional consequences.

That makes the central contribution neither “our equations” nor “we predicted what gamma does in WM.”

It is:

a simple recurrent circuit can use the frequency of the same oscillatory input to exert different effects depending on the circuit's current state, because resonance and the resulting mean-rate shifts are state dependent.

Then WM is not an incidental demo. It is where the significance of that mechanism becomes visible.

I think C is the right identity.

It is also strategically compatible with the future direction you described. The generalizable object you can later take into two-population/ring models is state-dependent oscillatory rate control, not the specific WM architecture. The present paper establishes that principle in the place where you already have its richest functional consequences.

2. Figure 3 should become much more conceptually important

I had underestimated this before.

Figure 3 is basically the hinge of the entire paper.

It already shows that the active and background states have different frequency responses: the active state has much stronger oscillatory responses and prominent gamma resonance, whereas responses are smaller in the background state. Correspondingly, alpha has a substantial negative mean-rate effect in the active state but little effect in the background, while gamma produces a much larger positive effect in the active state. The result is a frequency-dependent change in the distance between the two states. Results_clean

And the Results actually provide a mechanistic reason: at low activity, the gain functions are shallower and E-E facilitation is weaker, which reduces effective recurrent coupling and therefore the oscillatory response. Results_clean

That is much more than:

alpha decreases rates, gamma increases rates.

It is:

the circuit itself is a different oscillatory filter depending on which WM state it occupies.

And because mean-rate shift depends on the induced oscillatory response, it is also a different rate-shift filter.

That provides a unifying route from Fig. 3 to almost everything later.

I would therefore promote two concepts explicitly and distinguish them:

State-dependent resonance
Active and background states respond with different oscillation amplitudes/frequency profiles.

State-dependent oscillation-induced rate shift
Because the response differs between states, the same input frequency shifts their mean activities differently.

The second is what directly produces the functional consequences.

That distinction is important because resonance itself is not the main endpoint. It is the mechanism generating differential mean-rate control.

3. This gives you a much better way to describe the tuning

I would avoid both extremes:

“These effects emerged from the model.” — false.

“We tuned the model to reproduce these effects, so nothing is predicted.” — unnecessarily destructive.

What you have is closer to a constructive proof of principle / mechanistic synthesis.

You deliberately selected a compact parameter regime that has several experimentally motivated qualitative properties. But then you can ask:

What common circuit mechanism permits one simple model, receiving the same form of oscillatory input, to realize all these apparently different operations?

And the answer is state-dependent resonance and state-dependent mean-rate shifting.

That is legitimate theoretical work.

The richness is not that the optimizer accidentally discovered gamma improves fidelity. The richness is that:

frequency changes which populations are effectively recruited;

the same frequency acts differently in different attractor states;

the induced mean shifts move equilibria and bifurcation boundaries;

therefore changing only frequency/amplitude can alter representation strength, resistance to loading, retention and erasure.

That should be the explanatory claim.

I would probably be explicit somewhere in Discussion that the parameter regime was constructed to reproduce the qualitative frequency dependencies, so the model is intended as a mechanistic account rather than an independent prediction of those signs. One sentence can neutralize a potentially serious reviewer criticism.

4. Fidelity should become a main branch of the paper, not merely one side of the final tradeoff

I agree with you here.

My previous architecture buried it too much.

There are actually two major functional consequences of state dependence:

State-dependent shifts change attractor stability and transitions

This produces:

loading;

protection from loading;

erasure;

metastable retention.

State-dependent shifts change the distance between representations

This produces:

active/background contrast;

readoutability/decodeability;

your interpretation in terms of WM fidelity;

ultimately the fidelity–robustness tradeoff.

Those two branches are parallel.

That is a much cleaner organization.

The tradeoff is then the intersection of two major results, rather than the place where fidelity first becomes important.

Schematically:

state-dependent resonance
↓
state-dependent mean-rate shifts
↙︎　　　　　　　　　　　↘︎
attractor stability　　　 inter-state separation
↓　　　　　　　　　　　　　 ↓
loading / protection /　　　 contrast / decodeability /
erasure / retention　　　　　 fidelity
　　　　　　↘︎　　　　 ↙︎
　　　　 tradeoff

That is probably the conceptual diagram I would keep in mind while restructuring everything.

Mensh & Kording's advice to avoid zig-zag is especially relevant here: each concept should get one home, with later sections building on it rather than repeatedly restarting from gamma/alpha literature. Mensh and Kording, 2017 - Ten s…

5. I would keep “fidelity,” but stop asking the inter-state difference to carry the entire meaning by itself

Your direct primate literature changes the balance here.

The current Discussion already has unusually relevant support: informative spiking is greater during gamma bursts, gamma is stronger at informative sites, stimulus-information dynamics covary positively with gamma and negatively with lower-frequency activity, and human studies provide behavioral/decoding evidence in the same general direction. Discussion_upd_1

So I no longer think you should retreat to a dry term like “state separation” and make fidelity an afterthought.

Instead, I would establish a terminology hierarchy:

Measured directly in the model: inter-state firing-rate separation / representational contrast.

Functional interpretation: greater neural distinguishability/readoutability.

WM-level interpretation: greater representational fidelity.

That costs perhaps two sentences the first time it appears. After that, you can use “fidelity” as shorthand without asking the reader to silently accept that firing-rate distance is identical to behavioral precision.

It also lets you connect several literatures without pretending they measure the same thing.

6. The additional decoder/noise analysis is potentially worth doing—but only in a very constrained form

I think this is one of the rare additions that could actually save writing effort rather than create more of it.

Its value would not mainly be another result. It would provide the missing bridge:

inter-state rate separation → actual discriminability of the retained representation.

That would reduce the conceptual burden on the reader and make the fidelity section much easier to defend.

However, I would not turn it into another modeling project.

Your proposed two-module construction is sensible: two identical WM E-I modules, one active and one background, same global oscillatory input, noise added, and ask how reliably their states can be distinguished.

But I might make it even simpler than “train a decoder.”

If the modules are otherwise identical, the sufficient variable is close to the rate difference anyway. You could quantify:

distributions of rates in active versus background states;

d′;

ROC/AUC;

or simple optimal classification accuracy.

A trained classifier may make the result look more sophisticated while actually adding arbitrary choices—training sets, windows, regularization, cross-validation—which are irrelevant to your theoretical point.

A very simple readout analysis would say more cleanly:

gamma increases the statistical separability of noisy active and inactive representations; alpha/beta decreases it.

That turns your proxy into an explicit readout consequence.

But I would impose a hard strategic rule

Do it only if it remains mechanically simple.

If adding noise reveals unexpected variance effects, spontaneous state transitions, dependence on noise model, window length, etc., do not allow yourself to spend three weekends understanding every discrepancy. That is exactly the process that produced the two-year delay.

The analysis is valuable only as a short bridge.

I would treat it as:

high-value optional addition, low tolerance for scope expansion.

If successful, it could become part of Fig. 9 or a compact additional panel, rather than a new figure/result branch.

7. There is an important subtlety: don't accidentally conflate fidelity and robustness in the new analysis

If you use very strong dynamical noise, alpha/gamma might change the probability of actual transitions between states.

Then decoder failure could reflect:

reduced representational contrast, or

loss/replacement of the memory state.

But those are precisely the two axes you want to distinguish.

So ideally the fidelity analysis should measure within-state discriminability while both states remain stable, whereas your loading/robustness measure handles transitions between states.

Otherwise the new analysis would blur the conceptual separation that makes Fig. 9 interesting.

This is another argument for a minimal readout/noise model rather than a highly stochastic simulation where state-switching becomes common.

8. The beta discrepancy should be acknowledged, not “solved”

I strongly agree that rebuilding the model because primate beta shows approximately no active/background difference would be a terrible use of time.

And I don't think it is necessary.

The mistake would be to claim:

our model reproduces the experimentally observed gamma and beta effects on representational fidelity.

It doesn't quite.

A more precise hierarchy is available.

Gamma: unusually direct agreement. Strongest evidence.

Alpha: substantial broader evidence for suppression/deprioritization and relationships to behavioral precision, especially in human sensory WM.

Beta: supports the broader opposition to gamma, but the evidence for an actual reduction of active/background neural contrast is weaker; in the Miller/Lundqvist-type data it may be closer to reduced or absent enhancement rather than the clear compression produced by your model.

That is acceptable.

The current Discussion itself already says beta is less uniform and less directly tied to absolute rate than alpha. Discussion_upd_1

You can simply avoid treating “AB” as experimentally homogeneous at every level.

The model uses a continuous low-frequency band. Biology does not have to reproduce every point on that frequency curve quantitatively.

One compact caveat is much better than retuning the entire paper.

9. Your “stretching in two directions” is actually defensible if you make the logic explicit

I agree with your theoretical instinct here.

Because the exact intersection

oscillations × firing-rate contrast × WM

is poorly sampled experimentally, you have to triangulate.

But the Discussion should signal that these are different levels of support, rather than concatenate them into one giant evidence list.

For fidelity, for example:

Tier 1 — direct evidence

Primate WM studies measuring oscillations + informative spiking/decodability.

These should carry most of the argumentative weight.

Tier 2 — same cognitive phenomenon, less direct neural measurement

Human WM studies relating alpha/gamma to precision, prioritization, decoding, or tACS effects.

These support the functional interpretation.

Tier 3 — same neural mechanism outside WM

Studies/models showing oscillation-dependent rate contrast, gain, selectivity, information transmission.

These support mechanistic plausibility.

This is good theoretical synthesis.

The problem begins only when every tier expands into an exhaustive mini-review.

The writing guide explicitly says you do not need to contextualize every result; context should concentrate on results essential to the conclusion. 5 Putting results in context

Your job is to knit fields together, yes. Your job is not to demonstrate that you've located every strand of yarn.

10. I would therefore revise the large-scale Results architecture again

Something like this:

1. Harmonic balance reveals frequency-dependent shifts of mean activity

Short methodological establishment.

Remove analytic approximation.

2. WM states exhibit different oscillatory response profiles

This is current Fig. 3 and should become a major conceptual section, not merely “here is the WM model.”

Core result:

active and background states differ in resonance;

consequently they differ in frequency-dependent mean-rate shifts;

this produces frequency-dependent inter-state separation.

This establishes state dependence before discussing particular WM operations.

3. State-dependent rate shifts reshape WM attractor stability

Current phase-plane material.

This gives the mechanism for everything involving state existence and transition thresholds.

4. Oscillatory input controls maintenance and erasure

Could include ordinary active-state stability, strong-AB erasure, and perhaps metastable gamma stabilization.

Whether metastability deserves its own Results section is still debatable.

5. Oscillatory input controls loading and protection from new information

Current Figs. 7–8.

6. Oscillations control representational contrast/fidelity

Current Fig. 9 D/E, plus the optional readout analysis if successful.

This should be its own result.

7. Fidelity and robustness are coupled

Fig. 9 synthesis.

This need not be a huge section. Its significance comes from combining two already-established branches.

This architecture also follows the figure-writing advice: each figure/section should answer a question naturally raised by the previous one rather than simply follow the order in which analyses were performed. 2 Displaying data

11. And the Discussion becomes much easier to organize

I would now imagine something more like:

Discussion opening: one mechanism, many WM consequences

Very clear about the model being constructed rather than predictive.

State-dependent resonance links oscillatory dynamics to mean-rate control

This is the main theoretical/methodological section.

Discuss:

resonance versus mean-rate shift;

why state dependence matters;

same input configuration, different circuit states;

harmonic balance;

prior non-WM theoretical work.

This is where Börgers/Kopell and related oscillatory-routing work naturally belongs if relevant.

Frequency-dependent control of WM state transitions

Unify:

loading;

protection;

erasure;

retention;

metastable stabilization.

Experimental WM literature goes here selectively.

State-dependent oscillatory control of WM fidelity

A full major section, not buried.

Structure could be:

model result: differential shifts alter representational contrast;

direct primate evidence;

human WM evidence;

related non-WM contrast/information literature;

model/theoretical precedents.

That is precisely the place where knitting disparate evidence is scientifically useful.

Fidelity versus robustness

Then this is a short synthesis emerging from the previous two major WM sections.

Scope and implications

Simple tuned E-I model; oscillations represented abstractly; alpha/beta heterogeneity; what is and is not claimed.

Possibly end by pointing toward multi-population networks where state-dependent oscillatory rate shifts could dynamically control the contrast and competition among representations—but don't turn the Discussion into your next grant.

12. This also suggests what to preserve for future work versus spend now

I think your decision to remove the analytic approximation is exactly right strategically.

There are two kinds of material in the project.

Material whose natural scientific future is outside this paper

analytic approximation of the rate-shift curve;

systematic theory of oscillation-induced mean shifts;

multi-population harmonic balance;

two competing populations;

ring attractors;

systematic study of contrast/fidelity.

These can become a coherent future program.

WM consequences that are unlikely to get a better home later

loading/protection;

erasure;

metastable retention;

active/background state-dependent resonance;

inter-state contrast/fidelity;

fidelity–robustness tradeoff.

Those should indeed be completed here.

That is a much better criterion than simply “cut side material.”

Cut what belongs to the future general theory; finish what belongs specifically to this WM instantiation.

The decoder analysis passes this test because it closes the WM-fidelity story without requiring a new theoretical framework.

The analytic approximation fails it because it can live very naturally in a later general-theory paper.

13. The literature strategy should change at the same time

I think this is essential, otherwise even the improved outline won't get you finished.

For every major Discussion claim, create a finite evidence budget rather than a search topic.

For example, for the fidelity section you do not ask:

What is everything known about oscillations and WM precision?

You ask:

What evidence do I need for the reader to accept the interpretation of inter-state contrast as functionally meaningful?

Then perhaps:

2–3 direct primate WM papers;

2–3 strongest human WM papers;

1–2 causal stimulation papers if genuinely useful;

2–3 mechanistically closest non-WM/model papers.

Done.

The direct Miller/Bastos/Lundqvist line should probably appear repeatedly only where genuinely necessary, because it is the rare literature directly linking your variables. Other literature fills specific gaps rather than competing with it in volume.

This is also where the reverse-outline principle from the writing guide helps: every paragraph should perform one argumentative operation; if your paragraph summary becomes “human evidence, plus monkey evidence, plus another model, plus a caveat,” it is doing too many jobs. 9 Organization within a section

Where I land now

I would make four decisions now:

Adopt state-dependent resonance → state-dependent rate shift as the central mechanistic spine.

Treat WM fidelity/representational contrast as one of the two major functional branches, equal in importance to state-transition control.

Frame the tuned model as a constructive mechanistic synthesis, not as an emergent or independent prediction of alpha/gamma effects.

Try the minimal noisy-readout analysis, but give it no permission to become another research project.

And I would not yet decide the exact Discussion subsection boundaries or start pruning references one by one. First we should get the paper's claim hierarchy completely right.

The next useful step, I think, is to take the existing Results figures 1, 3–9 after Fig. 2/analytics is removed and, for each figure, write just three things: what it directly shows; what mechanistic conclusion it supports; what larger WM claim it supports. From that we can see whether the architecture above actually matches the data, rather than forcing a nice conceptual story onto them.

Источники
Источники

## Turn 5 — User

ok, proceed with parsing Results for the claims they support.

## Turn 6 — ChatGPT

I went through the Results as an evidential structure rather than taking the existing subsection titles at face value. This is the right level to work at now: Mensh & Kording recommend turning the Results into a sequence of declarative claims, each supported by a figure and each becoming a premise for later claims. Mensh and Kording, 2017 - Ten s… The figure-writing guide makes essentially the same point: ideally, each figure supports one result, and figure order should follow the questions raised by the preceding result. 2 Displaying data

There is a much clearer story in the existing data than in the current section structure.

1. First, the claim hierarchy I see

The Results support six levels of claim:

Methodological: harmonic balance can recover oscillatory responses and oscillation-induced shifts of time-averaged firing rate in the model.

Basic mechanism: the same periodically modulated input can produce different, even opposite, mean-rate shifts at different frequencies.

Central WM mechanism: the oscillatory response is state dependent: the active and background WM states have different frequency-response profiles, and consequently different frequency-dependent mean-rate shifts.

Dynamical consequence: those differential shifts reshape the attractor geometry—equilibrium positions, state separation, robustness, and ultimately existence of the states.

WM consequences: this can control retention/erasure, metastable maintenance, and loading/protection.

Representational consequence: because active and background states shift differently, oscillations change their separation; this produces your contrast/fidelity effect and, together with the loading result, the fidelity–robustness tradeoff.

That hierarchy is already in the Results. The current organization just does not make levels 3–4 prominent enough.

And there is an important distinction given what you told me about tuning: the individual signs of several effects were targets of parameter selection—the Methods explicitly list alpha inhibition, gamma excitation, alpha/gamma effects on inter-state separation, and their opposite effects on the critical offset. Results_clean So the strongest paper-level claim is not that these effects emerged or were predicted independently. It is that one simple recurrent mechanism can jointly realize them and explain how they are related.

Figure 1 — harmonic balance exposes oscillation-induced mean-rate shifts
What it directly shows

The harmonic-balance calculation accurately reproduces both:

the first-harmonic oscillatory response;

the time-averaged firing rate;

compared with direct simulations, with accuracy improving when more harmonics are retained. The selected circuit also shows a frequency-dependent sign reversal: low-frequency forcing suppresses mean firing, whereas gamma-range forcing increases it. The shifted phase-plane curves give the same mean equilibria, and simulations confirm the alpha/gamma rate shifts. Results_clean

Claim actually supported

Harmonic balance can quantify frequency-dependent oscillation-induced mean-rate shifts and represent them geometrically as shifts of the time-averaged equilibrium.

That is the proper main claim of Fig. 1.

Mechanistic claim supported

The important distinction is:

oscillatory response amplitude and mean-rate shift are different quantities.

The forcing produces oscillations; the nonlinear circuit converts those oscillations into a DC/mean-rate effect. Frequency determines the resulting effect.

Without the analytic approximation, I would be cautious about making Fig. 1 alone explain why the sign changes. The Discussion can discuss E-I interactions and nonlinear gain, but Fig. 1 itself primarily establishes the phenomenon and validates the numerical framework.

What it does not support

It does not establish that alpha inhibition/gamma excitation is generic. The parameter regime was selected to have those properties. Results_clean

Nor does a single example validate harmonic balance throughout arbitrary parameter space.

Logical role in the paper

Tool + phenomenon.

This figure should get the reader to:

Periodic input can change the mean rate in a frequency-dependent way, and we have a method for calculating that effect.

Then immediately go to WM.

So I would keep Fig. 1, but not let it become a large independent theoretical story.

Figure 3 — this is the conceptual center of the paper

This is the figure whose importance changes most under the new framing.

What it directly shows

The WM model has a background and active stable state separated by an unstable equilibrium. A stimulus switches the model from background to active, after which the active state persists. Results_clean

More importantly, the same oscillatory drive produces different frequency responses depending on which state the circuit occupies:

the active state has much stronger forced responses, including pronounced gamma resonance;

the background state responds substantially less;

low-frequency input substantially suppresses the active state but has little effect on the background state;

gamma increases activity much more in the active state than in the background state;

consequently alpha reduces active–background separation whereas gamma increases it.

First major claim

The oscillatory frequency response of the WM circuit depends on its current state.

This is your state-dependent resonance result.

And I think the current Results understate it by introducing Fig. 3 primarily as “the working memory model.”

Second major claim

More important still:

State-dependent oscillatory responses produce state-dependent mean-rate shifts.

The same forcing does not simply add some global “alpha inhibition” or “gamma excitation.” Its mean effect depends on which attractor the circuit currently occupies.

That is the bridge between resonance and WM function.

Third major claim

Differential rate shifts alter the separation between the background and active states.

This is already the origin of the fidelity/contrast story; Fig. 9 does not introduce it for the first time. Fig. 3 establishes the mechanism.

Larger WM claim

The functional consequence is:

oscillations can preferentially modulate the neural representation maintained in WM relative to background activity.

For gamma, the active representation is pushed farther away from background; for alpha, it is compressed toward it.

I would call the directly modeled quantity inter-state firing-rate separation or representational contrast here. Then introduce fidelity as the functional interpretation.

One important boundary

The figures clearly establish the state dependence itself. The stronger claim that a particular component—e.g. gain slope versus STP versus recurrent coupling—is the cause of that state dependence would require explicit decomposition if you want to assign causal weight among those mechanisms.

So:

strongly supported: state-dependent resonance → associated state-dependent rate-shift response.

more interpretive: precisely which operating-point property is responsible for how much of the state dependence.

That distinction can keep the theoretical statement powerful without making you do another mechanistic parameter-dissection project.

Figures 4–5 — state-dependent rate shifts reshape the attractor landscape

These two figures actually form one logical unit: Fig. 4 predicts the changed attractor geometry; Fig. 5 shows the corresponding dynamics.

Figure 4
What it directly shows

With weak forcing, bistability remains, but the equilibrium geometry changes.

Weak alpha:

decreases active-state firing;

reduces active/background separation;

makes the active state less robust and the background state more robust.

Weak gamma produces the opposite pattern:

increases active-state firing;

increases active/background separation;

makes the active state more robust and the background state less robust. Results_clean

At greater amplitudes, the same continuous shifts reach bifurcations:

strong alpha eliminates the active state;

strong gamma eliminates the background state.

Central claim

State-dependent oscillation-induced rate shifts reshape the WM attractor landscape.

This is the real claim. “Effects of oscillations on retention” is narrower than what Fig. 4 actually demonstrates.

It changes:

equilibrium locations;

inter-state separation;

relative robustness;

and, at sufficient amplitude, state existence.

Very important mechanistic synthesis

There isn't a separate mysterious mechanism for:

rate modulation,

fidelity change,

erasure,

spontaneous activation.

They are different-sized manifestations of the same displacement of the attractor geometry.

Weak forcing moves the equilibria.

Stronger forcing keeps moving them until a saddle-node-like boundary is crossed.

That is one of the strongest unifying ideas in the paper.

Figure 5
What it directly adds

The simulations confirm the phase-plane predictions:

weak alpha lowers active-state activity;

gamma increases active-state activity;

strong alpha terminates an active WM state;

strong gamma switches the background circuit into the active regime;

background activity is relatively insensitive to alpha and weak gamma.

Claim supported

The attractor changes inferred from the harmonic-balance analysis correspond to actual state-dependent dynamics of the forced system.

So Fig. 5 is fundamentally a validation figure, not a new theoretical branch.

Larger WM interpretation

Together, Figs. 4–5 show that oscillatory strength can move continuously from:

modulation of an existing representation → alteration of its stability → destruction/creation of the corresponding state.

This deserves much more emphasis in the paper.

Figure 6 — state dependence allows gamma to conditionally stabilize WM

This result looks somewhat isolated in the current Results, but it is actually a very clean demonstration of the state-dependent principle.

What it directly shows

You lower tonic excitation so that the original circuit has only the background attractor. At higher activity there is a near-intersection/slow region, producing a metastable stimulus-induced activation that eventually decays.

Gamma shifts the phase-plane curves sufficiently to create a genuine active state, making the model bistable. A stimulus-triggered active episode is then sustained while gamma remains present. Crucially, the same gamma input applied to the background state does not activate the circuit by itself.

Direct claim

Gamma can convert a metastable stimulus-evoked WM state into a stable state.

Deeper claim

This is a particularly clear instance of state-selective oscillatory control:

the same gamma drive is insufficient to activate the background circuit but sufficient to sustain activity after the circuit has entered the stimulus-evoked high-activity regime.

That is state dependence doing something functional.

Larger WM claim

Oscillations can support conditional maintenance rather than merely globally exciting a network.

This is much more interesting than “gamma is excitatory.”

In fact, Fig. 6 helps defend you from the trivial interpretation that the whole model is just:

gamma = positive input; alpha = negative input.

If it were simply a global additive excitation, the distinction between “cannot load from background” and “can maintain after stimulus” would be much less natural.

So I would definitely retain this result.

Figures 7–8 — state-dependent shifts control access to WM

Again, these are one logical result: Fig. 7 gives the stationary attractor analysis; Fig. 8 tests the actual transient operation.

Figure 7
What it directly shows

You use the tonic excitation required to eliminate the background state as a proxy for the input strength necessary to load information.

Alpha shifts the geometry so that a background equilibrium survives an offset that would otherwise destroy it.

Gamma does the converse: it eliminates the background equilibrium at an offset that is insufficient without gamma.

Direct claim

Alpha increases and gamma decreases the excitation required to destabilize the background WM state.

Because this directional property was explicitly part of parameter selection, I would not sell the signs themselves as predictions. Results_clean

Mechanistic claim

The same oscillation-induced reshaping of the attractor landscape changes the threshold for transition into the active state.

That is the important result.

Larger WM claim

Under the model interpretation:

alpha protects the empty/current state against incoming input;

gamma facilitates loading.

Again, this is not a separate mechanism from Fig. 4. It is another consequence of moving the attractor boundary.

Figure 8

This figure adds something important that the tuning did not automatically guarantee.

What it directly shows

For finite 300-ms stimuli:

weak stimulus alone fails to load;

strong stimulus alone loads;

overlapping gamma allows the weak stimulus to load;

overlapping alpha prevents the strong stimulus from loading.

But if the same weak oscillatory input is delivered only after the stimulus, gamma does not activate the background state and alpha does not erase the active state.

Direct claim

The stationary loading-threshold analysis correctly predicts loading effects for transient stimuli.

That validates the approximation behind Fig. 7.

More interesting WM claim

Weak oscillations gate the transition during stimulus processing without necessarily switching an already established state.

That temporal specificity matters.

It gives you a clean distinction between:

gamma facilitating input that is currently trying to enter WM;

gamma simply activating WM by itself.

and between:

alpha blocking incoming information;

alpha necessarily erasing an already retained representation.

That should probably be emphasized more.

Figure 9 — two consequences of state dependence become a functional tradeoff

This figure is currently titled/treated as the endpoint, but it actually does three jobs.

A. It systematizes the loading result

Across frequency and amplitude:

alpha raises the critical loading offset;

gamma lowers it;

the effects grow with input amplitude until state existence changes. Results_clean

B. It systematizes the representational-contrast result

Across frequency and amplitude:

alpha reduces active/background separation;

gamma increases it;

sufficiently strong inputs eventually eliminate bistability, at which point an inter-state separation is no longer defined. Results_clean

C. It relates these two axes

The same frequency manipulation moves them in opposite functional directions:

gamma → larger state separation, easier loading;

alpha → smaller state separation, harder loading.

Direct claim

Oscillatory frequency and amplitude jointly control both representational separation and susceptibility to new input.

Interpretive WM claim

If separation is interpreted as fidelity/readoutability and loading threshold as robustness to interference:

gamma favors a stronger/more distinguishable but more accessible-to-input representation, whereas alpha favors greater protection at the cost of reduced representational contrast.

That is the fidelity–robustness tradeoff.

Important limitation of the current evidence

Fig. 9 directly measures state separation, not information, decoding accuracy, or behavioral precision.

So at present:

state separation = result.

representational contrast = very close interpretation.

decodeability/fidelity = functional interpretation.

The proposed noisy readout analysis could collapse part of that gap. That is why I think it is unusually high-value.

What this tells us about the actual paper story

After removing Fig. 2, I would represent the logical chain like this:

Fig. 1
Oscillations can shift mean rates in a frequency-dependent manner, and harmonic balance captures this.

↓

Fig. 3
In a WM circuit, oscillatory response and mean-rate shift depend strongly on the current state.

↓

Figs. 4–5
Differential rate shifts reshape the attractor landscape; increasing forcing strength moves continuously from graded modulation to creation/destruction of WM states.

↙︎　　　　　　　　　　　　　　　↘︎

Fig. 6　　　　　　　　　　　 Figs. 7–8
Gamma can conditionally　　　　　 Attractor reshaping changes
stabilize a metastable　　　　　 access/loading thresholds.
active representation.

↘︎　　　　　　　　　　　　　　　↙︎

Fig. 9
The same state-dependent shifts control inter-state contrast and loading susceptibility, creating a fidelity–robustness tradeoff.

That story is considerably stronger than:

method → retention → metastability → loading → tradeoff.

The writing guide's “theorems built on previous theorems” analogy fits this structure unusually well. Mensh and Kording, 2017 - Ten s…

The most important finding from this exercise

I think Fig. 3, not Fig. 9, contains the theoretical core of the WM paper.

Fig. 9 contains an important functional synthesis, but the reason the model can do all these things is already visible in Fig. 3:

background and active WM states are different frequency-selective dynamical regimes, so the same oscillatory input produces different mean-rate effects in them.

Everything after that is essentially asking:

What does this differential response do to the attractor landscape and therefore to WM?

And there are two major answers:

It changes transitions and stability → loading, protection, erasure, metastable retention.

It changes inter-state separation → contrast/fidelity.

The final tradeoff follows because those two consequences do not favor the same frequency regime.

That, to me, is the cleanest claim architecture supported by the actual Results.

One structural problem also becomes visible

Your current Results introduce inter-state separation in Fig. 3, then largely leave it for Figs. 4–8, and return to it as “fidelity” in Fig. 9. That is a mild zig-zag. But I would not reorganize the figures just to fix it.

The low-cost solution is:

make Fig. 3 explicitly establish state-dependent resonance, state-dependent rate shifts, and differential state separation;

let Figs. 4–8 develop the state-transition/stability branch;

make Fig. 9 explicitly return to the second consequence introduced in Fig. 3 and develop it into the contrast/fidelity branch + synthesis.

If the noisy readout analysis works, this becomes especially clean: Fig. 9 would contain genuinely new evidence that state separation translates into noisy representational discriminability, so fidelity would no longer look like a quantity merely mentioned in Fig. 3 and relabeled at the end.

The next step I would take is to convert this claim map into a provisional Results outline with section titles and one-sentence purposes, while being very conservative about actual rearrangement of existing material. That should tell us exactly what needs rewriting after Fig. 2 is removed and what can simply remain where it is.

Источники
Источники

## Turn 7 — User

is it really a priority to reorganize results, give time limit and the fact that results are mostly ok?

## Turn 8 — ChatGPT

No. Given the time limit and the current state of the manuscript, reorganizing the Results is not a priority.

The claim-parsing exercise was useful diagnostically: it showed us what the paper actually supports and, especially, that Fig. 3/state-dependent resonance is more central than the current framing suggests. But that does not imply that the Results need structural rebuilding.

I would now classify the work like this:

High priority: Discussion. This is where the largest structural problem actually is: excessive literature, unfinished sections, duplicated functions, and insufficient emphasis on the central WM mechanism.

High priority: Introduction. It needs a real problem → gap → question structure and should establish WM, state-dependent oscillatory effects, and mean-rate control as the motivation. The writing guides explicitly say the Introduction should be designed backward from the paper's conclusion rather than function as broad background. 4 Explaining rationale

Medium priority: remove the analytic approximation cleanly. Delete its Results/Methods/Discussion material, fix references to it, renumber figures/sections, and make sure nothing depends logically on it.

Low priority: surgical Results reframing. Mainly section titles, opening/closing sentences, and perhaps a few transitions so the existing Results communicate the claim hierarchy we just identified.

Very low priority: figure/order restructuring. I would avoid this unless we discover an actual logical contradiction or a section becomes broken after removing the analytics.

For Results, I would probably make only three conceptual interventions.

First, Fig. 1: keep it largely as is, but reduce any implication that the methodological demonstration is the main event. It establishes the phenomenon and the tool, then moves on.

Second, Fig. 3: this is the one place worth modest rewriting. The section should explicitly tell the reader that the important finding is state-dependent frequency response / resonance and the resulting state-dependent rate shifts. We probably need only a stronger opening, a few sentences interpreting B/C/E/F, and a closing sentence that sets up the later WM consequences. No figure changes.

Third, Fig. 9: make explicit that it develops the representational-separation consequence already introduced in Fig. 3 and combines it with loading susceptibility. Again, probably a paragraph-level change rather than restructuring.

Figs. 4–8 can largely stay where they are. Their sequence already works reasonably well: phase-plane effects → dynamical confirmation → metastable retention → loading threshold → transient loading.

This is consistent with the writing advice too. The goal is not to rebuild a section that already communicates the evidence adequately; it is to make sure each part supports the central conclusion and omit work that is not essential. 7 Getting started on a paper or… The figure guide says figure organization determines Results structure, but your figures already form a defensible narrative. 2 Displaying data Changing them now would create a lot of secondary work—figure references, transitions, legends, possibly Methods organization—for limited gain.

So I would freeze the Results architecture now, with one exception: after deleting the analytic section, we do a single pass asking only:

Does the existing text make Fig. 3's state-dependent resonance/rate-shift mechanism sufficiently obvious?

If yes after a modest edit, Results are done for now.

The claim map we just produced should instead be used to restructure the Discussion and Introduction. That is where it gives us the biggest return.

I think the next step should therefore be the Discussion: not drafting it yet, but taking the existing Discussion sections/material and sorting them against the claim hierarchy into keep / merge / drastically shorten / move / delete, with particular attention to where state-dependent resonance, fidelity, and the WM literature should live. That would directly attack the main bottleneck rather than improving an already mostly functional Results section.

Источники
Источники

## Turn 9 — User

before we proceed with planning, I'd like to make few remarks.

- Fig. 3 doesn't establish robustness (and any osc-induced attractor changes), while it's one of 2 main branches of the paper. it means that Fig. 3 cannot be a central thing.

- About resonance and state shifts. Different resonance curves in 2 states are not enough to explain rate-shift effects, the character of E/I pop entrainment is also crucial. 

- Jumping straight into state-dependent effects would be not right. There's a lot to say about osc-induced shift before state-dependency, and freq-dependent shift by the same anatomical input is already a big deal and an important contribution to the field.

- If 2-pop analysis works (and I'm sure it will), then we'll automatically have timecourse of rate difference. It will oscillate due to state-dependent resonant properties, so different phases will have different contrastt/decodeability. A similar thing was shown in Siegel et al., 2009 for beta, and I think it's worth mentioning in Discussion. yes, our paper is not about phase-dependent effects, but giving theoretical explanation to such result would be good I think. and in non-WM tasks, similar thing was shown for gamma in Womelsdorf et al., 2012 - with both gamma power and phase having an effect (in this case the role of WM state is played by populations of different selectivity to the stimulus); I think it's also worth mentioning.

## Turn 10 — ChatGPT

These remarks correct the hierarchy in useful ways. I would revise the conceptual map rather than merely tweak the previous one.

First, Fig. 3 should not be treated as “the central figure.” It establishes state dependence of the oscillatory response and of the mean-rate shift, but it does not establish the attractor-robustness branch. Robustness only becomes visible once the forced equilibria and their relation to the saddle/bifurcations are analyzed in Figs. 4–8. So Fig. 3 is better viewed as a hinge between the general rate-shift theory and the WM consequences, not as the paper’s center.

Second, I was oversimplifying the causal chain when I wrote essentially “state-dependent resonance → state-dependent rate shifts.” That is incomplete. The oscillation-induced mean shift depends not only on how strongly the circuit resonates, but on how E and I are entrained—their amplitudes, phases, and relative contributions—and how those oscillatory responses are converted by the nonlinear recurrent circuit into a DC shift. Your current Discussion already makes that distinction in the general case: resonance can amplify the response, but it does not by itself determine whether the mean-rate effect is excitatory or inhibitory. Discussion_upd_1

So I would now represent the mechanism as:

frequency + circuit state
→ frequency- and state-dependent E/I entrainment
→ frequency- and state-dependent mean-rate shift
→ two main WM consequences:

attractor geometry / robustness → loading, protection, erasure, metastable maintenance;

inter-state separation / fidelity → contrast, readoutability, possibly phase-dependent information.

“Resonance” is a very interesting and important part of the E/I entrainment step, especially because it is state dependent, but it should not be used as shorthand for the entire rate-shift mechanism.

Your third point also changes how I would structure the eventual Introduction/Discussion. We should not rush to state dependence. There are really two conceptual advances before the WM-specific consequences:

Oscillatory input can systematically shift time-averaged activity.

The sign and magnitude of that shift can depend strongly on frequency even when the anatomical input pathway is unchanged.

That second point is already conceptually substantial. The same projection does not need to change its average strength or target different cells; changing the temporal frequency of its input can change the mean operating point of the target circuit, potentially even reversing the sign of the effect. That deserves a proper general discussion before introducing bistability or WM.

Only then comes the additional level:

The frequency-dependent response itself depends on the current circuit state.

That state dependence gives the WM model its richness.

So I now see the paper less as one linear chain starting with state-dependent resonance and more as a nested argument:

General phenomenon
Oscillations cause frequency-dependent mean-rate shifts.

General recurrent mechanism
The shifts depend on frequency-dependent E/I entrainment and nonlinear recurrent interactions.

Additional WM property
Because background and active states have different operating points, the same frequencies entrain them differently and shift them differently.

Functional consequences
Those differential shifts affect both robustness and fidelity.

That seems much more faithful to the actual work.

On your fourth point: yes, the phase-dependent contrast implication could become quite valuable if the two-population analysis works cleanly. And it is better than I initially thought because it would connect two aspects of the paper that otherwise risk looking artificially separated: mean-rate effects and the much larger literature on phase-dependent coding.

Suppose you have two identical E-I modules, one in the active state and one in the background state. Their excitatory rates could schematically be written as

r
A
	​

(t)=
r
ˉ
A
	​

+
r
~
A
	​

(t)

and

r
B
	​

(t)=
r
ˉ
B
	​

+
r
~
B
	​

(t).

Then the instantaneous representational contrast is

Δr(t)=
mean contrast
r
ˉ
A
	​

−
r
ˉ
B
	​

	​

	​

+
phase-dependent contrast
r
~
A
	​

(t)−
r
~
B
	​

(t)
	​

	​

.

Your present paper focuses primarily on the first term. But because the two states have different oscillatory responses, the second term is generally nonzero too. Therefore the same state-dependent entrainment that changes the average separation also predicts that the separation varies over the oscillatory cycle.

That is conceptually neat because it says the DC and phase effects are not two unrelated mechanisms. They can be two projections of the same differential oscillatory response.

And there is already literature in your notes that makes this relevant rather than speculative for its own sake:

Siegel et al. 2009 is specifically Phase-dependent neuronal coding of objects in short-term memory; your older Discussion notes summarize the result as more WM-content information being decodable from spikes at particular beta phases.

Your current Discussion notes Womelsdorf et al. 2012 as showing that spikes near a preferred gamma phase have stronger orientation selectivity and lower noise correlations, while stronger gamma power is also associated with improved coding-related statistics. Discussion_upd_1

Those are especially useful together because they support two related but distinct ideas:

Siegel: phase-dependent coding within WM.

Womelsdorf: phase- and power-dependent coding quality outside WM, where differently selective neuronal populations play a role somewhat analogous to your active/background or preferred/nonpreferred representations.

I would include these in Discussion if the new analysis works. But I would keep the hierarchy very clear:

primary result: oscillations change time-averaged inter-state separation;

additional consequence: because the states are entrained differently, the separation also varies within the cycle;

connection to literature: this offers a simple theoretical route by which oscillatory phase can modulate decodability/selectivity, as seen in Siegel and Womelsdorf.

That keeps you from accidentally turning the paper into a phase-coding paper.

It also suggests that the proposed two-population analysis may be more valuable than merely “validating fidelity.” It could do three jobs at once:

make the relation between inter-state separation and actual discriminability explicit;

show the time course of that discriminability;

connect your rate-shift framework to phase-dependent coding literature without needing a separate model.

That increases its value considerably, provided it stays mechanically simple.

So my revised high-level map is now:

I. Frequency-dependent oscillation-induced mean-rate shifts
Same anatomical input, different frequencies, different E/I entrainment, different mean effects.

II. State dependence in the WM circuit
Background and active states have different operating points and therefore different oscillatory E/I responses and different rate-shift functions.

III. Consequence branch 1: attractor geometry and robustness
Oscillations move equilibria relative to the saddle and bifurcation boundaries → maintenance, erasure, loading/protection, metastable stabilization.

IV. Consequence branch 2: representational contrast/fidelity
Differential state shifts change mean inter-state separation; differential within-cycle entrainment can additionally modulate instantaneous contrast/decodeability.

V. Synthesis
The same oscillatory control can improve representational contrast while reducing robustness to new input, or vice versa.

That feels substantially more balanced than my previous framing. It preserves the general rate-shift contribution, gives state-dependent resonance real prominence without making it explain more than it does, and puts robustness and fidelity on genuinely equal footing.

Источники
Источники

## Turn 11 — User

ok, let's proceed with laying out the Discussion structure

## Turn 12 — ChatGPT

I think we now have enough to lay out a Discussion architecture that is substantially different from the current one without requiring a wholesale rewrite of the science.

The main principle I would use is: organize by theoretical claims, not by individual Results sections and not by literature categories. That directly addresses the current review-like structure. The writing guides explicitly recommend that a Discussion start with the overall conclusion, contextualize only the results essential to it, and avoid going through the Results one by one. 5 Putting results in context Mensh & Kording likewise emphasize one central contribution and avoiding zig-zag between topics.

My current preferred structure is six sections, with the middle four carrying the scientific argument.

1. Overview: frequency-dependent rate shifts provide a mechanism for oscillatory control of WM

Short: ~2 paragraphs.

This replaces the current method-first Overview.

Paragraph 1 — overall conclusion

This should give the complete conceptual result, approximately:

periodic input can shift the mean firing rate of a recurrent E-I circuit in a strongly frequency-dependent way even when delivered through the same anatomical pathway;

in a bistable WM circuit, the oscillatory response and resulting rate shifts additionally depend on the current state;

these effects allow oscillatory frequency and strength to control both state robustness/transitions and representation fidelity/contrast.

Not final wording. The important thing is that all three levels appear immediately:

frequency-dependent rate shift → state dependence → WM consequences.

This fits the guide's recommendation that the Discussion start with the conclusion rather than a second Introduction. Mensh and Kording, 2017 - Ten s…

Paragraph 2 — what the method contributes

Very compactly:

harmonic balance provides the quantitative link between periodic activity and its time average;

the time-averaged phase-plane construction makes the consequences for bistable dynamics interpretable;

the method is then used as a tool for studying the WM problem.

This should be the only place where the whole methodology is summarized.

Current material: much of the present Overview, heavily compressed. Discussion_upd_1

2. Oscillation-induced shifts of mean firing rate

This should be a substantial general-theory section, because of your point that the frequency-dependent shift itself is an important contribution and should not be rushed past.

Probably 3–4 paragraphs.

2.1 Same input can have different mean effects at different frequencies

Start from the general result, before WM.

Core idea:

Changing the temporal frequency of the same oscillatory input can change not only the size but also the direction of its effect on the mean activity of a recurrent circuit.

Then explain the mechanism at the right level:

E and I do not entrain identically;

their amplitudes and relative phases vary with frequency;

those responses enter recurrent E-I interactions;

nonlinear transfer converts the oscillatory response into a mean component.

Importantly, resonance is part of this but does not determine the sign by itself. Your current Discussion already makes this distinction, although part of it currently sits in the analytic-approximation section that will disappear. Discussion_upd_1

This is where we preserve the conceptual insight from the deleted analytics without retaining the analytic approximation itself.

2.2 Relation to previous work on oscillation-induced rate effects

This is where the present long Comparison with other models goes—but reduced and sharpened.

I think the literature should be divided conceptually, not paper-by-paper:

direct single-neuron precedents for frequency-dependent mean-rate shifts;

network models in which oscillations alter rate-coded transmission, competition or gain;

distinction of your contribution: explicit treatment of mean-rate shifts in an active recurrent E-I population, including sign changes resulting from E/I interactions.

The current draft already contains these categories, but gives too much detail about the exact machinery of each Börgers/Akam/Sherfey model. Discussion_upd_1

The aim is positioning, not reviewing them.

2.3 Harmonic balance and time-averaged phase-plane analysis

I would merge the useful part of the current separate Phase-plane analysis section here.

Not a tutorial on nullclines.

Just:

harmonic balance calculates forced periodic solutions including the mean component;

dropping one mean-rate condition produces nullcline-like curves for the periodically forced system;

this lets oscillation-induced shifts be interpreted geometrically and is especially useful once bistability enters.

The current draft itself says that the stand-alone phase-plane section is too long for a WM-focused paper and proposes moving much of it. Discussion_upd_1

This subsection closes the general method/theory part.

Then we turn to WM.

3. State-dependent oscillatory responses in working memory

This is the bridge section. Important, but not “the central section.”

Probably 3 paragraphs.

3.1 Why state dependence matters

Start from the basic WM fact:

the model has two operating regimes—background and active—and oscillatory input does not act on them equivalently.

Then describe Fig. 3:

different frequency-response curves;

stronger/resonant response in the active state;

weaker response in the background state;

consequently different mean-rate-shift curves.

But explicitly avoid the oversimplification:

different resonance amplitudes alone do not determine the rate shifts.

Instead:

the state changes the whole E/I entrainment pattern, including resonance, amplitudes and phase relations, and those differences produce state-dependent mean effects through recurrent interactions.

That is the theoretical concept people have highlighted to you.

3.2 State-dependent resonance as a general theoretical idea

Here I would spend some Discussion space explaining why it matters beyond the particular WM model.

A circuit's present state changes its effective gain, recurrent coupling and STP state, and therefore changes which frequencies it responds to. In your model, active and background states are therefore different oscillatory filters despite identical anatomy.

This is a strong general concept.

I would keep the extrapolation restrained: don't claim universality, but explain that it creates a mechanism by which frequency can selectively affect one network state more than another.

3.3 Why the chosen alpha/beta–gamma regime is biologically meaningful

Here—not back in the general rate-shift section—I would put a short experimental justification for the particular tuned regime.

Your current text has a large gamma/alpha/beta literature section plus a second section on excitation/inhibition. Discussion_upd_1 I would collapse them into perhaps one or two paragraphs:

gamma is generally associated with increased task-related/informative spiking;

alpha and beta often accompany suppression/protection/deprioritization, with beta more heterogeneous;

therefore the parameter regime was deliberately chosen to instantiate this broad opposition.

And this is where I think you should disclose the tuning issue cleanly:

the qualitative signs were targets of parameter selection; the contribution is therefore a mechanistic account of how a simple circuit can jointly realize these effects, rather than their independent prediction.

That prevents a reviewer from discovering the point and feeling misled.

4. Oscillatory control of WM robustness and state transitions

This is branch 1, and should probably be the largest section or tied with fidelity.

I would merge the current loading, erasure and metastable-retention sections under this single conceptual umbrella.

Probably 4–5 paragraphs.

The unifying statement is:

Once oscillations shift the two states differently, they also move their equilibria relative to the separating saddle and the bifurcation boundaries, thereby changing the stability of stored and incoming representations.

That is the conceptual result behind Figs. 4–8.

4.1 Loading versus protection

This should probably come first because it gives the clearest interpretation of robustness.

Model:

gamma lowers the input needed to destroy the background state → facilitates loading;

weak AB raises it → protects against loading;

transient simulations validate the stationary prediction.

Experimental context, but selective:

gamma/beta changes around encoding in primate WM;

human gamma evidence for encoding/consolidation;

alpha enhancement before distractors / alpha reduction for relevant inputs;

perhaps strongest causal alpha result.

The current draft has far more evidence than needed here. Pages 7–8 are exactly where the literature begins to dominate the argument. Discussion_upd_1

4.2 Stronger oscillatory modulation can change state existence

Now generalize naturally:

weak modulation changes robustness; sufficiently strong modulation crosses the bifurcation.

This gives both:

strong AB → active-state destruction / erasure;

strong gamma → background-state destruction / spontaneous activation.

This is better than treating AB causes WM erasure as an unrelated topic.

The important theoretical message becomes:

graded rate shifts and categorical state switching are different amplitudes of the same mechanism.

Then compare to Dipoppa/Gutkin and Schmidt, because those are close theoretical precedents for oscillation-driven attractor transitions. The current comparison is useful and more directly relevant than much of the experimental post-task rebound excursion. Discussion_upd_1

I would cut most of:

motor beta rebound;

broad post-task rebound taxonomy;

intentional forgetting beyond one concise connection.

4.3 Gamma can selectively stabilize a metastable active state

Then the metastable result.

Its function in this section is not “another gamma result.” It provides a particularly striking form of robustness control:

gamma does not necessarily activate the background state;

after a stimulus places the circuit near the active regime, the same gamma input can sustain it.

That strengthens the state-dependence argument.

The current model comparison—to Lundqvist, your previous work, Schmidt—is already enough. Discussion_upd_1

I would keep experimental support very short, precisely because it is indirect. No requirement for a complete mini-review of activity-silent WM.

Section conclusion

End by synthesizing:

frequency and amplitude jointly control accessibility and persistence of WM states rather than simply adding excitation or inhibition.

That should lead directly into the other branch.

5. Oscillatory control of representational fidelity

This deserves a full section of its own.

Probably 4 paragraphs, perhaps 5 if the new analysis works.

5.1 Differential state shifts control representational contrast

Start with the model quantity directly:

active–background firing-rate separation;

gamma increases it;

AB decreases it;

strong modulation eventually destroys bistability, so increased contrast is not unbounded.

Define the terminology hierarchy explicitly:

inter-state separation → neural contrast/distinguishability → functional interpretation as WM fidelity.

The Results themselves currently say that the rate difference “could be interpreted as WM retention fidelity” because a larger difference should make the representation easier to decode. Results_clean

That is precisely the relationship the Discussion should make explicit rather than silently treating all these words as synonyms.

5.2 Direct WM evidence

Lead with the strongest evidence, not the broadest:

Miller/Bastos/Lundqvist primate work showing more stimulus information/informative spiking during gamma;

weaker or absent information differentiation during beta;

Pesaran if useful.

The current fidelity section already has the right core evidence. Discussion_upd_1

Here is also where you acknowledge the beta discrepancy:

your model predicts a clearer compression of state separation than those studies directly demonstrate for beta. That is a real but bounded mismatch, especially because alpha/beta effects are heterogeneous.

This is exactly the sort of criticism the writing guide recommends addressing rather than burying. 5 Putting results in context

5.3 Triangulation from human WM and non-WM coding studies

This is where your “knitting scattered evidence” is justified.

But make the logic explicit:

human WM: oscillations related to precision, content-specific decoding, causal gamma/alpha effects;

non-WM: oscillations related directly to selectivity, contrast, gain, or information.

Not every paper needs its own sentence.

Womelsdorf belongs naturally here.

5.4 Phase-dependent fidelity — only if the two-pop analysis works

I think this would be a valuable compact paragraph.

The new result would show that the two states differ not just in their mean rates but in their within-cycle responses, causing their instantaneous rate separation to oscillate.

Then connect:

Siegel et al. 2009: beta phase modulates decoding of WM content;

Womelsdorf et al. 2012: gamma phase modulates stimulus selectivity/noise correlations.

Your interpretation would be:

state-dependent entrainment provides one simple route by which oscillatory phase can modulate representational contrast, even though the present work focuses primarily on time-averaged effects.

That remains one logical step beyond the data, which is consistent with the writing guide's caution on speculation. 5 Putting results in context

If the analysis does not work cleanly, this paragraph disappears. Nothing else in the architecture depends on it.

6. Fidelity–robustness tradeoff and broader implications

Now the tradeoff becomes the synthesis, not the place where fidelity first appears.

Probably 2–3 paragraphs.

6.1 The two branches meet

By this point the reader already understands independently that:

oscillations affect robustness/loading;

oscillations affect fidelity/contrast.

Now Fig. 9 combines them:

gamma → greater contrast/fidelity but easier entry of competing input;

AB → stronger protection but lower contrast.

This is much stronger logically than introducing both variables simultaneously in the final section.

6.2 Relation to broader WM theories

Here is where Lorenc, van Ede, prioritized versus protected states, sensory recruitment, etc. become useful.

The question is no longer:

what does every precision model say?

It is:

Is there precedent for the general idea that increasing accessibility/readout quality can increase susceptibility to interference?

The auxiliary list in the current draft already contains several papers directly relevant to that question. Discussion_upd_1

I would use only the few that genuinely articulate this tension.

6.3 Scope and final perspective

This can be the concluding paragraph, or possibly two.

Main limitations worth mentioning because they constrain interpretation:

deliberately tuned, minimal two-population rate model;

oscillations supplied externally rather than generated by the modeled local circuit;

alpha and beta grouped functionally despite biological differences;

inter-state separation is a proxy for fidelity unless strengthened by the new analysis.

But the paragraph should not end as a list of shortcomings.

The final move should be broader:

oscillation-induced mean-rate shifts provide a route by which temporal input structure can control rate-coded representations, with frequency and network state jointly determining both their stability and their distinguishability.

That returns from WM to the broader theory without introducing the future analytic/ring-model research program in detail.

The resulting Discussion arc

So at the highest level:

1. Overall conclusion

↓

2. General phenomenon:
frequency-dependent oscillation-induced mean-rate shifts

↓

3. WM adds state dependence:
different states → different E/I entrainment and rate-shift responses

↓

4. Functional branch A:
attractor robustness → loading, protection, erasure, retention

↓

5. Functional branch B:
inter-state separation → contrast, information, fidelity

↓

6. Synthesis:
fidelity–robustness tradeoff + scope + broader significance

I think this is now a much better structure than either the current Discussion or my earlier proposals.

What happens to the existing Discussion material
Current material	New home
Overview	§1, mostly rewritten
Oscillation-induced activity shifts	§2.1
Analytic approximation/effect reversal	Remove, salvage conceptual mechanism only
General gamma/AB experimental justification	§3.3, much shorter
Comparison with other rate-shift models	§2.2, shorter
Phase-plane analysis	§2.3 + small pieces in §4
Gain function / STP / bistability review	Mostly cut; small amount in §3 if needed
Gamma and AB in WM tasks	Mostly §3.3; functional evidence distributed to §§4–5
Gamma excitation / AB inhibition	§3.3
Loading	§4.1
Loading model comparisons / status quo	§4.1 or §4 conclusion
Erasure	§4.2
Post-task/motor rebound excursion	Mostly cut
Metastable retention	§4.3
Fidelity	§5
Large WM-precision literature notebook	Select a few for §§5–6; remove rest from manuscript
Siegel/Womelsdorf phase material	§5.4 if new analysis succeeds
Tradeoff literature	§6.2
Old drafts / irrelevant / candidate refs	Separate notes file

This directly implements the reverse-outline principle from the writing guide: each paragraph/section should perform one logical job; material serving the same job should be brought together, and material without a role should leave the manuscript. 9 Organization within a section

One thing I would not do

I would not preserve the present repeated internal template:

our results → experiments → models → broader perspective

for each phenomenon.

That parallelism looked attractive, but it is a major reason the Discussion feels review-like. Every section repeatedly leaves your argument to tour three literatures and then returns.

Instead, the new structure uses conceptual parallelism:

first establish the mechanism;

then robustness;

then fidelity;

then combine them.

Within each section, literature appears exactly where it answers a question about the claim.

That is the key structural change I would make before we plan the actual 30 workdays.

Источники
Источники

## Turn 13 — User

I see big asymmetry in this scheme. 4.1-4.3 are each about a specific control mechanism; I guess you meant that each of them should contain both the relevant results and referrences. but in 5, only 5.1 is about results, while 5.2 and 5.3 are reference-only, and then we return to results in 5.4.

## Turn 14 — ChatGPT

Yes. That asymmetry is real, and it would recreate the review-like problem in a subtler form.

In §4 I organized around scientific claims/results, with literature used to interpret each claim:

loading/protection → result + relevant evidence;

erasure/state destruction → result + relevant evidence;

metastable retention → result + relevant evidence.

But in §5 I accidentally switched organizing principles halfway through:

result;

primate literature;

human/non-WM literature;

result again.

That's exactly the sort of zig-zag we are trying to eliminate.

I think §5 should instead be organized around the two possible fidelity results, and the experimental/model literature should live inside those subsections.

5. Oscillatory control of representational fidelity

5.1 Oscillations control time-averaged representational contrast

This is the existing result from Figs. 3/9, potentially strengthened by the average discriminability from the new two-population analysis.

Logical sequence:

active and background states are shifted differently;

therefore their mean firing-rate separation changes with oscillatory frequency/amplitude;

interpret this first as neural contrast/distinguishability and then as a contribution to WM fidelity;

bring in the direct primate WM evidence here because it measures almost exactly the variables we care about: gamma/beta, informative firing, decoding;

then use a smaller amount of human WM and non-WM evidence to broaden support;

address the beta mismatch here rather than creating a separate “limitations” literature subsection.

So all of the present proposed §§5.1–5.3 mostly collapse into one coherent result-centered subsection.

5.2 State-dependent entrainment can make representational contrast phase dependent — only if the new analysis works

This would be the second actual result:

because the two states have different oscillatory responses, their instantaneous firing-rate difference varies over the cycle;

quantify this directly, ideally including phase-dependent discriminability if that falls out cleanly;

then Siegel 2009 becomes the closest WM comparison;

Womelsdorf 2012 becomes the closest non-WM mechanistic parallel;

make clear that phase-dependent coding is a secondary consequence of the same differential entrainment, while the paper's primary focus remains the mean shift.

Then a short concluding paragraph for §5 could say that differential entrainment affects representation at two temporal scales: it changes the mean separation between states and, potentially, modulates that separation within the oscillatory cycle.

That would be a very coherent section.

If the new analysis does not get added, I would not artificially split the fidelity section into three subsections just to match §4. It could simply be one substantial section of perhaps 3–4 paragraphs:

result → direct WM comparison → broader supporting evidence + discrepancy → conclusion.

The scientific asymmetry is legitimate: right now the robustness branch simply contains more distinct demonstrated phenomena than the fidelity branch. What we want to avoid is an organizational asymmetry, where one branch is result-driven and the other becomes a literature review.

So the cleaner middle of the Discussion becomes:

3. State-dependent oscillatory responses in the WM circuit

Mechanistic bridge: state-dependent E/I entrainment and mean-rate shifts.

4. Oscillatory control of WM robustness and transitions

4.1 Loading and protection — results + literature

4.2 Erasure and state activation — results + literature

4.3 Stabilization of metastable WM — results + literature

5. Oscillatory control of representational fidelity

5.1 Time-averaged representational contrast — results + direct and indirect literature

5.2 Phase-dependent representational contrast — new result + literature, if added

6. Fidelity–robustness tradeoff

Now combine the two branches; then discuss related WM ideas of prioritization/protection, limitations, and broader implications.

I like this substantially better. It also reveals something useful about the paper: §4 and §5 are not supposed to be perfectly symmetric in size. They are symmetric in logical status. They are the two consequences of state-dependent rate shifts, but one currently has three demonstrated manifestations and the other one (potentially two) manifestations. Forcing equal subdivision would make the paper worse.

## Turn 15 — User

ok. let's try to lay out bullet points for Discussion, down to paragraph level (i.e. statements within parags). number sections/subcsections/parags all the way down (not statements), e.g. 4.2.1. take into consideration our whole conversation, not only the last part.  adhere to the writing tips from pdfs.

## Turn 16 — ChatGPT

Yes. I would treat this as a working reverse outline, not final headings. Each numbered paragraph below has one logical job; the bullets are the statements that should occur inside it, approximately in C–C–C order. This follows the guides' recommendations that the first Discussion paragraph state the conclusion, that each paragraph be a single logical unit, and that literature be used to contextualize or defend claims rather than form separate mini-reviews. Mensh and Kording, 2017 - Ten s… 9 Organization within a section

The central message I am using to test every paragraph is approximately:

Oscillatory input can shift the mean activity of a recurrent circuit in a frequency-dependent manner through frequency-specific E/I entrainment; in a WM circuit, state-dependent entrainment makes these shifts state dependent, allowing oscillations to control both the robustness and the fidelity of WM states. Harmonic balance provides a framework for analyzing these effects.

Not proposed manuscript wording—just the organizing statement.

1. Overview
1.1 Main conclusion
1.1.1 — Frequency- and state-dependent rate shifts provide a common mechanism for multiple forms of oscillatory WM control

Periodic input can alter not only the temporal modulation of neural activity but also its time-averaged firing rate.

The mean effect can depend strongly on frequency even when the oscillatory input is delivered through the same fixed pathway.

In the WM model, the active and background states respond differently to the same oscillatory input, producing state-dependent mean-rate shifts.

These differential shifts have two main functional consequences: they change attractor robustness and state transitions, and they change the separation/fidelity of neural representations.

Harmonic balance makes the oscillatory response and its mean component accessible within one framework, while the time-averaged phase-plane analysis connects these shifts to WM dynamics.

End on the synthesis: frequency-dependent rate shifts provide a common mechanism through which oscillations can support a surprisingly broad set of WM operations.

Do not: open with the derivation of harmonic balance, list every Result, or introduce the literature here. The first Discussion paragraph should tell the reader what the paper means. Mensh and Kording, 2017 - Ten s…

2. Frequency-dependent oscillation-induced mean-rate shifts

This is the general part of the paper. It should be substantial enough that state dependence does not appear before the underlying phenomenon has been established conceptually.

2.1 Frequency controls the mean effect of oscillatory input
2.1.1 — The same anatomical input can suppress or enhance mean activity depending on its temporal frequency

Establish the basic result from Fig. 1: changing input frequency can change both the magnitude and the sign of the mean firing-rate shift.

Emphasize what is nontrivial: the input pathway and mean input are unchanged; only temporal structure changes.

Explain the basic mechanism without the deleted analytic approximation:

excitatory and inhibitory populations are entrained differently;

their oscillation amplitudes and relative phases vary with frequency;

nonlinear gain converts oscillatory activity into a mean component;

recurrent E/I interactions determine how these components combine into the final mean-rate shift.

Make explicit that resonance alone does not determine the sign of the rate shift. Resonance can strengthen entrainment, but the resulting shift depends on the joint E/I response.

Distinguish this phenomenon from the much more familiar phase-dependent modulation of excitability, spike timing, synchronization, or communication.

Conclude: temporal frequency can therefore serve as a control variable for the mean operating point of a recurrent circuit.

This preserves the important mechanistic insight currently partly contained in the analytic-approximation discussion while dropping claims that depended on that approximation, such as broad parameter-space genericity. The present Discussion already distinguishes response resonance from mean-rate shift. Discussion_upd_1

2.1.2 — Harmonic balance links periodic entrainment to the time-averaged circuit state

State briefly what harmonic balance contributes: it solves the harmonics of the periodically forced system together with the zero-frequency component representing mean activity.

Note that it reproduces the relevant oscillatory amplitudes and mean shifts seen in direct simulations.

Introduce the time-averaged r_e/r_i curves as the geometrical extension: their intersections identify mean forced states and allow oscillation-induced equilibrium shifts to be visualized.

Emphasize usefulness rather than derivation: this is what later allows rate shifts to be translated into changes in bistability and robustness.

Mention synaptic dynamics/STP only insofar as they show that the framework can incorporate the ingredients used in the WM model.

Conclude: the method connects oscillatory entrainment to familiar rate-model concepts such as equilibria, bistability, and bifurcations.

The detailed construction belongs in Methods; the Discussion only needs why this particular representation is useful. The current separate phase-plane discussion is therefore mostly absorbed here. Results_clean

2.2 Relation to previous theories of oscillation-induced rate modulation
2.2.1 — Mean-rate shifts have precedents, but have rarely been treated as the main population-level object

Begin by acknowledging that oscillatory forcing changing average firing is not unprecedented.

Use a small set of the closest single-neuron precedents: Voronenko & Lindner, Franzen et al., Stark et al.

Explain what they establish: oscillatory input can produce frequency-dependent changes of mean spiking, sometimes with resonant structure.

Then delimit the present contribution:

recurrent E/I population rather than isolated neuron;

already active circuit;

mean-rate effect depends on the joint entrainment of interacting populations;

sign reversal can occur under the same input configuration.

Avoid “first,” “unique,” or “generic.”

Conclude that the paper moves the rate-shift problem from isolated response properties toward recurrent population dynamics. Discussion_upd_1

2.2.2 — Existing oscillatory routing and competition models contain related rate effects but usually emphasize timing-based mechanisms

Group Börgers/Kopell, Akam/Kullmann, Sherfey, etc. as one conceptual family rather than summarizing each paper at length.

Their models show that oscillatory frequency/coherence can alter signal throughput, competition, selectivity, or average output.

In many of them, the main explanation involves spike timing, coherence, disinhibitory windows, synchronization, or locking rather than the shift of the mean equilibrium itself.

The present framework complements these accounts by explicitly extracting the mean-rate component and following its effect on circuit state.

If useful, note that some previous mechanisms could in principle also be examined from this mean-shift perspective when a stable periodic regime exists.

Conclude: oscillation-induced rate shift is not proposed as the only way oscillations influence computation, but as an underexamined component that can coexist with timing-based effects. Discussion_upd_1

Cut from this section: detailed tours of every Börgers paper, long alpha-specific mechanistic excursions, Kopell examples whose relationship is uncertain.

3. State-dependent oscillatory responses in the WM circuit

This is the hinge from the general theory to WM. It is important, but it does not by itself contain the robustness branch.

3.1 Active and background states respond differently to the same oscillatory input
3.1.1 — WM state changes both oscillatory entrainment and the resulting mean-rate shift

Introduce the bistable model simply: the background and active regimes are two different operating states of the same circuit.

Fig. 3 shows substantially different frequency-response curves in these states, including stronger gamma-band resonance in the active state.

The excitatory and inhibitory populations both show state-dependent responses; the effect is therefore not adequately described as a single excitatory resonance curve.

The resulting mean-rate shifts also differ between states:

gamma has a much larger positive effect in the active regime;

low-frequency input has a stronger negative effect there;

the background regime is comparatively insensitive over much of the same range.

Differential mean shifts already change active–background separation.

Conclude: the same oscillatory signal is interpreted differently depending on the current network state.

Fig. 3 directly supports different oscillatory responses and different mean shifts; the subsequent robustness claims require Fig. 4 onward. Results_clean

3.1.2 — State-dependent resonance is one component of a broader state-dependent E/I response

Explain why changing circuit state can change its frequency response:

the operating point on nonlinear gain functions changes;

effective recurrent interactions differ;

STP changes E–E coupling between low- and high-activity regimes.

These properties can modify resonance and the relative entrainment of E and I.

Emphasize the distinction raised in our discussion:

state-dependent resonance is theoretically important;

but resonance amplitude alone does not specify the state-dependent mean-rate shift;

the whole E/I entrainment pattern and nonlinear recurrent transformation matter.

Do not claim that the Results quantitatively decomposed the contributions of gain, STP, amplitudes, and phase unless such an analysis is actually added.

Generalize one step: a fixed anatomical projection can have frequency- and state-specific functional effects without rewiring or changing its mean strength.

Conclude that state dependence adds conditionality to frequency-based control.

This is where state-dependent resonance gets real prominence without being made to explain effects it does not by itself establish.

3.2 Biological interpretation of the selected alpha/beta–gamma regime
3.2.1 — The model is a tuned mechanistic synthesis of a broad experimental opposition between gamma and lower-frequency activity

State openly that the parameter regime was deliberately chosen so gamma raises active-state activity while alpha/beta lowers it, and to reproduce related qualitative WM effects.

Therefore the signs are not emergent predictions of unconstrained parameter selection.

Explain what the model does contribute: one compact mechanism is sufficient to reproduce and relate a surprisingly broad set of experimentally motivated effects.

Give only the broad empirical basis needed for this choice:

gamma commonly accompanies stronger local/informative spiking;

alpha is frequently associated with reduced excitability or suppression;

prefrontal beta often opposes gamma/informative spiking in WM, although its relationship to absolute rate is more heterogeneous.

Be explicit that alpha and beta are grouped functionally in the model, not claimed to be biologically identical.

Conclude: later alpha/beta-versus-gamma comparisons should be interpreted as a mechanistic instantiation of this broad opposition, not a detailed fit to every frequency band or dataset. Discussion_upd_1

This paragraph replaces most of the current standalone “Gamma and AB in WM tasks” + “Gamma excitation / AB inhibition” sections.

4. Oscillatory control of WM robustness and state transitions

This is the first major WM branch.

4.1 Loading new information versus protecting the background state
4.1.1 — Frequency-dependent rate shifts change the threshold for entering the active WM state

Define the functional question: how readily can external input destabilize the background regime and load a representation?

The critical tonic offset at which the background state disappears provides a stationary measure of this susceptibility.

Alpha raises this threshold by making the background state more robust; gamma lowers it by bringing the system closer to loss of the background state.

The finite-stimulus simulations validate the stationary interpretation:

alpha blocks a stimulus that would otherwise load;

gamma permits a weaker stimulus to load.

Importantly, the weak oscillatory inputs do not simply switch the state when delivered after stimulus processing; their effect is specific to the interaction with incoming input.

Conclude: weak oscillations can regulate access to WM, rather than merely add generic excitation or inhibition. Results_clean

4.1.2 — Experimental alpha/beta–gamma dynamics are consistent with opposite gate-in and protection regimes

Lead with the most direct primate evidence:

gamma rises and beta falls during stimulus encoding;

gamma is strongest where stimulus-informative spiking occurs;

lower-frequency activity recovers as the task moves away from encoding.

Use the strongest human evidence as a complementary level:

gamma associated with actual encoding/consolidation rather than sensory presentation alone;

posterior alpha decreases for relevant incoming information;

alpha increases when anticipated distractors should be blocked or ignored.

Add causal stimulation evidence only if it cleanly supports susceptibility to input.

Avoid explaining each experiment separately; group them by gate-in versus protection.

Conclude that the model supplies an attractor-level mechanism for a functional opposition already suggested across these experimental literatures.

The current draft contains more than enough references for this paragraph; the work is primarily selection and compression, not additional searching. Discussion_upd_1

4.2 Stronger oscillatory input can destroy or create WM states
4.2.1 — Graded robustness changes and categorical state switching are two amplitudes of the same mechanism

Return to Fig. 4: weak inputs move stable and unstable equilibria without eliminating bistability.

Increasing amplitude continues the same displacement until a bifurcation is crossed.

Strong alpha removes the active state, so an ongoing representation collapses to background.

Strong gamma removes the background state and can drive the circuit into the active regime.

The key point is continuity: rate modulation → robustness change → state elimination does not require a new mechanism at each stage.

Treat strong-gamma spontaneous activation mainly as the symmetric dynamical consequence of the model; do not force a strong biological claim if direct evidence is lacking.

Conclude that oscillatory amplitude determines whether frequency-dependent control remains modulatory or becomes state switching. Results_clean

4.2.2 — Strength-dependent lower-frequency control provides the closest link to proposed protection-versus-clearance regimes

Schmidt et al. is the strongest conceptual precedent: moderate beta associated with stabilization/protection and larger beta with clearance.

The model gives a concrete attractor interpretation of such amplitude dependence: weak AB increases protection against competing input, whereas stronger AB eliminates the active state itself.

Human findings on alpha increase during de-prioritization or removal can be mentioned as compatible indirect evidence.

Oscillation-driven WM-erasure models such as Dipoppa/Gutkin and Schmidt should be compared here, because they address the same functional outcome.

Acknowledge that experimental evidence for an actual oscillation-driven bifurcation is indirect; the model proposes one mechanistic route rather than demonstrating that biology literally crosses this particular bifurcation.

Conclude on the useful comparison, not on the uncertainty.

Cut: the long detour through motor beta rebound and a general taxonomy of post-task rebounds. The current draft already shows how easily this section expands sideways. Discussion_upd_1

4.3 Gamma can selectively stabilize metastable WM activity
4.3.1 — Gamma can maintain an active representation without globally forcing the circuit into the active state

Introduce the modified model only as needed: without oscillations it lacks a stable active equilibrium but has slow post-stimulus dynamics near its remnant.

Gamma shifts the system into the bistable regime and creates a stable active state.

After a stimulus, gamma therefore sustains the elevated representation for as long as it is present.

Crucially, the same gamma input applied to the background state does not by itself activate the circuit in this parameter regime.

This is a particularly clear example of conditional/state-dependent control rather than generic gamma excitation.

Conclude: oscillatory input can selectively stabilize activity that has already been recruited by a stimulus. Results_clean

4.3.2 — The result extends existing links between gamma, reactivation, and metastable WM

Place it first against metastable/activity-silent WM models with STP.

Lundqvist-type models show gamma accompanying transient reactivation, but gamma there is largely a consequence/signature of reactivation rather than the external stabilizing signal considered here.

Your previous work on gamma-supported metastable WM is a closer theoretical precedent and can establish continuity.

Other relevant models can be added only if they specifically address oscillatory support of metastable retention.

Direct experimental evidence that gamma causally stabilizes an otherwise metastable WM representation appears sparse; do not manufacture an experimental section from indirect papers.

Frame this result as a mechanistic possibility consistent with gamma-linked reactivation and as one consequence of oscillation-induced attractor shifts.

Close the whole robustness branch: oscillations can regulate both access to and persistence of WM states.

The current Discussion already has the core model literature; this is not a section that should trigger another major literature search. Discussion_upd_1

5. Oscillatory control of representational fidelity

This is the second major WM branch, equal in conceptual status to robustness even though it currently contains fewer distinct phenomena.

5.1 Oscillations alter time-averaged representational contrast
5.1.1 — State-dependent rate shifts change the neural separation of active and background representations

Begin with the directly measured model quantity: difference between active- and background-state firing rates.

Because the two states have different rate-shift responses, oscillations can change this separation without changing circuit anatomy.

Gamma increases inter-state separation over the relevant regime; alpha/beta decreases it.

Gamma's effect is bounded: beyond an optimal range the two-state regime itself is lost, so “more gamma” does not imply unlimited improvement.

Establish terminology carefully:

inter-state separation is the direct model quantity;

representational contrast/distinguishability is the immediate neural interpretation;

fidelity/readoutability is the functional WM interpretation.

If the planned two-WM-module noisy analysis succeeds:

show that changes in separation translate into changes in statistical discriminability/decoder performance;

use this to strengthen, rather than replace, the simple separation measure.

Conclude that state-dependent rate shifts provide a direct way for oscillations to regulate how prominently retained information stands out from background activity. The current Results explicitly motivate the separation measure as a proxy for readout/fidelity. Results_clean

5.1.2 — Primate WM data provide unusually direct evidence linking gamma to informative spiking

Give these studies priority because they jointly measure oscillations and neuronal information during WM.

In monkey PFC:

stimulus information in spiking is higher during gamma bursts;

information covaries with gamma burst rate;

gamma is strongest at informative recording sites;

across regions, information dynamics track gamma positively and lower-frequency activity negatively.

Pesaran-type results can support content-specific gamma outside PFC if needed.

Then state the limitation precisely:

gamma-related enhancement closely parallels the model;

beta data more often show weak/absent information enhancement or suppression than a clearly demonstrated compression of active–background firing-rate separation.

Do not retune the model around that discrepancy.

Explain why it does not invalidate the mechanism: the model captures a broad alpha/beta-versus-gamma regime, while the exact magnitude and sign of beta's contrast effect are not claimed to fit every dataset.

Conclude that gamma has the strongest direct experimental correspondence; the lower-frequency side is supported more indirectly. Discussion_upd_1

5.1.3 — Human WM and non-WM coding studies broaden support for oscillation-dependent fidelity

Explicitly tell the reader why the evidence is being triangulated: experiments jointly measuring oscillation, firing-rate contrast, and WM are rare.

Same cognitive phenomenon, less direct neural measure: human WM studies connect lower posterior alpha to better recall precision/content prioritization, while gamma patterns can carry retained content and gamma tACS can improve recall precision.

Same neural/coding phenomenon outside WM: gamma can improve selectivity or reduce noise correlations; Womelsdorf is particularly useful.

Related theoretical work: Börgers/Kopell-type oscillatory competition and contrast mechanisms can be cited here only for the aspect relevant to separation/selectivity; avoid re-summarizing material already discussed in §2.2.

These literatures are complementary, not equivalent measurements of “fidelity.”

Conclude that they make oscillatory control of representational contrast biologically plausible without implying that firing-rate separation is identical to behavioral precision. Discussion_upd_1

5.2 Phase-dependent representational contrast (conditional on the new analysis)
5.2.1 — State-dependent entrainment can modulate fidelity within each oscillatory cycle as well as on average

In two otherwise identical WM modules occupying different states, active and background populations have different within-cycle responses.

Their instantaneous firing-rate difference should therefore vary over oscillatory phase, in addition to having a shifted time average.

If the noisy readout/decoder is used, quantify whether discriminability itself becomes phase dependent.

This provides a natural bridge to Siegel et al. 2009, where WM information depended on beta phase.

Womelsdorf et al. 2012 provides a non-WM parallel in which gamma phase affects stimulus selectivity and noise correlations, while gamma power also relates to coding quality.

Explain the theoretical point: mean-rate and phase-dependent coding effects can be two consequences of the same differential entrainment rather than mutually exclusive explanations of oscillatory function.

Keep the scope explicit: phase-dependent coding is a secondary implication; the present paper remains centered on oscillation-induced changes of mean activity.

Fallback if the new analysis is not done: no §5.2 subsection. Reduce this to 1–2 speculative sentences near the end of §5.1.3, or omit it. Do not create a literature-only subsection.

6. Fidelity–robustness tradeoff, scope, and implications
6.1 Oscillatory control couples representation quality to susceptibility to new input
6.1.1 — The robustness and fidelity branches produce a common tradeoff

Bring together only results already established:

gamma increases inter-state separation but lowers the excitation needed to destabilize the background state;

alpha/beta reduces separation but raises the loading threshold.

Therefore the same oscillatory manipulation that makes a representation more prominent can make the circuit more permissive to new input, and vice versa.

The tradeoff is not an independent mechanism; it follows from the differential movement of the two WM states and their boundaries.

Preserve the important amplitude qualification:

gamma has an optimal range for contrast;

sufficiently strong forcing can eliminate bistability altogether.

Distinguish the directly demonstrated result from the schematic extension in Fig. 9:

the model directly measures active/background separation and the background-state loading threshold;

replacement of one item by a distractor in a multi-population WM system is an interpretation/hypothesis, not directly simulated in the current single-module model.

If the two-module analysis is added, explain exactly which part of this extrapolation it now tests.

Conclude: oscillations provide a possible control axis between representation prominence and protection from interference. Results_clean

6.1.2 — The proposed tradeoff parallels distinctions between prioritized/accessibile and protected WM states

Use only literature that actually addresses this tension.

Van Ede-type sensory recruitment arguments: high-resolution sensory representations can gain precision while becoming more susceptible to sensory interference.

Lorenc et al.: prioritization and distractor susceptibility provide another close behavioral analogy.

De Vries: prioritized representations can interact with current input, whereas prospectively relevant ones may be shielded.

Myers/TMS can be added if it directly strengthens the point that prioritized/excitable representations become more perturbable.

Do not expand into generic capacity–precision/resource literature unless a paper specifically helps explain this accessibility-versus-protection tradeoff.

Conclude that the model supplies one oscillatory circuit mechanism that could shift representations along a distinction already proposed in WM theory. The current notes already contain several close candidates; this subsection should require selection, not broad new searching. Discussion_upd_1

6.2 Scope of the interpretation
6.2.1 — The tuned minimal model establishes mechanistic compatibility and sufficiency, not emergence or uniqueness

Reiterate only as much as needed that several qualitative alpha/gamma effects were targets of parameter selection.

Therefore the model does not independently predict that biology must show those signs.

Its stronger contribution is that one simple E/I+STP circuit and one oscillatory input pathway can express many of these effects through a common rate-shift mechanism.

Alternative biological mechanisms can coexist with this one.

The particular division into alpha/beta versus gamma is an idealization of a heterogeneous empirical literature.

Experimental support comes from several partially overlapping domains because direct WM experiments jointly measuring oscillations, state-dependent firing rates, robustness, and fidelity are rare.

Conclude positively: simplicity is useful here because it exposes relationships among effects that are harder to isolate in more detailed models.

6.2.2 — Several functional interpretations extend beyond quantities directly represented by the model

The present WM system is a minimal bistable module, not a full multi-item population code.

Inter-state firing-rate separation is therefore a neural contrast measure and only a proxy for behavioral fidelity unless the new noisy-decoding analysis strengthens this link.

Loading threshold measures susceptibility of the background state to excitation; distractor-induced rewriting in a multi-representation circuit is a one-step extrapolation.

Oscillatory input is externally imposed and sinusoidal rather than generated by the modeled circuit; the paper addresses the response to oscillatory drive, not the biological source of alpha/beta/gamma.

Harmonic balance describes stationary periodic regimes; transient loading claims are supported separately by direct simulation, which is why Figs. 7–8 together matter.

Conclude by delimiting rather than undermining: these simplifications isolate the proposed interaction between oscillatory temporal structure and rate-coded circuit states.

This is the expert-facing paragraph the Discussion guide recommends: identify what the methods do and do not establish, then explain why the conclusion remains useful. Mensh and Kording, 2017 - Ten s…

6.3 Broader conclusion
6.3.1 — Oscillatory temporal structure can serve as a control dimension for rate-coded network states

Return from the WM details to the general question.

Oscillations need not influence neural computation only through within-cycle spike timing; their temporal structure can also reshape the time-averaged state of a recurrent circuit.

Because E/I entrainment depends on frequency, the same anatomical input can produce qualitatively different mean effects at different frequencies.

Because entrainment also depends on circuit state, the effect of a given frequency can itself be conditional on the representation currently active.

In WM, this provides a common mechanism for regulating state accessibility, persistence, and representational contrast.

Harmonic balance provides a tractable way to connect the periodic dynamics to these time-averaged computational consequences.

A single restrained future-facing sentence can note that extending the framework to interacting populations could test how these effects control competition and fidelity among multiple representations.

Final sentence should return to the conceptual contribution, not future work: oscillatory frequency and network state together can determine how strongly a recurrent circuit represents information and how readily that representation can change.

What this structure deliberately does not preserve

There are about 22 paragraphs here if the phase-dependent analysis is included, ~21 without it. At roughly 110–160 words each, this points toward a Discussion around 3,000–3,500 words, perhaps somewhat longer once citations are inserted. That seems realistic given how much science you need to cover, while still being far shorter than the present working document.

Several current pieces should lose their status as standalone topics:

no analytic-approximation section;

no separate tutorial on nullclines;

no separate gain-function/STP literature review;

no generic “gamma and AB in WM” review section;

no separate “experimental support” subsections detached from the result they support;

no long post-movement-beta/rebound excursion;

no broad inventory of WM precision models;

no standalone phase-coding literature unless the new result exists.

The guides' reverse-outline test is useful here: every paragraph above can be summarized by one clause, and adjacent paragraphs do different jobs while building on previous conclusions. 9 Organization within a section The main repeated concept is intentionally the rate-shift mechanism; everything else should have one principal home, which is the anti-zig-zag rule that the present Discussion needs most. Mensh and Kording, 2017 - Ten s…

The part I am least certain about is §3.2.1: whether the tuning disclosure + broad biological alpha/beta/gamma justification can comfortably fit into one paragraph without becoming overloaded. Conceptually they belong together—“why this parameter regime, and what should we claim from it?”—but when we later outline the actual references, it may turn out cleaner as two short paragraphs. Everything else currently looks paragraph-stable to me.

Источники
Источники

## Turn 17 — User

evaluate these bullet points based on writing tips, matching to the paper material, logical flow, repetitions, size balance, and completeness of supporting material.

## Turn 18 — ChatGPT

The overall architecture is strong now, but the paragraph-level outline still has several problems that would make the finished Discussion longer and more repetitive than necessary. The main issue is that I over-expanded the outline after getting the large-scale logic right.

The writing guides give a useful standard here: a Discussion paragraph should have one identifiable job; later paragraphs should build on earlier conclusions; literature should contextualize important findings and answer likely criticism, not make every result into a mini-review. 9 Organization within a section 5 Putting results in context Mensh & Kording also explicitly recommend scrutinizing the role of every paragraph at the outline stage, before investing in prose. Mensh and Kording, 2017 - Ten s…

Overall assessment

The six-section arc is good and I would keep it:

general rate shift → state dependence → state stability/transitions → fidelity → tradeoff/scope.

It matches the actual Results much better than the current Discussion. The Results really do support a general frequency-dependent rate-shift phenomenon, then state-dependent responses, then bifurcation/state-transition effects, loading, metastable retention, and finally state separation/tradeoff. Results_clean

But I would reduce the planned Discussion from 23 paragraphs to roughly 17–19. At 23 paragraphs, several are likely to become 180–250 words once references are inserted, pushing us back toward a 4,000+ word Discussion and recreating the present problem.

The main changes I would make are:

Issue	Assessment
Large-scale logic	Strong
Match to Results	Mostly strong; a few mechanistic claims need softening
Paragraph unity	Mixed; ~5 paragraphs are overloaded
Repetition	Too much in the current bullet outline
WM/method balance	Better, but general-method section can still shrink
Literature completeness	Already sufficient for most sections
Need for more literature work	Limited to a few narrow gaps
Likely final size as outlined	Too long unless compressed
1. Overview
1.1.1 — Keep, but simplify

This paragraph has the correct function. The Discussion guide specifically recommends putting the overall conclusion first and stating it directly. 5 Putting results in context

The problem is that the bullets currently ask this single paragraph to do almost everything:

mean-rate shifts;

frequency dependence;

state dependence;

robustness;

fidelity;

harmonic balance;

phase-plane analysis;

broad synthesis.

That is acceptable as an outline of the paper, but not all deserve equal space in the opening paragraph.

I would keep only four moves:

oscillatory input can produce frequency-dependent mean-rate shifts;

these shifts become state dependent in the WM circuit;

they affect both state stability/transitions and representational separation;

harmonic balance provides the framework used to analyze them.

The phase-plane details can wait.

Verdict: keep, tighten.

2. Frequency-dependent oscillation-induced mean-rate shifts

This section is scientifically justified. Your earlier correction was important: the general phenomenon is itself a substantial contribution, so the paper should not rush immediately into state dependence.

But the outline currently allocates four paragraphs here. That is probably one too many for a WM-emphasized paper.

2.1.1 — Strong and well matched to the paper

This is one of the best paragraphs in the outline.

The current Discussion already contains almost exactly the material needed: frequency changes E/I amplitudes and phase relationships; recurrent interactions therefore differ across frequencies; nonlinear transfer converts oscillatory responses into mean-rate shifts. Discussion_upd_1

One qualification matters after deleting the analytic approximation. The bullets currently say recurrent E/I interactions “determine” how components combine into the final mean shift and emphasize that resonance does not determine the sign. The latter is conceptually important and consistent with the current theory, but without the analytic section we should be careful not to present a quantitative causal decomposition that the retained Results no longer demonstrate.

So the Discussion can say the effect can be understood in terms of frequency-dependent E/I entrainment and nonlinear recurrent interactions, rather than claiming we separately established the contribution of each factor.

Also, formally the model has a fixed input configuration; “same anatomical pathway” is the biological interpretation. I would probably use “same input pathway/configuration” at first and make the anatomical point afterward.

Verdict: keep; central paragraph.

2.1.2 — Useful, but too method-like

This paragraph risks repeating Methods and Results.

The Discussion guide explicitly warns against excessive Results repetition. 5 Putting results in context And the current Methods already explain in detail how the mean r_e/r_i curves are constructed. Results_clean

What the Discussion needs is only:

harmonic balance treats the oscillatory harmonics and mean component together;

the nullcline-like construction turns the resulting mean shift into a geometrical description of equilibria/bistability;

this is what enables the later WM interpretation.

Probably 80–120 words, not a full methodological explanation.

Verdict: keep but compress aggressively.

2.2.1 + 2.2.2 — I would merge them

This is the clearest place where the outline risks reproducing the current review-like Discussion.

The existing draft already has plenty of material on direct single-neuron precedents and oscillatory routing/competition models, and it is explicitly too detailed about individual Börgers/Akam/Sherfey mechanisms. Discussion_upd_1

Two consecutive literature-only paragraphs would slow the paper right before reaching WM.

I would make one positioning paragraph:

direct precedents show frequency-dependent mean-rate shifts at the neuron level;

network/routing models show oscillation-dependent changes in average output, competition, or transmission;

our distinction is explicit treatment of the time-averaged equilibrium of a recurrent E-I circuit and its later consequences for bistability.

That is enough.

Supporting material: already more than sufficient. No more literature search needed here.

Verdict: merge 2.2.1 and 2.2.2.

So §2 becomes three paragraphs, not four.

3. State-dependent oscillatory responses

The conceptual role of this section is good: it is the hinge, not the center of the whole paper.

3.1.1 — Strong

This matches Fig. 3 well.

The Results directly show different frequency responses in background and active states and different mean shifts; they also explicitly show that alpha decreases and gamma increases inter-state separation. Results_clean

It should not mention robustness, which only appears with the phase-plane/bifurcation analysis later. That fixes the concern you raised earlier.

Verdict: keep.

3.1.2 — Important concept, but currently overclaims mechanism

This paragraph needs revision.

The first half is good:

state-dependent resonance deserves emphasis;

resonance is only one component of the broader state-dependent E/I response;

differing entrainment can make the same input functionally conditional on current state.

But the current bullets say:

gain operating point changes;

effective recurrent interactions differ;

STP changes E-E coupling;

“these properties modify resonance...”

Those things are all plausible and some are inherent in the model, but the Results do not contain a decomposition showing how much each causes the observed state dependence. The Results establish the state dependence itself, not a causal partition among gain, STP, and recurrent coupling.

So I would make this paragraph more conceptual:

the two states differ in operating point and effective circuit properties;

accordingly they have different E/I entrainment profiles;

the present analysis does not isolate which state-dependent property contributes most;

the general consequence is conditional frequency sensitivity.

That is stronger scientifically because it does not claim more than the data.

Literature gap: this is one place where the supporting literature is relatively thin. Because state-dependent resonance is becoming a major conceptual point, it would be useful eventually to identify a very small number of precedents on operating-state-dependent resonance/frequency response. But this should be a bounded search, not another literature project.

Verdict: keep, soften causal decomposition; narrow literature gap.

3.2.1 — Overloaded; split

This is the paragraph I was already uncertain about, and on review I think it definitely contains two separate logical jobs.

One job is:

The model was deliberately tuned, so its contribution is mechanistic sufficiency/unification rather than emergence or prediction of the alpha/gamma signs.

The other is:

The selected alpha/beta–gamma regime is nevertheless motivated by a broad experimental pattern.

Those are different argumentative purposes. Under the reverse-outline rule, they should be separate. 9 Organization within a section

I would therefore have:

3.2.1 — Interpretive status of the tuned model

qualitative signs were tuning targets;

do not claim emergence;

contribution is that one simple circuit mechanism can jointly realize many effects.

3.2.2 — Biological basis of the chosen frequency regime

gamma/informative spiking;

alpha suppression/inhibition;

beta more heterogeneous but often opposed to gamma in WM;

alpha and beta are grouped functionally, not equated biologically.

The current Discussion already contains far more references than needed for the latter.

Supporting material: complete. No additional human gamma search is needed just to make this paragraph defensible.

4. Oscillatory control of WM robustness and state transitions

I would slightly rename this section:

Oscillatory control of WM state stability and transitions

“Robustness” is used in several senses in the paper—distance to saddle, critical loading offset, resistance to distractors. “State stability and transitions” is more exact and comfortably includes loading, erasure, and metastable stabilization.

This is the largest WM section, appropriately.

4.1.1 — Strong

The Results clearly support:

critical offset as a stationary proxy for loading susceptibility;

alpha raising it;

gamma lowering it;

direct transient simulations validating the prediction;

weak oscillations affecting loading only when present during the stimulus rather than simply switching an already established state.

This is a good Discussion paragraph because the result is summarized only enough to support the new interpretation: oscillations regulate access to WM.

Verdict: keep.

4.1.2 — Supporting material is sufficient; strict pruning required

There is already a large amount of relevant literature on:

primate gamma/beta during encoding;

informative sites;

human gamma at encoding/consolidation;

alpha suppression for relevant input;

alpha increase for distractor protection;

some causal alpha evidence. Discussion_upd_1

The problem is not incompleteness. It is abundance.

One paragraph is enough if organized by gate-in vs protection, not species.

I would explicitly prohibit additional broad searching here unless we later discover a factual hole.

Verdict: keep one paragraph; literature complete.

4.2.1 — Strong

The Results clearly show the continuous progression from weak equilibrium displacement to state loss under stronger forcing. Results_clean

This paragraph has a real conceptual job beyond repeating results:

rate modulation, robustness changes, and categorical switching can be different strengths of the same oscillation-induced deformation of the attractor landscape.

That is worth emphasizing.

Strong gamma activation should probably occupy one sentence. Strong alpha erasure is the more biologically developed side.

Verdict: keep.

4.2.2 — Too many jobs; split differently

The current bullet paragraph tries to contain:

Schmidt's weak/strong beta hypothesis;

human alpha de-prioritization;

Dipoppa & Gutkin;

Schmidt's model;

experimental caveat;

protection-versus-clearance synthesis.

That will turn into another 300-word paragraph.

The existing Discussion has enough detail for two genuinely different comparisons:

A. Closest theoretical precedents for oscillation-induced erasure.
Dipoppa/Gutkin and Schmidt produce similar functional outcomes through different fast/synchronization mechanisms; your model gives a time-averaged attractor-shift account. This is scientifically informative and directly positions the mechanism. Discussion_upd_1

B. Weak versus strong lower-frequency control.
Schmidt's proposed moderate-beta protection versus strong-beta clearance; primate post-trial beta and human alpha de-prioritization provide experimental context. Discussion_upd_1

Those are separate logical jobs and deserve two concise paragraphs if retained.

Crucially, do not restore the motor-beta-rebound excursion. The current draft demonstrates exactly how this topic can escape into a general review. Discussion_upd_1

Verdict: split into two concise paragraphs; existing literature sufficient.

4.3.1 — Strong and worth retaining

The Results directly show:

metastable activation without gamma;

gamma-induced bistability;

maintenance only while gamma is present;

gamma alone failing to activate background.

The most interesting interpretation is indeed conditional stabilization rather than generic excitation.

Verdict: keep.

4.3.2 — Mostly complete despite weak experimental support

The model literature is already adequate: activity-silent/STP frameworks, Lundqvist reactivation, your previous work, Schmidt-type oscillatory stabilization. Discussion_upd_1

The current notes clearly show that the experimental section is unfinished. But I do not think that means the paper is incomplete.

The correct solution is not to search until a direct experiment appears. It is to say:

models and experiments link gamma to reactivation/active WM;

direct causal evidence that gamma stabilizes an otherwise metastable trace is limited;

the present result therefore provides a mechanistic possibility/prediction.

That satisfies the Discussion guide's instruction to be explicit about what the evidence does and does not establish. 5 Putting results in context

Verdict: keep; no major new experimental literature search required.

5. Oscillatory control of representational fidelity

This section needs the most revision from my previous bullet outline.

I had partly reintroduced the exact asymmetry you objected to: result paragraph followed by two literature paragraphs.

5.1.1 — Too overloaded in one way, too isolated in another

The core is good:

direct model quantity = inter-state firing-rate separation;

interpretation = representational contrast/distinguishability;

higher-level interpretation = fidelity/readoutability;

gamma increases and AB decreases it;

effect is amplitude/frequency dependent.

But the optional noisy decoder analysis should not be appended to the end of this paragraph. If added, it is a genuine new result and should get its own paragraph.

Also, this paragraph should already make contact with the strongest direct primate evidence rather than leaving all contextualization for later.

I would make it:

5.1.1 — Mean inter-state separation provides an oscillation-sensitive measure of representational contrast

model result;

terminology hierarchy;

immediately compare to direct primate gamma/informative-spiking evidence;

acknowledge the weaker beta correspondence.

That creates a true Discussion paragraph: result → interpretation → closest literature → caveat.

The current draft already has strong supporting material for this. Discussion_upd_1

Current 5.1.2 + 5.1.3 — combine

A second paragraph can broaden the interpretation:

5.1.2 — Human WM and non-WM coding results support a broader link between oscillatory state and representational quality

human alpha and recall precision;

gamma content specificity / gamma tACS;

Womelsdorf-type selectivity/noise-correlation evidence;

clarify that these measure related, not identical, quantities.

This is technically literature-heavy, but it remains part of one result-centered subsection, rather than becoming separate “primate evidence / human evidence / models” subsections.

The supporting material is already rich.

No more broad fidelity search is needed.

5.2.1 — Good if the new analysis exists

If the two-population analysis works, this is legitimately a second fidelity result:

mean separation changes;

instantaneous separation also oscillates;

perhaps noisy discriminability follows it;

phase therefore becomes another dimension of representational contrast.

That gives a clean reason to discuss Siegel and Womelsdorf.

Womelsdorf 2012 is already summarized in the working Discussion. Discussion_upd_1

Actual gap: Siegel 2009 does not appear to be developed in the current Discussion material I searched. That is one reference we should verify and summarize accurately before drafting this paragraph.

This is a small, defined literature task, not a topic search.

If the analysis is not added, delete the subsection rather than leave a phase-coding literature paragraph.

Verdict: conditional keep; one specific literature item needs checking.

6. Tradeoff, scope, implications
6.1.1 — Strong synthesis, but keep it short

This paragraph is justified even though it repeats facts from §§4–5, because its job is to combine them into a conclusion that neither branch establishes alone.

Fig. 9 itself explicitly combines loading threshold and inter-state separation.

But it should not re-explain all frequency/amplitude curves. Something like:

gamma increases separation while lowering the loading threshold;

AB does the converse;

thus representational prominence and protection can be opposed control objectives.

Then the multi-item replacement interpretation can be clearly marked as an extrapolation.

Verdict: keep, concise.

6.1.2 — Good, and literature is already sufficient

The strongest material is exactly what is already in the notes:

Lorenc;

Van Ede;

de Vries;

perhaps Myers/TMS.

These directly concern prioritized/accessibile versus protected representations.

The capacity/precision literature—Roggeman, Wei, Standage—is much more sideways. I would not include it merely because it also contains the word “tradeoff.”

This is a good example of the writing guide's advice to contextualize the essential conclusion rather than every loosely related result. 5 Putting results in context

Verdict: keep; prune aggressively; no more search.

6.2 is currently the weakest part of the outline

The two planned scope paragraphs repeat caveats that are already handled better where they arise.

6.2.1 repeats:

tuning → already §3.2;

alpha/beta idealization → already §3.2;

sufficiency rather than emergence → already §3.2.

6.2.2 repeats:

fidelity proxy → already §5.1;

multi-item rewriting extrapolation → already §6.1;

stationary loading approximation → already §4.1.

This violates both the anti-zig-zag rule and the paragraph-organization advice: once an issue has been resolved where it becomes relevant, dragging it back near the end makes the reader reopen a closed thread. Mensh & Kording explicitly warn against returning repeatedly to noncentral topics. Mensh and Kording, 2017 - Ten s…

I would replace 6.2.1 + 6.2.2 with one short global scope paragraph containing only limitations that genuinely apply to the entire paper and have not already been addressed:

minimal two-population WM module;

imposed sinusoidal oscillatory input rather than locally generated rhythms;

therefore the study isolates the consequences of oscillatory drive rather than its biological origin;

perhaps one sentence that the framework treats a deliberately simplified regime to expose the mechanism.

Everything else belongs earlier.

Verdict: merge drastically.

6.3.1 — Keep, but reduce

The final paragraph currently contains seven prospective statements and risks becoming another summary of the whole Discussion.

Its job should be simpler:

broaden from WM to the general implication that temporal structure can regulate mean rate-coded circuit states;

emphasize joint dependence on frequency and network state;

mention harmonic balance as a tool for studying this;

end with the central significance.

I would avoid a specific future plan involving interacting populations/ring models. It is scientifically natural, but it adds another thread and could invite the obvious “why wasn't this done here?” question. The writing guide specifically warns against future experiments that make the current story look incomplete. 5 Putting results in context

Verdict: keep, simplify.

Revised size balance

After these changes, I would aim roughly for:

Section	Paragraphs	Approx. role
1. Overview	1	5–7%
2. General rate-shift theory/method	3	15–18%
3. State dependence + tuned regime	3–4	15–18%
4. State stability/transitions	6–7	30–35%
5. Fidelity	2–3	15–20%
6. Tradeoff/scope/conclusion	3–4	15–18%

That gives roughly 18 paragraphs, perhaps 19 if the new phase-dependent analysis is included.

Importantly, most of the Discussion is then WM-related. The general method/rate-shift material remains substantial enough to establish the broader contribution, but it no longer dominates.

A realistic target would be ~2,700–3,200 words, not 3,500–4,500. Given the current project history, I would regard that difference as strategically important.

Literature status

This is probably the most useful conclusion for planning your work.

The outline does not reveal a general literature deficit. Quite the opposite: for most sections you have substantially more material than you need.

Topic	Status
General oscillation-induced rate shifts	Enough / excess
Routing/competition precedents	Excess
Gamma vs alpha/beta general physiology	Excess
WM loading/protection	Enough / excess
WM erasure	Enough
Metastable gamma retention	Enough modeling; sparse experiments, but acceptable
Fidelity/direct primate evidence	Strong
Human fidelity/precision	Enough
Non-WM gamma contrast/selectivity	Enough
Fidelity–robustness tradeoff	Enough
General state-dependent resonance precedent	Relatively thin
Phase-dependent WM fidelity	Need to verify/add Siegel 2009 if analysis is included

So I would impose a very strong rule now:

no open-ended literature searches.

There are only two potentially justified targeted searches/checks:

a few close precedents for state-dependent resonance / operating-point-dependent frequency response, because this has become a major theoretical concept;

Siegel et al. 2009 and perhaps one closest companion paper, but only if the new phase-dependent analysis is actually added.

The metastable experimental section should not trigger a third search project. Sparse direct evidence is itself an acceptable state of the field.

The biggest substantive corrections I would make to the outline

There are four:

First, merge the two general-literature paragraphs in §2.

Second, split the tuning disclosure from the biological justification in §3; the former is an interpretive caveat, the latter is empirical context.

Third, revise §5 so it does not revert to result → primate review → human review. Make the closest primate evidence part of the paragraph interpreting the mean-separation result, with only one broader evidence paragraph afterward.

Fourth, collapse the two end-of-paper limitations paragraphs into one. Most limitations should be handled exactly where the corresponding claim is made, which is both more coherent and more persuasive.

With those changes, I think the outline is close to being stable enough to plan the actual work around.

Источники
Источники

## Turn 19 — User

ok, write revised bullet points

## Turn 20 — ChatGPT

Below is the revised paragraph-level outline. I’m treating each numbered paragraph as one logical unit; the bullets are the statements/functions inside it, not necessarily sentence-by-sentence wording. This follows the writing guides’ emphasis on one job per paragraph, a Discussion that begins with the conclusion, and literature used to contextualize claims rather than drive the organization. 5 Putting results in context 9 Organization within a section

1. Overview
1.1 Main conclusion
1.1.1 — Frequency- and state-dependent mean-rate shifts provide a common mechanism for oscillatory WM control

Periodic input can alter the time-averaged firing rate of a recurrent E-I circuit, not only its moment-to-moment activity.

The magnitude and sign of this shift can depend strongly on input frequency even when the input configuration is unchanged.

In the WM circuit, the oscillatory response and resulting mean-rate shift additionally depend on whether the circuit occupies the background or active state.

These differential effects have two major WM consequences:

they alter state stability and transitions;

they alter inter-state separation and representational fidelity/contrast.

Harmonic balance provides a framework for relating periodic entrainment to these time-averaged effects.

Conclude with the unifying point: a simple circuit receiving the same oscillatory input can realize several different WM-control operations through frequency- and state-dependent rate shifts.

2. Frequency-dependent oscillation-induced mean-rate shifts
2.1 Oscillatory frequency can control mean circuit activity
2.1.1 — The same input can suppress or enhance mean activity depending on frequency

Establish the basic Fig. 1 result: different frequencies of the same periodic input can produce opposite shifts of mean firing rate.

Emphasize why this matters: temporal structure alone can change the circuit’s mean operating point.

Explain the mechanism at the level supported by the retained paper:

E and I populations are entrained with frequency-dependent amplitudes and phase relationships;

nonlinear gain converts oscillatory activity into a non-zero mean component;

recurrent E-I interactions shape the resulting population-level rate shift.

Distinguish oscillatory resonance from mean-rate shift:

resonance can amplify the periodic response;

response amplitude alone does not specify the sign or magnitude of the mean shift.

Distinguish the phenomenon from better-studied effects of oscillations on spike timing, coherence, and phase-dependent excitability.

End with the conceptual implication: frequency can provide a control dimension for the mean activity of a fixed recurrent circuit. The present draft already contains the core material for this argument. Discussion_upd_1

2.1.2 — Harmonic balance makes the mean component of periodically forced activity accessible

Briefly explain what the method contributes, without repeating the derivation:

oscillatory harmonics and the zero-frequency component are solved together;

the zero-frequency component gives the time-averaged activity under forcing.

Note that the method agrees with direct simulations for the relevant oscillatory responses and mean shifts.

Introduce the time-averaged r_e–r_i curves only by function:

they provide a geometrical view of the mean forced states;

later they allow oscillation-induced rate shifts to be interpreted as changes in bistability and state stability.

Mention that the framework accommodates the synaptic dynamics/STP used in the WM model only if needed.

Conclude that harmonic balance connects oscillatory entrainment to the equilibrium-like quantities used to understand rate-based circuit computation. The detailed construction remains in Methods. Results_clean

2.2 Relation to previous oscillation-dependent rate effects
2.2.1 — Previous studies contain related mean-rate effects, but usually address different levels or emphasize timing-based mechanisms

Start with the closest precedents:

single-neuron studies directly demonstrate frequency-dependent shifts in average firing under oscillatory input;

network/routing/competition models show oscillation-dependent changes in average output, transmission, selectivity, or competitive outcome.

Avoid individual mini-summaries of each Börgers/Akam/Sherfey paper.

Explain the distinction of the present work:

an active recurrent E-I circuit;

explicit focus on its time-averaged state;

mean effects arising from interacting population responses;

later extension to bistability and WM.

Emphasize complementarity:

mean-rate shifts need not replace timing/coherence mechanisms;

both may operate in the same circuit.

If useful, note that harmonic balance could provide a complementary way of examining the mean component of some previously studied oscillatory mechanisms.

Conclude by positioning oscillation-induced mean-rate shift as an underexamined population-level consequence of periodic forcing, rather than claiming a unique mechanism. The current Discussion contains more literature than is needed for this paragraph. Discussion_upd_1

3. State-dependent oscillatory responses in the WM circuit
3.1 WM state changes the response to oscillatory input
3.1.1 — Background and active WM states have different frequency-dependent E/I responses and mean-rate shifts

Introduce the two states as different operating regimes of the same bistable circuit.

Fig. 3 shows different frequency-response profiles in the two states, including substantially stronger gamma-range resonance in the active state.

Emphasize that the relevant quantity is the joint E/I response, not only excitatory resonance.

The resulting mean-rate shifts are also state dependent:

gamma raises active-state firing substantially more than background firing;

lower-frequency input suppresses the active state more strongly;

the background state is comparatively insensitive over much of the same range.

Differential rate shifts therefore already change active–background firing-rate separation.

Do not introduce robustness here; Fig. 3 does not establish it.

Conclude: the functional effect of a given oscillatory input depends on the state occupied by the circuit. Results_clean

3.1.2 — State-dependent resonance is part of a broader state-dependent entrainment mechanism

Explain the conceptual source of state dependence without claiming a decomposition that was not performed:

the background and active states occupy different operating points;

effective circuit properties therefore differ between them;

their E/I populations consequently respond differently to the same frequencies.

State-dependent resonance is an important manifestation of this difference and deserves explicit emphasis.

But resonance alone is insufficient to explain the state-dependent rate shifts:

E/I amplitudes;

relative phases;

nonlinear transformation;

recurrent interactions
all contribute to how periodic entrainment changes the mean.

Do not assign quantitative causal contributions to gain slope, STP, or individual connections unless an explicit analysis supports them.

Generalize one step: identical anatomy can support different frequency selectivity and different mean effects depending on current network state.

Conclude that frequency-based control can therefore be conditional on network state, rather than globally excitatory or inhibitory.

3.2 Interpretation of the chosen alpha/beta–gamma regime
3.2.1 — The tuned model should be interpreted as a mechanistic synthesis, not an emergent prediction

State clearly that several qualitative properties of the WM regime were targets of parameter selection:

alpha inhibition of the active state;

gamma excitation;

opposite effects on inter-state separation;

opposite effects on the loading threshold. Results_clean

Therefore the paper does not claim that these signs emerged unexpectedly from unconstrained parameters.

The theoretical contribution is different:

one minimal E-I+STP circuit;

one fixed oscillatory input configuration;

one common frequency-dependent rate-shift mechanism
can jointly realize many experimentally motivated WM effects.

Emphasize the explanatory question: why can one simple circuit reproduce such a diverse set of operations?

Answer at the high level: because frequency-dependent entrainment and mean-rate shifts themselves depend on circuit state.

Conclude that the model demonstrates mechanistic compatibility and sufficiency rather than uniqueness.

3.2.2 — The selected gamma versus alpha/beta opposition is broadly motivated by WM physiology

Provide only the empirical justification needed for the chosen regime.

Gamma:

commonly associated with stronger local/task-related/informative spiking;

particularly relevant in primate WM.

Alpha:

frequently associated with reduced excitability, suppression, or protection from irrelevant input.

Beta:

often opposes gamma/informative spiking in primate WM;

its relationship to absolute firing rate is less uniform than alpha’s.

State explicitly that grouping alpha and beta is a useful functional simplification of the model, not a claim that the rhythms are physiologically identical.

Conclude that the selected parameter regime captures a broad empirical opposition whose specific functional consequences are examined next. The current Discussion already contains ample references for this paragraph. Discussion_upd_1

4. Oscillatory control of WM state stability and transitions
4.1 Loading new information versus protecting the background state
4.1.1 — Oscillation-induced attractor shifts change the threshold for loading information into WM

Introduce the functional question: how easily can incoming excitation destabilize the background state and load a representation?

Use the critical tonic offset as a stationary measure of susceptibility to loading.

Alpha increases the critical offset, making the background state harder to destabilize.

Gamma decreases it, making the background state easier to destabilize.

Direct transient simulations confirm the functional interpretation:

alpha can prevent a normally effective stimulus from loading;

gamma can allow a normally ineffective stimulus to load.

Weak oscillatory input applied after the stimulus does not simply switch the established state, showing that these effects cannot be reduced to a generic additive excitation/inhibition.

Conclude that oscillations can regulate access to WM by changing the stability of the state encountered by incoming input. Discussion_upd_1

4.1.2 — Experimental gamma and alpha/beta dynamics are consistent with opposite gate-in and protection regimes

Organize the evidence by function, not by species.

Gate-in:

primate gamma rises and beta falls during encoding;

gamma is strongest at sites/times carrying stimulus information;

human gamma is linked to encoding/consolidation rather than stimulus presence alone.

Protection:

posterior alpha decreases for relevant incoming information;

alpha increases when distractors are anticipated or irrelevant information should be suppressed;

lower-frequency activity tends to recover after encoding in primate WM.

Include causal stimulation results only if they specifically strengthen the input-gating interpretation.

Do not attempt to reconcile every alpha/beta task dependence here.

Conclude that the model provides an attractor-level mechanism for the experimentally suggested opposition between admitting and shielding information. The literature base in the current draft is already sufficient. Discussion_upd_1

4.2 Increasing oscillation strength can turn graded stability changes into state switching
4.2.1 — Modulation, robustness changes, and state elimination form a continuous dynamical progression

Weak oscillatory input shifts stable and unstable states while bistability remains.

Those shifts change the relative stability of active and background states.

Increasing oscillation amplitude continues the deformation until a bifurcation is reached.

Strong alpha eliminates the active state, producing loss of the retained representation.

Strong gamma can eliminate the background state and drive the circuit into the active regime.

Emphasize continuity: these are not separate mechanisms added to explain different behaviors.

Instead:

small shifts → rate modulation;

larger shifts → changed transition thresholds;

still larger shifts → loss of one attractor.

Conclude that oscillatory amplitude determines whether frequency-dependent control remains modulatory or becomes categorical state switching. Results_clean

4.2.2 — Previous erasure/protection models and experiments provide related outcomes through partly different mechanisms

Use only the closest theoretical comparisons:

Dipoppa/Gutkin;

Schmidt et al.

Explain the important comparison rather than each model's full machinery:

previous work also links oscillatory regimes to preservation or loss of WM;

those models often emphasize synchrony, oscillatory state transitions, or other fast mechanisms;

the present model shows how a similar functional outcome can follow from a shift of the time-averaged attractor structure.

Schmidt’s distinction between moderate beta supporting maintenance/protection and stronger beta promoting clearance is especially relevant to the model’s amplitude dependence.

Use human alpha de-prioritization/forgetting and primate lower-frequency rebound only as concise compatible context.

State that experiments do not establish that biological WM literally undergoes the particular bifurcation in this model.

Conclude that oscillation-induced mean-state displacement provides one possible circuit mechanism linking weak protection and stronger clearance effects.

Exclude: the long motor-beta/post-movement rebound detour currently present in the notes. Discussion_upd_1

4.3 Gamma can selectively stabilize metastable WM activity
4.3.1 — Gamma can maintain stimulus-recruited activity without globally activating the circuit

Introduce the modified regime: without gamma, the stimulus produces elevated activity that is metastable and eventually decays.

Gamma changes the attractor structure so that a stable active state exists.

Once a stimulus recruits the high-activity regime, gamma can maintain it.

The same gamma input presented while the circuit remains in background does not activate it in this parameter regime.

Therefore the result is not simply “gamma excites the circuit.”

It demonstrates state-conditional stabilization: the effect of gamma depends on whether a representation has already been recruited.

Conclude that oscillatory input can regulate the persistence of WM activity as well as its accessibility. Results_clean

4.3.2 — The result connects gamma-linked reactivation with theoretical metastable and activity-silent WM

Place the result against models in which STP or other slow variables support latent/metastable WM states.

Compare with Lundqvist-type models:

gamma accompanies/reactivates active representations;

but there gamma is not necessarily the external stabilizing signal modeled here.

Use your previous gamma-supported metastable-WM work and other close theoretical precedents as stronger mechanistic comparisons.

Acknowledge that direct experimental evidence for gamma causally stabilizing an otherwise metastable WM state is sparse.

Do not respond to this gap with a broad literature search.

Frame the present result as a mechanistic possibility consistent with gamma-linked WM activation/reactivation rather than as an experimentally established operation.

Close §4 by synthesizing: oscillatory input can control both entry into and persistence of WM states.

5. Oscillatory control of representational fidelity
5.1 Time-averaged representational contrast
5.1.1 — State-dependent rate shifts allow oscillations to control the separation between active and background representations

Begin with the directly measured quantity: the difference between active- and background-state firing rates.

Because the two states respond differently to oscillatory input, their time-averaged separation changes with frequency and amplitude.

Gamma increases this separation over the relevant regime; alpha/beta decreases it.

Very strong modulation cannot indefinitely improve or reduce separation because eventually one of the two states ceases to exist.

Establish terminology carefully:

inter-state separation = direct model quantity;

representational contrast/distinguishability = immediate neural interpretation;

WM fidelity/readoutability = functional interpretation.

Bring in the strongest direct primate WM evidence here, rather than in a separate literature subsection:

informative spiking/decodability is enhanced during gamma;

information covaries positively with gamma and negatively or weakly with lower-frequency activity.

Address the beta mismatch explicitly:

the primate studies more clearly support gamma-related enhancement than a beta-induced reduction of active/background separation;

the model should therefore not be presented as quantitatively reproducing the beta result.

Conclude that the experimental correspondence is strongest for gamma, while the lower-frequency fidelity effect remains a broader mechanistic interpretation. The current Discussion already contains the main supporting studies. Discussion_upd_1

5.1.2 — A direct noisy-readout analysis can test whether firing-rate separation translates into discriminability (if added)

Use the planned two-module analysis as a focused bridge between the model variable and its functional interpretation.

Two otherwise identical E-I modules occupy the active and background states.

Add noise and quantify how well the two states can be distinguished from their activity.

Prefer a simple measure such as d′, ROC/AUC, or straightforward decoder performance rather than introducing an unnecessarily complex classifier.

Test whether oscillation-induced changes in mean state separation produce corresponding changes in mean discriminability.

Keep this analysis distinct from transition robustness:

choose conditions in which the states remain stable;

avoid making decoder failure primarily reflect spontaneous state switching.

Conclude that this analysis either strengthens the use of “fidelity” directly or, if the relationship proves complicated, defines the limits of the simple separation proxy.

If this analysis is not added, delete this paragraph rather than replacing it with literature.

5.1.3 — Human WM and non-WM coding studies provide complementary support for oscillation-dependent representational quality

Explain why evidence must be triangulated: experiments jointly measuring oscillations, firing-rate separation, and WM information are rare.

Human WM evidence:

alpha changes associated with recall precision/prioritization;

gamma carrying retained content or gamma stimulation affecting recall precision, where the evidence is sufficiently strong.

Direct coding effects outside WM:

gamma-related changes in selectivity, contrast, or information;

Womelsdorf-type results are especially useful because they link oscillatory strength to coding quality.

Related theoretical contrast/competition work such as Börgers/Kopell can be cited here only for the aspect relevant to representational separation; do not repeat §2.2.

Make explicit that behavioral precision, decodability, neural selectivity, and firing-rate separation are related but non-identical quantities.

Conclude that these literatures support the functional interpretation of the model while leaving the model's own quantity precisely defined.

5.2 Phase-dependent representational contrast (conditional on the two-module analysis)
5.2.1 — Differential entrainment can modulate representational contrast within the oscillatory cycle as well as in the mean

Because active and background states have different oscillatory E/I responses, their instantaneous firing rates should not remain separated by a constant amount over the cycle.

The two-module analysis gives the time course of this separation directly.

Test whether instantaneous contrast/discriminability changes systematically with oscillatory phase.

Interpret this as another consequence of state-dependent entrainment, not a separate phase-coding mechanism added to the model.

Connect to Siegel et al. 2009:

WM information varies with beta phase.

Connect to Womelsdorf et al. 2012:

stimulus coding/selectivity depends on gamma phase, while gamma strength also affects coding quality.

Use the comparison to make a restrained theoretical point:

mean-rate and phase-dependent coding effects can arise together when different representations/states are entrained differently.

Keep the hierarchy explicit: the paper remains primarily about oscillation-induced mean-rate shifts; the phase effect is an additional consequence of the same dynamics.

If the new analysis is omitted, delete §5.2 rather than leaving a reference-only phase-coding section.

6. Fidelity–robustness tradeoff, scope, and broader significance
6.1 Fidelity and protection are coupled by the same oscillatory control
6.1.1 — Gamma and alpha/beta move representational contrast and loading susceptibility in opposite functional directions

Bring together the two branches already established:

gamma increases active–background separation but lowers the excitation required to destabilize the background state;

alpha/beta decreases separation but raises the loading threshold.

Therefore greater representational contrast can coincide with greater susceptibility to incoming information, whereas stronger protection can coincide with reduced contrast.

Emphasize that the tradeoff is a synthesis, not another independent mechanism.

It follows because the same oscillatory manipulation acts differently on the two WM states and their attractor boundaries.

Keep the multi-item interpretation clearly one step beyond the simulated model:

the present model measures loading into an active state;

actual replacement of one stored item by a distractor would require interacting representations.

Relate the result briefly to WM theories distinguishing prioritized/accessibile representations from protected/deprioritized ones:

van Ede;

Lorenc;

de Vries;

Myers/TMS if directly relevant.

Avoid generic capacity–precision literature unless it specifically addresses the accessibility/protection tension.

Conclude that oscillations may provide a circuit-level control axis between representational prominence and resistance to interference.

6.2 Scope of the mechanism
6.2.1 — The simplified model isolates one mechanism without claiming a complete biological account of alpha, beta, gamma, or WM

Keep only limitations not already handled where their claims arise.

The WM system is a minimal bistable E-I module rather than a full multi-item population code.

Oscillations are imposed as periodic inputs rather than generated locally, so the paper studies the effects of oscillatory drive, not the biological origin of the rhythms.

The sinusoidal forcing and functional alpha/beta grouping intentionally simplify real oscillatory waveforms and heterogeneous frequency-band physiology.

Alternative timing-, synchrony-, or communication-based oscillatory mechanisms can coexist with the mean-rate mechanism studied here.

These simplifications are useful because they isolate the relationship between input frequency, circuit state, and time-averaged activity.

Do not repeat here:

that the model was tuned (§3.2.1);

the beta fidelity discrepancy (§5.1.1);

the separation/fidelity distinction (§5.1);

the multi-item extrapolation (§6.1.1).

6.3 Broader conclusion
6.3.1 — Oscillatory temporal structure can control both the mean state and the functional role of rate-coded neural representations

Return from WM to the broader theoretical issue.

Oscillations need not influence neural computation only through spike timing or within-cycle excitability.

Frequency-dependent E/I entrainment can also shift the time-averaged operating point of a recurrent circuit.

Because the entrainment itself depends on network state, identical oscillatory input can have different effects on different representations or circuit regimes.

In the WM model, this common mechanism controls:

accessibility of states;

persistence of states;

separation/fidelity of representations.

Harmonic balance provides a tractable link between the periodic dynamics and these time-averaged consequences.

Do not end with a detailed future-work program.

End on the conceptual contribution: oscillatory frequency and current network state jointly determine how strongly a recurrent circuit represents information and how readily that representation can change.

This gives 19 core paragraphs, plus up to 2 conditional paragraphs for the new two-module/fidelity analysis. That is a better target than the previous 23-paragraph version: the general-theory part remains substantial, but the majority of the Discussion is now devoted to the WM consequences, and most literature appears inside the paragraph whose result it actually interprets rather than as a separate review layer. Mensh and Kording, 2017 - Ten s…

Источники
Источники

## Turn 21 — User

good. now evaluate this version

## Turn 22 — ChatGPT

This version is substantially better, but I would not freeze it yet. The large-scale architecture is now right; the remaining issues are mostly at the paragraph-order level. I see one important logical problem in §4, plus several smaller issues of paragraph overload and repetition.

The writing guides give the right tests here: each paragraph should be one logical step, later material should build on conclusions already established, and the Discussion should not repeatedly reopen topics once they have been dealt with. 9 Organization within a section Mensh & Kording make the same point as avoiding zig-zag and minimizing the number of loose threads the reader must retain. Mensh and Kording, 2017 - Ten s…

Overall

The six-part architecture works:

rate shift → state dependence → robustness/transitions → fidelity → tradeoff → scope/significance.

It matches the actual Results and gives WM considerably more weight without demoting the general rate-shift contribution. The paper's two main WM branches are now recognizable.

The current outline is also much better about literature: most references have a specific argumentative job instead of constituting stand-alone reviews. That directly addresses the biggest problem in the existing Discussion. Discussion_upd_1

My assessment:

Aspect	Assessment
Overall scientific architecture	Strong
Match to Results	Strong
General/WM balance	Good
Paragraph unity	Mostly good; several overloaded paragraphs
Logical progression	One significant problem in §4
Repetition	Moderate, manageable
Literature completeness	Mostly already sufficient
Scope for further literature search	Very small
Expected length	Reasonable if paragraphs stay disciplined
1. Overview
1.1.1 — good

This paragraph now does what the Discussion-opening guide asks: states the conclusion rather than replaying the Introduction or methods. 5 Putting results in context

The bullets are comprehensive without being conceptually scattered:

frequency-dependent mean shift;

state dependence;

robustness branch;

fidelity branch;

harmonic balance as framework.

I would make sure that during drafting the harmonic-balance sentence remains subordinate. The memorable message should concern what oscillations do, not how you calculated it.

No structural change needed.

2. Frequency-dependent rate shifts

The content is right. The order may not be optimal.

Current order:

phenomenon/mechanism;

harmonic-balance method;

relation to previous work;

WM.

That creates a mild pattern:

science → method → field context → science again.

I think this would flow slightly better as:

frequency-dependent rate shift and E/I mechanism;

relation to existing oscillation/rate literature;

harmonic balance + time-averaged phase plane as the framework that lets you take this phenomenon into bistable WM.

That gives:

what we found → where it fits → what the framework lets us do next.

The last paragraph would naturally end with bistability and therefore lead directly into §3.

This is not urgent enough to rewrite anything now, but I would change the outline order before drafting.

2.1.1 — very strong

This is one of the key Discussion paragraphs and is well matched to Fig. 1.

Particularly good is the explicit distinction between:

resonant oscillatory response

and

oscillation-induced mean-rate shift.

That distinction will matter again under state dependence.

One caution: without the analytic approximation, avoid wording that implies you quantitatively decomposed the shift into E/I amplitudes, phases, gain nonlinearities, and recurrence. The retained Results support the interpretation that these jointly matter, not a causal partition among them.

So phrases like:

“can be understood from…”

are safer than:

“is caused by X, with Y determining the sign…”

The current Discussion already contains the relevant mechanistic material. Discussion_upd_1

2.1.2 — good, but must remain short

This could easily become a Methods recap.

Its proper job is only:

Why does harmonic balance help us think about the biological/computational question?

The nullcline-like construction especially should be described by what it buys you, not how it is calculated. The full construction is already in Methods. Results_clean

Target perhaps 100–130 words.

2.2.1 — good

Combining the single-neuron and network precedents was the right change.

I would keep the Börgers/Akam/Sherfey material extremely compressed. Your current Discussion notes already contain enough detail to write several paragraphs, which is precisely the danger. Discussion_upd_1

Literature status: complete. No more searching here.

3. State dependence

This section is now conceptually accurate.

3.1.1 — very good

It stays within what Fig. 3 actually demonstrates:

state-dependent entrainment;

state-dependent resonance;

state-dependent mean shift;

change of inter-state separation.

Importantly, it does not claim robustness yet.

That fixes the earlier overreach.

3.1.2 — important, but watch repetition with §2.1.1

There is a potential duplicate:

§2.1.1 explains:

E/I amplitudes + phases + nonlinear transformation + recurrent interactions → rate shift.

§3.1.2 currently explains essentially the same list again.

The paragraph should instead take the mechanism in §2.1.1 as established and ask only:

Why does that same mechanism become state dependent?

So I would make its internal logic more like:

§2 showed that mean shift depends on the joint E/I response;

Fig. 3 shows that this joint response changes strongly with WM state;

resonance is one conspicuous manifestation of the change;

therefore the whole rate-shift function becomes conditional on current state.

You do not need to enumerate amplitude/phase/nonlinearity/recurrent interactions a second time.

That will make state-dependent resonance stand out more, not less.

Supporting literature

This remains the one area where your manuscript material is relatively sparse.

Because state-dependent resonance is now an explicit theoretical contribution, a bounded search for perhaps 2–4 close precedents on operating-state-dependent resonance/frequency response is justified.

But the search question must be narrow. Not:

“state-dependent oscillations in cortex”

but something like:

“same circuit/population has different resonance or frequency response depending on baseline activity/operating state.”

This is one of only two literature tasks I currently think is worth doing.

3.2.1 — strong

The tuning disclosure now has a clean argumentative purpose and belongs here.

It protects the paper from a serious possible criticism:

You chose parameters to get these signs, so why are you presenting them as discoveries?

Your answer becomes:

The signs were constructed; the common mechanism relating the diverse consequences is the theoretical contribution.

That is good.

3.2.2 — good, but keep it very compact

This is the first place where repetition with later experimental sections could creep back in.

Here the refs should establish only:

why gamma-positive / lower-frequency-negative is a sensible regime;

why alpha/beta grouping is an approximation.

Do not already discuss:

loading;

informative gamma;

distractor protection;

fidelity.

Those belong in §§4–5.

Otherwise the reader will see Lundqvist/Bastos three times.

Literature status: more than sufficient.

4. This section still has the main logical problem

The paper has two major WM branches:

robustness / attractor transitions

inter-state separation / fidelity

Section 5 starts correctly by establishing the second branch itself.

Section 4, however, currently starts immediately with one specific consequence:

loading.

The general robustness result from Figs. 4–5 does not get its own foundational paragraph until current §4.2.1—and by then loading has already been discussed.

That reverses the logic.

This is especially important given the correction you made earlier: Fig. 3 does not establish robustness. Therefore §4 has to establish robustness before using it to explain loading.

I would reorder §4
4.1 — Oscillations alter the robustness of WM states

A new/reworked first paragraph should establish the branch:

Fig. 4 shows that weak forcing moves the stable states relative to the separating saddle;

alpha and gamma alter the background and active states in opposite directions;

therefore oscillations change how resistant each state is to perturbation;

this is distinct from the inter-state-separation effect already visible in Fig. 3;

larger shifts can eventually eliminate an attractor, setting up later subsections.

This is essentially the weak-forcing half of current §4.2.1.

Then the section becomes:

4.1 General attractor robustness
4.2 Loading/protection
4.3 Erasure/state elimination
4.4 Metastable stabilization

That is much cleaner.

It also creates excellent parallelism with §5:

§4: differential shifts affect attractor robustness.
§5: differential shifts affect representational separation.

Then each branch develops its consequences.

I think this is the single most important change needed before freezing the outline.

Current 4.1.1 → future loading paragraph

Very good once robustness has already been established.

Then the logic becomes:

background-state robustness changes → therefore loading threshold changes → transient simulations confirm the interpretation.

That is stronger than introducing the critical offset from scratch.

Current 4.1.2 — good

The gate-in/protection organization is much better than species-by-species discussion.

No new literature work needed.

Current 4.2.1 — should be divided conceptually

As above:

weak equilibrium/saddle displacement belongs in the new opening robustness paragraph.

Then the erasure subsection can focus on:

larger forcing continues those shifts;

bifurcation eliminates a state;

strong alpha erases active;

strong gamma eliminates background.

This eliminates repetition and makes the amplitude-continuity argument clearer.

Current 4.2.2 — acceptable

This is somewhat dense, but it has one identifiable job:

compare the model's protection/erasure continuum with the closest previous mechanisms and experiments.

Theoretical comparisons to Dipoppa/Gutkin and Schmidt are directly relevant and worth preserving.

I agree with explicitly excluding the motor-beta excursion.

Literature status: sufficient.

4.3.1 and 4.3.2 — strong

These work very well as result + contextualization.

The metastable result has a particularly useful theoretical role because it shows that gamma's action depends on what the circuit is already doing:

cannot activate background, but can stabilize stimulus-recruited activity.

That is a strong concrete illustration of the broader state-dependent principle from §3.

The direct experimental literature remains weak, but the paragraph now handles that honestly rather than trying to fill the hole artificially.

No more broad search needed.

5. Fidelity

The scientific logic is good, but I think 5.1.1 is now too overloaded.

It currently does all of this:

defines the direct model result;

discusses amplitude dependence;

establishes terminology;

argues from contrast to fidelity;

presents the closest primate evidence;

discusses the beta discrepancy.

That can easily become 250–300 words.

And because fidelity is one of the two major WM branches, it deserves more room structurally.

I would split it
5.1.1 — State-dependent shifts control mean representational contrast

Only the model and interpretation:

state separation changes;

gamma versus AB;

bounded by bistability;

separation → contrast/distinguishability → fidelity/readoutability.

End by saying this predicts corresponding changes in neural discriminability.

5.1.2 — Primate WM provides the closest experimental correspondence

informative spiking/decoding during gamma;

lower-frequency relation;

especially direct Miller/Bastos/Lundqvist evidence;

beta discrepancy;

conclude exactly what agrees and what does not.

This is technically an evidence paragraph, but it is not a detached literature review. Its explicit question is:

Does the closest experiment support the interpretation of the result in 5.1.1?

That is a legitimate Discussion unit.

Then current broader evidence becomes 5.1.3.

This would also give fidelity more appropriate visual weight relative to the robustness branch.

Conditional noisy-readout paragraph

If you do the analysis, I would place it before the experimental correspondence, or possibly immediately after 5.1.1:

model separation;

noisy discriminability;

closest primate evidence;

broader evidence.

That keeps all the paper's own evidence together before moving outward into literature.

The writing guide's general principle is to use observations as evidence for the new ideas being discussed, rather than repeatedly narrating Results. 5 Putting results in context This ordering fits that nicely.

5.1.3 broader triangulation — good

This paragraph now has a clear purpose:

because exact WM + oscillation + firing-rate contrast evidence is rare, evaluate convergent evidence along the two adjacent dimensions.

That is precisely the kind of theoretical synthesis you want to do.

Two cautions:

Keep human WM and non-WM coding visibly distinct. Do not write as if alpha-related recall precision and gamma-related orientation selectivity measure the same thing.

Börgers/Kopell should probably get only a short callback here. They already have their main home in §2.2.

Supporting literature is abundant enough.

5.2 Phase-dependent contrast

If the analysis works, this is strong and worth including.

In fact, it would do something valuable conceptually:

mean-rate effects and phase-dependent coding cease to look like competing explanations.

Different state-dependent periodic responses naturally produce both:

Δ
r
ˉ

and

Δr(t).

That makes the connection to Siegel and Womelsdorf much more than decorative citation.

However, the literature claims need exact checking before drafting—especially Siegel 2009. This is the second bounded literature task I would preserve.

The outline appropriately keeps phase dependence secondary.

6. Tradeoff and conclusion
6.1.1 — overloaded again

The first half is the climax of the paper:

fidelity and protection move in opposite directions.

Then the paragraph shifts into:

Van Ede;

Lorenc;

de Vries;

Myers.

Those are two different jobs.

I would restore two paragraphs here.

6.1.1 — The model produces a fidelity–robustness tradeoff

Pure synthesis:

gamma increases contrast, lowers loading threshold;

AB does the converse;

same mechanism produces both;

multi-item replacement remains extrapolation.

End strongly.

6.1.2 — This tradeoff resembles prioritized versus protected WM states

Then:

Van Ede;

Lorenc;

de Vries;

perhaps Myers.

This is the place for literature.

That separation is worth an extra paragraph because §6.1.1 is probably the most important WM conclusion of the paper after the general mechanism. It should not share its paragraph with four outside theories.

6.2 Scope

Good, but I would trim one repetition.

The bullet:

“functional alpha/beta grouping intentionally simplifies...”

has already been explicitly discussed in §3.2.2.

No need to reopen it.

The genuinely global limitations are:

minimal bistable E-I unit rather than multi-item network;

externally imposed periodic input;

sinusoidal/stationary forcing;

harmonic balance addresses periodic steady regimes;

other oscillatory mechanisms can coexist.

The stationary-periodic limitation is actually worth adding explicitly here. It is central to the method, and you deal with its relevance to loading by using direct transient simulations.

That is an expert-facing methodological qualification genuinely appropriate to the Discussion. The writing guide explicitly recommends explaining why methodological limitations do not invalidate the interpretation. 5 Putting results in context

6.3 Final paragraph

Good conceptually, but it can be shorter than the bullet list suggests.

There will necessarily be some repetition of 1.1.1, and that's fine: the Discussion guide even notes that a long Discussion can profitably return to the main conclusion at the end. 5 Putting results in context

But the final paragraph probably only needs four moves:

oscillations affect mean states as well as timing;

frequency determines the E/I response and rate shift;

state dependence makes that control conditional;

in WM this jointly regulates robustness and representational distinction.

Then final sentence.

No future ring-model program.

Repetition audit

The main repeated concepts and how I would constrain them:

Concept	Primary home	Elsewhere
E/I amplitudes/phases → rate shift	2.1.1	§3 says only that this response becomes state-dependent
State-dependent resonance	3.1.2	Mention, not re-explain, in fidelity/retention sections
Gamma vs AB physiological opposition	3.2.2	Later sections discuss only operation-specific evidence
Tuned nature of model	3.2.1	Do not repeat under limitations
Attractor robustness	new §4.1	Loading/erasure use it as established premise
Fidelity terminology	5.1.1	Later use consistently without redefining
Beta discrepancy	direct primate fidelity paragraph	Do not repeat in limitations
Multi-item extrapolation	6.1.1	Do not repeat under scope
External sinusoidal forcing	6.2	No need to defend earlier unless relevant

If we adhere to that, the Discussion should avoid the current zig-zag.

Size balance after the changes

I would actually be comfortable with ~20–21 core paragraphs, because paragraph count itself is not the problem. Long multi-purpose paragraphs are.

Approximate distribution:

Overview: 1

General rate shift/method: 3

State dependence/tuning: 4

Robustness/transitions: 7

Fidelity: 3, or 5 with new analyses

Tradeoff/scope/end: 4

Without new analyses: ~22? Let's calculate based on revised structure:
1 +3 +4 + (new robustness1 + loading2 + erasure2 + metastable2=7) + (model contrast1 + primate1 + broader1=3) + (tradeoff2 + scope1 + conclusion1=4) = 22. With noisy+phase =24. That's a lot numerically, but many are short literature/result units. I'd target 2,800–3,300 words, not let paragraph count dictate length.

The earlier concern about 3,000 words remains sound. The “Summarizing” guide's advice is relevant: omit details and minor results that are not essential to the conclusion before shortening sentences locally. 6 Summarizing

Supporting-material audit

At this point, the paper is not blocked by literature collection.

Already sufficient

frequency-dependent rate shifts;

single-neuron/network precedents;

generic gamma vs alpha/beta physiology;

WM loading/protection;

erasure/protection models;

metastable modeling literature;

direct primate fidelity evidence;

human fidelity/precision;

non-WM coding/selectivity;

prioritized versus protected WM.

Deliberately acceptable as sparse

direct experimental evidence for gamma stabilizing metastable WM.

Worth one bounded check/search

State-dependent resonance / operating-point-dependent frequency response.

Siegel et al. 2009 and exact phase-dependent WM-information claim, if the new analysis is retained.

That's it. I would not create any other literature-search task from this outline.

Bottom line

The outline is close, but I would make four changes before declaring the Discussion structure fixed:

End §2 with the harmonic-balance/phase-plane paragraph, so it bridges naturally from the general rate-shift phenomenon into bistable WM.

Give §4 an opening paragraph establishing attractor robustness before discussing loading. This is the most important correction.

Split fidelity result/interpretation from its direct primate experimental comparison.

Split the tradeoff result from the prioritized/protected-WM literature.

After that, I think the Discussion architecture is stable enough that further structural thinking would have diminishing returns. The next stage should be mapping the existing Discussion text and reference notes onto that outline rather than inventing more structure.

Источники
Источники

