# Discussion Section 2 statement plan — continuous view

### 2. State-dependent mean-rate shifts in a working-memory model

### 2:P1

1. In the classical attractor approach to WM, the background state represents an empty memory buffer, whereas persistent activity in an active state represents a maintained memory trace ([Amit and Brunel, 1997](https://webhome.phy.duke.edu/~nb170/pdfs/amit97CC.pdf); [Brunel and Wang, 2001](https://webhome.phy.duke.edu/~nb170/pdfs/brunel01JCNS.pdf)). We implemented this representation in the E/I circuit introduced above.
2. The circuit uses rectified quadratic gain functions, sharing the rectified power-law form used for WM modeling by [Kraynyukova and Tchumatchenko (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5879648/).
3. We added short-term plasticity (STP) to recurrent E–E synapses ([Hansel and Mato, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618646/)) to reduce the fine-tuning needed for bistability. In the selected circuit, STP shapes the excitatory nullcline-like curve so that it has three well-separated intersections with the inhibitory curve (Fig. 3A).

### 2:P2

1. Population gains and STP-dependent effective recurrent weights differ between the background and active operating points, so the same periodic input need not produce the same E/I entrainment or mean-rate shift around the two states.
2. In the selected circuit, entrainment is stronger and resonance more pronounced around the active state than around the background state (Fig. 3B/E), illustrating this state dependence.
3. State-dependent responses allow periodic input to control the recruitment and persistence of memory activity in bistable and metastable WM models ([Dipoppa and Gutkin, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3732977/); [Schmidt et al., 2018](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1006430); [Novikov et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8096914/)).
4. In our circuit, we use harmonic balance to track the background, active, and unstable states as points in the time-averaged firing-rate plane and identify the input conditions under which they coexist.
5. In this representation, oscillation-induced mean-rate shifts change both the separation between the background and active states and their distances from the intervening unstable state (Fig. 4B/C).
6. Oscillatory input also shifts the critical tonic-input values at which the background or active state appears or disappears, changing the tonic-input range over which the circuit is bistable (Fig. 4A–F).
7. These changes in the time-averaged state configuration affect memory loading and persistence in the WM model, as well as the active–background E-rate separation.

### 2:P3

1. We applied sinusoidal input to the WM circuit to model rhythmic influences from the surrounding network, including possible control signals from other brain areas.
2. The choice of input frequency bands was motivated by WM experiments that recorded spiking and local field potentials ([Lundqvist et al., 2018](https://www.nature.com/articles/s41467-017-02791-8); [Lundqvist et al., 2020](https://doi.org/10.1162/jocn_a_01600)). Higher gamma power was associated with higher firing rates, whereas higher alpha/beta power was associated with lower firing rates.
3. Broader physiological studies have reported related associations between gamma power and higher firing rates ([Mukamel et al., 2005](https://doi.org/10.1126/science.1110913)) and between alpha power and lower firing rates ([Haegens et al., 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228466/)). [Jensen and Mazaheri (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2990626/) proposed that gamma reflects processing in task-relevant regions, whereas alpha reflects inhibition in task-irrelevant regions.
4. Following [Lundqvist et al. (2020)](https://doi.org/10.1162/jocn_a_01600), we grouped alpha and beta as AB; theta-related WM effects are outside the scope of this study.
5. Lower-frequency mean-rate suppression and higher-frequency mean-rate enhancement arose readily for different parameter choices within the E/I model, as already illustrated by the monostable case (Fig. 1).
6. Motivated by the experimental associations, we tuned the WM circuit parameters so that gamma input increases and AB input decreases the mean E-population firing rate relative to the unforced active state (Fig. 3C).
7. With deliberately selected parameters, this simple E/I model reproduced several oscillation-related WM effects through a common mean-rate-shift mechanism.
