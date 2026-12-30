# 2. Phase kickback and controlled operations (120 minutes)

**Prerequisites:** eigenvectors/eigenvalues of unitary matrices, circuit model, H, controlled gates.  
**Lab:** [Notebook 02](../notebooks/02-phase-kickback.ipynb)

## Outcomes
- K1: Derive the control's acquired phase when the target is a unitary eigenstate.
- K2: Interpret controlled-X and controlled-phase circuits; identify when kickback fails.
- K3: Calculate readout probabilities and compare them with exact and sampled simulation.

## Eigenvalue becomes a relative phase

For controlled U, $C_U=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes U$. If $U|u\rangle=e^{i\phi}|u\rangle$, then
$$C_U[(\alpha|0\rangle+\beta|1\rangle)|u\rangle]=(\alpha|0\rangle+e^{i\phi}\beta|1\rangle)|u\rangle.$$
The target vector has not permanently changed; the branch in which U acts acquires its eigenphase. The controlled operation has turned a phase that would be global for U acting on its eigenstate into a phase relative to the other control branch. The state remains separable in this eigenstate case.

For a control initially in $|+\rangle$, the control becomes $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$. In the computational basis both outcomes still have probability 1/2. An H before measurement maps phase to populations:
$$P(0)=\left|\frac{1+e^{i\phi}}2\right|^2=\cos^2(\phi/2),\quad P(1)=\sin^2(\phi/2).$$
This experiment cannot distinguish $\phi$ from $-\phi$ with X measurement alone. Measure Y as well to obtain $\langle Y\rangle=\sin\phi$, whereas $\langle X\rangle=\cos\phi$; infer phase with atan2, except for noise/finite-shot uncertainty.

## Worked circuits

**Controlled phase:** H(q0), X(q1), CP(q0,q1,φ), H(q0), measure q0. The target is $|1\rangle$, an eigenstate of P. With φ=π/3, q0 yields 0 with probability 3/4. φ=π yields 1 deterministically in the ideal circuit; if H is omitted, the sign remains invisible to Z readout.

**Controlled-X:** X|+⟩=|+⟩ and X|−⟩=−|−⟩. For a target prepared as |−⟩ using X then H, CX transfers a sign to the control's |1⟩ branch. If target is |+⟩, the eigenvalue is +1, so no relative phase appears. If target is |0⟩ rather than an eigenstate, H on control followed by CX yields an entangled Bell state, not a separable phase-shifted control. The reduced control density is I/2; tracing out the target destroys the observed interference.

**Boolean oracle:** $U_f|x,y\rangle=|x,y\oplus f(x)\rangle$. With workspace |−⟩ the output is $(-1)^{f(x)}|x\rangle|−\rangle$. Reversibility is essential: the oracle XORs into a workspace rather than erases the input. This relationship underlies Deutsch, Deutsch–Jozsa and one implementation of phase oracles for amplitude amplification.

![Phase readout](../figures/phase_kickback.png)

## Measurement, errors and interpretation

The plot compares exact analytic probabilities with exact vector simulation and 1,024 simulated multinomial shots per angle. A 95% Wilson interval describes binomial sampling uncertainty in each point, not a device confidence guarantee: coverage is pointwise, and intervals cannot quantify model error. A device phase sweep could test calibration with an independent reference. Separate systematic phase rotation, dephasing and readout bias by preparing appropriate controls; none is represented in the ideal experiment.

## Practical schedule
| Minutes | Activity |
|---:|---|
| 20 | Write controlled-unitary action and derive an eigenphase example. |
| 25 | Calculate H readout for φ=0, π/3, π/2, π; predict before simulation. |
| 25 | Run the sweep and compare exact simulation with shot intervals. |
| 25 | Replace eigenstate with |0⟩; compute reduced control density, explain missing interference. |
| 15 | Derive the Boolean phase oracle, connecting to Deutsch. |
| 10 | Diagnose a missing H and a wrong ancilla from output distributions. |

## Exercises
1. Find P(0) for φ=2π/3 and explain whether that alone establishes phase sign.
2. For CX with |+⟩ control and |−⟩ target, give the state before and after the final H.
3. For CX with |0⟩ target, show why the control does not exhibit deterministic phase readout.
4. Design a second measurement basis to distinguish φ=π/2 from −π/2.
