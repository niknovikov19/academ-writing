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

