# Discussion Section 2 statement plan — continuous view

### 2. State-dependent mean-rate shifts in a working-memory model

### 2:P1

1. In the classical attractor approach to WM, the background state represents an empty memory buffer, whereas persistent activity in an active state represents a maintained memory trace ([Amit and Brunel, 1997](https://webhome.phy.duke.edu/~nb170/pdfs/amit97CC.pdf); [Brunel and Wang, 2001](https://webhome.phy.duke.edu/~nb170/pdfs/brunel01JCNS.pdf)). We implemented this approach in the E/I circuit introduced above.
2. The circuit use rectified quadratic gain functions, of the same power-law form used for WM modeling by [Kraynyukova and Tchumatchenko (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5879648/).
3. We added short-term plasticity (STP) to recurrent E–E synapses ([Hansel and Mato, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618646/)) to reduce the fine-tuning needed for bistability; the resulting excitatory nullcline-like curve yields three well-separated intersections with the inhibitory curve (Fig. 3A).

### 2:P2

1. Because population gains and STP-dependent effective recurrent weights differ between the background and active operating points, the same periodic input need not produce the same E/I entrainment or mean-rate shift around the two states.
2. The selected circuit illustrates this state dependence through stronger entrainment and more pronounced resonance around the active state (Fig. 3B/E).
3. Such state-dependent responses allow periodic input to control the recruitment and persistence of memory activity in bistable and metastable WM models ([Dipoppa and Gutkin, 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3732977/); [Schmidt et al., 2018](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1006430); [Novikov et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8096914/)).
4. In our circuit, oscillation-induced mean-rate shifts change both the separation between the background and active states and their distances from the intervening unstable state (Fig. 4B/C).
5. Oscillatory input also changes the critical tonic-input values at which the background or active state appears or disappears, thereby changing the tonic-input range over which the circuit is bistable (Fig. 4A–F).
6. Using harmonic balance, we can track the positions of the background, active, and unstable states in the time-averaged firing-rate plane and identify the input conditions under which they coexist.
7. In the WM model, these changes affect memory loading and persistence as well as the active–background E-rate separation. In the WM model, these changes affect memory loading and persistence as well as the active–background E-rate separation.

### 2:P3

1. To model rhythmic influences from the surrounding network, including possible control signals from other brain areas, we applied sinusoidal input to the WM circuit.
2. To choose the frequency bands for this input, we drew on WM experiments that recorded spiking and local field potentials ([Lundqvist et al., 2018](https://www.nature.com/articles/s41467-017-02791-8); [Lundqvist et al., 2020](https://doi.org/10.1162/jocn_a_01600)). Higher gamma power was associated with higher firing rates, whereas higher alpha/beta power was associated with lower firing rates.
3. Related associations have been reported for gamma ([Mukamel et al., 2005](https://doi.org/10.1126/science.1110913)) and alpha ([Haegens et al., 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228466/)) in broader physiological studies. [Jensen and Mazaheri (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2990626/) proposed that gamma reflects processing in task-relevant regions, whereas alpha reflects inhibition in task-irrelevant regions.
4. We treated alpha and beta together as AB, following [Lundqvist et al. (2020)](https://doi.org/10.1162/jocn_a_01600); theta-related WM effects are outside the scope of this study.
5. Lower-frequency mean-rate suppression and higher-frequency mean-rate enhancement arose readily for different parameter choices within the E/I model; the monostable case already illustrates this pattern (Fig. 1).
6. Motivated by the experimental associations, we tuned circuit parameters so that gamma input increases and AB input decreases the mean E-population firing rate relative to the unforced active state (Fig. 3C).
7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.
