# 5. Grover search and amplitude amplification (180 minutes)

**Prerequisites:** phase oracles, H gates, multi-controlled operations, probability and interference.  
**Lab:** [Notebook 05](../notebooks/05-grover.ipynb) | [Sweep data](../results/grover_sweep.csv)

## Outcomes
- G1: Specify unstructured search, its oracle and classical/quantum query scaling.
- G2: Construct a phase oracle and diffusion operator and interpret their action geometrically.
- G3: Execute small search circuits and calculate marked-state probabilities.
- G4: Compare analytic, ideal numerical and finite-shot results with uncertainty.
- G5: Evaluate errors, over-rotation and resource limits without overstating simulated performance.

## Problem and subspace geometry

Given a predicate $f(x)$ over N=2^n labels with M marked states, find any x such that f(x)=1. In ordinary classical black-box access, worst-case bounded-error query scaling for unstructured search is O(N) for one marked item; with M marked items sampling requires order N/M checks under appropriate assumptions. In the coherent oracle model, Grover uses order $\sqrt{N/M}$ query iterations for known M. This is quadratic, not exponential, and does not guarantee end-to-end advantage when oracle synthesis, data movement, circuit scheduling and fault tolerance are counted.

Start with $|s\rangle=H^{\otimes n}|0^n\rangle$. Let |w⟩ be the normalised uniform superposition of the marked items and |r⟩ the unmarked one. Define $\sin\theta=\sqrt{M/N}$ so $|s\rangle=\sin\theta|w\rangle+\cos\theta|r\rangle$. The phase oracle $O_f=I-2\sum_{x:f(x)=1}|x\rangle\langle x|$ negates marked amplitudes. The diffusion operator $D=2|s\rangle\langle s|-I$ reflects about the original superposition; component-wise it maps an amplitude a to $2\bar a-a$. The product DO_f rotates in the two-dimensional span by 2θ toward the marked direction. After k iterations,
$$P_{marked}(k)=\sin^2((2k+1)\theta).$$
The first peak occurs near $k=\pi/(4\theta)-1/2$; compare the nearby nonnegative integers. If M is unknown, this fixed iteration count cannot be assumed known: adaptive/randomised methods or amplitude estimation variants are beyond this core lab. Multiple marks share the success probability equally in the ideal uniform construction.

### Worked case N=4, mark 10

Initial vector is (1,1,1,1)/2. Marking 10 produces (1,1,−1,1)/2. Its mean is 1/4, and reflection about the mean produces (0,0,1,0), so one iteration suffices. The local gate-level diffusion is the negative of canonical D; the one-round result differs by an overall sign, physically irrelevant. Testing raw amplitude equality without a global-phase convention would falsely reject this circuit.

### Circuit construction

For a marked bit pattern, X-flip the wires corresponding to zeros, apply an all-ones multi-controlled Z, then undo X. Test this phase operator on every basis label before integrating it. The code represents a multi-controlled Z as an elementary logical gate with explicit arity. For each iteration, follow the oracle by H on all wires, X on all wires, multi-Z, X on all wires, H on all wires. This implements −D; it has uncomplicated probability equivalence but must be documented for phase-sensitive composition. Several marks are handled by separate pattern reflections (correct here; not necessarily optimal synthesis). Avoid confusing the known marked index used for an educational oracle construction with a real search problem in which the index is unknown.

### Validation and shot statistics

For N=8, M=1, θ=arcsin(1/√8). Two iterations give 0.9453125 success; three produce approximately 0.330078. For larger spaces, one iteration will typically be insufficient. The CSV compares exact empirical statevector probabilities to the analytical formula for five (N,M) cases and k=0,…,12. Seeded multinomial counts provide a statistically noisy representation of those same probabilities; they are not separate hardware validation.

![Iteration sweep](../figures/grover_iterations.png)

With s successes in T independent trials, estimate p=s/T. Use the pointwise 95% Wilson interval:
$$\frac{\hat p+z^2/(2T)\pm z\sqrt{\hat p(1-\hat p)/T+z^2/(4T^2)}}{1+z^2/T}.$$
For a device, shots may not be independent (drift, correlated errors); document calibration dates, transpilation, gate counts and run grouping. A narrow interval does not remove model bias.

### Illustrative noise and native resources

The separate model applies global depolarisation with probability p after each **complete iteration**, not after each individual gate:
$$\rho_k=(1-p)^k |\psi_k\rangle\langle\psi_k|+[1-(1-p)^k]I/N.$$
Because global depolarisation commutes with unitaries, the marked probability becomes $(1-p)^k P_{ideal}(k)+[1-(1-p)^k]M/N$. Increasing p damps oscillations towards M/N and may move the best iteration earlier. This is an analytic stress test, not an IBM/EuroHPC device noise model. Real gate-dependent coherent errors, measurement errors, connectivity and idle exposure are omitted.

![Toy-noise iteration sweep](../figures/grover_noise_model.png)

## Practical schedule
| Minutes | Activity |
|---:|---|
| 25 | Define oracle search and classical comparison. |
| 35 | Derive amplitude reflections and calculate the N=4 example. |
| 35 | Implement mark oracle and diffuser; verify basis action and state. |
| 35 | Run iteration and multi-mark sweeps; interpret Wilson intervals. |
| 25 | Explore toy noise and compare logical resources. |
| 25 | Report a justified iteration choice; distinguish simulation from hardware evidence. |

## Exercises
1. Calculate the N=4, mark 01 amplitude vector after one iteration.
2. Predict success for N=16, M=1 at k=0, 1, 2, 3 and identify the first peak.
3. For N=16, M=2, compare iteration counts and explain how to evaluate either mark as success.
4. Demonstrate why omitting uncomputation of the X pattern in a phase oracle changes its action.
5. Choose one setting from the toy-noise CSV, identify its best iteration within the listed range, and explain why that finding is not a hardware recommendation.

**Reading:** [R7, R8](../REFERENCES.md).
