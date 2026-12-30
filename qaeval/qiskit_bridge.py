"""Optional independent SDK cross-check. Requires requirements-qiskit.txt.
The local simulator uses MSB-first labels; Qiskit uses q0 as LSB.
Map logical q -> n-1-q to preserve the statevector index convention.
"""
from .circuit import fidelity

def to_qiskit(circuit):
    from qiskit import QuantumCircuit
    from qiskit.circuit.library import XGate,YGate,ZGate,HGate,RYGate,RZGate,PhaseGate
    n=circuit.n; qc=QuantumCircuit(n)
    for g in circuit.gates:
        gate={"X":lambda:XGate(),"Y":lambda:YGate(),"Z":lambda:ZGate(),
              "H":lambda:HGate(),"RY":lambda:RYGate(g.angle),
              "RZ":lambda:RZGate(g.angle),"P":lambda:PhaseGate(g.angle)}[g.name]()
        if g.controls: gate=gate.control(len(g.controls))
        qc.append(gate,[n-1-q for q in g.wires])
    return qc

def sdk_fidelity(circuit):
    from qiskit.quantum_info import Statevector
    return fidelity(circuit.run(),Statevector.from_instruction(to_qiskit(circuit)).data)

if __name__=="__main__":
    from .algorithms import deutsch,grover,single_state,ghz
    for c in [single_state(.9,.7),ghz(4),deutsch((1,0)),grover(3,[5],2)]:
        f=sdk_fidelity(c)
        print(c.resources(),f)
        assert f>1-1e-9
