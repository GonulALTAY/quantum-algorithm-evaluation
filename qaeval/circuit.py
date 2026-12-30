"""Educational gate simulator. Qubit 0 is leftmost / most significant.
Statevector only, no hidden backend or external quantum service.
"""
from dataclasses import dataclass
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]], complex)
Z = np.diag([1,-1]).astype(complex)
H = np.array([[1,1],[1,-1]], complex)/np.sqrt(2)

def ry(t):
    return np.array([[np.cos(t/2),-np.sin(t/2)],[np.sin(t/2),np.cos(t/2)]],complex)
def rz(t):
    return np.diag([np.exp(-1j*t/2),np.exp(1j*t/2)])
def phase(t):
    return np.diag([1,np.exp(1j*t)])

def zero(n):
    v = np.zeros(2**n,complex); v[0]=1
    return v

def normalized(v):
    v=np.asarray(v,complex)
    if v.ndim!=1 or not np.all(np.isfinite(v)) or not np.isclose(np.linalg.norm(v),1,atol=1e-10):
        raise ValueError("Expected a finite normalized statevector.")
    return v

def fidelity(a,b):
    a,b=normalized(a),normalized(b)
    return float(np.clip(abs(np.vdot(a,b))**2,0,1))

@dataclass(frozen=True)
class Gate:
    name: str
    target: int
    controls: tuple[int,...]=()
    angle: float=0.0
    @property
    def wires(self):
        return (*self.controls,self.target)
    def matrix(self):
        return {"X":lambda:X,"Y":lambda:Y,"Z":lambda:Z,"H":lambda:H,
                "RY":lambda:ry(self.angle),"RZ":lambda:rz(self.angle),
                "P":lambda:phase(self.angle)}[self.name]()

class Circuit:
    def __init__(self,n):
        if not isinstance(n,int) or not 1<=n<=14: raise ValueError("1–14 simulated qubits.")
        self.n=n; self.gates=[]
    def add(self,name,target,*controls,angle=0.0):
        g=Gate(name,target,tuple(controls),angle)
        if len(set(g.wires))!=len(g.wires) or any(not isinstance(q,int) or not 0<=q<self.n for q in g.wires):
            raise ValueError("Invalid target or controls.")
        if not np.isfinite(angle): raise ValueError("Non-finite angle.")
        g.matrix()
        self.gates.append(g); return self
    def extend(self,other):
        if other.n!=self.n: raise ValueError("Mismatched circuit widths.")
        self.gates.extend(other.gates); return self
    def run(self,state=None):
        v=zero(self.n) if state is None else normalized(state).copy()
        if v.shape!=(2**self.n,): raise ValueError("Wrong initial dimension.")
        for g in self.gates:
            v=apply(v,self.n,g)
        return v
    def resources(self):
        # ASAP scheduling within the supplied logical gate list; controls
        # and target each occupy a wire. No connectivity/decomposition costs.
        ready=[0]*self.n
        for g in self.gates:
            layer=1+max(ready[q] for q in g.wires)
            for q in g.wires: ready[q]=layer
        return {"qubits":self.n,"logical_gates":len(self.gates),
                "controlled_gates":sum(bool(g.controls) for g in self.gates),
                "max_gate_arity":max((len(g.wires) for g in self.gates),default=0),
                "logical_depth":max(ready)}

def apply(v,n,g):
    """Update amplitude pairs for a single-qubit unitary with positive controls."""
    out=v.copy(); t=1<<(n-1-g.target)
    cm=sum(1<<(n-1-q) for q in g.controls)
    indices=np.arange(len(v))
    low=indices[((indices&t)==0)&((indices&cm)==cm)]
    high=low|t
    m=g.matrix()
    out[low]=m[0,0]*v[low]+m[0,1]*v[high]
    out[high]=m[1,0]*v[low]+m[1,1]*v[high]
    return out

def marginal(v,n,qubit):
    v=normalized(v); mask=1<<(n-1-qubit)
    p1=float(np.sum(abs(v[(np.arange(len(v))&mask)!=0])**2))
    p1=np.clip(p1,0,1)
    return np.array([1-p1,p1])

def sample(p,shots,seed):
    p=np.asarray(p,float)
    if p.ndim!=1 or np.any(p<-1e-12) or not np.isclose(p.sum(),1) or shots<=0:
        raise ValueError("Invalid probability distribution or shots.")
    p=np.maximum(p,0); p/=p.sum()
    return np.random.default_rng(seed).multinomial(shots,p)

def wilson(k,n,z=1.959963984540054):
    if not 0<=k<=n or n<=0: raise ValueError("Invalid count.")
    p=k/n; d=1+z*z/n
    midpoint=(p+z*z/(2*n))/d
    radius=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0.,midpoint-radius),min(1.,midpoint+radius)
