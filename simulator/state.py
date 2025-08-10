import numpy as np
from math import sqrt

def kronecker(mats):
    out = mats[0]
    for m in mats[1:]:
        out = np.kron(out, m)
    return out

# basic single-qubit gates
X = np.array([[0,1],[1,0]], dtype=complex)
H = np.array([[1,1],[1,-1]], dtype=complex) / sqrt(2)
Z = np.array([[1,0],[0,-1]], dtype=complex)

class StateVector:
    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        self.state = np.zeros(2**num_qubits, dtype=complex)
        self.state[0] = 1.0  # |00..0>

    def apply_gate(self, gate_matrix, targets):
        # build full operator
        ops = []
        for q in range(self.num_qubits):
            if q in targets:
                ops.append(gate_matrix)
            else:
                ops.append(np.eye(2, dtype=complex))
        full = kronecker(ops[::-1])  # little-endian convention
        self.state = full.dot(self.state)

    def apply_cx(self, control, target):
        # construct CX for num_qubits (naive)
        n = self.num_qubits
        dim = 2**n
        new = np.zeros(dim, dtype=complex)
        for i in range(dim):
            bits = [(i>>k)&1 for k in range(n)]
            if bits[control] == 1:
                bits[target] ^= 1
            j = sum([bits[k]<<k for k in range(n)])
            new[j] = self.state[i]
        self.state = new

    def apply_circuit(self, circuit):
        for gate, targets, param in circuit.gates:
            if gate == 'H':
                self.apply_gate(H, targets)
            elif gate == 'X':
                self.apply_gate(X, targets)
            elif gate == 'RZ':
                theta = param
                RZ = np.array([[np.exp(-1j*theta/2),0],[0,np.exp(1j*theta/2)]], dtype=complex)
                self.apply_gate(RZ, targets)
            elif gate == 'CX':
                self.apply_cx(targets[0], targets[1])
