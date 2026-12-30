# Worked solutions and scoring guidance

## A. State preparation
1. X(q0), X(q2) under MSB-first convention; H then P(π/2) or Ry(π/2) then P(π/2) for |+i⟩. Reset sets an initial state and is not generally a reversible unitary. (2+2+1)
2. Branch weights 5/7 and 2/7 (2); angles 2 atan√(2/5), 2 atan2, π/2 (3). Relative phases are needed afterward.
3. Complex vector length 2^n; remove normalisation/global phase to obtain 2^(n+1)−2 real parameters (3); n H gates produce uniform amplitudes with depth 1 given parallel execution (2).
4. Fidelity ≈1 (2); actual logical depth/gates reported and reproducible (2); decomposition, connectivity or hardware scheduling distinction (1). Run the notebook for the precise chosen preparation; different valid decompositions need not match depth.

## B. Phase kickback
5. Apply controlled U to α|0⟩|u⟩+β|1⟩|u⟩; replace U|u⟩ with exp(iφ)|u⟩ and factor the unchanged eigenvector, leaving relative phase on β. (2+2+2)
6. With |-⟩ the target eigenvalue of X is -1: control becomes |-⟩, still separable (3). With |0⟩ the output is Bell state, mixed control marginal I/2 (2).
7. cos²(π/3)=1/4 (2 formula, 2 result).
8. Example use `sample([.25,.75],1024,20261230)`, `wilson(count,1024)`; accept any declared seed (2), correct interval and interpretation (2), simulated rather than device uncertainty (1).

## C. Teleportation
9. H(q1), CX(q1,q2), CX(q0,q1), H(q0), measure q0 and q1, condition X on m1 and Z on m0 (one each). (6)
10. Conditional state XZ|+i⟩ = (-i|0⟩+|1⟩)/√2; X then Z returns |+i⟩ (3+2). Equivalent global phase accepted.
11. Each p=1/4, all corrected F=1; uncorrected density I/2 and weighted pure-state fidelity 1/2. (2+2+1)
12. Two bits identify correction; original Alice state measured, no second independent unknown copy; Bob's marginal before message is independent of input; no superluminal messaging. (1 each)

## D. Deutsch
13. One classical value leaves one constant and one balanced possibility (3), exactly two queries guaranteed; one coherent U_f query in ideal case (2).
14. Before final H: -( |0⟩−|1⟩ )|−⟩/√2; afterward −|1⟩|−⟩. Outcome 1, balanced; global sign immaterial. (2+2+1)
15. Four oracle truth tables × four input pairs with explicit expected mapping (3); four correct outputs (2). If only classification is checked, deduct truth-table portion.
16. Missing H leaves Z marginal 1/2 for both outcomes (2); validation across all cases (1); oracle decomposition/compilation and timing distinct from one abstract oracle call (2).

## E. Grover
17. O=diag(1,1,−1,1), vector after O=(1,1,−1,1)/2; mean=1/4 and canonical diffusion yields (0,0,1,0) (2+1+2). Global sign accepted for local circuit.
18. P(k)=sin²((2k+1)arcsin(1/√8)); k 0,1,2,3 = 0.125, 0.78125, 0.9453125, 0.330078125. k=2 first peak (1 formula+3 values, 1 choice).
19. Verify exact/sampled comparison plus seed and 1,024 shots (2); interval correctly calculated (2); conclusion sampling fluctuations (1).
20. More rotations can move away from the marked subspace (2); correct selected toy-model result (1); any two of gate-dependent noise, connectivity, SPAM, correlated errors, leakage, and drift limitations (2).

## Rubric for the laboratory component (applied within programming item points)
- Full credit: prediction, correct reproducible implementation, meaningful metric and limitations.
- Approximately half credit: correct code/result but incomplete derivation, weak interpretation, or missing reproducibility detail.
- Minimal credit: relevant conceptual work without functioning test or incorrect measurement target.
- No credit: unrelated output or fabricated results.

The instructor can provide feedback using three fields: observed evidence, identified misconception, and concrete correction plus rerun to verify. No classroom performance data are asserted.
