# Learning-outcome traceability matrix

This is a proposed course design, not evidence of delivered training. The mapping links each outcome to an actual activity, check and assessment item. Core duration is 12 h plus an optional 3 h extension.

| Outcome | Observable performance | Practical evidence | Assessment |
|---|---|---|---|
| S1 | Explain preparation, reset, basis and parameterised patterns | Notebook 01 basis/phase activity | A1 |
| S2 | Construct complex and structured states | Notebook 01 GHZ, arbitrary 2q; unit tests | A2 |
| S3 | Justify state-dependent circuit complexity | Depth figure and resource discussion | A3 |
| S4 | Compare fidelity/depth with hardware caveat | state_preparation.csv | A4 |
| K1 | Explain eigenphase transfer | Module 02 derivation, relative-phase test | B5 |
| K2 | Interpret controlled operations and non-eigenstate failure | Notebook 02 reduced-state purity | B6 |
| K3 | Compute and observe control phase readout | phase_kickback.csv and shot lab | B7–8 |
| T1 | Explain teleportation goal/structure/resource | Module 03 circuit and branch table | C9 |
| T2 | Interpret measurement outcomes and classical corrections | Notebook 03 branch enumeration | C9–10 |
| T3 | Explain state transfer versus physical/classical transfer | No-message density discussion | C12 |
| T4 | Verify input recovery, no post-selection | teleportation.csv and density checks | C11 |
| D1 | State problem, exact classical query complexity | Module 04 information argument | D13 |
| D2 | Explain superposition, phase and interference | Notebook 04 intermediate vectors | D14 |
| D3 | Build and execute oracle circuits, classify outcomes | 16 oracle basis checks, four classifications | D15 |
| D4 | Identify and repair common errors | Wrong-ancilla and missing-H experiments | D16 |
| D5 | Distinguish query and implementation cost | Logical resource columns | D16 |
| G1 | Define search and its classical scaling | Module 05 query-model comparison | E17 |
| G2 | Explain reflections and amplification | Oracle signs + diffusion matrix tests | E17 |
| G3 | Execute Grover and calculate marked probabilities | Notebook 05, 65 sweep cases | E18 |
| G4 | Compare simulated outcome with expectation and shot counts | grover_sweep.csv | E19 |
| G5 | Evaluate iteration count, noise assumptions and overhead | grover_toy_noise.csv, resource analysis | E20 |
| A1 | Compare advanced promise algorithms | Optional notebook 06 | Optional task |
| A2 | Test support and variational gradients | Simon support, parameter-shift tests | Optional task |
| A3 | Explain limitations of ideal model and fair baselines | Module 06 report | Optional task |

## Alignment checks
- Explain-level outcomes require a derivation or a conceptual interpretation, not just recall.
- Execute-level outcomes require code and a numerical expected result; no QPU access is required.
- Evaluation-level outcomes require a fault diagnosis or limitation grounded in a comparison.
- Learner self-checks are separated from the instructor's 100-point assessment. Independent study learners may consult the worked answers after attempting tasks.
