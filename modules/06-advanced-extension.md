# 6. Advanced algorithm evaluation (optional 3-hour extension)

**Lab:** [Notebook 06](../notebooks/06-advanced-extension.ipynb). The core five modules total 12 hours; this extension is additional.

## Outcomes
- A1: Compare the promises, information returned and query access assumptions of Deutsch–Jozsa, Bernstein–Vazirani and Simon.
- A2: Verify the support of ideal output distributions and derive a parameter-shift gradient.
- A3: Identify the limitations of small exact simulators, truth-table oracles and variational claims.

## Deutsch–Jozsa

The promise is an n-bit Boolean f that is either constant or balanced. After the H superposition, phase oracle and final H layer, amplitude at y is $2^{-n}\sum_x(-1)^{f(x)+x\cdot y}$ over GF(2). At y=0 this is ±1 for constant and 0 for balanced. One exact coherent query suffices; the worst-case deterministic classical algorithm uses $2^{n-1}+1$ queries. Randomised classical algorithms can distinguish with bounded error using far fewer samples, so the exponential exact-query contrast must not be conflated with bounded-error speedup. Our lab implements a generic truth-table controlled-X synthesis: it grows exponentially and exposes this access assumption.

## Bernstein–Vazirani

Let $f_s(x)=s\cdot x\oplus b$ for hidden s, optional bias b. The phase oracle and final H return |s⟩ up to phase (−1)^b; the hidden mask is recovered in one quantum query under the promise. A deterministic classical algorithm needs n queries without bias, n+1 in the worst case for unknown b if s must be recovered exactly. Check the lab for multiple masks and both biases. The oracle generator already uses the hidden mask to construct the circuit: teaching validation, not practical advantage.

## Simon

Given an oracle f with $f(x)=f(y)$ iff y=x or y=x⊕s, nonzero s, H transformation yields y with $y\cdot s=0$ over GF(2). Repeated independent samples provide linear constraints; at least n−1 independent rows are needed to determine a unique nonzero vector in the nullspace. A series of repeated or all-zero rows is insufficient. The lab builds the small two-register vector for $f(x)=\min(x,x\oplus s)$, an explicit two-to-one truth-table example, then applies H to the first register. Measuring either register earlier is not needed to compute the marginal distribution. Enumerate candidate masks against sampled constraints, then discuss why Gaussian elimination over GF(2) is preferable at scale. This oracle is pedagogical, not an efficient implementation of a black-box problem.

## Variational quantum algorithm evaluation

A variational method couples a parameterised quantum circuit and a classical optimiser. For a transparent one-qubit example, use $H=0.6Z+0.8X$ whose eigenvalues are ±1, and the ansatz Ry(θ)|0⟩. The objective is
$$E(\theta)=0.6\cos\theta+0.8\sin\theta.$$
Since this parameterised gate has generator with eigenvalues ±1/2, the parameter-shift gradient is $(E(\theta+\pi/2)-E(\theta-\pi/2))/2$. Compare this with the exact derivative; do not generalise this two-evaluation formula to arbitrary generators. Gradient descent from 0.35 rad with learning rate 0.35 converges toward the exact -1 ground energy in the ideal experiment. On a QPU each expectation would require finite-shot measurements (separate X and Z bases), multiple circuit submissions and potentially error mitigation. Record seeds, stopping criteria, number of expectation evaluations, precision and failures. This small example demonstrates validation, not quantum advantage or a benchmarking claim for VQE at useful scales.

![Variational training trace](../figures/variational_energy.png)

## Schedule (180 minutes)
45 min Deutsch–Jozsa and Bernstein–Vazirani; 45 min Simon distribution and GF(2) constraints; 60 min variational gradient and classical reference; 30 min comparative review and reproducibility checklist.

**Reading:** [R6, R9, R10, R11](../REFERENCES.md).
