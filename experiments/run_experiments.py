"""Reproduce CSV evidence and plots from exact simulation + seeded multinomial sampling."""
from pathlib import Path
import csv,json,platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from qaeval.circuit import *
from qaeval.algorithms import *

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results"; FIG=ROOT/"figures"
OUT.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
SEED=20261230; SHOTS=1024

def write(name,rows):
    with (OUT/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def save(fig,name):
    fig.tight_layout();fig.savefig(FIG/name,dpi=150,bbox_inches="tight");plt.close(fig)
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.alpha":.2,"font.size":10})
def main():
    # State preparation: logical resource accounting and numerical correctness.
    prep=[]; rng=np.random.default_rng(SEED)
    for n in range(2,9):
        for label,c in [("basis",basis_state("1"*n)),("uniform",Circuit(n)),("GHZ chain",ghz(n))]:
            if label=="uniform":
                for q in range(n): c.add("H",q)
            v=c.run()
            expected={"basis":np.eye(2**n)[-1],"uniform":np.ones(2**n)/np.sqrt(2**n),"GHZ chain":np.array([1]+[0]*(2**n-2)+[1])/np.sqrt(2)}[label]
            prep.append({"family":label,**c.resources(),"fidelity":fidelity(v,expected)})
    for i in range(10):
        target=rng.normal(size=4)+1j*rng.normal(size=4);target/=np.linalg.norm(target)
        c=two_qubit_state(target)
        prep.append({"family":f"arbitrary-2q-{i}",**c.resources(),"fidelity":fidelity(c.run(),target)})
    write("state_preparation.csv",prep)
    fig,ax=plt.subplots(figsize=(7.2,4))
    for label,style in [("basis","--"),("GHZ chain","-")]:
        rows=[r for r in prep if r["family"]==label]
        ax.plot([r["qubits"] for r in rows],[r["logical_depth"] for r in rows],style,marker="o",label="Basis and uniform (same depth)" if label=="basis" else label)
    ax.set(xlabel="Qubits",ylabel="Logical depth (all-to-all)",title="Structured preparation: depth is not set by qubit count alone");ax.legend()
    save(fig,"state_preparation_depth.png")
    # Phase kickback: probability is read out by the final H.
    phase_rows=[]
    for i,p in enumerate(np.linspace(0,2*np.pi,25)):
        actual=marginal(kickback(p).add("H",0).run(),2,0)[0]; k=int(sample([actual,1-actual],SHOTS,SEED+i)[0]);lo,hi=wilson(k,SHOTS)
        phase_rows.append({"phase_rad":p,"theory_p0":np.cos(p/2)**2,"simulated_p0":actual,"shots":SHOTS,"zero_count":k,"sample_p0":k/SHOTS,"wilson_low":lo,"wilson_high":hi})
    write("phase_kickback.csv",phase_rows)
    fig,ax=plt.subplots(figsize=(7.2,4));x=[r["phase_rad"] for r in phase_rows];y=np.array([r["sample_p0"] for r in phase_rows])
    ax.plot(x,[r["theory_p0"] for r in phase_rows],label="Analytic probability",color="#234a76")
    ax.errorbar(x,y,yerr=np.maximum(0,[y-np.array([r["wilson_low"] for r in phase_rows]),np.array([r["wilson_high"] for r in phase_rows])-y]),fmt="o",ms=3,color="#df7d28",label="1,024 synthetic shots; 95% Wilson")
    ax.set(xlabel="Controlled phase (rad)",ylabel="P(control = 0)",ylim=(-.04,1.04),title="Relative phase becomes measurable after interference");ax.legend()
    save(fig,"phase_kickback.png")
    # Teleportation fidelity before/after classical feedforward.
    tele=[]
    cases=[("|0>",0,0),("|1>",np.pi,0),("|+>",np.pi/2,0),("|+i>",np.pi/2,np.pi/2),("generic",.9,1.1)]
    for name,t,p in cases:
        a=single_state(t,p).run()
        for correct in (False,True):
            branches=teleportation_branches(t,p,correct)
            for outcome,prob,b in branches: tele.append({"input":name,"theta":t,"phi":p,"correction":correct,"outcome":outcome,"branch_probability":prob,"fidelity":fidelity(a,b)})
    write("teleportation.csv",tele)
    fig,ax=plt.subplots(figsize=(7.6,4));x=np.arange(len(cases))
    for offset,correct,label in [(-.18,False,"No conditional correction"),(.18,True,"Corrected")]:
        mean=[sum(r["branch_probability"]*r["fidelity"] for r in tele if r["input"]==name and r["correction"]==correct) for name,_,_ in cases]
        ax.bar(x+offset,mean,.34,label=label)
    ax.set(xticks=x,xticklabels=[name for name,_,_ in cases],ylim=(0,1.15),ylabel="Outcome-weighted fidelity",title="Teleportation requires measurement-dependent correction");ax.legend(loc="upper center",bbox_to_anchor=(.5,-.13),ncol=2)
    save(fig,"teleportation_fidelity.png")
    # All four Boolean functions, plus two purposeful circuit defects.
    ds=[]
    for f in [(0,0),(0,1),(1,0),(1,1)]:
        expected=f[0]^f[1]
        for label,anc,final in [("correct",True,True),("wrong ancilla",False,True),("missing last H",True,False)]:
            c=deutsch(f,anc,final); p=marginal(c.run(),2,0)
            ds.append({"f0":f[0],"f1":f[1],"scenario":label,"expected_bit":expected,"p0":p[0],"p1":p[1],"correct_probability":p[expected],**c.resources()})
    write("deutsch.csv",ds)
    fig,ax=plt.subplots(figsize=(7.5,4));x=np.arange(4)
    for offset,label in [(-.24,"correct"),(0,"wrong ancilla"),(.24,"missing last H")]:
        ax.bar(x+offset,[r["correct_probability"] for r in ds if r["scenario"]==label],.22,label=label)
    ax.set(xticks=x,xticklabels=["00 constant","01 balanced","10 balanced","11 constant"],ylabel="Probability of correct bit",ylim=(0,1.2),title="Fault-injection detects plausible-looking Deutsch circuits");ax.legend(loc="upper center",bbox_to_anchor=(.5,-.13),ncol=3)
    save(fig,"deutsch_faults.png")
    # Sweeps: ideal numerical vs formula, with logical gates and shot uncertainty.
    gr=[]
    for n,marks in [(2,[2]),(3,[5]),(4,[3]),(4,[3,9]),(6,[17])]:
        for k in range(13):
            c=grover(n,marks,k);p=float(sum(abs(c.run()[marks])**2));p=float(np.clip(p,0,1))
            count=int(sample([p,1-p],SHOTS,SEED+len(gr))[0]);lo,hi=wilson(count,SHOTS)
            gr.append({"n":n,"marked":";".join(map(str,marks)),"M":len(marks),"iterations":k,"theory":grover_theory(n,len(marks),k),"simulator":p,"shot_success":count,"shots":SHOTS,"estimate":count/SHOTS,"wilson_low":lo,"wilson_high":hi,**c.resources()})
    write("grover_sweep.csv",gr)
    fig,ax=plt.subplots(figsize=(7.5,4))
    for n,m in [(2,1),(3,1),(4,1),(4,2),(6,1)]:
        a=[r for r in gr if r["n"]==n and r["M"]==m]
        ax.plot([r["iterations"] for r in a],[r["simulator"] for r in a],marker=".",label=f"N={2**n}, M={m}")
    ax.set(xlabel="Grover iterations",ylabel="Success probability",ylim=(-.04,1.04),title="Amplitude amplification oscillates: more iterations can hurt");ax.legend(loc="upper center",bbox_to_anchor=(.5,-.16),ncol=3)
    save(fig,"grover_iterations.png")
    noise=[]
    for p in (0,.02,.08,.2):
        for k in range(15):
            noise.append({"n":6,"M":1,"iteration":k,"depolarization_per_iteration":p,"predicted_success":grover_noise_probability(6,1,k,p)})
    write("grover_toy_noise.csv",noise)
    fig,ax=plt.subplots(figsize=(7.2,4))
    for p in (0,.02,.08,.2):
        a=[r for r in noise if r["depolarization_per_iteration"]==p]
        ax.plot([r["iteration"] for r in a],[r["predicted_success"] for r in a],marker=".",label=f"p = {p:g}")
    ax.set(xlabel="Iterations",ylabel="Predicted success",ylim=(-.04,1.04),title="Illustrative global depolarization (not device measurements)");ax.legend()
    save(fig,"grover_noise_model.png")
    # Optional variational method: compare shift rule with known analytic slope.
    va=[];theta=.35
    for i in range(31):
        energy=variational_energy(theta); grad=parameter_shift(theta)
        va.append({"step":i,"theta_rad":theta,"energy":energy,"parameter_shift_gradient":grad,"analytic_gradient":-.6*np.sin(theta)+.8*np.cos(theta)})
        theta-=.35*grad
    write("variational_trace.csv",va)
    fig,ax=plt.subplots(figsize=(7.2,4))
    ax.plot([r["step"] for r in va],[r["energy"] for r in va],marker=".",label="Exact simulated expectation")
    ax.axhline(-1,ls="--",color="gray",label="Exact lowest eigenvalue")
    ax.set(xlabel="Gradient step",ylabel="Energy (dimensionless)",title="One-qubit variational optimization: a checkable baseline");ax.legend()
    save(fig,"variational_energy.png")
    metadata={"seed":SEED,"shots_per_sample":SHOTS,"python":platform.python_version(),"numpy":np.__version__,"matplotlib":matplotlib.__version__,"backend":"local NumPy statevector; sampled counts from exact probabilities; analytic toy noise","hardware_runs":0,"max_grover_formula_error":max(abs(r["simulator"]-r["theory"]) for r in gr),"min_preparation_fidelity":min(r["fidelity"] for r in prep),"min_corrected_teleportation_fidelity":min(r["fidelity"] for r in tele if r["correction"]),"rows":{"preparation":len(prep),"phase":len(phase_rows),"teleportation":len(tele),"deutsch":len(ds),"grover":len(gr),"noise":len(noise),"variational":len(va)},"final_variational_energy":va[-1]["energy"]}
    (OUT/"metadata.json").write_text(json.dumps(metadata,indent=2)+"\n")
    print(json.dumps(metadata,indent=2))
if __name__=="__main__": main()
