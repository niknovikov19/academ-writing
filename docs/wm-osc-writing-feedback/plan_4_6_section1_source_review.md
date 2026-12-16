# Plan 4.6, Section 1 — Review and source reading

Date: 2026-09-14. The statements were rebuilt after two rounds of user criticism and remain provisional. The [reviewed copy](reviews/plan_4_6_section1_user_review_2026-09-14.md) preserves the user's original parenthetical comments verbatim.

## Second review: structural failure of the source-corrected revision

The first revision corrected grammar, claim scope, citation placement, and several factual errors, but shifted to the opposite failure mode. Paragraph 1 recapitulated the monostable result and mechanism without stating their importance. Paragraph 2 was organized as one claim per paper and ended on the method used here; the cited studies could be reordered without changing the paragraph because they did not form an argument. Paragraph 3 listed the harmonic-balance calculation, validation, and graphical construction without establishing the explanatory need for the method or the significance of extending it to WM. The three paragraphs therefore lacked functional context–content–conclusion structure and did not build a section-level progression.

The rebuilt interpretive spine is:

> Frequency selects the direction of a mean-rate effect through the joint E/I response → previous theory establishes several routes to mean shifts, while oscillatory-routing work explains within-cycle consequences → harmonic balance joins entrainment and its mean consequence and carries that relation into WM state geometry.

Under this spine, present results supply evidence rather than the narrative order. The direct mean-shift papers are the primary literature for the mechanism comparison; the timing and routing papers are secondary and enter only to explain how the mean-rate contribution relates to the better-known within-cycle account. Each paragraph now ends with the meaning established by its evidence.

## What failed

The previous statements preserved the paragraph inventory but lost scientific relations already expressed in the old Discussion. Annotations asserted that sentences had appropriate functions and support without establishing that the wording actually performed those functions. The branch strategy also deferred reference reading beyond the stage at which literature-dependent claims were being formulated. That deferral was incompatible with accurate statement construction.

| Reviewed passage | Failure | Repair in the revised sequence |
| --- | --- | --- |
| 1.1:P1, S1/S5: summary reference, “already,” “before,” repeated return to WM | Planning context became reader-facing prose; the ending repeated the opening and interrupted the argument. | Open with the monostable demonstration and end with its mechanism. |
| 1.1:P1, S2: unspecified pathway/properties; apparent discovery | The manipulation was vague and parameter selection was concealed. | Name the fixed tonic inputs and oscillatory amplitudes; scope the behavior to selected parameters. |
| 1.1:P1, S3/S4: “within-cycle modulation” and amplitude-versus-mean negation | An abstract distinction replaced the actual E/I explanation. | Recover the amplitude/phase, nonlinear-gain, and recurrent-interaction explanation from Discussion 2.1:P1. |
| 1.1:P2, S1/S4: simplified/excitatory grouping and novelty by analytical focus | Lindner's direct analysis was missed; Stark's models were misclassified. | Credit the single-neuron mean-rate analyses, separate the NMDA precedent, and use Stark for the exact rate/timing distinction. |
| 1.1:P2, S2/S3/S5: “time-averaged firing,” “many models,” coexistence as a conclusion | Loose terminology and an unnamed comparison created an overstated synthesis. | Name quantities and mechanisms; attach citations to the claims; omit the ceremonial coexistence conclusion. |
| 1.2:P1, S1/S2: “relate quantitatively,” unspecified zero-frequency terms, mean versus shift | Joint estimation was presented as a relation between separately obtained quantities; a mean coefficient was confused with a shift. | Describe Fourier expansion and joint algebraic solution; define the shift by subtraction of the unforced rate. |
| 1.2:P1, S3/S5: “response curves,” “full conditions” | An inaccurate label from the plans displaced the actual construction. | Restore nullcline-like curves in the mean-rate plane, whose intersections locate time-averaged equilibria. |
| 1.2:P1, S6: generic “common description” handoff | Empty metadiscourse took the place of the method's application. | End with tracking the WM states under oscillatory input. |

The correction is to source use and evaluation, not to the accepted three-paragraph organization. The user's correction of “response curves” supersedes that wording in Plans 4.2–4.4; their paragraph jobs and order are unchanged.

## Manuscript sources checked

- Read the mapped prose in `Discussion_upd_4.docx`, including 1:P1/P3/P4, 2.1:P1, 2.4:P1–P3/P5, and 3:P1–P3. The DOCX hash matches the existing extract. The extract was used for retrieval, followed by direct DOCX verification of the consequential passages.
- Checked Results §2.1 and the relevant Methods passages in `Results_clean.pdf`: Fourier expansions and balance equations, the parameter-selection targets, fixed input amplitudes, the nullcline-like construction, and validation against simulations. Visually inspected current Fig. 1. Consulted Results §§2.3–2.4 for the extension to the WM states.
- The retained support does not depend on the analytic-approximation branch scheduled for removal. No parameter sweep, spiking-network validation, or decoder is treated as a completed result.

## Reference reading and citation decisions

These are claim-specific readings of full-text passages, not claims to have audited every derivation or supplement. Zotero `WM/Paper` was consulted first. Discussion openings in Voronenko and Lindner, Franzen et al., and Akam and Kullmann were also read as examples of direct scientific framing.

**Voronenko and Lindner (2017), [Weakly nonlinear response of noisy neurons](https://doi.org/10.1088/1367-2630/aa5b81).** Zotero item `8I4Q8LLC`; PDF attachment `GT3DYUVW`. Read §§3.2–3.6 and Discussion, especially §3.3/Fig. 3. The second-order response explicitly includes a frequency-dependent mean-rate correction. Both signs occur in the suprathreshold case; subthreshold behavior differs. The theory describes a single neuron or an uncoupled population, not recurrent E/I dynamics. Cited in 1.1:P2/S2. This directly invalidates novelty phrased as making mean-rate shift the object of analysis.

**Franzen, Ramlow, and Lindner (2023), [The steady state and response to a periodic stimulation of the firing rate for a theta neuron with correlated noise](https://doi.org/10.1007/s10827-022-00836-6).** Zotero item `C94HSP3U`; indexed PDF `DWIYYRAY`. Read the nonlinear-response treatment in §4.2, Eq. 52/Figs. 12–13, and §5. The matrix-continued-fraction calculation includes a second-order correction to the mean rate; the sign depends on frequency in the mean-driven case. Do not describe this exclusively as an analytical closed-form calculation. Cited with Voronenko and Lindner in 1.1:P2/S2.

**Novikov and Gutkin (2020), [Role of synaptic nonlinearity in persistent firing rate shifts caused by external periodic forcing](https://doi.org/10.1103/PhysRevE.101.052408).** Zotero item `L5B2FSPK` has no attachment. Read the published abstract and the accessible [NMDA preprint](https://arxiv.org/abs/1812.03609), especially the linearization argument in §II.C and the conclusion in §VI. Both support nonlinear NMDA-mediated mean-rate shifts in a recurrent E/I circuit with linearized population gain functions. The published PDF returned HTTP 403, so publication-specific details beyond this shared claim remain unverified. Cited in 1.1:P2/S3; this is not the separate WM preprint.

**Stark, Levi, and Rotstein (2022), [Network resonance can be generated independently at distinct levels of neuronal organization](https://doi.org/10.1371/journal.pcbi.1010364).** Zotero item `YZVIZCCF`; its local PDF did not yield usable text. Read the publisher full text: the opening Results/Fig. 1, inhibitory-transmission examples/Figs. 7–8, and the Discussion's mechanism comparison. The paper distinguishes cycle-averaged firing-rate resonance from spike-timing resonance. It includes excitatory and inhibitory transmission; the illustrated inhibitory connection is feedforward without feedback. Cited in 1.1:P2/S5 for the distinction, not as evidence of recurrent-feedback mean-rate shifts.

**Akam and Kullmann (2010), [Oscillations and Filtering Networks Support Flexible Routing of Information](https://doi.org/10.1016/j.neuron.2010.06.019).** Zotero item `T9DP2RAC`; indexed PDF `H666BJHH`. Read the opening/model description, the Results treatment of the spiking network filter (Fig. 4), and Discussion. The sender networks are recurrent E/I circuits; the receiver uses a recurrent interneuron layer to provide feedforward inhibitory filtering to convert a spatial pattern of oscillation amplitude into a firing-rate pattern. Sender mean rates were kept approximately matched when switching between asynchronous and oscillatory conditions. Cited in 1.1:P2/S5 for the conversion through rhythmic disinhibition, not for a generic recurrent mean-rate-shift mechanism.

**Börgers and Kopell (2008), [Gamma Oscillations and Stimulus Selection](https://doi.org/10.1162/neco.2007.07-06-289).** Zotero item `X9RY9NPU`; indexed PDF `327LRFG8`. Read the opening/model scope and §5 Discussion. Coherent input entrains an E/I target and suppresses less coherent competitors. The authors distinguish effects of inhibition that depend on timing from amplification of coherent-input advantage that does not. Their target network is fully entrained in the analyzed construction. Cited in 1.1:P2/S5; this is the selected optional network example.

## Evaluation outcome

The current sequence has 18 statements in the original three paragraphs. Paragraph 1 moves from the controlled frequency comparison through the E/I mechanism to the implication that entrainment amplitude alone does not determine the mean-rate direction. Paragraph 2 moves from direct mean-shift precedents to the distinct present mechanism, then uses timing-centered studies as a secondary comparison and concludes with the complementary temporal levels. Paragraph 3 begins from the need to represent both levels, develops the harmonic and geometric constructions, and concludes with their significance for WM state dynamics. The annotated mirror records these functions but does not supply any relation absent from the continuous text. Citations remain in the statements themselves. User acceptance remains pending.
