# Measurement, feedforward and the coherent cost

After the [upward pass](exact-compiler.md#bottom-up-phase-and-copy), the original data hold the target phase and the scratch registers hold functions of the data's computational-basis labels. The classical messages used in cleanup report randomized measurement outcomes. Their distribution is independent of the input state.

## Top-down erasure

On each edge, let $`A_e`$ at the child be the retained sender and $`B_e`$ at the parent its bitwise copy. Both hold the same binary label $`u_e(x)`$ on a basis input. Start at the root and clear the matching copy on each edge before descending below its child.

1. Measure every bit of $`B_e`$ in the $`X`$ basis. Number the positive and negative outcomes zero and one. Send the resulting bit string $`h_e`$ from parent to child in one message.
2. Apply a $`Z`$ gate to each bit of $`A_e`$ selected by $`h_e`$. Reset the measured register locally. Reverse the arithmetic that produced $`A_e`$ at the child using its original data and its still-live receive registers from below.
3. Repeat on the child's outgoing branches away from the root. Every measured scratch bit and arithmetic register ends in a known zero state after reset.

For any given outcome string, the measurement contributes the amplitude $`2^{-m_e/2}(-1)^{h_e\cdot u_e(x)}`$. The child correction contributes the same sign. Their product is independent of $`x`$, so the normalized transformation in this branch is exactly clean erasure of the copy on this edge. This argument applies termwise to a superposition with arbitrary reference vectors. It also shows that the outcome string is uniform. The procedure uses exactly $`m_e`$ classical bits on edge $`e`$ and one measurement/reset layer at each active tree level. Both outcomes of every measured bit are kept and corrected.

A coherent option for any bit replaces its measurement, message and correction with an inverse link CNOT while its sender is still live. The two erasure operations act independently on the binary coordinates, so they can be selected separately without changing the output. In particular, clearing everything coherently gives a circuit with $`2m_e`$ link CNOTs on every edge and no link messages.

## Parallel cyclic measurement

For a single quantum measurement layer, reverse sender arithmetic immediately after each upward copy. Only receive registers remain at the end of the upward pass. Their binary labels are $`w_e(x)\bmod Q_e`$, with $`Q_e=d`$ whenever finite-order truncation is in use and $`Q_e=2^{m_e}`$ for exact counts. A zero-width edge has $`Q_e=1`$.

Locally apply the inverse Fourier transform of the cyclic group of order $`Q_e`$ to each receive register, then measure in the computational basis. For nonbinary cyclic orders the transform acts on the first $`Q_e`$ labels of the binary register, with an arbitrary unitary extension on the unused labels. Outcome $`y_e`$ contributes the amplitude

```math
Q_e^{-1/2}\exp\!\left(-\frac{2\pi i y_e w_e(x)}{Q_e}\right).
```

All outcomes are jointly uniform. The residual phase is a product of single-qubit phases, because $`w_e(x)`$ is a sum of original data bits. A bit at vertex $`v`$ receives the sum of angles along the path from the root to $`v`$. Let $`D`$ be the least common multiple of the active $`Q_e`$. Start with prefix zero at the root, and send the integer prefix modulo $`D`$ along each active edge. For edge $`e`$ from parent to child during this downward pass, the parent adds $`(D/Q_e)y_e`$ to its current prefix and sends the result modulo $`D`$. Each vertex applies the positive phase $`P(2\pi\,\mathrm{prefix}/D)`$ to every original bit at that vertex. These local gates cancel the measured phase exactly. Quantum buffers are reset locally.

The classical pass sends at most $`\lceil\log_2 D\rceil`$ bits per active edge and propagates one message per tree level. For dyadic moduli, the bound is the largest register width. For other moduli, all nonbinary values equal the same $`d`$, and all other denominators are powers of two, so the prefix width is at most $`2\lceil\log_2(N+1)\rceil`$. This variant trades sender storage and quantum measurement rounds for a larger classical message when edge widths vary. It still requires nearest-neighbor classical propagation to finish.

## Why coherent circuits can use more link gates

At any angle with $`e^{i\theta}\ne1`$, two occupied modules can signal to each other through the target. For any pair of their qubits, place all other data at zero. A sender's choice between zero and one changes the receiver's output on $`|+\rangle`$ from $`|+\rangle`$ to $`P(\theta)|+\rangle`$. The target also signals with the sender and receiver reversed.

Suppose two distinct positive-width edges each have one link gate in a coherent circuit. There are occupied vertices on the far sides of the two edges, because each edge belongs to the minimal subtree joining the data. A directed dependence path from one of these vertices to the other must visit the two gates in one order, and the reverse dependence path must visit them in the opposite order. A unitary circuit with no other cross-edge interaction or classical communication admits at most one of those paths. This contradicts the two-way signalling of the target. At most one positive-width edge can therefore be used exactly once, giving

```math
G_{\mathrm{coh}}\ge \sum_e m_e+\max\{0,\#\{e:m_e=1\}-1\}.
```

The inequality supplements the cut-rank bound with temporal order. On a star with $`n\ge 2`$ leaves and one data qubit at each, the adaptive circuit uses $`n`$ link gates and any coherent circuit needs at least $`2n-1`$. At $`\theta=\pi`$, copy the bits from all but one leaf into the center and apply all phases among their copies locally. Compute their parity at the center. A single link CZ between the remaining leaf and that parity supplies the missing phase. Reverse the center arithmetic and the original link copies for an exact $`2n-1`$ circuit. The coherent-to-measured link-count ratio thus approaches two.

## Clean one-gate cuts at non-Clifford angles

If $`e^{i\theta}`$ is neither $`1`$ nor $`-1`$, one crossing CNOT or CZ with local unitaries and clean returned scratch cannot implement the target on a positive-width cut. To see this, fix all but one data qubit per side at zero. The desired two-qubit restriction is the controlled phase with angle $`\theta`$. Group all operations before and after the bridge into local isometries on the two logical qubits. In a CNOT basis, the two terms of the bridge are $`P\otimes I`$ and $`(I-P)\otimes X`$, where $`P`$ projects onto one state of the control qubit. The two terms are linearly independent on both sides of the encoded map, since the desired restricted gate has operator Schmidt rank two. Projecting either side onto the complement of its logical output subspace then shows that each bridge term maps into that subspace. The pre-bridge and post-bridge subspaces coincide, since the sum of the two control-side terms and the identity target-side term preserve the input embedding. The projector restricts to rank one and the Pauli restricts to a nontrivial two-dimensional reflection. The result is locally equivalent to CNOT and has two equal operator Schmidt coefficients. The actual controlled phase has squared coefficients $`2\pm|1+e^{i\theta}|`$, which are unequal. The same argument applies to a link CZ after a local Hadamard.

In particular, for the star at $`\theta=\pi/4`$ both link copies per leaf are necessary in a clean coherent circuit, and the adaptive circuit saves a factor of exactly two in the link gate count. The argument concerns this native link alphabet and exact implementation.
