We propose the code for the heuristic algorithm.

In the file "code":
	The matrix is saved in "matrix.txt"
	The output circuit of our algorithm is saved in "quantumcircuit.txt", and the best circuit is saved in "quantumcircuitbest.txt"
	
	Run "python3 main.py" to generate the quantum circuit.
	
	After generating the circuit, we put our circuit into "quantumcircuit.txt", we can check it:
		1. Run "check_sxor_circuit_with_matrix.py" to generate each output value.
		2. Run "AnalysisQuantumCircuit.py" to generate the circuit by depth, the qubit count and the CNOT count.
		
		
		
	Note some parameters:
		In "main.py" line6, "TIMES" represents the times the algorithm runs.
		In "check_sxor_circuit_with_matrix.py" line73, we need to modify the number of columns and the number of rows.
		In "AnalysisQuantumCircuit.py" line116, we need to add the number of columns.
		
		
	We take an example of AES Mixcolumns:
		In "main.py" line6, "TIMES = 100".
		In "check_sxor_circuit_with_matrix.py" line73, we set "checkresult = check(32, 32, 1)".
		In "AnalysisQuantumCircuit.py" line116, we set "GenerateCircuitWithDepth(32)".
		
		If we want to run our algorithm, run "python3 main.py".
		Then, we can check our circuits.
		
		
		
In the file "results":
	we provide the matrix in "matrix.txt" and the best quantum circuit in "quantumcircuitbest.txt".
	Copy the matrix into "matrix.txt" in "code", we can generate the quantum circuit using "main.py".
	Copy the matrix and the circuit into "matrix.txt" in "code" and "quantumcircuit.txt" in "code", we can check the circuit using "check_sxor_circuit_with_matrix.py" and "AnalysisQuantumCircuit.py".
