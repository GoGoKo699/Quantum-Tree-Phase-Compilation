# Exact compiler and converse

The [model](model.md) fixes the tree, data placement, and native link gates. This proof derives the minimum link demand from arbitrary-input channel implementation and shows how one upward pass meets it for all cuts together.

## Converse from a cut

Delete an edge and group its two components, with $`s\le t`$ data qubits. The exponent terms internal to either side are local. The cross term for a string of weight $`a`$ on the first side and $`b`$ on the second is $`\theta ab`$. Hence the relevant weight-level matrix is

```math
M_{ab}=e^{i\theta ab},\qquad 0\le a\le s,\quad 0\le b\le t.
```

This has rank $`r=\min\{s+1,d\}`$. For finite order $`d`$, rows and columns repeat on residue classes, proving the upper bound. The leading $`r`$ by $`r`$ minor is Vandermonde in $`1,e^{i\theta},\ldots,e^{i\theta(r-1)}`$. Its nodes are pairwise distinct, giving the lower bound for both finite and infinite order.

Feed in $`|+\rangle^{\otimes N}`$. Within each side, combine all equal-weight computational-basis strings into normalized, mutually orthogonal vectors. The resulting output amplitude matrix is $`M`$ multiplied by nonzero diagonal row and column factors, including the phases from pairs internal to each side. Consequently the target pure output has Schmidt rank $`r`$.

From a product state across the cut, each cross-cut CNOT or CZ multiplies the Schmidt rank of a pure branch by at most two, because the gate is a sum of two tensor products. Classical communication selects subsequent local operations. Local measurements, state preparation and discarding can be refined to product Kraus branches, and each local branch map can only preserve or lower the rank. Refining the removal of all scratch produces a decomposition of the output on the data. When the output is exactly the target pure state, every nonzero vector in that decomposition is parallel to the target. Thus a hard link budget of $`g`$ implies $`2^g\ge r`$. This argument permits arbitrary local quantum operations, classical traffic, and adaptive choices elsewhere in the tree.

## Orient the tree by its data count

Choose a vertex whose removal leaves each component with at most $`N/2`$ data qubits. Such a weighted centroid always exists. From any vertex, move into a neighboring component with more than $`N/2`$ data qubits if one exists. The component behind the move then has fewer than $`N/2`$, so no edge is traversed twice and the walk ends at a centroid. Orient every edge toward that root. The child subtree for edge $`e`$ now contains exactly $`s_e`$ data qubits, using either side if they tie.

Write $`w_e(x)`$ for the number of ones in that subtree. Set the child register to hold the exact integer $`w_e`$ if $`s_e+1\lt d`$ or $`d=\infty`$. Otherwise hold $`w_e\bmod d`$. For either encoding there are at most $`r_e`$ labels, each represented on $`m_e`$ binary wires. A zero-width edge has the unique label zero and carries no traffic.

## Bottom-up phase and copy

Visit the children before their parent. A module starts with the data bits at that module and the received binary weights from its children. Treat each original bit as a group of size one and each received child register as the weight of a group. Use any fixed ordering of these groups.

1. Start a local reversible accumulator at zero. Before adding each group weight $`z`$, apply the local phase $`e^{i\theta a z}`$ from the running count $`a`$ and the next weight $`z`$. Then add $`z`$ to the accumulator.
2. For a nonroot module, copy the completed accumulator into a fresh zero register at its parent with one link CNOT per binary bit. Retain the resulting local sender register for [top-down erasure](phase-readout.md#top-down-erasure). The root has no outgoing copy.
3. Erase temporary carry bits after each addition. At the root, reverse the arithmetic once its phases are in place. For the [parallel variant](phase-readout.md#parallel-cyclic-measurement), reverse the sender arithmetic immediately after each upward copy, leaving only the receive copies.

If the subtree count is exact, all child counts feeding it are also exact. If a subtree count uses residues, the children can be added with their original binary labels into an accumulator reduced modulo $`d`$. Replacing either argument of $`e^{i\theta a z}`$ by an integer congruent to it modulo $`d`$ leaves that phase unchanged. The phases involve products between groups. A direct substitution of a residue into $`\binom{W}{2}`$ can change the phase for even $`d`$.

Within a module, expanding two binary registers in powers of two implements the phase from at most one controlled phase per pair of register bits. Reversible addition leaves its input register unchanged. At odd or other non-dyadic $`d`$, first compute the exact short sum of two residues, conditionally subtract $`d`$, and clear the temporary wrap flag using the updated output and the preserved input. [Resources](resources.md#local-arithmetic) specifies the gate accounting, including wider cases at the reduction boundary.

Every pair of original bits is in distinct groups at exactly its least common ancestor. If the two bits belong to the same module, they appear there as two groups of size one. The gate therefore includes each pair exactly once. For a basis label the state after this pass is the desired phase on the data and computational-basis encodings of the retained weights. Linearity gives the same description for an arbitrary reference-entangled input. Cleanup returns the exact channel for every outcome, as shown in [measurement and feedforward](phase-readout.md).

## A root-only phase when it is useful

An alternative computes subtree counts upward and applies a single phase to the total count at the root. The generic exact-weight version uses the original function $`e^{i\theta\binom{W}{2}}`$. For finite $`d`$, set $`\alpha=\theta(d-1)/2`$ and multiply every data qubit by $`P(\alpha)=\operatorname{diag}(1,e^{i\alpha})`$. The residual function $`g(W)=e^{i\theta W(W-d)/2}`$ has period $`d`$, since $`g(W+d)/g(W)=e^{i\theta d W}=1`$. Thus the root only needs the total residue. At dyadic angles the local phase $`\alpha`$ can require a smaller angle increment than the LCA circuit, which keeps the discrete Clifford+T specialization straightforward.
