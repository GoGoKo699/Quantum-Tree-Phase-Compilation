# Gate count, storage, latency and synthesis

The link count comes from the [cut theorem](exact-compiler.md#converse-from-a-cut). The other costs below describe an explicit compiler and its cleanup. They are upper bounds for this circuit.

## Local arithmetic

Take $`n_v`$ to be the data count of the rooted subtree at $`v`$. Use an accumulator of width $`L_v=\lceil\log_2\min\{n_v+1,d\}\rceil`$, including the root. At an active nonroot module, this is the outgoing link width. Process one group at a time using the original data bits and the recorded child weights. A phase between two binary registers of widths at most $`L_v`$ uses at most $`L_v^2`$ local controlled phase gates. For bit positions $`i,j`$, the controlled angle is $`2^{i+j}\theta`$. An uncontrolled arithmetic reversal takes out the accumulator without reversing the phase gates.

- **Exact binary counts.** Add each preserved input into the accumulator with reversible ripple addition. The computational support keeps every sum in the chosen width, so ordinary binary modular addition implements integer addition there.
- **Dyadic residue.** At $`d=2^k`$, use the same adder at width $`k`$, keeping the low bits. For a smaller child, pad its encoded exact count with zeros as load-free constants in the compiled operation.
- **Other finite orders.** Add two labels less than $`d`$ into a register wide enough for the unreduced sum. Compute a flag for sum at least $`d`$, and conditionally subtract $`d`$. For unchanged addend $`z`$ and reduced output $`a'`$, the wrap flag is equivalently $`a'\lt z`$. XOR the result of that comparison into the old flag and erase its work. This returns all temporary carry and flag bits to zero and is a unitary addition on the modular labels used by the circuit. An exact (unsaturated) child feeding a modular parent has weight less than $`d`$ and uses the same routine.

A ripple adder, comparator and controlled subtraction from a classical constant give a conservative $`O((L_v+1)^2)`$ local elementary gates and $`O(L_v+1)`$ workspace per group. For example, propagate a comparison carry by ordinary reversible binary arithmetic, copy the comparison result into its control bit, then reverse the carry computation. Replace any extra control on an arithmetic gate by computing the product of two controls into a local work bit and uncomputing it after use. One and two-qubit gates suffice with an exact Toffoli decomposition. The same temporary workspace is reused for all groups.

## Whole-tree cost

Ignore edges carrying width zero and let $`c_v`$ be the number of retained children of $`v`$. The construction with bitwise readout has the following budgets.

| Resource | Budget |
| --- | --- |
| Link gates | One CNOT per edge-width bit, only in the upward pass. |
| Classical traffic | One downward message per active edge containing exactly its width in bits. |
| Weight registers | At most two link-width registers per edge, one at each endpoint. |
| Measured scratch | One measured and reset qubit per edge-width bit. |
| Local gates | At each module, a constant times its number of groups times the squared accumulator width rounded up to at least one. |
| Local temporary workspace | A constant times the accumulator width rounded up to at least one per active module, in addition to its incident weight storage. |

More explicitly, the local gate bound at $`v`$ is $`O((p_v+c_v)(L_v+1)^2)`$. It includes the arithmetic reversal, X-basis measurement basis changes, and Pauli corrections. The root holds one extra accumulator. Given selectable local bridge operands, routing does not add intermodule gates. A module with a dedicated bridge port can instead move an intended operand to and from that port with a constant number of local SWAPs per use in the assumed all-to-all module. That cost belongs to local gates. A stricter intra-module coupling graph would require its own local routing account.

A level schedule processes the upward circuit from leaves to root, then cleanup from the root down. At each node process its incident operations serially so no qubit or bridge port must participate in two gates simultaneously. The upward latency is at most the maximum root-to-leaf sum of these local stage costs plus link gates at the incident interfaces. The cleanup follows the same tree height and includes one measurement, message and reset stage per active level plus the local reversals. A string of width $`m_e`$ sent with link startup cost $`\tau_e`$ and throughput $`b_e`$ bits per unit time can be charged $`\tau_e+m_e/b_e`$ on the downward dependency path. Only when hardware supplies these costs can gate-count savings be compared directly with latency.

For a complete balanced tree of bounded branching with bounded data per module and positive data on a number of vertices of order the tree size, there are geometrically fewer subtrees as their height grows, while the count width grows at most linearly with their height. Summing the squared widths therefore gives $`O(N)`$ local gates, link gates and classical bits. Scratch also totals $`O(N)`$. At fixed finite $`d`$ the widths are bounded, and quantum and classical depth are $`O(\log N)`$ in unit-cost layers. At generic angles, the direct serial-per-module schedule has depth at most $`O(\log^3 N)`$ on such a tree. On a path with one data qubit per module the exact count instead sums to order $`N\log N`$ at incommensurate angles.

For example, a 15-module complete binary tree with one qubit per module has eight width-one edges, four width-two edges, and two width-three edges. At $`\theta=\pi/4`$, it uses 22 link CNOTs and 22 classical link bits in the bitwise variant, or 22 link CNOTs and 42 classical link bits with a three-bit cyclic prefix. Both totals count traffic at every traversed edge.

## Discrete gate specialization

At angles that are integer multiples of $`\pi/4`$, $`d`$ divides eight. Reversible arithmetic uses X, CNOT and Toffoli, so it has an exact local Clifford+T implementation. To apply a two-bit phase of angle a multiple of $`\pi/4`$, compute their AND with a local Toffoli, apply the required power of T on the work bit, then reverse the Toffoli. The same method implements the controlled rotations of the Fourier transform of order at most eight. The bitwise variant needs only local Pauli corrections. In the parallel variant, a signed prefix multiplied by $`\pi/4`$ selects a local power of T. Both branches of every measurement are corrected and the work is reset.

The [parallel variant](phase-readout.md#parallel-cyclic-measurement) otherwise adds a local inverse Fourier transform per receive register. At power-of-two order it needs $`O(m_e^2)`$ local gates. For general finite order, an explicit exact option is a two-level decomposition of the embedded Fourier matrix, using $`O(Q_e^2\operatorname{poly}(\log Q_e))`$ local gates and logarithmic clean workspace for the controls. Exact arbitrary-order Fourier algorithms can improve this implementation. The bitwise procedure avoids these Fourier costs at every angle. The prefix corrections can be implemented without a branch-indexed table, by applying each fixed rotation $`P(2\pi 2^j/D)`$ conditioned on the corresponding classical prefix bit.

## Finite synthesis and device errors

The exact arbitrary-angle result prices phase gates in the ideal rotation model. To use a discrete gate set at other angles, select a uniform operator approximation tolerance across all possible local gate settings in the compiled circuit. If at most $`A`$ local phase primitives and Fourier gates are synthesized along any branch, then error at most $`\epsilon/A`$ in half-diamond distance per gate bounds the extra channel error by $`\epsilon`$. This follows by composing channels with the classical records retained, applying the triangle inequality one operation at a time, then discarding the records. Controlled rotations can first be decomposed into a constant number of one-qubit rotations and CNOTs, and those one-qubit rotations can be synthesized separately. Synthesis increases local gate counts and does not add bridge calls under this layout.

The half-diamond guarantee in the [model](model.md) assumes ideal link CNOTs and reliable readout and messages. Finite-angle synthesis does not account for gate noise, idle decoherence, message loss, or hardware-dependent reset errors. A protocol mixing controlled quantum erasure and bitwise classical erasure can move costs between the two passes, while error and link capacity remain separate constraints.
