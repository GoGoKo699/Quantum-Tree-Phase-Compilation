# Related work

## Collective phases

Wang, Roy, Maskey and Ramachandran study the same collective quadratic phase up to a product of local phases. Their linear-combination-of-unitaries method replaces entangling gates with sampled single-qubit layers and characterizes the sampling overhead, including rational-denominator resonances and an irrational-angle dichotomy. Carrera Vazquez, Egger and Woerner develop related Fourier-based decompositions and cardinality-penalty examples. The present task returns the physical output register of a deterministic channel on an arbitrary input. Its cost is the number of executed link CNOTs or CZs across each cut. The rational-denominator law is shared structure, with different resource consequences. [Wang et al.](https://arxiv.org/abs/2610.03595) · [Carrera Vazquez et al.](https://arxiv.org/abs/2605.18985)

Moitra establishes spectral conditioning bounds for Vandermonde matrices with separated nodes. The [irrational-angle proof](../science/approximate-irrational.md) uses a self-contained near-Fourier minor selected from physically attainable weight labels. Its spectrum gives a hard cut bound for a channel implementation. [Moitra](https://arxiv.org/abs/1408.1681)

## Cut bounds and connected hardware

Yamasaki, Soeda and Murao characterize exact state construction on trees from edge entanglement using the Schmidt rank on each edge. Stahlke and Griffiths use operator Schmidt rank as a lower bound on entanglement for bipartite unitary implementation. These are antecedents for the cut-resource method. Here a single native link gate has rank two, and the rank-tight construction performs the unknown-input phase channel directly. Preparing its Choi state would still leave implementation and possible nonlocal correction gates to be accounted for. [Yamasaki et al.](https://arxiv.org/abs/1705.00006) · [Stahlke and Griffiths](https://arxiv.org/abs/1104.1652)

Bäumer and Woerner use measurements and feedforward to reduce quantum depth for long-range CNOT and fanout on a line. Architecture-aware parity synthesis also uses trees to compute phase gadgets. The current circuit exploits common integer weights across the entire collective phase, and determines the exact count of link gates on each hardware cut. [Bäumer and Woerner](https://arxiv.org/abs/2408.03064) · [Meijer-van de Griend and Duncan](https://arxiv.org/abs/2004.06052)

## Arithmetic and erasure primitives

Cuccaro and coauthors give a reversible ripple-carry adder. Gidney treats temporary logical AND and Hamming-weight phasing, and Zi, Yuan and Nie give exact all-to-all Hamming-weight circuits with optimal depth and width. Luongo and coauthors develop single-bit measurement-based uncomputation and modular arithmetic. The compiler uses these standard kinds of subroutines for local processing. The optional parallel procedure uses exact cyclic Fourier transforms and assembles the measurement phases into a classical prefix along the physical tree. [Cuccaro et al.](https://arxiv.org/abs/quant-ph/0410184) · [Gidney](https://doi.org/10.22331/q-2018-06-18-74) · [Zi et al.](https://arxiv.org/abs/2610.25315) · [Luongo et al.](https://arxiv.org/abs/2407.20167) · [Mosca and Zalka](https://arxiv.org/abs/quant-ph/0301093)

## Companion results

**Quantum Distributed Addressed Phases** also uses a tree cut calculation, coherent aggregation, and measurement-based erasure. Its input includes distributed address and table registers, and its cost counts supplied Bell pairs. The addressed compiler gathers and broadcasts the global XOR before local lookups and erases scratch using binary linear characters. The present compiler moves integer counts or residues upward once using native CNOTs. It applies phase terms as paths meet, and its cyclic character cleanup accounts for ordinary integer carries. The angle-dependent link profile and finite-error witness concern this collective channel. [Model](https://github.com/GoGoKo699/Quantum-Distributed-Addressed-Phases/blob/f0b8c121c4279fed8a8436eb0027f6f095cfd380/science/model.md) · [Tree compiler](https://github.com/GoGoKo699/Quantum-Distributed-Addressed-Phases/blob/f0b8c121c4279fed8a8436eb0027f6f095cfd380/science/interactive-tree.md)

The [combined phase](../science/fused-addressed-phase.md) implements both effects on the same table qubits. Its saving comes from the residue identity for one-bit addresses and from the cut labels used to synthesize joint phases for two-bit addresses. Farber and Gour study single-shot source compression assisted by classical communication, where rank-constrained projector instruments serve a source-fidelity objective. The combined compiler uses overlapping projector supports to approximate a prescribed diagonal channel in worst-case diamond norm. [Farber and Gour](https://arxiv.org/abs/2610.14785)

**Kerr Phase Query Thresholds** treats the same all-to-all Ising evolution, up to one-qubit and global phases, as a supplied fixed-time interrogation of an unknown coupling. Its arithmetic obstruction concerns estimation confidence. The present compiler treats the angle as known and the interaction as a gate to synthesize. [Ising application](https://github.com/GoGoKo699/Kerr-Phase-Query-Thresholds/blob/f1f305a34e64313bf22524e818d991cd271b12b3/science/ising_application.md)

Bibliographic records are in [references.bib](references.bib).
