# Quantum tree phase compilation in 30 milestones

The first 11 milestones build the compilation task from individual qubit labels, local gates, and tree cuts. The remaining 19 derive the exact link law, assemble two cleanup circuits, and compare the robustness and coherent gate cost. Follow the [Watrous bridge](WATROUS_BRIDGE.md) for the foundation and a complete three-module example.

| Milestones | What they establish |
|---|---|
| [M01](#m01-computational-labels)–[M06](#m06-finite-phase-order) | From qubit labels to the collective phase on a tree cut |
| [M07](#m07-copy-a-basis-label-coherently)–[M11](#m11-the-complete-compilation-task) | Gate primitives, channel accuracy, and the cost model |
| [M12](#m12-pick-cut-weight-representatives)–[M18](#m18-assign-each-pair-to-its-meeting-module) | Cut lower bound, weighted centroid, and compressed counts |
| [M19](#m19-gather-counts-with-clean-local-work)–[M25](#m25-read-the-exact-all-link-theorem) | Gate schedule, feedback, and simultaneous optimality |
| [M26](#m26-build-a-flat-schmidt-spectrum)–[M30](#m30-the-compilation-result-and-its-boundary) | Finite-error witness, coherent gate gap, and examples |

## Phase I — background and preliminaries

### M01 Computational labels

**Central question.** What does a computational-basis string label?

**Understanding target.** Identify a basis vector and distinguish its labels from a measurement record.

**Dependencies and role.** Entry point. Names the degrees of freedom of the distributed data.

**Conceptual connection.** Counts will be computed as functions of basis labels inside a coherent circuit.

**Read.** [Watrous §§2.1.1–2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [Model and claims](../science/model.md).

### M02 Phase and interference

**Central question.** How does a diagonal gate change a superposition?

**Understanding target.** Predict what happens to relative phase while computational-basis populations stay fixed.

**Dependencies and role.** M01. Adds the gate action on amplitudes to the label description.

**Conceptual connection.** The target is an unknown-input channel, so a basis-population test alone cannot verify it.

**Read.** [Watrous §1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Model and claims](../science/model.md).

### M03 Occupied pairs and weight

**Central question.** Why does one Hamming weight count all occupied pairs?

**Understanding target.** Derive the number of unordered pairs of ones and relate it to the exponent of the collective phase.

**Dependencies and role.** M01–M02. Turns a dense product of controlled phases into one count-dependent function.

**Conceptual connection.** The quadratic function will be assembled from products of separate weights in the tree.

**Read.** [Model and claims](../science/model.md), [Exact compiler](../science/exact-compiler.md).

### M04 Modules and a tree cut

**Central question.** What can a gate across one tree link change?

**Understanding target.** Identify the two components after deleting a link and distinguish local operations, bridge gates, and classical messages.

**Dependencies and role.** M01. Places the data labels in the architecture and defines the first cost ledger.

**Conceptual connection.** All interactions between these components cross the same link.

**Read.** [Model and claims](../science/model.md), [Resource accounting](../science/resources.md).

### M05 Group weights and crossing pairs

**Central question.** Which part of the phase needs information from both sides?

**Understanding target.** Split the all-pairs phase into two local phases and a term given by the product of the side weights.

**Dependencies and role.** M03–M04. Combines the target with an architectural cut.

**Conceptual connection.** The crossing product produces the phase matrix for the lower bound and the local phase rule for the compiler.

**Read.** [Model and claims](../science/model.md), [Exact compiler](../science/exact-compiler.md).

### M06 Finite phase order

**Central question.** When can distinct integer counts act identically across a cut?

**Understanding target.** Determine whether weights separated by a given integer induce identical crossing products for every opposite-side weight.

**Dependencies and role.** M05. Introduces the phase order used to compress a count.

**Conceptual connection.** Order determines which rows repeat and when a subtree can report a modular residue.

**Read.** [Model and claims](../science/model.md), [Exact compiler](../science/exact-compiler.md).

### M07 Copy a basis label coherently

**Central question.** What does a CNOT into a zero scratch qubit preserve?

**Understanding target.** Track basis labels and amplitudes through a CNOT, including the correlations it leaves with a scratch register.

**Dependencies and role.** M01–M02. Supplies the primitive for one-way transmission of a binary count.

**Conceptual connection.** The data label can stay on its original side while the receiving module uses its coherent copy.

**Read.** [Watrous §§2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [Exact compiler](../science/exact-compiler.md).

### M08 Erase a copied label in the X basis

**Central question.** Why does an X measurement of scratch produce a correctable sign?

**Understanding target.** Compute a binary measurement byproduct and identify how a phase correction on a matching label removes it.

**Dependencies and role.** M02, M07. Introduces the local operation underlying the return message.

**Conceptual connection.** The retained sender count can correct a receive register one bit at a time.

**Read.** [Watrous §§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [Measurement cleanup](../science/phase-readout.md).

### M09 Schmidt rank from a coefficient array

**Central question.** How does an array of amplitudes reveal entanglement across a cut?

**Understanding target.** Relate matrix rank to the number of product vectors required for a bipartite pure state.

**Dependencies and role.** M04–M05. Gives a way to measure the nonlocal structure of the crossing phase.

**Conceptual connection.** Representative weights let a product probe expose the phase matrix as its target coefficient array.

**Read.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Exact compiler](../science/exact-compiler.md).

### M10 Conditioned branches and channel error

**Central question.** What must hold when the data might be entangled with another register?

**Understanding target.** Distinguish a conditional branch map from an overall channel, and explain why a single input and output test can lower-bound half-diamond error.

**Dependencies and role.** M02, M04, M07–M09. Connects circuit outcomes to channel correctness and testing.

**Conceptual connection.** The upper proof corrects every branch while the robust lower proof bounds the acceptance of every branch.

**Read.** [Watrous §§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [Watrous §§3.1.1 and 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), [Model and claims](../science/model.md).

### M11 The complete compilation task

**Central question.** What exactly must a compiler deliver on all links?

**Understanding target.** State the unknown-input target, initialized local scratch and entanglement assumptions, the per-link worst-branch budget, and the charged classical return.

**Dependencies and role.** M03–M10. Integrates the primitives and success criteria into one model.

**Conceptual connection.** A construction has to attain compatible minima simultaneously, while a cut argument may bound each link on its own.

**Read.** [Model and claims](../science/model.md), [Resource accounting](../science/resources.md).

## Phase II — narrative and innovation

### M12 Pick cut weight representatives

**Central question.** How can a product input expose many independent weight sectors?

**Understanding target.** Choose one orthogonal basis string for each selected local weight and form the local superpositions.

**Dependencies and role.** M05–M06, M09, M11. Begins the exact converse with an explicit test state.

**Conceptual connection.** Its output coefficient matrix contains the crossing phase matrix up to nonzero local factors.

**Read.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Exact compiler](../science/exact-compiler.md).

### M13 Rank of the crossing phase matrix

**Central question.** Why is the number of distinct rows also the exact rank?

**Understanding target.** Build the leading square Vandermonde minor from distinct powers of the phase and explain how row repetition gives the matching upper bound.

**Dependencies and role.** M06, M12. Converts the weight summary into the exact cut invariant.

**Conceptual connection.** The smaller-side count and phase order now give one integer rank for each tree link.

**Read.** [Exact compiler](../science/exact-compiler.md).

### M14 One bridge gate can at most double rank

**Central question.** Why does a cross-cut CNOT buy only one binary factor?

**Understanding target.** Expand CNOT into two product terms and follow the resulting rank bound through conditioned operations and discarded workspace.

**Dependencies and role.** M07, M09–M10, M13. Converts target rank to a physical gate lower bound.

**Conceptual connection.** The argument allows general local processing and classical messages, even if the schedule is adaptive.

**Read.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Watrous §6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), [Exact compiler](../science/exact-compiler.md).

### M15 Root at a weighted centroid

**Central question.** How can all upward subtrees be the smaller sides of their cuts?

**Understanding target.** Find a root with no component heavier than half of the data; explain why a descendant subtree inherits that bound.

**Dependencies and role.** M04, M11, M13. Makes all link compression directions compatible with one traversal.

**Conceptual connection.** Root choice depends on data placement, while the optimal cost of an undirected link does not.

**Read.** [Exact compiler](../science/exact-compiler.md), [Resource accounting](../science/resources.md).

### M16 Represent each subtree count

**Central question.** Which labels does the count register have to hold?

**Understanding target.** Use exact counts before saturation and residues modulo the phase order after saturation, and infer the necessary number of bits.

**Dependencies and role.** M06, M13, M15. Defines the payload actually sent on each link.

**Conceptual connection.** The register needs width for its valid alphabet even when the binary encoding leaves unused labels.

**Read.** [Exact compiler](../science/exact-compiler.md).

### M17 Add counts of mixed widths

**Central question.** Why can a parent combine both exact child values and residues?

**Understanding target.** Explain that saturation propagates to an ancestor and that addition modulo the phase order only needs each child's residue.

**Dependencies and role.** M06, M15–M16. Establishes closure of the distributed summary operation.

**Conceptual connection.** Parent arithmetic uses the count as a representative while its cross-product phases stay invariant under shifts by the phase order.

**Read.** [Exact compiler](../science/exact-compiler.md).

### M18 Assign each pair to its meeting module

**Central question.** Where is the phase for two separated data bits applied?

**Understanding target.** Identify the least common ancestor and connect each pair to one product of group counts at that module.

**Dependencies and role.** M03, M05, M15–M17. Connects local products to the full target phase.

**Conceptual connection.** This argument also explains why one cannot blindly evaluate the whole pair-count polynomial on a residue.

**Read.** [Exact compiler](../science/exact-compiler.md).

### M19 Gather counts with clean local work

**Central question.** How can a module compute its message reversibly?

**Understanding target.** Trace the local running sum, products with the next group, reversible arithmetic, and CNOTs into the parent buffer.

**Dependencies and role.** M07, M16–M18. Turns the combinatorial identity into a gate schedule.

**Conceptual connection.** Keep the sender count, or restore it before a receive buffer it needs is erased.

**Read.** [Exact compiler](../science/exact-compiler.md), [Measurement cleanup](../science/phase-readout.md).

### M20 Measure the receive bits

**Central question.** Which register removes the measurement sign?

**Understanding target.** Derive the bitwise X byproduct for a binary count and match every measured bit to its retained sender bit.

**Dependencies and role.** M08, M19. Replaces a return quantum traversal with classical messages.

**Conceptual connection.** Binary digits may be nonlinear functions of the raw bits, so the correction naturally targets the stored count.

**Read.** [Watrous §§2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [Measurement cleanup](../science/phase-readout.md).

### M21 Erase in top-down order

**Central question.** Why do nearby receive buffers have cleanup dependencies?

**Understanding target.** Trace the order from parent measurement to sender correction to reversal of arithmetic, then release the next level. Repeat the argument with a three-bit residue carrying both weight and one address bit in the [combined phase](../science/fused-addressed-phase.md).

**Dependencies and role.** M15, M19–M20. Assembles a full deterministic cleanup protocol.

**Conceptual connection.** This schedule sends exactly one classical outcome bit per transmitted count bit and preserves the channel on every corrected branch.

**Read.** [Measurement cleanup](../science/phase-readout.md), [Resource accounting](../science/resources.md).

### M22 Erase one cyclic count with a Fourier basis

**Central question.** When does the measurement sign become a phase that splits over original data bits?

**Understanding target.** Write the character for a cyclic-group measurement and distribute it over a subtree sum.

**Dependencies and role.** M06, M16, M20–M21. Introduces a cleanup option that bypasses retained binary digits.

**Conceptual connection.** A suitable modulus keeps the character consistent with the true subtree weight on every input.

**Read.** [Measurement cleanup](../science/phase-readout.md).

### M23 Apply a prefix of Fourier corrections

**Central question.** How can many simultaneous outcomes be repaired locally?

**Understanding target.** Accumulate the angles for edges on each root-to-module path and use the sum for local single-qubit phase gates.

**Dependencies and role.** M15, M18, M22. Converts separate subtree phases to one classical tree sweep.

**Conceptual connection.** Parallel measurement trades sender-register lifetime for a shared-precision correction message.

**Read.** [Measurement cleanup](../science/phase-readout.md), [Resource accounting](../science/resources.md).

### M24 Account for local gates and synchronization

**Central question.** What must be measured beyond the bridge CNOT number?

**Understanding target.** Track local work, peak scratch, classical payload, communication depth, and the exact gate repertoire.

**Dependencies and role.** M19–M23. Compares the two operational versions on the same hardware assumptions.

**Conceptual connection.** A dyadic phase of order dividing eight has an exact Clifford+T realization via local reversible arithmetic and controlled phase synthesis.

**Read.** [Resource accounting](../science/resources.md), [Measurement cleanup](../science/phase-readout.md).

### M25 Read the exact all-link theorem

**Central question.** Why do the per-link lower bounds hold in one simultaneously optimal circuit?

**Understanding target.** Combine the individual cut witnesses with the centroid schedule and either valid cleanup to derive a componentwise optimum.

**Dependencies and role.** M12–M24. Integrates the exact converse, gate construction, and return resources.

**Conceptual connection.** Different cuts can use different lower-bound input witnesses while the same circuit attains every link minimum.

**Read.** [Model and claims](../science/model.md), [Exact compiler](../science/exact-compiler.md), [Resource accounting](../science/resources.md).

### M26 Build a flat Schmidt spectrum

**Central question.** How does a finite phase order remove the risk of tiny target Schmidt weights?

**Understanding target.** Use complete opposite-side residues to make the smaller-side phase rows orthogonal and equal in norm.

**Dependencies and role.** M06, M12–M14, M25. Opens the fixed-error converse with a different test state.

**Conceptual connection.** The larger side needs room for all residues used by the Fourier witness.

**Read.** [Watrous §1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [Robustness](../science/robustness.md).

### M27 Convert a rank deficit into channel error

**Central question.** What fixed error follows from saving a gate at order eight?

**Understanding target.** Bound acceptance of the target projector branch by branch and minimize the resulting gap over the allowed ranks. In the [two-bit combined phase](../science/fused-addressed-phase.md), compute how much of the weighted cut spectrum six gates can retain.

**Dependencies and role.** M10, M14, M26. Extends the exact gate accounting to the stated finite-error regime.

**Conceptual connection.** At the designated angle and data size, adding extra gates on other links cannot erase the deficit at this cut.

**Read.** [Watrous §§3.1.1,3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), [Robustness](../science/robustness.md).

### M28 Bidirectional signaling without feedback

**Central question.** What obstructs using two links only once in a fully coherent circuit?

**Understanding target.** Trace opposite directions of influence through the ordered bridge gates along a path between occupied sites.

**Dependencies and role.** M02, M04–M05, M25. Gives a causal resource test distinct from entanglement rank.

**Conceptual connection.** Reversing the relative gate order switches which direction is blocked, while the target permits both.

**Read.** [Resource accounting](../science/resources.md).

### M29 Compare a star and a binary tree

**Central question.** Which costs change in concrete architectures?

**Understanding target.** Add per-link counts and messages for a binary tree, and explain the nearly factor-two coherent gate gap on a star.

**Dependencies and role.** M15–M16, M21, M23–M24, M27–M28. Grounds the exact law, feedback choice, and coherent lower bound in examples.

**Conceptual connection.** Topology and data placement fix link budgets. Measurement scheduling and scratch trade against the classical return work.

**Read.** [Resource accounting](../science/resources.md), [Finite checks](../verification/check_science.py).

### M30 The compilation result and its boundary

**Central question.** Which guarantees follow for a new hardware tree and angle?

**Understanding target.** State the exact law, select a cleanup variant, identify when the robust theorem applies, and distinguish the proven coherent bounds from an exact coherent optimum claim.

**Dependencies and role.** M01–M29. Integrates the model and contributions into an end-to-end compilation decision.

**Conceptual connection.** The proof and finite checks identify an exact link law, an exact fixed-error threshold at order eight, and an additive-constant fixed-error result for fixed badly approximable irrational angles. The [combined phase](../science/fused-addressed-phase.md) illustrates how fixing which table qubits both gates act on can lower the exact link cost.

**Read.** [Model and claims](../science/model.md), [Exact compiler](../science/exact-compiler.md), [Measurement cleanup](../science/phase-readout.md), [Robustness](../science/robustness.md), [Irrational-angle bounds](../science/approximate-irrational.md), [Resource accounting](../science/resources.md), [Finite checks](../verification/check_science.py).
