from simulator.circuit import QuantumCircuit
from simulator.state import StateVector
from visualization.bloch import plot_bloch

def demo_teleportation():
    # small demo building a Bell pair and measuring state evolution
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0,1)
    print("Circuit gates:", qc.gates)
    state = StateVector(qc.num_qubits)
    state.apply_circuit(qc)
    print("Statevector:", state.state)
    # visualize first qubit on Bloch sphere (reduced density)
    plot_bloch(state, qubit_index=0, filename='bloch_demo.png')

if __name__ == '__main__':
    demo_teleportation()
