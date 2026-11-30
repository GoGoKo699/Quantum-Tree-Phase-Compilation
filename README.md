# Quantum Tree Phase Compilation

**How many entangling gates must each hardware link execute to implement a collective Ising phase?** A modular tree compiler attains the exact minimum on every link at once. It acts on arbitrary quantum data, including data entangled with an untouched reference.

The target assigns phase $`e^{i\theta\binom{w}{2}}`$ to a basis string of Hamming weight $`w`$. Deleting a hardware edge $`e`$ splits the data into two sides. Let $`s_e`$ count the data qubits on the smaller side and let $`d`$ be the order of $`e^{i\theta}`$, with $`d=\infty`$ for an incommensurate angle. In a model with native link CNOT or CZ gates, local scratch and paid classical messages, the exact number of link CNOTs is

```math
m_e=\left\lceil\log_2\min(s_e+1,d)\right\rceil.
```

All edges attain this profile in the same circuit. Each edge of width $`m_e`$ sends $`m_e`$ outcome bits back during cleanup. At $`\theta=\pi/4`$, exact local Clifford+T suffices. With at least 14 data qubits, saving one link CNOT on any edge forces half-diamond error at least $`1/5`$.

| Operating regime | Guarantee |
|---|---|
| Exact channel, any known angle | The circuit meets each native link minimum simultaneously. |
| Fixed error at the non-Clifford angle $`\pi/4`$ | Below half-diamond error $`1/5`$, the exact link profile is still necessary with at least 14 data qubits. |
| Fixed error at badly approximable irrational angles | On every link, the exact profile is optimal to within an additive constant at fixed error and angle. |
| Coherent cleanup | Reverse the upward copy gates. At the angle of the order-eight example, a star with one data qubit per leaf needs exactly twice the link gates with clean coherent cleanup. |

## Sister project

[Quantum Distributed Addressed Phases](https://github.com/GoGoKo699/Quantum-Distributed-Addressed-Phases) studies a distributed lookup on quantum tables. When those same tables also receive the collective Ising phase at $`\pi/4`$, the [combined compiler](science/fused-addressed-phase.md) uses three link CNOTs per edge for one-bit addresses, saving one or two against serial compilation. For two address bits on a four-module path, the exact link profile is 6, 7, 6.

## Run the compiler

1. Root the hardware tree at a data-weighted centroid. Give each receiving port a clean register wide enough for its child subtree's exact weight or its residue modulo the phase order.
2. Gather counts from leaves to root. At each module, reversible adders combine local bits and child counts. Controlled phases between these groups account for each data pair where its paths meet. A link CNOT per count bit copies the outgoing register into the parent.
3. Clear copies from root to leaves. A parent measures the receive bits in the X basis and sends the outcome to the child. The child applies the indicated Z corrections to its live count register and reverses its local arithmetic. Reset the measured receive bits. Every branch returns the same unitary on the data.

See the [complete circuit](science/exact-compiler.md) and the [resource ledger](science/resources.md) for arithmetic, local gates, scratch, classical traffic, and timing. Measurement and classical communication are local to modules and their links. The model begins with product-initialized scratch and requires no preshared entanglement.

## Read the science

| Question | Source |
|---|---|
| Which inputs, gates, and costs enter the theorem? | [Model and results](science/model.md) |
| How do the cut lower bound and the matching circuit work? | [Exact compiler](science/exact-compiler.md) |
| How does measurement erase a count without dephasing data? | [Count readout and correction](science/phase-readout.md) |
| When does approximation preserve the link budget? | [Finite-order robustness](science/robustness.md) and [irrational-angle lower bound](science/approximate-irrational.md) |
| How much computation and classical traffic does the circuit use? | [Resources](science/resources.md) |
| How can the table weight and address share a link? | [Combined addressed and collective phases](science/fused-addressed-phase.md) |
| Which ingredients and comparison tasks were established earlier? | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

The educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [Watrous bridge](learning/WATROUS_BRIDGE.md) develops the connection from measurements and bipartite rank to the compiler. The [30-milestone map](learning/MILESTONES.md) provides a self-directed route through the argument. The [reading guide](llms.txt) maps the theorem and implementation to their source files.

```bash
python3 verification/check_science.py
python3 verification/verify_fused_phase.py
```

The [verification guide](verification/README.md) describes the circuit interpreter, exact phase bookkeeping, and finite test scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
