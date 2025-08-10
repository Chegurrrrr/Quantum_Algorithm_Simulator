from simulator.circuit import QuantumCircuit
from simulator.state import StateVector
from visualization.bloch import plot_bloch

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

state = StateVector(2)
state.apply_circuit(qc)
print("Statevector:", state.state)
plot_bloch(state, qubit_index=0, filename='bloch_teleport.png')
print("Bloch sphere saved to bloch_teleport.png")
