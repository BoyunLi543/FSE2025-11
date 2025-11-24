We propose the code for the matrix in KECCAK.

In each file:
	The matrix is saved in "matrix.txt"
	The output circuit of our algorithm is saved in "quantumcircuit.txt", and the best circuit is saved in "quantumcircuitbest.txt"
	
	After generating the circuit, we put our circuit into "quantumcircuit.txt", we can check it:
		1. Run "check_sxor_circuit_with_matrix.py" to generate each output value.
		2. Run "AnalysisQuantumCircuit.py" to generate the circuit by depth, the qubit count and the CNOT count.
		
	We can also run "python3 main.py" to generate another quantum circuit.
		
	Note some parameters:
		In "main.py" line6, "TIMES" represents the times the algorithm runs.
		In "check_sxor_circuit_with_matrix.py" line73, we need to modify the number of columns and the number of rows.
		In "AnalysisQuantumCircuit.py" line116, we need to add the number of columns.
		