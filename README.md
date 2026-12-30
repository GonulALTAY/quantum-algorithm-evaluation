# Quantum Algorithm Evaluation

**An applied curriculum in quantum circuit design, mathematical verification and reproducible algorithm evaluation.**

Quantum algorithms are best understood through the correspondence between their mathematical claims, circuit implementations and observable outcomes. This repository develops that correspondence using complete teaching modules, explicit gate-level simulation, failure experiments, analytic reference calculations, assessments and reproducible code.

**Repository maintainer:** Dr. Gönül Altay ([GitHub profile](https://github.com/GonulALTAY)).  
**Scope:** independent academic learning resource; no proprietary research code, datasets or hardware results. The teaching design and code should be reviewed by the maintainer before classroom or portfolio use.

## Learning pathway

Prerequisites: elementary linear algebra, complex numbers, normalised quantum states, single- and multi-qubit systems, elementary gates, measurement, and basic Python/NumPy.

| Module | Recommended time | Key practical evidence |
|---|---:|---|
| [1. State preparation](modules/01-state-preparation.md) · [lab](notebooks/01-state-preparation.ipynb) | 2 h | Basis, parameterised and entangled states; arbitrary two-qubit target fidelity; resource trade-offs |
| [2. Phase kickback](modules/02-phase-kickback.md) · [lab](notebooks/02-phase-kickback.ipynb) | 2 h | Controlled-phase sweep, eigenstate vs non-eigenstate targets, measurement probabilities |
| [3. Quantum teleportation](modules/03-teleportation.md) · [lab](notebooks/03-teleportation.ipynb) | 2 h | Explicit measurement branches, classical feedforward, uncorrected density |
| [4. Deutsch's algorithm](modules/04-deutsch.md) · [lab](notebooks/04-deutsch.ipynb) | 3 h | All four Boolean functions, truth-table validation, deliberately faulty circuits |
| [5. Grover's algorithm](modules/05-grover.md) · [lab](notebooks/05-grover.ipynb) | 3 h | Phase oracle/diffusion, multi-mark iteration sweeps, shot intervals, illustrative noise |
| [6. Advanced algorithm evaluation](modules/06-advanced-extension.md) · [lab](notebooks/06-advanced-extension.ipynb) | 3 h optional | Deutsch–Jozsa, Bernstein–Vazirani, Simon, one-qubit variational algorithm and gradients |

**12 hours core + 3 hours optional extension.** Timings are proposed, not observed classroom hours.

## Selected reproducible results

| Experiment | Actual local validation |
|---|---|
| State preparation | 31 cases; minimum fidelity > 0.999999999999 |
| Phase kickback | 25 phase angles, 1,024 synthetic shots per angle |
| Teleportation | 40 conditional branch records, all corrected branch fidelities ≈ 1 |
| Deutsch | 4 oracle functions, 16 truth-table basis mappings; 12 scenario rows |
| Grover | 65 ideal sweep conditions; max formula difference ≈ 1.51e-14 |
| Noise sensitivity | 60 analytic toy-noise conditions, no QPU measurements |
| Variational extension | Ground energy approx. −1.000 after 30 updates |

See [run metadata](results/metadata.json), [unit tests](results/unit_tests.txt) and [notebook check log](results/notebook_checks.txt). **35 local automated tests passed; one optional SDK test skipped** because Qiskit was unavailable. 30 notebook Python code cells executed. Results derive from a classical local statevector engine, seeded synthetic shots, or explicitly analytic toy noise. No claims of QPU performance or quantum speedup from these data.

![Grover search iteration comparison](figures/grover_iterations.png)

![Phase kickback interference experiment](figures/phase_kickback.png)

![Comparing corrected and uncorrected teleportation](figures/teleportation_fidelity.png)

## Getting started

Clone or download this repository and open a terminal in its root directory.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m experiments.run_experiments
python -m experiments.check_notebooks
```

To work interactively: install `requirements-notebooks.txt`, then launch `jupyter lab`. For an optional second simulator cross-check, install `requirements-qiskit.txt` and run `python -m qaeval.qiskit_bridge`. The optional SDK path has not been tested locally. Detailed [reproduction instructions and limits](review/reproducibility.md).

## Educational and technical evaluation

- [Outcome mapping](review/learning-outcome-map.md): 21 core outcomes, three extension outcomes, observable evidence and linked assessment.
- [Technical and pedagogical review](review/technical-and-pedagogical-review.md): misconception-driven review, fault injection, proposed classroom and hardware validation.
- [Assessment](assessment/assessment.md) and [worked solutions](assessment/solutions.md): 100-point scoring, analytical and programming tasks.
- [Scientific references](REFERENCES.md): foundational papers and public learning resources.

## Directory structure

```text
modules/       Detailed theory, derivations and teaching schedules
notebooks/     Six practical Python notebooks
qaeval/        Explicit circuit simulator and algorithm implementations
experiments/   Reproducible experiment generation, notebook builder/checker
tests/         Unit tests, edge cases and optional SDK verification
results/       CSV evidence, metadata and actual test logs
figures/       Reproducible graphs
assessment/    Assessment and worked solutions
review/        Learning alignment, review and reproducibility
.github/       Proposed CI workflow
```

All examples and generated data are intended for teaching and reproducible methodological review. Standard algorithms are credited in the references. No third-party course material is copied. No open-source licence has been selected in this prepared repository; the maintainer can select one before redistributing code or inviting reuse.
