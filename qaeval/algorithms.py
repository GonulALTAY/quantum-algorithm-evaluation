"""Original educational implementations; no proprietary research code."""
import numpy as np
from collections import Counter
from .circuit import Circuit, fidelity, marginal, normalized, apply, Gate, zero, X, Z

def single_state(theta,phi):
    return Circuit(1).add("RY",0,angle=theta).add("P",0,angle=phi)

def basis_state(bits):
    if not bits or set(bits)-{"0","1"}: raise ValueError("Binary string required.")
    c=Circuit(len(bits))
    for q,b in enumerate(bits):
        if b=="1": c.add("X",q)
    return c

def ghz(n):
    c=Circuit(n).add("H",0)
    for q in range(1,n): c.add("X",q,q-1)
    return c

def two_qubit_state(target):
    """Prepare a general normalized two-qubit pure state up to global phase.
    Magnitudes via branch rotations; relative phases via pattern-controlled P.
    """
    a=normalized(target)
    if a.shape!=(4,): raise ValueError("Two qubits required.")
    m=np.abs(a); w0=np.linalg.norm(m[:2]); w1=np.linalg.norm(m[2:])
    c=Circuit(2).add("RY",0,angle=2*np.arctan2(w1,w0))
    # Open control for the 0 branch, closed control for the 1 branch.
    if w0>1e-14: c.add("X",0).add("RY",1,0,angle=2*np.arctan2(m[1],m[0])).add("X",0)
    if w1>1e-14: c.add("RY",1,0,angle=2*np.arctan2(m[3],m[2]))
    anchor=np.angle(a[np.argmax(m)])
    for i in range(4):
        if m[i]<1e-14: continue
        t=float(np.angle(a[i])-anchor)
        if abs(t)<1e-14: continue
        zeros=[q for q,b in enumerate(f"{i:02b}") if b=="0"]
        for q in zeros: c.add("X",q)
        c.add("P",1,0,angle=t)
        for q in reversed(zeros): c.add("X",q)
    return c

def kickback(phi):
    # target is |1>, an eigenvector of P(phi), control |+>.
    return Circuit(2).add("H",0).add("X",1).add("P",1,0,angle=phi)

def teleportation_preparation(theta,phi):
    return (Circuit(3).add("RY",0,angle=theta).add("P",0,angle=phi)
            .add("H",1).add("X",2,1).add("X",1,0).add("H",0))

def teleportation_branches(theta,phi,correct=True):
    """Explicit computational basis measurement of Alice's two wires.
    Return outcomes and conditional Bob pure states; no deferred or fake feedforward.
    """
    v=teleportation_preparation(theta,phi).run().reshape(4,2)
    branches=[]
    for i,row in enumerate(v):
        p=float(np.vdot(row,row).real)
        if p<1e-14: continue
        b=row/np.sqrt(p); m0,m1=i//2,i%2
        if correct:
            if m1: b=X@b
            if m0: b=Z@b
        branches.append((f"{i:02b}",p,b))
    return branches

def ensemble_density(branches):
    return sum(p*np.outer(b,b.conj()) for _,p,b in branches)

def deutsch_oracle(f):
    f=tuple(f)
    if len(f)!=2 or any(x not in (0,1) for x in f): raise ValueError("Two binary outputs required.")
    c=Circuit(2)
    if f[0]: c.add("X",1)
    if f[0]^f[1]: c.add("X",1,0)
    return c

def deutsch(f,ancilla_minus=True,final_h=True):
    c=Circuit(2)
    if ancilla_minus: c.add("X",1)
    c.add("H",0).add("H",1).extend(deutsch_oracle(f))
    if final_h: c.add("H",0)
    return c

def mark_phase(c,marked):
    n=c.n
    for k in marked:
        if not 0<=k<2**n: raise ValueError("Invalid marked index.")
        zeros=[q for q,b in enumerate(f"{k:0{n}b}") if b=="0"]
        for q in zeros: c.add("X",q)
        c.add("Z",n-1,*range(n-1))
        for q in reversed(zeros): c.add("X",q)
    return c

def diffusion(n):
    # H^n X^n multi-Z X^n H^n = I-2|s><s|, the negative of D.
    c=Circuit(n)
    for name in ("H","X"):
        for q in range(n): c.add(name,q)
    c.add("Z",n-1,*range(n-1))
    for name in ("X","H"):
        for q in range(n): c.add(name,q)
    return c

def grover(n,marked,iterations):
    m=tuple(sorted(set(marked)))
    if not m or len(m)>=2**n or iterations<0 or not isinstance(iterations,int):
        raise ValueError("Need 0<M<N and nonnegative integer iteration count.")
    if any(not 0<=k<2**n for k in m): raise ValueError("Invalid marks.")
    c=Circuit(n)
    for q in range(n): c.add("H",q)
    for _ in range(iterations): mark_phase(c,m); c.extend(diffusion(n))
    return c

def grover_theory(n,m,k):
    return float(np.sin((2*k+1)*np.arcsin(np.sqrt(m/2**n)))**2)

def grover_optimal_iterations(n,m):
    theta=np.arcsin(np.sqrt(m/2**n)); target=np.pi/(4*theta)-.5
    # nearest nonnegative integer for first peak; compare directly, not later recurrences.
    candidates={max(0,int(np.floor(target))),max(0,int(np.ceil(target)))}
    return min(candidates,key=lambda k:(-grover_theory(n,m,k),k))

def grover_noise_probability(n,m,k,p):
    """Global depolarization after each complete iteration, not gate-level/device noise."""
    if not 0<=p<=1: raise ValueError("p outside [0,1].")
    return (1-p)**k*grover_theory(n,m,k)+(1-(1-p)**k)*m/2**n

def bernstein_vazirani(secret,bias=0):
    if not secret or set(secret)-{"0","1"} or bias not in (0,1): raise ValueError("Invalid affine oracle.")
    n=len(secret); c=Circuit(n+1).add("X",n)
    for q in range(n+1): c.add("H",q)
    if bias: c.add("X",n)
    for q,b in enumerate(secret):
        if b=="1": c.add("X",n,q)
    for q in range(n): c.add("H",q)
    return c

def deutsch_jozsa(table):
    """General truth-table synthesis with one abstract oracle invocation.
    Open-controlled X for each truth-table 1; exponential construction cost.
    """
    a=tuple(table); n=(len(a)-1).bit_length()
    if n<1 or len(a)!=2**n or any(x not in (0,1) for x in a) or sum(a) not in (0,len(a)//2,len(a)):
        raise ValueError("Constant/balanced truth table required.")
    c=Circuit(n+1).add("X",n)
    for q in range(n+1): c.add("H",q)
    for i,b in enumerate(a):
        if not b: continue
        zeros=[q for q,k in enumerate(f"{i:0{n}b}") if k=="0"]
        for q in zeros: c.add("X",q)
        c.add("X",n,*range(n))
        for q in reversed(zeros): c.add("X",q)
    for q in range(n): c.add("H",q)
    return c

def simon_distribution(secret):
    """Exact two-register vector via a reversible oracle f(x)=min(x,x xor s).
    This is an educational truth-table oracle, not efficient general synthesis.
    """
    if not secret or set(secret)-{"0","1"} or int(secret,2)==0: raise ValueError("Nonzero binary mask.")
    n=len(secret)
    if n>7: raise ValueError("At most seven input qubits.")
    s=int(secret,2); N=2**n; v=np.zeros((N,N),complex)
    for x in range(N): v[x,min(x,x^s)]=1/np.sqrt(N)
    h=np.array([[1,1],[1,-1]])/np.sqrt(2); Hn=np.array([[1.]])
    for _ in range(n): Hn=np.kron(Hn,h)
    return np.sum(abs(Hn@v)**2,axis=1)

def variational_energy(theta):
    """One-qubit VQE teaching model H=0.6Z+0.8X; exact ground energy -1."""
    v=single_state(theta,0).run()
    return float(np.vdot(v,(.6*Z+.8*X)@v).real)

def parameter_shift(theta):
    return (variational_energy(theta+np.pi/2)-variational_energy(theta-np.pi/2))/2
