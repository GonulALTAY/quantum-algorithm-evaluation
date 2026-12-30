"""Regenerate the original teaching notebooks; check_notebooks executes their Python cells."""
import json
from pathlib import Path
from textwrap import dedent
ROOT=Path(__file__).resolve().parents[1]
COMMON="""from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
root = Path.cwd()
if not (root / 'qaeval').exists():
    root = root.parent
sys.path.insert(0, str(root))
from qaeval.circuit import *
from qaeval.algorithms import *
np.set_printoptions(precision=5, suppress=True)
"""
def md(s):
    return {"cell_type":"markdown","metadata":{},"source":dedent(s).strip().splitlines(keepends=True)}
def code(s):
    return {"cell_type":"code","metadata":{},"source":dedent(s).strip().splitlines(keepends=True),"execution_count":None,"outputs":[]}
def nb(name,title,cells):
    out={"cells":[md(f"# {title}\nRun in order. Local exact statevector and synthetic sampling; no cloud credentials or hardware required. Make a prediction before running each check."),code(COMMON),*cells],
    "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3.12"}},
    "nbformat":4,"nbformat_minor":4}
    (ROOT/"notebooks"/name).write_text(json.dumps(out,indent=1,ensure_ascii=False)+"\n")

nb("01-state-preparation.ipynb","State preparation: fidelity and resources",[
md("## 1. Basis states and phase\nPredict the index of |101⟩ and Z probabilities for |+⟩ and |+i⟩. Can Z measurements see their phase difference?"),
code("""v=basis_state("101").run()
assert np.argmax(abs(v))==5
plus=single_state(np.pi/2,0).run()
plus_i=single_state(np.pi/2,np.pi/2).run()
print(v, abs(plus)**2, abs(plus_i)**2)
print("Y values:", np.vdot(plus,Y@plus).real, np.vdot(plus_i,Y@plus_i).real)
assert np.isclose(np.vdot(plus_i,Y@plus_i).real,1)"""),
md("## 2. Entanglement versus mixture\nPredict the even parity probability of GHZ after H on every wire. Compare with the mixture of all-zero and all-one."),
code("""for n in [2,3,4]:
    c=ghz(n)
    v=c.run()
    basis_change=Circuit(n)
    for q in range(n): basis_change.add("H",q)
    p=abs(basis_change.run(v))**2
    even=np.array([i.bit_count()%2==0 for i in range(2**n)])
    mixed=(abs(basis_change.run(np.eye(2**n)[0]))**2+abs(basis_change.run(np.eye(2**n)[-1]))**2)/2
    print(n,c.resources(),p[even].sum(),mixed[even].sum())
    assert np.isclose(p[even].sum(),1)
    assert np.isclose(mixed[even].sum(),.5)"""),
md("## 3. Complex state preparation\nInspect controlled rotations and phase gates. Compare the target with a magnitude-only impostor."),
code("""target=np.array([1,2j,-1,1j])/np.sqrt(7)
c=two_qubit_state(target)
out=c.run()
print("Target:",target,"Prepared:",out)
print("Fidelity:",fidelity(target,out),"Magnitude-only:",fidelity(target,abs(target)))
assert fidelity(target,out)>1-1e-12
assert np.allclose(abs(target)**2,abs(out)**2)
print(c.resources())
for g in c.gates: print(g)"""),
md("## 4. Resource scaling\nExplain why counting logical depth does not estimate native hardware cost. Predict where the uniform and basis curves lie."),
code("""ns=range(2,9)
depths=[ghz(n).resources()["logical_depth"] for n in ns]
fig,ax=plt.subplots()
ax.plot(list(ns),depths,marker="o",label="GHZ chain")
ax.plot(list(ns),np.ones(len(list(ns))),ls="--",label="Basis/all-H")
ax.set(xlabel="Qubits",ylabel="Logical depth");ax.legend()
plt.show()
assert depths==list(ns)"""),
md("**Independent task:** choose a new normalised, complex target and validate its fidelity. Describe a phase-sensitive experimental test, not just Z counts.")
])
nb("02-phase-kickback.ipynb","Phase kickback: from phase to measured probability",[
md("## 1. Controlled phase\nDerive the predicted marginal when a final H is included. Check several phases."),
code("""for phi in [0,np.pi/3,np.pi/2,np.pi]:
    v=kickback(phi).run()
    out=kickback(phi).add("H",0).run()
    pred=np.cos(phi/2)**2
    print(phi,marginal(v,2,0),marginal(out,2,0),pred)
    assert np.isclose(marginal(out,2,0)[0],pred)"""),
md("## 2. Negative branch / phase sign\nX and Y expectations distinguish phases that Z and X readout alone cannot."),
code("""for phi in [np.pi/2,-np.pi/2]:
    v=kickback(phi).run().reshape(2,2)
    rho=v@v.conj().T
    x=np.trace(rho@X).real; y=np.trace(rho@Y).real
    print(phi,x,y,np.arctan2(y,x))
    assert np.isclose(y,np.sin(phi))"""),
md("## 3. Non-eigenstate target\nCompare CX applied to |+>|0> versus |+>|->; inspect the reduced control density."),
code("""bell=Circuit(2).add("H",0).add("X",1,0).run().reshape(2,2)
eigen=Circuit(2).add("H",0).add("X",1).add("H",1).add("X",1,0).run().reshape(2,2)
for mat in [bell,eigen]:
    rho=mat@mat.conj().T
    print(rho,"purity",np.trace(rho@rho).real)
assert np.allclose(bell@bell.conj().T,I/2)
rho=eigen@eigen.conj().T
assert np.isclose(np.trace(rho@rho).real,1)"""),
md("## 4. Synthetic shots and uncertainty\nFor π/3, exact P(0)=0.75. Observe a sample and compute a Wilson interval."),
code("""p=marginal(kickback(np.pi/3).add("H",0).run(),2,0)[0]
count=sample([p,1-p],1024,20261230)[0]
print("exact",p,"sample",count/1024,"95% Wilson",wilson(count,1024))
assert 0<=count<=1024
assert np.isclose(p,.75)"""),
md("**Independent task:** repeat at three seeds and explain the difference between sampling fluctuations and a systematic controlled-phase offset.")
])
nb("03-teleportation.ipynb","Teleportation: every measurement branch",[
md("## 1. Derive Bob's state for the four outcomes before running."),
code("""theta,phi=.9,1.1
target=single_state(theta,phi).run()
print("input",target)
for s,p,b in teleportation_branches(theta,phi,False):
    print("uncorrected",s,p,b,fidelity(target,b))
for s,p,b in teleportation_branches(theta,phi,True):
    print("corrected",s,p,b,fidelity(target,b))
    assert abs(p-.25)<1e-12
    assert fidelity(target,b)>1-1e-12"""),
md("## 2. Test phase-sensitive inputs\nWhy is computational-basis-only testing insufficient?"),
code("""inputs=[(0,0),(np.pi,0),(np.pi/2,0),(np.pi/2,np.pi/2),(1.1,-.8)]
for t,p in inputs:
    target=single_state(t,p).run()
    fs=[fidelity(target,b) for _,_,b in teleportation_branches(t,p)]
    print(t,p,fs)
    assert min(fs)>1-1e-12"""),
md("## 3. The unconditional state before classical feedforward\nShow that Bob cannot distinguish different inputs using local observations."),
code("""for t,p in inputs:
    uncorrected=ensemble_density(teleportation_branches(t,p,False))
    a=single_state(t,p).run()
    corrected=ensemble_density(teleportation_branches(t,p,True))
    assert np.allclose(uncorrected,I/2)
    assert np.allclose(corrected,np.outer(a,a.conj()))
print("Verified unconditional density I/2 for all five states.")"""),
md("## 4. Outcome-weighted fidelity versus post-selection"),
code("""a=single_state(.9,1.1).run()
for enabled in [False,True]:
    b=teleportation_branches(.9,1.1,enabled)
    avg=sum(p*fidelity(a,v) for _,p,v in b)
    print("correction",enabled,"weighted fidelity",avg)
    assert np.isclose(avg,1 if enabled else .5)
print("Keeping only 00 retains 25% of ideal trials, not a deterministic protocol.")"""),
md("**Independent task:** specify which input and measurement basis could expose a missing Z correction. Draft a hardware evaluation plan with uncertainty and all outcomes retained.")
])
nb("04-deutsch.ipynb","Deutsch algorithm: oracle tests and fault injection",[
md("## 1. Validate reversible truth tables. The answer is not stored in the workspace bit."),
code("""functions=[(0,0),(0,1),(1,0),(1,1)]
for f in functions:
    oracle=deutsch_oracle(f)
    for x in range(2):
        for y in range(2):
            final=oracle.run(np.eye(4)[2*x+y])
            assert np.argmax(abs(final))==2*x+(y^f[x])
    print(f,"oracle gates",oracle.gates)
print("All 16 basis mappings validated.")"""),
md("## 2. Step-by-step classification"),
code("""for f in functions:
    before_final_H=deutsch(f,final_h=False).run()
    c=deutsch(f); out=c.run()
    desired=f[0]^f[1]
    print(f,before_final_H,marginal(out,2,0),c.resources())
    assert np.isclose(marginal(out,2,0)[desired],1)"""),
md("## 3. Fault injection\nPredict which balanced oracles pass if the workspace is prepared as |+⟩."),
code("""for f in functions:
    wrong_ancilla=marginal(deutsch(f,ancilla_minus=False).run(),2,0)
    missing_H=marginal(deutsch(f,final_h=False).run(),2,0)
    print(f,"wrong ancilla",wrong_ancilla,"missing H",missing_H)
    assert np.isclose(wrong_ancilla[0],1)
    assert np.isclose(missing_H[0],.5)"""),
md("## 4. Classical query argument and optional SDK cross-check. One exact query is insufficient classically; the two functions below agree at input zero."),
code("""assert (0,0)[0]==(0,1)[0] and (0,0)[1]!=(0,1)[1]
try:
    from qaeval.qiskit_bridge import sdk_fidelity
    import qiskit
except ImportError:
    print("Optional Qiskit unavailable; local gate simulator exercises still run.")
else:
    for f in functions:
        assert sdk_fidelity(deutsch(f))>1-1e-9
    print("SDK cross-check passed")"""),
md("**Independent task:** omit the workspace X in oracle f=(1,0), compare truth-table failures with the classification alone, and explain why classification tests may miss a wrong oracle.")
])
nb("05-grover.ipynb","Grover search: analytic curve, shots and resource trade-off",[
md("## 1. Validate phase oracle and one-iteration result for N=4."),
code("""mark=2
oracle=mark_phase(Circuit(2),[mark])
for x in range(4):
    v=oracle.run(np.eye(4)[x]); assert np.allclose(v,np.eye(4)[x]*(-1 if x==mark else 1))
out=grover(2,[mark],1).run()
print("Final amplitudes",out,"probabilities",abs(out)**2)
assert np.isclose(abs(out[mark])**2,1)"""),
md("## 2. Amplitude amplification and overshoot: compare exact circuit with formula."),
code("""for n,marks in [(3,[5]),(4,[3]),(4,[3,9])]:
    klist=list(range(8))
    vals=[sum(abs(grover(n,marks,k).run()[marks])**2) for k in klist]
    theory=[grover_theory(n,len(marks),k) for k in klist]
    assert np.allclose(vals,theory)
    plt.plot(klist,vals,marker='o',label=f"N={2**n}, M={len(marks)}")
    print(n,marks,"first peak",grover_optimal_iterations(n,len(marks)))
plt.xlabel("iterations");plt.ylabel("marked probability");plt.legend();plt.show()"""),
md("## 3. Sampling and logical resources."),
code("""for k in [0,1,2,3]:
    c=grover(3,[5],k);p=float(abs(c.run()[5])**2)
    count=sample([p,1-p],1024,20261230+k)[0]
    print(k,round(p,6),count/1024,wilson(count,1024),c.resources())
assert np.isclose(grover_theory(3,1,2),.9453125)"""),
md("## 4. Noise sensitivity: global depolarisation per complete iteration, not hardware."),
code("""for p in [0,.02,.08,.2]:
    vals=[grover_noise_probability(6,1,k,p) for k in range(15)]
    plt.plot(vals,label=f"p={p}");print(p,"best in sweep",np.argmax(vals))
plt.xlabel("iterations");plt.ylabel("predicted success");plt.legend();plt.show()
assert np.isclose(grover_noise_probability(6,1,5,1),1/64)"""),
md("**Independent task:** select M=2 and compare tuning to the M=1 assumption. Design a native-gate evaluation using a fixed backend, optimisation level, calibration snapshot, shot budget and an appropriate classical baseline.")
])
nb("06-advanced-extension.ipynb","Optional extension: query algorithms and variational gradients",[
md("## Deutsch–Jozsa: test constant and balanced promise cases."),
code("""for table in [[0]*8,[1]*8,[1,0,1,0,1,0,1,0]]:
    v=deutsch_jozsa(table).run().reshape(-1,2)
    p0=sum(abs(v[0])**2); expected=float(sum(table) in [0,len(table)])
    print(table,p0);assert np.isclose(p0,expected)"""),
md("## Bernstein–Vazirani: recover the mask with the promised affine oracle."),
code("""for secret in ["1011","0010","0000"]:
    for bias in [0,1]:
        p=np.sum(abs(bernstein_vazirani(secret,bias).run().reshape(-1,2))**2,axis=1)
        print(secret,bias,np.argmax(p));assert np.isclose(p[int(secret,2)],1)"""),
md("## Simon: sampled GF(2) constraints. Enumerate candidate masks for this tiny case."),
code("""secret="101";p=simon_distribution(secret)
rng=np.random.default_rng(20261230)
ys=rng.choice(len(p),size=12,p=p)
candidates=[s for s in range(1,len(p)) if all((int(y)&s).bit_count()%2==0 for y in ys)]
print([f"{int(y):03b}" for y in ys],candidates)
assert int(secret,2) in candidates
assert np.isclose(p.sum(),1)"""),
md("## Variational expectation and parameter shift"),
code("""theta=.35
trace=[]
for step in range(31):
    trace.append(variational_energy(theta))
    grad=parameter_shift(theta)
    assert np.isclose(grad,-.6*np.sin(theta)+.8*np.cos(theta))
    theta-=.35*grad
print("Final energy",trace[-1]);assert trace[-1]<-.99999
plt.plot(trace);plt.axhline(-1,ls="--");plt.xlabel("step");plt.ylabel("energy");plt.show()"""),
md("**Independent task:** propose a matched classical baseline, a quantum shot budget and a reproducibility checklist. Explain which costs are absent from these idealised examples.")
])
