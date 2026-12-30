# 4. Deutsch's algorithm and debugging (180 minutes)

**Prerequisites:** phase kickback, reversible Boolean oracles, interference and shot sampling.  
**Lab:** [Notebook 04](../notebooks/04-deutsch.ipynb)

## Outcomes
- D1: Define the Boolean promise problem and the classical/quantum exact query counts.
- D2: Derive how superposition, kickback and interference solve it.
- D3: Run and interpret all four oracles using explicit simulator circuits.
- D4: Diagnose circuit-construction mistakes with truth tables, expected probabilities and targeted fault tests.
- D5: Separate oracle complexity from circuit cost and observed runtime.

## Problem and computational model

Given black-box access to $f:\{0,1\}\to\{0,1\}$, find whether f(0)=f(1) (constant) or f(0)≠f(1) (balanced). An exact classical deterministic solution needs both evaluations: one answer cannot distinguish a constant from a balanced possibility. Randomised guessing based on one evaluation does not establish the classification with certainty, either. Deutsch's algorithm, under coherent access to the XOR oracle and ideal gates, determines the answer with one oracle call. Constructing a particular oracle from its truth table is not free, and our code already knows the truth table to create the oracle; it illustrates the query model, not a practical secret discovery.

A reversible two-wire oracle acts as $U_f|x,y\rangle=|x,y\oplus f(x)\rangle$.
| f(0),f(1) | f(x) | Gate-level example |
|---|---|---|
| 0,0 | 0 | identity |
| 0,1 | x | CX |
| 1,0 | 1⊕x | X on workspace, CX |
| 1,1 | 1 | X on workspace |

Each should be tested on all four input basis vectors. A plausible circuit diagram that does not implement that map is not a valid oracle.

## Step by step

Initialise $|0\rangle|1\rangle$ (apply X on q1). Apply H to each wire:
$$\tfrac1{\sqrt2}(|0\rangle+|1\rangle)|-\rangle.$$
One call to U_f gives
$$\tfrac{(-1)^{f(0)}}{\sqrt2}(|0\rangle+(-1)^{f(0)\oplus f(1)}|1\rangle)|-\rangle.$$
After H(q0), the first wire is $|f(0)\oplus f(1)\rangle$ up to global phase. Read q0 only. The result bit is 0 for constant and 1 for balanced, regardless of the oracle's particular output polarity.

```text
q0: |0> ──H─────┌─────┐──H──M
                │ U_f │
q1: |0> ─X──H───└─────┘──────
```

The bottom wire is not read to classify f. The phase encoding does not reveal both independent f values.

## Debugging methods

1. **Oracle truth table:** apply U_f to each |x,y⟩; compare output index to 2x+(y XOR f(x)).
2. **State at the phase step:** compare the actual signed amplitudes to the analytical expression up to a global phase.
3. **End-to-end classification:** verify both constant and both balanced cases rather than a single oracle.
4. **Fault injection:** replace workspace |-⟩ with |+⟩. The oracle then contributes no relative phase and even balanced functions are reported constant. Omit final H and the control yields 50:50 in Z for both categories. These are targeted counterexamples; they show why passing one favorable case is not sufficient.
5. **Bit order:** inspect which register is measured. The local simulator uses MSB-first index; the optional Qiskit bridge reverses the logical label mapping. Count-string display and classical register mapping must be checked separately on a shot backend.

![Deutsch fault injection](../figures/deutsch_faults.png)

## Complexity versus evidence

The reported logical operations differ by oracle construction; all execute one abstract U_f invocation even when U_f is identity. Counting primitive gates in a compiled circuit is a different quantity. To claim a speedup, specify exact/ bounded-error problem, access model, oracle cost, preparation, repetitions and comparison. Toy NumPy simulations cannot establish real quantum acceleration. Deutsch–Jozsa and Bernstein–Vazirani extend this phase-based pattern, but their promises and task outputs differ; see [extension](06-advanced-extension.md).

## Practical schedule
| Minutes | Activity |
|---:|---|
| 25 | Define the promise, build the classical information argument. |
| 35 | Derive and draw the circuit; calculate intermediate state signs. |
| 35 | Construct all oracle circuits, validate truth tables. |
| 35 | Simulate correct and deliberately faulty cases; explain results. |
| 25 | Compare logical gate counts and design a bit-order check. |
| 25 | Assessment: fix a faulty circuit and justify the query claim. |

## Exercises
1. Derive the state for f=(1,0) immediately after the oracle and final H.
2. Demonstrate why |+⟩ as workspace makes the balanced oracle fail.
3. Given 1,024 samples roughly half zero and half one for all four f values, list plausible circuit errors and a discriminating experiment.
4. Implement a truth-table validator for U_f and report which tests catch an omitted workspace X in f=(1,0).

**Reading:** [R5, R6](../REFERENCES.md).
