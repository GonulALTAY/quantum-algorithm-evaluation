# Applied assessment: 100 points

**Conditions:** open notes and simulator; 90 min individual written assessment plus a 60 min reproducible lab report. Do not award marks solely for obtaining the expected output without explanation. The extension is optional and has no effect on the core score. Submit a notebook or report with parameter settings, seed where relevant, analytical prediction, output and one limitation per experiment.

## A. State preparation (20)

1. (5, S1) Give a gate sequence for |101⟩ starting from |000⟩, and another for |+i⟩. Distinguish initialisation from a unitary.
2. (5, S2) For ψ=(1,2i,−1,i)/√7, derive the first two branch probabilities and the three magnitude preparation rotation angles.
3. (5, S3) Explain why an arbitrary n-qubit state generally requires exponentially many preparation parameters but uniform superposition does not.
4. (5, S4) Use the simulator to report the target fidelity, logical gate depth, and one reason the depth is not a device runtime prediction.

## B. Phase kickback (20)

5. (6, K1) Derive the controlled-U action when the target is an eigenstate of U with eigenvalue exp(iφ).
6. (5, K2) Explain the difference between targets |−⟩ and |0⟩ for CX applied with control |+⟩.
7. (4, K3) Calculate P(0) after H on the control for φ=2π/3.
8. (5, K3) Use 1,024 simulated shots at the specified angle, report the seed, zero count, Wilson interval and interpretation. Explain why this does not characterise a device.

## C. Teleportation (20)

9. (6, T1/T2) Draw or describe the full three-wire circuit, including preparation of the entangled pair, Alice's operations and measurement, and classically conditioned Bob operations.
10. (5, T2) For outcome 11 and input |+i⟩, specify the conditional state and time order of corrections.
11. (5, T4) Evaluate all four branches for a generic complex input; compare the corrected and uncorrected ensembles.
12. (4, T3) Explain the role of two classical bits, absence of cloning and absence of faster-than-light information transfer.

## D. Deutsch (20)

13. (5, D1) Explain the exact deterministic classical query bound and ideal coherent quantum query count.
14. (5, D2) Derive the first wire after the final H when f(0)=1, f(1)=0.
15. (5, D3) Validate all four oracles using basis-vector mappings and classification outputs.
16. (5, D4/D5) Deliberately omit the final H and test the effect. Explain why query count and total native gate/time cost differ.

## E. Grover (20)

17. (5, G1/G2) Specify the oracle and construct the iteration for N=4, mark 10. Show the amplitudes after the oracle and canonical diffusion.
18. (5, G3) Calculate P(success) for N=8, M=1, k=0,1,2,3. Recommend the first-peak iteration for ideal simulation.
19. (5, G4) Reproduce the N=8 sweep with 1,024 simulated shots per point; give uncertainty for k=2 and compare with theory. Count either mark as success in an optional multi-mark test.
20. (5, G5) Explain overshoot, evaluate one setting in the global depolarisation model and identify at least two limitations of applying that model to actual hardware.

## Optional transfer task (unscored)

Pick Deutsch–Jozsa, Bernstein–Vazirani, Simon, or the one-qubit variational exercise. Specify the problem/promise, a checkable reference, two failure cases and what evidence would support a useful real-device comparison. For variational methods include the objective, gradients, optimisation traces, shot cost and classical benchmark.

## Scoring and integrity

Award points for correct reasoning, reproducible computation and accurate interpretation; see [worked solutions](solutions.md). For numerical answers allow sensible rounding. For each programming item, partial credit is available for predicted output and justified code even if execution fails. Do not require a specific proprietary tool or physical quantum resource. To distinguish memorisation from understanding, vary oracle marks, phase angles and input coefficients while preserving the task's structure.
