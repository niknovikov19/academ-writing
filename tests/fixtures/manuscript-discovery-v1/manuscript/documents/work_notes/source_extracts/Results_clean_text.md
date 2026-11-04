# Results_clean derived Results extract

> Derived search aid; not a manuscript authority. The source PDF controls exact wording, figures, equations, symbols, pagination, and evidential support.
> Source: `paper/Results_clean.pdf`  
> Extracted: 2026-09-13  
> Source SHA-256: `2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c`  
> Source pages: 26; extracted Results span: PDF pages 9-26

The Methods section on PDF pages 1-9 is intentionally omitted except for the part of page 9 on which Section 2 begins. This file is optimized for Discussion evidence retrieval, not for reconstructing the full manuscript. Each extracted page begins with a stable `pdf-page-NN` anchor. Body lines were conservatively reflowed when the PDF text layer exposed paragraph indentation. Return to the PDF whenever exact symbols, spacing, panel content, or wording matters.

<a id="pdf-page-09"></a>
## PDF page 9

### 2 Results

In the present study, we explore the effects of input oscillations on the time-averaged activity in a firing rate model with rectified quadratic gain function. The model comprises an excitatory and an inhibitory population, with instantaneous AMPA and GABAA synapses and slow NMDA synapses.

For this model, we propose a novel method that allows us to estimate time-averaged firing rates in the presence of input oscillations, without explicitly simulating the system. The method is based on harmonic balance, wherein we expand every dynamic variable into a Fourier series, plug these expansions into the main system, and write a system of algebraic equations that links the amplitudes of various harmonics in a self-consistent manner. Frequencies of the harmonics are multiples of the external forcing frequency, including the 0-th harmonic that denotes the time-averaged activity level. The chosen form of the gain function (rectified quadratic) allows us to explicitly write down the harmonic balance equations. Although the resulting system is not analytically solvable, it can be solved numerically – which is much faster compared to simulation of the original dynamical model.

Besides numerical prediction of activity, our method allows us to acquire intuition about time-averaged equilibria of the system, using a graphical analysis of the phase plane. By discarding one of the harmonic balance equations, we can obtain two curves on the phase plane that are conceptually similar to nullclines: their intersections correspond to time-averaged equilibria. Visualization of these curves is very helpful in understanding the effects of input oscillations on the time-averaged activity – including those cases, in which oscillations push the system beyond bifurcation, thus creating or destroying activity regimes.

We present our results as follows. First, we demonstrate how the method works for a system with a single steady state. Next, we discuss intuitive relations between frequency response and oscillation-induced firing rate shift, using simplified versions of the model and the method. Finally, we apply our method to a bistable system serving as a WM model and describe several hypothetical effects of oscillations on WM functioning.

#### 2.1 Estimation of oscillation-induced firing rate shift with harmonic balance method

In this section, we demonstrate the capabilities of our harmonic balance method, using a system with a single equilibrium as an example.

Fig. 1 demonstrates the work of our method in comparison to direct simulation results. Panels A, D show the frequency response of the system (A – excitatory population, D – inhibitory population). Solid black

<a id="pdf-page-10"></a>
## PDF page 10

curves represent the total peak-to-through amplitude measured from the simulated firing rate signals. This amplitude results from a superposition of all harmonics entrained by the external input. Dashed black curves represent the amplitude of the 1-st harmonic of the simulated firing rate signals (given by the absolute value of the Fourier coefficient at the external input frequency). Colored curves represent the predicted amplitude of the 1-st harmonic, obtained via harmonic balance analysis. Blue – the analysis takes one harmonic into account, red and yellow – two and three harmonics, respectively. One can see that the red and yellow curves are close to the dashed black curve, so the harmonic balance analysis gives an accurate prediction of the 1-st harmonic amplitude.

Panels B, E show the oscillation-induced firing rate shift (B – excitatory population, E – inhibitory population). Horizontal dotted black lines represent the unperturbed firing rate (i.e. observed in the absence of oscillatory input). Solid black curves represent the time-averaged firing rate measured from the simulated signals. Colored curves represent the time-averaged firing rate predicted by harmonic balance analysis (i.e. the 0-th firing rate harmonic); the legend is the same as in A, D. There is a good match between the prediction and simulation results, and the prediction quality gets better with increasing the number of harmonics taken into account.

Panels C, F show the ( re-ri) phase plane with the re- and ri-curves (blue and red, respectively), which are analogous to nullclines. Solid curves correspond to the unperturbed system, and their intersection is the equilibrium of this system. Note, however, that the curves are not true nullclines, since the system is not 2-dimensional. Instead, re-curve is the projection onto the ( re-ri) plane of a multi-dimensional curve comprised of the state-space points at which all the derivatives are zero, except for dri/dt (in a 2-d system, it would simply mean that dre/dt = 0). Similarly, ri-curve is the projection of the curve comprised of the points at which all the derivatives except for dre/dt are zero.

Dotted curves in panels C, F can be interpreted as “nullclines, shifted by input oscillations”. More specifically, the re-curve is obtained by discarding the condition for ri0 (0-th harmonic of the inhibitory firing rate) from the harmonic balance system. It is analogous to dropping the dri/dt = 0 condition for the autonomous (unperturbed) system. Similarly, the ri-curve is obtained by discarding the harmonic balance condition for re0. By construction, an intersection of the re- and ri-curves satisfies all the harmonic balance conditions and thus corresponds to a time-averaged equilibrium of the system.

In panel C, one can see that alpha-band input oscillations exert an inhibitory effect on the system, shifting its time-averaged equilibrium to the left. In panel D, one can see that gamma-band input has an excitatory effect, shifting the equilibrium to the right. These observed effects are in agreement with the firing rate shift plot from panel B.

Panels G and F show numerical simulations of the system in the presence of alpha and gamma input, respectively. Dashed black lines show the excitatory firing rate of the system in the absence of oscillations. Solid black lines show the time-averaged excitatory firing rate observed under oscillatory input. The simulations confirm the inhibitory effect of alpha input and the excitatory effect of gamma input, which were previously shown in panels B, C, and F.

#### 2.2 Analytic approximation of oscillation-induced firing rate shift

In this section, we use a simplified version of our method to intuitively explain how resonant properties of a system give rise to a bi-phasic oscillatory-induced firing rate shift with excitatory and inhibitory frequency bands. First, we express the forced oscillations’ amplitude as a function of the unperturbed activity level and the sinusoidal input strength. Second, we represent the time-averaged effect of these oscillations as a small constant addition to the baseline tonic input. Third, we linearize the system about the unperturbed equilibrium and solve it for the time-averaged firing rate shift. The result is analytically tractable, and here

<a id="pdf-page-11"></a>
## PDF page 11

we explore its properties.  
The main part of the analysis is described in Methods. The expression (25) gives the amplitude of the  
forced synaptic current oscillations |µa1| (where a ∈ {e, i} and the subscript 1 stands for the 1-st harmonic.  
One can easily check that |µa1|2 is a ratio of two quadratic polynomials of ω2 (where ω is the circular  
frequency). From the formula (28), it follows that excitatory firing rate shift ∆ re0 has the same form. Let us  
denote x = ω2 and ∆re0 = P (x)/Q(x), where P and Q are quadratic polynomials of x. Consequently, ∆ re0  
can be represented as:  
∆re0 = C + L(x)  
Q(x) (31)  
where C is a constant, and L(x) is a linear function.  
Note that Q(ω2) = |A|2, where A is given by (25). Thus, the function 1 /Q(ω2) largely determines the  
frequency response of the system, including the resonant frequency and the peak width.  
In Fig. 2 A-C, we visualized ∆ re0(x) (blue curve), together with the related functions: C (horizontal  
dashed black line), C + L(x) (red curve), and C + 1/Q(x) (black curve). By definition, x should be positive;  
however, it is useful to build the plots over the whole real axis. We introduced a parameterqi = hi1/(he1+hi1)  
that shows which part of the oscillatory input comes into the inhibitory population, and built the plots for  
three values of qi: 0.3, 0.42, and 0.55 (panels A, B, and C, respectively). The plots of C and ∆re0(x) represent  
their actual values, while Q(x) and L(x) are arbitrarily rescaled for illustrative purposes.  
Intuitively, the construction of ∆ re0(x) plot could be explained as follows: (1) move the horizontal axis  
so it matches the horizontal dashed curve, (2) take the product of the black curve and red line, (3) return  
the horizontal axis to its original level. As a result, blue curve, red line, and dashed black line intersect at  
the same point. One can see that in the right part of panel A, the firing rate shift ∆ re0(x) (blue) roughly  
follows the shape of the resonance curve C + 1/Q(x) (black). In the central part, ∆ re0(x) has a positive  
slope and crosses the level C (dashed black line). In the left part of panel A, ∆ re0(x) follows the resonance  
curve inverted relative to the dashed black line. Thus, the unimodal resonance curve 1 /Q(x) converts into a  
bi-phasic firing rate shift curve. According to this scheme, the shape of ∆ re0(x) plot depends on the slope  
of L(x), as well as on the position of the L(x) = C point relative to the resonance peak.  
Fig. 2 A-C shows that the slope of L(x) decreases with increasing qi. When this slope becomes negative  
(panel C), a major change in the behavior of ∆ re0(x) occurs: now low-frequency inputs produce higher shift  
of the firing rate compared to high-frequency inputs. The value of C also decreases as qi gets larger, so the  
overall effect of input oscillations becomes less excitatory / more inhibitory. When C becomes negative, the  
effect of very high frequencies is guaranteed to be inhibitory. Note that all changes of ∆ re0(x) with qi are  
governed by C and L(x), since Q(x) does not depend on the input amplitudes he1, hi1 - and thus does not  
depend on qi.  
Panels D-F show the same functions as in A-C, but plotted versus the forcing frequency f = ω/2π. The  
corresponding plots are distorted horizontally compared to A-C, but the sign of their slope is preserved, so  
the resulting plots have the same intervals of increasing/decreasing behavior, as well as the same minima  
and maxima. The only exception is the point f = 0, where all the plots in D-F have zero derivatives (since  
g′(4π2ω2) = 8π2f g′(x) for any function g). The parts of the A-C plots with x < 0 are discarded in D-F.  
In summary, the excitatory and inhibitory frequency bands depend on:  
• Peaks of ∆re0(x) (upward and downward): whether each of them does exist, how prominent it is, and  
at which frequency it is located;  
• Vertical position of ∆re0(x) plot (given by C), which defines where exactly the plot intersects the zero  
level;

<a id="pdf-page-12"></a>
## PDF page 12

Figure 1: Prediction of oscillation-induced firing rate shift with harmonic balance method. A, D - amplitudes of entrained firing rate oscillations in (E)xcitatory and (I)nhibitory populations, respectively. Solid black line - total amplitude (min-to-max) of simulated firing rate signal, dashed black line - amplitude of its 1-st harmonic. Blue, red, yellow lines - amplitude of 1-st harmonic predicted via harmonic balance method with taking into account one, two, or three harmonics, respectively. B, E - time-averaged firing rates of E and I populations, respectively. Legend is the same as in A, D. Horizontal dotted line - firing rates without external forcing. C, F - re-curves (blue) and ri-curves (red), which are roughly equivalent to nullclines (see main text). Solid curves - system without forcing; dotted curves in C and F - systems with alpha and gamma forcing, respectively. Intersection of re- and ri-curves corresponds to time-averaged activity level. G,H - numerical simulation of system with alpha (G) and gamma (H) input. Blue - firing rate dynamics of E population, red - of I population. Dashed black line - firing rate of E population without forcing, solid black line - time-averaged firing rate with forcing. Panels B,C,G show inhibitory effect of alpha input; panels B,F,H - excitatory effect of gamma input.

<a id="pdf-page-13"></a>
## PDF page 13

- Horizontal position of ∆re0(x) plot, which defines where it intersects the vertical axis, and thus - which

part of it will be clipped.

In panels D and E, there is one inhibitory band (at low frequencies, without a prominent peak) and one excitatory band (at high frequencies, with a peak around 60 Hz). In panel F, the two bands have roughly the same properties, but their excitatory/inhibitory effects are reversed. From our analysis, it follows that, in principle, three frequency bands are possible in a model: two excitatory and one inhibitory, or two inhibitory and one excitatory (see the examples in Supplementary materials).

#### 2.3 Working memory model

Starting from this section, we explore the application of our harmonic balance method to a model of working memory (WM). The model is described by the same system as in the previous sections (excitatory-inhibitory firing rate model with quadratic gain functions and slow NMDA synapses), with the addition of short-term plasticity (STP) acting on the E-E connection. The parameters are chosen in such a way that the system has two steady states. The lower state (background) corresponds to the idle regime, in which the WM buffer is empty. The upper state (active) corresponds to the retention of an object in WM. We show how input oscillations could affect the system in both states, as well as during the transition between them. Based on that, we propose several hypotheses about the role of oscillations in WM functioning.

Fig. 3 shows the phase plane with the re- and ri-curves for the WM model (without input oscillations). One can observe three intersections of the curves. The left one is the background state, the right one is the active state, and the middle one is an unstable fixed point, roughly corresponding to the transition threshold. Note that STP included in the model is responsible for the specific shape of the re-curve, which has three intersections with the ri-curve for a relatively wide range of parameters. Thus, STP allows for achieving bistability without excessive fine-tuning, even in a model with non-saturating gain functions. Panel D shows a numerical simulation of the model. The system is initially in the background state; then it receives a brief excitatory pulse (imitating stimulus presentation), which makes it switch to the active state. After the stimulus termination, the system maintains a high level of activity, which represents WM retention. Two activity levels (before and after the stimulus presentation) match the steady states shown in panel A.

Panels B and E show the frequency responses of the excitatory and inhibitory populations, respectively. These responses were calculated as amplitudes of the 1-st harmonic of the forced firing rate oscillations, estimated with the harmonic balance method. Solid curves in B, E represent the response of the system in the active state, and dotted curves – the response in the background state.

Panels C and F show the time-averaged firing rate of the excitatory population, estimated with the harmonic balance method. Panel C corresponds to the active state, and panel F – to the background state. Both plots are given in the same scale. Horizontal dashed lines represent the activity levels in the absence of input oscillations (same as in panels A and D).

We chose the parameters in such a way that the system has gamma-band resonance in the active state (solid curves in B, E), and this resonance converts into a biphasic firing rate shift (distance from the solid curve to the dashed line in C). The mechanism of such conversion is described in the previous section (“Analytic approximation”). The oscillation-induced firing rate shift is negative at lower frequencies (alpha) and positive at higher frequencies (gamma).

The response amplitudes are smaller in the background state (dotted curves in B, E) compared to the active state (solid curves in B, E). The reason behind that is weaker self- and cross-coupling in the system – due to less steep gain functions at lower activity levels, and less short-term potentiation of the E-E connection. The corresponding oscillation-induced firing rate shift for the excitatory population is about zero at low frequencies and positive at higher frequencies (panel D). The overall positivity of the shift in the background

<a id="pdf-page-14"></a>
## PDF page 14

Figure 2: Analytic approximation of oscillation-induced firing rate shift. The shift induced by input of frequency f can be approximated as R(x) = C + L(x)/Q(x), where x = (2πf )2, C is constant, L(x) is linear function, Q(x) is quadratic function. Solid blue curves in A-C: R(x), black curves: C + 1/Q(x), red lines: C + L(x), horizontal dashed lines: C. In D-F, the same functions are plotted versus f instead of x. Dashed blue curves - predictions based on harmonic balance with one harmonic. Plots are built for three values of qi (proportion of oscillatory input coming into inhibitory population): A,D: qi = 0.3, B,E: qi = 0.42, C,F: qi = 0.55. As qi increases, both C and slope of L(x) get smaller. Since C = R(∞), high frequencies have excitatory / inhibitory effect when C > 0 / C < 0. When slope of L(x) is positive / negative, minimum of R(x) has lower / higher frequency than maximum. Thus, in D,E low frequencies are inhibitory, and high frequencies are excitatory. In F, low frequencies are excitatory, and high frequencies are inhibitory.

<a id="pdf-page-15"></a>
## PDF page 15

state is related to the fact that the original firing rate of the excitatory population is close to zero, so the entrained oscillations are strongly rectified.

Vertical arrows between panels C and F show the firing rate difference between the active and background states. Since C and F have the same scale, the arrows represent the actual inter-state difference, minus 10 Hz skipped between C and F. The rightmost arrow (between the dashed horizontal lines) corresponds to the inter-state difference in the absence of external oscillatory forcing. Two other arrows (between the solid curve in C and the dotted curve in F) correspond to the time-averaged inter-state difference under alpha (10 Hz) or gamma (60 Hz) input. Following the experimental findings, we chose the model parameters in such a way that alpha input decreases the inter-state difference (compared to the case of no forcing), while gamma input increases this difference.

#### 2.4 Effects of alpha and gamma oscillations on WM retention

In this section, we describe in more detail how input oscillations affect the system in each of the states. We start from predictions obtained with the harmonic balance and then confirm them by numerical simulations of the system.

To demonstrate the relations between oscillatory input and the existence of the background and the active state, we varied the tonic input he0 and visualized bistability regions on the (he0 -f) plane. Dashed horizontal lines in Figs. 4 A, D enclose the bistability region for the system without oscillatory input. As expected, the system has only the background state when he0 is too small, only the active state when he0 is too large, and it is bistable in between.

The bistability region in the presence of oscillatory input is enclosed by solid lines and shaded in grey. Alpha-band input produces an inhibitory effect, so larger he0 values are required for bistability, and the bistability region shifts upwards. On the contrary, gamma-band input provides excitation, so the bistability region is shifted downwards. The resulting distortion of the bistability region is more pronounced for the strong oscillatory input (D) compared to the weak input (A).

In Fig. 4 A, we highlighted two points of interest with a circle and a triangle marker, respectively. They have the f values from the alpha and gamma band, respectively, and the same he0 value as we used in the previous section (Fig. 1). These points lie within the bistability region both for the original system (between the dashed lines) and for the system with oscillatory input (in the grey area). Alpha input (circle) inhibits the system, pushing it closer to the bifurcation, in which the active state disappears (magenta line). Gamma input (triangle) excites the system and pushes it towards the bifurcation that destroys the background state (green line).

Fig. 4 B represents the phase plane with the re- and ri-curves, which intersect at the fixed points of the time-averaged system. Solid curves represent the system without oscillatory input, dotted curves – the system with a weak alpha input (corresponding to the circle marker in panel A). One can observe several effects of the weak alpha input. First, the firing rate is decreased in the active state (the corresponding fixed point shifts to the left). Second, the background state becomes more robust, and the active state – less robust (the unstable middle fixed point shifts closer to the active state and further from the background state). Third, the difference between the active and background gets smaller in the presence of weak alpha oscillations (marked by “+osc.”) compared to the original system (marked by “-osc.”).

Fig. 4 C is similar to Fig. 4 B, but the dotted curves correspond to the system with a weak gamma input. One can observe the effects opposite to the alpha input: (1) the firing rate increases in the active state, (2) the background state becomes less robust and the active state – more robust, and (3) the inter-state difference increases compared to the original system.

Note that the oscillation-induced changes in the equilibrium firing rates and inter-state difference observed

<a id="pdf-page-16"></a>
## PDF page 16

Figure 3: Working memory model. A - ( re-ri) phase plane with re-curve (blue) and ri-curve (red), equivalent to nullclines (see main text). Left and right intersections - background and active states, respectively; middle intersection is unstable. D - numerical simulation. Blue and red traces - firing rate dynamics of excitatory and inhibitory populations, respectively. Simulation begins from the background state, then a stimulus (excitatory impulse) is presented, switching the system to the active state (corresponds to loading and retention of the stimulus in WM). Activity levels correspond to fixed points in A. B - amplitude of forced firing rate oscillations of excitatory population (1-st harmonic) in the active (solid curve) and background (dotted curve) states. E - same as B, but for inhibitory population. C - time-averaged firing rate of excitatory population in the active state. Solid curve - with input oscillations, dashed line - without oscillations. F - same as C, but in the background state; dotted curve corresponds to the system with oscillations. Vertical arrows between C and F show inter-state firing rate difference under alpha and gamma input, and in the absence of forcing (C and F have same vertical scale, with 10-Hz interval skipped between them). Forced oscillations are stronger in the active state, with prominent gamma-band resonance (B,E). Low-frequency (alpha) input has inhibitory effect in the active state, and high-frequency (gamma) input has excitatory effect (C). In the background state, low-frequency input has no effect, and high-frequency input has weak excitatory effect (F). Compared to the system without forcing, inter-state difference is smaller under alpha input and larger under gamma input (vertical arrows between C and F).

<a id="pdf-page-17"></a>
## PDF page 17

in panels B and C are the same as in Fig. 1 C, F, but shown in a different way.

Figs. 4 D-F are similar to Figs. 4 A-C, but they demonstrate the effects of strong oscillations. The same two points of interest as in panel A, are shown in panel D by a square and a diamond marker. In contrast to panel A, these points lie outside of the bistability region in the presence of oscillations. Under the strong alpha input, the system is inhibited to such an extent that it has only the background state (the square marker is below the magenta border of the bistability region). Under the strong gamma input, the system is sufficiently excited so it has only the active state (the diamond marker is above the green border).

Fig. 4 E is similar to Fig. 4 B, but the dotted curves correspond to the system with the strong alpha input. Such input pushes the system beyond the bifurcation that was approached in panel B, so only the background state survives. Thus, if the strong alpha input is turned on while the system is active, it will make the system fall to the background state – which corresponds to the erasure of WM content.

Similarly, Fig. 4 F is analogous to Fig. 4 C, but for the strong gamma input. Such input pushes the system beyond the bifurcation in which the background state disappears, and only the active state is left. Thus, if strong gamma is applied to the system in the background state, it will activate it in a similar way that the stimulus presentation does.

We confirmed the effects of alpha and gamma oscillations on WM retention using direct numerical simulations of the model; the results are shown in Fig. 5. The left column shows the effects on the system while it is in the background state (empty WM buffer); the right column – the effects on the system in the active state (during the retention of an object in WM). Panels A, B show the system’s behavior without oscillations: in A, it just stays in the background state, while in B, it is switched to the active state by a brief stimulus presentation. Panels C – J show the effects of oscillations; the parameters of the oscillations in each panel are represented by the same markers as those in Figs. 4 A, D.

As expected, the weak alpha input during WM retention has an inhibitory effect. In Fig. 5 D, one can see that the time-averaged firing rate of the excitatory population during the alpha input (solid black line) is smaller than the original firing rate without oscillations (dashed black line). On the contrary, the gamma input (either weak or strong) has an excitatory effect during WM retention: in panels F and J, the time-averaged level of the excitatory population activity during the gamma input is above its original level in the absence of oscillations. Panel H confirms that the strong alpha input terminates WM retention (performs WM erasure), switching the system from the active to the background regime.

In the background state, neither the alpha input (panels C, G) nor the weak gamma input (panel E) significantly affects the system’s dynamics. However, the strong gamma input (panel I) switches the system from the background to the active regime even in the absence of stimulus.

#### 2.5 Gamma-based WM retention in a metastable system

In the previous section, we considered the excitatory effect of gamma input in a bistable system. Now we demonstrate that gamma input can also provide sufficient excitation to support an active regime in a system that originally has only the background state. For this section, we step back from our main WM model and consider a modified model with decreased tonic input.

Fig. 6 A demonstrates the same diagram as Fig. 4 A. In this diagram, we selected a point of interest (star marker) that lies outside of the bistability region in the absence of oscillations (below the dashed magenta line), and the corresponding system has only the background state. However, in the presence of gamma input, the system is bistable (the star marker is inside the grey region).

Fig. 6 B shows the phase plane with the re- and ri-curves corresponding to the selected parameters. The curves for the original system (solid) have a single intersection which corresponds to the background state. At high levels of activity, the curves come close to each other, creating a region of slow dynamics

<a id="pdf-page-18"></a>
## PDF page 18

Figure 4: Effects of oscillations on stimulus retention in WM model. A, D - bistability regions on ( he0-f) plane. Systems with low tonic excitation have only the background state; with high excitation - only the active state. For the original system (without oscillatory forcing), bistability region is enclosed by dashed lines; for the system with forcing (A - weak, D - strong), it is enclosed by solid lines and shaded in grey. From bistability region of the original system, we selected two points with the same he0 and f from alpha / gamma band, respectively. Under weak forcing, they stay in bistability region (circle and triangle in A); under strong forcing - fall away from this region (square and diamond in D). B, C, E, F - phase plane with re-curves (blue) and ri-curves (red), roughly equivalent to nullclines. Solid curves - system without forcing; dotted curves - with forcing (B, C - weak; E, F - strong; B, E - alpha; C, F - gamma). Forcing parameters correspond to selected points in A, D. Weak alpha / gamma provides inhibition / excitation of system in the active state (B, C). Strong alpha destroys active state, erasing WM content (E); strong gamma destroys background state, activating the system (F). Alpha input decreases the distance between two states (B), gamma input increases it (C).

<a id="pdf-page-19"></a>
## PDF page 19

(metastability), but do not intersect and thus do not create an active state. In the presence of gamma, the curves (dotted), intersect three times, so both the background and the active regimes exist.

Figs. 6 C-F show the results of simulations that confirm the stabilizing effect of gamma. Panel C shows the background state, and panel D – the result of a stimulus presentation. After the stimulus termination, the system’s activity stays at an elevated level for some time and then falls back to the background level. This transient activity corresponds to the temporary retention of an object in WM.

Gamma input started after the stimulus termination stabilizes its retention in WM, so the activity stays at the elevated level as long as the gamma input is present; when the gamma is turned off, the system returns to the background state (panel F). At the same time, the gamma input by itself is not enough to activate the system from the background state in the absence of a stimulus (panel E). Thus, gamma input supports the bistable behavior in the initially monostable system.

#### 2.6 Effects of alpha and gamma oscillations on loading of information into WM

In the previous sections, we described the effects of oscillations on WM retention. Now we describe how oscillations affect the loading of information into WM. We return to the bistable model of WM and explore its transition from the background to the active state in the presence of input oscillations.

Our harmonic balance method implies that the system is settled into a stationary regime, in which the average activity level and oscillatory properties do not change over time. Thus, the method is unable to capture transient effects such as the system’s response to a stimulus presentation. To tackle this problem, we explored how the system’s regime depends on tonic offset. The logic is the following. Consider that a positive tonic offset hs is strong enough so it destroys the system’s background state. Thus, when this offset is turned on, the system will switch to the active regime. Let us wait for a time T that is long enough so the transient effects are gone. Now if we turn off the tonic offset, the system will likely stay in the active regime (although the system itself will become bistable again). This sequence of events can be interpreted as the loading of a “stimulus” with the amplitude hs and duration T . It is reasonable to assume that the effect of an oscillatory input on the loading of such “stimulus” would be similar to its effect on the loading of a more realistic (stronger and shorter) stimulus. Following this logic, we apply our method to find the critical tonic offset that is enough to destroy the background state (under various oscillatory conditions) – and use it as an estimate of how “easy” it is to load a stimulus into WM. Then we confirm our estimations by direct numerical simulations of the system with realistic stimulus duration.

Figs. 7 A, D show the same diagram as in Fig. 4 A, but the vertical axis is now interpreted as tonic offset added to the baseline tonic input. Zero offset is visualized by the black dashed line. The baseline tonic input is the same as in the bistable WM model described previously (the circle and triangle markers in Fig. 4 A are located at the same level as the dashed black line in Figs. 7 A, D). We chose two offset values (“weak” and “strong”) and explored their effects in the presence of alpha and gamma oscillations.

Fig. 7 A corresponds to the strong offset which is enough to destroy the background state in the absence of oscillations (the black circle and triangle markers are above the dashed green line). In the presence of alpha input, the background state is spared (the circle lies within the grey bistability region). Following the analogy between tonic offset and stimulus presentation, the alpha input prevents the loading of information into WM.

Fig. 7 D corresponds to the weak offset which spares the background state in the absence of oscillations (the grey circle and triangle markers lie within the bistability region between the dashed green and magenta lines). However, in the presence of gamma input, even the weak offset becomes enough to destroy the background state (the triangle is above the solid green line, outside the grey bistability region). Following the analogy – the gamma input promotes the loading of information into WM.

<a id="pdf-page-20"></a>
## PDF page 20

Figure 5: Simulations of WM model with oscillations. Plots represent firing rate dynamics of excitatory (blue) and inhibitory (red) populations. Left column - no stimulus presentation, system is in the background state. Right column - system is switched to the active state by stimulus presentation, oscillations are started after switching. A,B - no oscillations, C,D - weak alpha input; E,F - weak gamma input; G,H - strong alpha; I,J - strong gamma. Parameters of oscillations correspond to points in Fig. 4A,D (marked by the same symbols). Dashed lines - active state without input oscillations; solid black curves - time-averaged excitatory activity. In the active state, gamma provides additional excitation (F,J), and alpha provides inhibition (D,H). For strong alpha, inhibition is enough to switch the system to the background state, i.e. erase WM content (H). Strong gamma input switches the system to the active state even without stimulus presentation (I).

<a id="pdf-page-21"></a>
## PDF page 21

Figure 6: Oscillation-induced bistability. A - bistability regions on ( he0-f) plane; legend is same as in Fig. 4D. We selected a point (denoted by asterisk) that is outside bistability region without oscillatory forcing, but within it when gamma is applied. B - phase plane; legend is same as in Fig. 4C. Forcing parameters correspond to selected point in A. Original system is monostable (solid curves), while forced system is bistable (dotted curves). C-F - simulations. C - background state; D - stimulus induces temporarily metastable activity, which drops to the background; F - stimulus is retained until gamma input is on; E - gamma does not activate system in the absence of stimulus.

<a id="pdf-page-22"></a>
## PDF page 22

Figure 7: Effect of oscillations on stimulus loading. A,D - bistability regions on (∆ he0-f) plane, where ∆ he0 is tonic offset from baseline input that mimics stimulus presentation. Diagram is the same as in 4A, with re-interpreted vertical axis. Baseline is represented by black dashed line. In A, we chose an offset that is enough to destroy the background state (imitates stimulus loading) in the original system, but not in a system with alpha input (black circle). In D, we chose an offset that spares the background state in the original system, but destroys it under gamma input (grey triangle). B,C,E,F - phase plane with re-curves (blue) and ri-curves (red); legend is same as in Fig. 4. Alpha input restores the background state destroyed by strong offset (B); gamma destroys the background state spared by weak offset (F).

Panels B, C, E, F show the phase plane with the re- and ri-curves corresponding to the weak/strong offset in the presence of alpha/gamma input. Compared to Fig. 4, the re-curve in the absence of oscillations (solid blue curve) is shifted upwards due to the additional tonic offset. In panels B, C (strong offset), it is shifted high enough so the intersection corresponding to the background state disappears. In panels E, F (weak offset), the solid re- and ri-curves still intersect in the low-activity region, but the system is close to a bifurcation, in which it would lose the background state.

Panel B shows that the alpha input rescues the background state under the strong offset, as the dotted re- and ri-curves do intersect in the low-activity region (while the solid curves do not). Panel F shows that the gamma input destroys the background state under the weak offset, as the dotted re- and ri-curves do not intersect in the low-activity region (while the solid curves do). Thus, the alpha input prevents the loading of information into WM, while the gamma input promotes it. At the same time, the system’s behavior does not change qualitatively under the gamma input and the strong offset (panel C), as well as under the alpha

<a id="pdf-page-23"></a>
## PDF page 23

input and the weak offset (panel D).

We tested our predictions about the effects of alpha and gamma oscillations on WM loading using numerical simulations of the model with a realistic stimulus duration. The results are shown in Fig. 8. The left column shows the results of presentation of a weak stimulus that is not enough by itself to activate the system (panel A). The right column shows the result of a strong stimulus presentation, enough to activate the system (panel B). In panels C-F, the stimulus presentation occurs during the oscillatory input. Panel D shows that alpha oscillations prevent the loading of the strong stimulus. Panel E shows that gamma oscillations promote the loading of the weak stimulus. Note that the system in panel E stays active even after the termination of the gamma input, in contrast to Fig. 6 F, where the active regime was sustained only in the presence of the gamma input. In panels G-J, the oscillatory input was delivered after the stimulus presentation. In this case, the system stayed in the active state after a strong stimulus presentation even in the presence of alpha input. Similarly, gamma input started after the stimulus presentation did not switch the system to the active state. Thus, the effects of alpha (panel D) and gamma (panel E) oscillations were specific to the period of stimulus presentation, and not to the period of WM retention.

#### 2.7 Tradeoff between retention fidelity and robustness to loading

In Fig. 9, we summarize our hypothesis about the role of alpha and gamma oscillation in WM. Panels A, B show the effects of oscillations on the critical tonic offset that is enough to activate the system by destroying its background state; this critical offset serves as a measure of how easy it is to load new information into WM. Panels D, E show the effects of oscillations on the difference between the active and background states, which serves as a measure of WM retention “fidelity” (how prominent is WM representation on the background). Panels A, D show the dependence of the corresponding measures on the input frequency for two input amplitudes (“weak” and “strong”). Panels B, E show the dependence of the measures on the input amplitudes for two input frequencies (alpha and gamma).

Dashed line segments in Figs. 9 A, B represent the situation, in which the system without an offset has only one stable regime. Under a strong alpha input, the system has only the background state (left part of the red plot in panel A, right part of the green plot in panel B). Under a strong gamma input, the system has only the active state (right part of the red plot in A, right part of the magenta plot in B). The corresponding segments are missing in panels D, E, since the calculation of inter-state difference requires the existence of both states.

In panels A, B, the critical offset required for activation in the absence of oscillations is shown by the horizontal black dashed line. It is seen that alpha input causes an increase of the critical offset, thus making the loading into WM harder (left part of panel A, green plot in panel B). The effect is more pronounced for larger input amplitudes: the green plot (alpha input) in panel B grows monotonically with the amplitude, and the red plot (strong input) in panel A has a larger upward deflection from the black horizontal line in the alpha band, compared to the blue plot (weak input). On the contrary, gamma input causes a decrease of the critical offset, making the loading easier (right part of panel A, magenta plot in panel B). Again, the effect is more pronounced for larger amplitudes: the magenta plot (gamma input) in panel B decreases monotonically with the amplitude, and the red plot in panel A has a larger downward deflection from the black horizontal line in the gamma band compared to the blue plot.

In panels D, E, the difference between the active and background states observed in the absence of oscillations is shown by the horizontal black dashed line. Alpha input reduces this difference, thus making an active representation of WM content less distinguishable from the background activity (left part of panel D, green plot in panel E). As with the critical offset, stronger alpha input has a stronger effect: the green plot in E monotonically decreases with amplitude. Gamma input makes the inter-state difference larger, so WM

<a id="pdf-page-24"></a>
## PDF page 24

Figure 8: Effects of weak oscillations on stimulus loading into WM. Left column - weak stimulus (not enough to load), right column - strong stimulus (enough to load). A,B - no input oscillations; C-F - oscillations delivered before stimulus presentation; G-J - after presentation. C,D,G,H - alpha input; E,F,I,J - gamma input. Gamma promotes loading of weak stimulus (C), and alpha prevents loading of strong stimulus (F). However, gamma does not activate the system by itself (I), and alpha does not turn it off (J).

<a id="pdf-page-25"></a>
## PDF page 25

representation becomes more distinguishable from the background activity (right part of panel D, magenta plot in panel E). Interestingly, the magenta plot in E has a maximum, so there is an optimal amplitude, for which the effect of gamma input is the most prominent.

In panel C, we sketch the proposed effects of alpha and gamma inputs, as they would be observed in a hypothetical multi-population WM model. Each position on the horizontal axis represents a population that becomes active when the corresponding object is retained in WM. The vertical axis represents population firing rate. The horizontal bar represents the low firing rate background activity that spans all idle populations not involved in WM retention. The vertical bar represents the high firing rate activity of a population that serves as a neural representation of the information currently retained in WM. The difference between these two activity levels (WM content representation and background) could be interpreted as WM retention fidelity. When this difference is high, the WM content could be better decoded by a downstream population or by an experimenter who analyzes the neural activity.

During WM retention, the system should withstand an inflow of irrelevant information (e.g. related to distractor presentation). In our sketch, this inflow targets one of the background populations. In some cases, it may activate the corresponding population (dashed vertical bar), thus distorting or rewriting the retained information. Otherwise, the inflow is blocked (black cross) and does not interfere with WM retention.

We hypothesize that there is a tradeoff between WM retention fidelity and its robustness to rewriting, and that an oscillatory input, delivered to every population in the system, could shift the balance between these two properties. Specifically, gamma input makes the system prefer fidelity over robustness: the firing rate difference between the active and background populations increases, while the system gets more prone to switching to a different code by an external input. On the contrary, alpha input decreases the retention fidelity but protects the system from external interference.

<a id="pdf-page-26"></a>
## PDF page 26

Figure 9: Trade-off between retention fidelity and robustness to distractors. A,B - robustness of the background state, measured as minimal tonic offset required to activate the system. D,E - Retention fidelity, measured as difference between the active and background states. A,D - dependence on the frequency of weak (blue) or strong (red) oscillatory input. B,E - dependence on alpha (green) or gamma (magenta) input amplitude. Horizontal dashed lines - robustness / fidelity without oscillations. Alpha oscillations increase robustness, i.e. make it harder to load information into WM; gamma oscillations decrease robustness, making the loading easier (A,B). Dashed lines in A,B correspond to regions of monostability. C - hypothetical role of oscillations in working memory. Gamma makes WM-related activity more distinct from the background, but increases the chance that WM content is replaced by irrelevant information. Alpha makes WM-related activity more similar to the background but decreases the chance of replacement.
