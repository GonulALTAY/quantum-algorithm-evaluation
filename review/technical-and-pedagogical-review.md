# Technical and pedagogical evaluation record

**Scope:** this repository's newly prepared educational content. This is an internal design and validation record, not a review of a third-party course or documentation of actual external reviewing activity. No learner study, formal peer-review panel, or real-device benchmark has been completed.

## Findings and design actions

| Risk or common misconception | Design action | Evidence / proposed review criterion |
|---|---|---|
| A state passes computational-basis counts but has incorrect complex phase. | Add phase-sensitive metrics, two-qubit arbitrary complex targets and GHZ H-basis parity. | Phase-mismatched target has nonunit fidelity even when Z counts match; notebook 01. |
| Logical depth presented as hardware performance. | Separate gate arity, controlled-gate count and logical schedule; explain native decomposition and routing. | Inspect state and Grover CSV resources; native backend work remains future validation. |
| Phase kickback explained as generic entanglement. | Derive the eigenstate requirement and add a non-eigenstate Bell counterexample. | Test reduced density and purity. |
| Teleportation appears successful from a single favourable outcome. | Evaluate all four branches without post-selection; include phase-sensitive inputs and no-message density. | 40 branch records across five input states, two correction conditions. |
| A Deutsch circuit seems correct on only constants. | Test all four oracle truth tables and fault injection, including |+⟩ workspace. | 16 truth-table combinations, 12 classification/scenario records. |
| Grover taught as monotone improvement or hardware speedup. | Sweep across iterations/mark counts, compare exact analytics, counts and toy-noise model. | 65 ideal cases; 60 toy-noise conditions; explicit query-cost caveats. |
| Probability = exact certainty despite finite shots. | Distinguish exact statevector, sampled outcomes and analytic noise; pointwise Wilson intervals. | Reproduce with fixed seed and inspect failure/coverage caveats. |
| Advanced algorithms considered demonstrated by trivial oracle encoding. | Disclose truth-table construction and promise assumptions; add one variational problem with known classical answer. | Optional tests and energy/gradient trace. |
| Environment-specific setup blocks learners. | Core NumPy engine and plain-Python tests, optional notebook viewer/SDK. | Local code checks completed; Qiskit cross-check pending dependency availability. |

## Instructor review method

Before use: verify prerequisite diagnostic, outcome-to-activity fit, estimated time and accessible local setup; ensure assessment items require the declared skill. During a pilot: observe task completion, misconceptions, time-on-task and code errors; preserve only consented/anonymised learner evidence. After: compare matched pre/post items with a transparent scoring rubric and consider effect sizes and uncertainty; distinguish improvement from practice effects. Iterate on the lowest-performing outcome, re-run the verification suite and document what changed. Do not infer learning effectiveness from software correctness alone.

## Usability / accessibility review
- Each module includes prerequisites, step-by-step reasoning, expected outputs, practice and links to associated data.
- Figures are generated from CSV values with labelled axes; underlying numerical data provide a non-visual alternative.
- Notebooks avoid credentials, GPU/QPU queues and private datasets. Python-only cell execution was verified; browser rendering, assistive-technology interaction and installation on other operating systems have not been tested.
- The optional SDK bridge checks alignment with an external framework; it is not required to use core material.
- The repository contains original examples, not third-party course materials or confidential project code.

## Hardware evaluation checklist (proposed, not run)
1. Record device name, qubit count, connectivity, backend timestamp, native gate basis, compiler/version, optimisation level and circuit mappings.
2. Plot transpiled depth, 2-qubit gate counts, shots, queue/run times separately from abstract query counts.
3. Randomise or interleave matched baseline and modified circuits; repeat across calibration windows. Report paired or grouped uncertainty where appropriate.
4. For state prep/teleportation use phase-sensitive validation or appropriate tomography. For search, score any marked label, verify oracle on small instances and report unconditioned success.
5. Report raw and corrected/mitigated counts separately, noise assumptions and limitations, classical baseline and data-access cost. Do not claim advantage from a simulator.
