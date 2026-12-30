import unittest,importlib.util
import numpy as np
from qaeval.circuit import *
from qaeval.algorithms import *

class CircuitTests(unittest.TestCase):
    def test_h_squared(self):
        np.testing.assert_allclose(Circuit(1).add("H",0).add("H",0).run(),[1,0],atol=1e-12)
    def test_bit_order(self):
        np.testing.assert_allclose(basis_state("101").run(),np.eye(8)[5])
    def test_cnot_truth_table(self):
        for a in range(4):
            v=Circuit(2).add("X",1,0).run(np.eye(4)[a])
            self.assertEqual(np.argmax(abs(v)),a^(a>>1))
    def test_control_validation(self):
        with self.assertRaises(ValueError): Circuit(2).add("X",0,0)
    def test_normalization_validation(self):
        with self.assertRaises(ValueError): Circuit(1).run([1,1])
    def test_parallel_depth(self):
        c=Circuit(2).add("H",0).add("X",1).add("X",1,0)
        self.assertEqual(c.resources()["logical_depth"],2)
    def test_global_phase_metric(self):
        self.assertAlmostEqual(fidelity([1,0],[1j,0]),1)
    def test_seed(self):
        np.testing.assert_array_equal(sample([.3,.7],100,42),sample([.3,.7],100,42))
    def test_wilson_edges(self):
        self.assertAlmostEqual(wilson(0,100)[0],0)
        self.assertAlmostEqual(wilson(100,100)[1],1)
        self.assertLess(wilson(0,100)[1],.04)

class PrepTests(unittest.TestCase):
    def test_parametric_amplitude(self):
        for t,p in [(0,1),(np.pi/2,np.pi/2),(np.pi,0),(.71,-.8)]:
            np.testing.assert_allclose(single_state(t,p).run(),[np.cos(t/2),np.exp(1j*p)*np.sin(t/2)],atol=1e-12)
    def test_ghz(self):
        for n in range(2,7):
            expected=np.zeros(2**n);expected[[0,-1]]=1/np.sqrt(2)
            np.testing.assert_allclose(ghz(n).run(),expected,atol=1e-12)
    def test_two_qubit_arbitrary(self):
        rng=np.random.default_rng(73)
        for _ in range(30):
            v=rng.normal(size=4)+1j*rng.normal(size=4);v/=np.linalg.norm(v)
            self.assertGreater(fidelity(v,two_qubit_state(v).run()),1-1e-12)
    def test_two_qubit_sparse(self):
        for v in list(np.eye(4))+[np.array([1,0,0,1j])/np.sqrt(2)]:
            self.assertGreater(fidelity(v,two_qubit_state(v).run()),1-1e-12)

class KickbackTests(unittest.TestCase):
    def test_relative_phase(self):
        for phi in [0,.37,np.pi/2,np.pi,2*np.pi]:
            expected=np.kron(np.array([1,np.exp(1j*phi)])/np.sqrt(2),[0,1])
            np.testing.assert_allclose(kickback(phi).run(),expected,atol=1e-12)
    def test_interference_readout(self):
        for p in np.linspace(0,2*np.pi,9):
            c=kickback(p).add("H",0)
            self.assertAlmostEqual(marginal(c.run(),2,0)[0],np.cos(p/2)**2)
    def test_non_eigenstate_entangles(self):
        v=Circuit(2).add("H",0).add("X",1,0).run().reshape(2,2)
        np.testing.assert_allclose(v@v.conj().T,np.eye(2)/2,atol=1e-12)

class TeleportTests(unittest.TestCase):
    def test_all_branches(self):
        for t,p in [(0,0),(np.pi,0),(np.pi/2,0),(np.pi/2,np.pi/2),(.8,-1.2)]:
            target=single_state(t,p).run()
            for _,prob,b in teleportation_branches(t,p):
                self.assertAlmostEqual(prob,.25)
                self.assertGreater(fidelity(target,b),1-1e-12)
    def test_no_classical_message(self):
        for t,p in [(.8,.2),(2.2,1.4),(0,0)]:
            np.testing.assert_allclose(ensemble_density(teleportation_branches(t,p,False)),I/2,atol=1e-12)
    def test_ensemble_corrected(self):
        a=single_state(.8,.3).run()
        np.testing.assert_allclose(ensemble_density(teleportation_branches(.8,.3)),np.outer(a,a.conj()),atol=1e-12)

class DeutschTests(unittest.TestCase):
    def test_all_oracle_basis_mappings(self):
        for f in [(0,0),(0,1),(1,0),(1,1)]:
            for x in range(2):
                for y in range(2):
                    v=deutsch_oracle(f).run(np.eye(4)[2*x+y])
                    self.assertEqual(np.argmax(abs(v)),2*x+(y^f[x]))
    def test_all_promises(self):
        for f in [(0,0),(0,1),(1,0),(1,1)]:
            self.assertAlmostEqual(marginal(deutsch(f).run(),2,0)[f[0]^f[1]],1)
    def test_wrong_ancilla(self):
        self.assertAlmostEqual(marginal(deutsch((0,1),False).run(),2,0)[0],1)
    def test_missing_final_h(self):
        self.assertAlmostEqual(marginal(deutsch((0,1),final_h=False).run(),2,0)[0],.5)

class GroverTests(unittest.TestCase):
    def test_oracle_signs(self):
        c=mark_phase(Circuit(3),[1,6])
        for x in range(8):
            np.testing.assert_allclose(c.run(np.eye(8)[x]),np.eye(8)[x]*(-1 if x in (1,6) else 1))
    def test_diffusion_matrix(self):
        n=3; s=np.ones(8)/np.sqrt(8)
        expected=np.eye(8)-2*np.outer(s,s)
        for i in range(8):
            np.testing.assert_allclose(diffusion(n).run(np.eye(8)[i]),expected[:,i],atol=1e-12)
    def test_theory_single_multiple(self):
        for n in range(2,6):
            for marks in [[0],[1,2]]:
                for k in range(5):
                    p=sum(abs(grover(n,marks,k).run()[marks])**2)
                    self.assertAlmostEqual(p,grover_theory(n,len(marks),k),places=11)
    def test_four_items_exact(self):
        for m in range(4): self.assertAlmostEqual(abs(grover(2,[m],1).run()[m])**2,1)
    def test_optimal_first_peak(self):
        for n in range(2,8):
            k=grover_optimal_iterations(n,1)
            self.assertGreaterEqual(grover_theory(n,1,k),grover_theory(n,1,max(k-1,0))-1e-12)
            self.assertGreaterEqual(grover_theory(n,1,k),grover_theory(n,1,k+1)-1e-12)
    def test_noise_endpoints(self):
        self.assertAlmostEqual(grover_noise_probability(4,1,3,0),grover_theory(4,1,3))
        self.assertAlmostEqual(grover_noise_probability(4,1,3,1),1/16)
    def test_reject_invalid_marks(self):
        with self.assertRaises(ValueError): grover(3,[8],1)

class ExtensionTests(unittest.TestCase):
    def test_bv(self):
        for s in ["0","1","1011","0101"]:
            for bias in [0,1]:
                p=np.abs(bernstein_vazirani(s,bias).run().reshape(-1,2))**2
                self.assertAlmostEqual(p[int(s,2)].sum(),1)
    def test_dj(self):
        for table in [[0]*8,[1]*8,[1,0,0,1,1,0,0,1]]:
            p=abs(deutsch_jozsa(table).run().reshape(-1,2))**2
            self.assertAlmostEqual(p[0].sum(),float(sum(table) in (0,len(table))))
    def test_simon_support(self):
        for s in ["101","011","110"]:
            p=simon_distribution(s)
            for i,x in enumerate(p):
                self.assertAlmostEqual(x,1/4 if (i&int(s,2)).bit_count()%2==0 else 0)
    def test_parameter_shift(self):
        for t in np.linspace(-np.pi,np.pi,11):
            self.assertAlmostEqual(parameter_shift(t),-.6*np.sin(t)+.8*np.cos(t))
    def test_ground_energy(self):
        self.assertAlmostEqual(variational_energy(np.arctan2(-.8,-.6)),-1)

@unittest.skipUnless(importlib.util.find_spec("qiskit"),"optional Qiskit not installed")
class SDKTests(unittest.TestCase):
    def test_sdk(self):
        from qaeval.qiskit_bridge import sdk_fidelity
        for c in [single_state(.9,.7),ghz(4),deutsch((1,0)),grover(3,[5],2)]:
            self.assertGreater(sdk_fidelity(c),1-1e-9)

if __name__=="__main__": unittest.main()
