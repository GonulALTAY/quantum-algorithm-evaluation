# 3. Quantum teleportation (120 minutes)

**Prerequisites:** entanglement, measurement, tensor products, controlled gates, Pauli operators.  
**Lab:** [Notebook 03](../notebooks/03-teleportation.ipynb) | [Branch data](../results/teleportation.csv)

## Outcomes
- T1: Explain the goal, entanglement resource and circuit structure.
- T2: Predict the outcome-dependent receiver state and calculate its correction.
- T3: Distinguish classical communication, state transfer, physical particle transport and cloning.
- T4: Verify all branches and contrast corrected fidelity with the uncorrected ensemble.

## Protocol and identities

The sender Alice holds a state q0, $|\psi\rangle=\alpha|0\rangle+\beta|1\rangle$. Alice and Bob share a Bell pair on q1 and q2: Alice owns q1 and Bob owns q2. Prepare it using H(q1) then CX(q1,q2). Alice applies CX(q0,q1) and H(q0), then measures her two qubits in Z. The three-qubit vector just before this measurement can be expanded as
$$\frac12[|00\rangle|\psi\rangle+|01\rangle X|\psi\rangle+|10\rangle Z|\psi\rangle+|11\rangle XZ|\psi\rangle].$$
Here q0 is the first measurement bit and q1 the second. Each outcome occurs with probability 1/4 for any normalised input.

| Alice's bits m0 m1 | Conditional Bob state | Operations in time order |
|---|---|---|
| 00 | ψ | none |
| 01 | Xψ | X |
| 10 | Zψ | Z |
| 11 | XZψ | X, then Z |

For 11, applying X then Z implements ZX, the inverse of XZ. Reversing this order changes only a global sign in the ideal case, but the table fixes the convention.

```text
q0 Alice  |ψ> ─────────●──H──M[m0]─────────────
                      │        │ classical
q1 Alice  |0> ─H──●───X─────M[m1]─────────────
                  │           │ classical
q2 Bob    |0> ────X───────────X^(m1)─Z^(m0)──|ψ>
```

The labels on the final two operations indicate *classically conditioned* gates, not additional quantum controls on already measured qubits. Alice's outcomes provide the necessary two classical bits. In a physical implementation the pair must first be distributed; the classical communication and feedforward incur latency. No matter is transported, no unknown state is copied, and communication is not faster than light. Alice's original register has been measured; Bob reconstructs the quantum state using the shared resource and classical outcome. If the input was entangled with a reference, the ideal protocol transfers the correlations as well.

## Why the classical outcome is necessary

Before the message reaches Bob, his ensemble is
$$\rho_B=\tfrac14(\rho+X\rho X+Z\rho Z+XZ\rho ZX)=I/2.$$
Therefore no local measurement distinguishes different inputs without the classical bits. After conditional corrections each branch has fidelity one, so the ensemble becomes ρ. In the local simulation we explicitly project onto each measurement outcome, normalise and condition on the two classical bits; no post-selection of only successful cases is allowed. Without corrections, the outcome-weighted fidelity for any pure input is 1/2. Individual branches may have fidelity one or zero depending on the input; testing only |0⟩ is insufficient to validate phase transfer.

![Corrected and uncorrected outcome-weighted fidelity](../figures/teleportation_fidelity.png)

## Experimental validation versus hardware

A simulated statevector exposes amplitudes; an actual device supplies measurement results. To validate experimentally, prepare at least X, Y and Z eigenstates, collect sufficient counts in relevant bases, estimate the recovered Bloch vectors, and report state fidelity with uncertainty. For process-level claims, use tomography or an explicitly justified protocol. For a uniformly distributed set of input pure states, the ideal classical measure-and-prepare benchmark is 2/3 under the standard assumptions; the averaged 1/2 in our deliberate missing-correction experiment is *not* the best classical benchmark. Entanglement fidelity, SPAM, measurement error and conditional gate latency could matter. No QPU data are collected here.

## Practical schedule
| Minutes | Activity |
|---:|---|
| 20 | Explain resource and information flow, prepare Bell pair. |
| 25 | Expand state immediately before Alice's measurement. |
| 25 | Enumerate four conditional branches and correct them. |
| 20 | Repeat for phase-sensitive states; compare the uncorrected density. |
| 20 | Design a tomography-based hardware evaluation with classical communication enabled. |
| 10 | Exit test: explain why retaining just outcome 00 fails as evaluation. |

## Exercises
1. With input |+i⟩ and outcome 01, give Bob's state and correction.
2. With input |+⟩ and outcome 10, show the effect of missing Z correction.
3. Derive I/2 from the four Pauli conjugates for a Bloch vector (rx,ry,rz).
4. Write a clear account of why teleportation neither clones a state nor sends a message instantaneously.

**Reading:** [R3, R4](../REFERENCES.md).
