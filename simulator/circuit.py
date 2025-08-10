import numpy as np

class QuantumCircuit:
    def __init__(self, num_qubits):
        self.num_qubits = num_qubits
        self.gates = []  # list of (name, targets, params)

    def h(self, target):
        self.gates.append(('H', [target], None))

    def x(self, target):
        self.gates.append(('X', [target], None))

    def cx(self, control, target):
        self.gates.append(('CX', [control, target], None))

    def rz(self, target, theta):
        self.gates.append(('RZ', [target], theta))
