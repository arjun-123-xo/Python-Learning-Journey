from qiskit.quantum_info import Statevector
from IPython.display import display
import numpy as np

u = Statevector([1/np.sqrt(2), 1/np.sqrt(2)])


print(u.draw("latex"))

from qiskit import QuantumCircuit

# Create 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)

qc.measure([0, 1], [0, 1])

# Display circuit
print(qc.draw())
