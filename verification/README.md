# Verify the tree circuit

Use Python 3.10 or later. The reference compiler and checks use the standard library.

```bash
python3 verification/check_science.py
python3 verification/verify_fused_phase.py
```

[The compiler](reference_circuit.py) takes the numbers of data qubits at each module, the undirected links between modules, and the order of the chosen phase. Use `None` for an incommensurate angle. It returns a sequential gate list with module addresses, the weighted centroid, and the binary width of every link. Data wires follow module order. Register bits are little endian.

```python
from reference_circuit import compile_tree, simulate_basis

circuit = compile_tree([1, 0, 1], [(0, 1), (1, 2)], phase_order=8)
assert circuit.link_resources() == ((0, 0), (1, 1), (1, 1))
branch = simulate_basis(circuit, bits=(1, 1), outcomes=(1, 0))
assert branch.phase_exponent == 1 and branch.sign_bit == 0
```

Run this example from the `verification/` directory. The count profile is indexed by child module. Each entry gives the upward CNOT count and the downward classical bit count, and the root has a zero entry.

The gate list expands integer and residue accumulation into local X, CNOT and Toffoli operations. Binary addition uses the majority and unmajority stages of the [Cuccaro ripple-carry adder](https://arxiv.org/abs/quant-ph/0410184). For a non-dyadic modulus, the compiler computes an overflow-width sum, conditionally subtracts the modulus, then clears the reduction flag by comparing the reduced value to the unchanged input. The controlled phase instruction adds an integer multiple of the chosen angle. Link CNOTs, X readout, classical sends, conditional Z corrections and resets appear as separate instructions.

For a chosen computational-basis label and measurement record, the interpreter follows the emitted gates and returns the integer phase exponent, the binary measurement sign and the branch probability. Every branch acts diagonally. Equality of all basis amplitudes for one circuit and one record therefore gives equality on arbitrary superpositions and on inputs with an untouched reference for that circuit and record. The interpreter also checks that every data wire is returned and every scratch wire is cleared.

The finite checks cover weighted trees with data-free relay sites, finite phase orders including non-dyadic values, and exact integer accumulation for an incommensurate angle. They check the resource profile, measured phases, sender corrections, and the 15-module example with 22 link CNOTs and 22 classical bits. Separate diagnostics check small cut ranks and the row overlaps of finite-order Fourier witnesses. The [proof of the compiler](../science/exact-compiler.md) and the [robustness argument](../science/robustness.md) give the all-size channel and resource guarantees.

## Combined phase

[The combined-phase check](verify_fused_phase.py) verifies small-tree phase and cleanup identities, exact modular ranks of cut matrices, the weighted Fourier witness, and the cyclic window labels. The [scientific account](../science/fused-addressed-phase.md) gives the general channel and resource arguments.
