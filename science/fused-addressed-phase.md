# Fused addressed and collective phases

Put a $`k`$-bit address $`a_v`$ and a table $`z_v`$ of $`2^k`$ qubits at every vertex of a finite hardware tree. On computational-basis labels let $`A=\bigoplus_v a_v`$, $`Z=\bigoplus_v z_v`$ and $`W=\sum_v |z_v|`$. Set $`\zeta=e^{i\pi/4}`$. The target is the diagonal channel with phase

```math
\zeta^{\binom{W}{2}}(-1)^{Z[A]} .
```

The same table registers carry both phases. All original registers return to their modules, including when they are entangled with a reference. The model allows arbitrary local gates, local scratch, measurement, reset and classical feedforward. A CNOT or CZ between adjacent modules costs one native link gate. Scratch begins in a product state across modules. Classical messages are charged separately. Error is half the diamond distance of the unconditional channel.

| Case | Exact native link budget | Error when the specified edge saves one gate |
| --- | --- | --- |
| One address bit, any tree | Three on every edge | For a single deficient edge, exactly $`1/3`$ on a $`1+\text{many}`$ cut and exactly $`1/2`$ on a $`\text{many}+\text{many}`$ cut. |
| Two address bits, four-module path | $`(6,7,6)`$ | With six gates on the central edge, the optimum lies in $`[329/841,13/29]`$. |

A many-module side has at least two vertices. For the one-edge tree and one address bit, two link gates have error at least $`3-2\sqrt2`$ and at most $`1/3`$. The two-bit central interval is approximately $`[0.3912,0.4483]`$.

## Native gate lower bound

Cut an edge and assign each untouched reference to the same side as its input. On a product input across the cut, every pure branch begins with Schmidt rank one. Each cross-cut CNOT or CZ multiplies that rank by at most two, since it is a sum of two product operators. Local operations and classical feedback cannot increase the rank of a pure branch. Refining all discards into local outcomes gives a final state of Schmidt number at most $`2^g`$ when the hard budget on the cut is $`g`$.

For a pure target witness with squared Schmidt coefficients $`\lambda_1\ge\lambda_2\ge\cdots`$, the projection onto that target accepts any state of Schmidt number at most $`2^g`$ with probability at most $`\sum_{i\le 2^g}\lambda_i`$. This follows from the singular-value characterization of the largest overlap with a vector of bounded rank and convexity. The same projector therefore gives the half-diamond error lower bound $`1-\sum_{i\le 2^g}\lambda_i`$. For exact synthesis, any witness of rank greater than $`2^g`$ rules out the budget. This is the cut-rank method of [Stahlke and Griffiths](https://doi.org/10.1103/PhysRevA.84.032316).

## One address bit

### One fused residue

Write the local table bits as $`z_{v0},z_{v1}`$, the local weight as $`w_v=z_{v0}+z_{v1}`$ and the local address as $`a_v\in\{0,1\}`$. Since $`Z[A]\equiv\sum_v z_{v0}+AW\pmod 2`$, the full phase exponent modulo eight is

```math
\sum_v\left[\binom{w_v}{2}+4z_{v0}+4a_vw_v\right]
+\sum_{u\lt v} q_uq_v,\qquad
q_v=w_v+4a_v\pmod 8 .
```

Indeed, $`q_uq_v\equiv w_uw_v+4(a_uw_v+a_vw_u)\pmod8`$ and the remaining terms are local. The cross phase of any cut depends on the residues $`q=\sum_{u\in L}q_u`$ and $`r=\sum_{v\in R}q_v`$ only through $`\zeta^{qr}`$, with all other factors local to the two sides.

Root the tree anywhere. A module computes its local residue and adds its children's residues modulo eight. Before adding each new group residue, it applies $`\zeta^{xy}`$ where $`x`$ is its running sum and $`y`$ is the incoming one. This charges each cross term at its least common ancestor. Apply the local exponent terms at their original modules. Send each nonroot result into a zeroed three-bit register at its parent with three link CNOTs. Retain each source sum through cleanup. Expanding $`xy`$ into a product of binary registers uses at most nine two-qubit controlled phases per multiplication, and three-bit modular addition has constant-size local reversible circuitry per child.

After the phases, reverse unused local arithmetic and process edges from root to leaves. Measure a received register in the $`X`$ basis. The three-bit outcome $`m`$ contributes $`(-1)^{m\cdot q}`$ to the branch. Send it back to the child, apply the matching $`Z`$ gates at the retained child sum, and reverse the child's arithmetic when its sum is cleared. There are three reverse classical bits per edge. Each full outcome contributes a scalar of magnitude $`2^{-3|E|/2}`$, independent of the input and reference. Local measurements and corrections implement the phase on every branch.

A single module can produce $`I=\{0,1,2,4,5,6\}`$, and a side with two or more modules can produce every residue modulo eight. The latter already holds with two modules by varying their aggregate weight in $`\{0,1,2,3,4\}`$ and their XOR address. One witness takes uniform basis representatives of the residues on either side. Its matrix is the corresponding Fourier submatrix of $`F=(\zeta^{qr})_{q,r\in\mathbb Z_8}`$, divided by the square root of its number of entries. All side-local phases leave the Schmidt spectrum unchanged.

- For $`I\times\mathbb Z_8`$ the squared Schmidt weights are six copies of $`1/6`$, by orthogonality of Fourier rows.
- For $`\mathbb Z_8\times\mathbb Z_8`$ they are eight copies of $`1/8`$.
- For $`I\times I`$, the complementary block of the unitary Fourier matrix $`F/\sqrt8`$ on $`J=\{3,7\}`$ is proportional to $`\begin{pmatrix}1&-1\\-1&1\end{pmatrix}`$. Its squared singular values are $`1/2,0`$. Completing the columns of $`F/\sqrt8`$ gives squared singular values $`1,1,1,1,1/2,0`$ for the normalized Fourier submatrix before normalizing the witness. After dividing the original submatrix by six, the squared Schmidt weights are $`2/9`$ four times, $`1/9`$ once, and zero.

The three ranks are $`6,8,5`$, respectively. Each requires three link gates, so the same compiler is optimal on every edge. Serial synthesis uses two link gates for the addressed phase and two or three for the table weight, for totals of four on leaf links and five on links with several modules on both sides. One link CNOT creates one Bell pair for the serial addressed compiler when Bell pairs are charged as native gates.

### An isolated edge with only two gates

A diagonal-label projection works with any alphabet of size $`n`$ even when $`n`$ is not a power of two. Let the permitted coherent payload have size $`h=2^b\le n`$. Order the labels cyclically and set $`P_j`$ to the projection onto the $`h`$ consecutive labels beginning at $`j`$, for $`j\in\mathbb Z_n`$. The instrument with Kraus operators $`P_j/\sqrt h`$ is deterministic, since every label appears in exactly $`h`$ windows.

To implement it, given a label $`i`$, prepare a uniform coherent offset $`t\in\{0,\ldots,h-1\}`$ with $`b`$ Hadamards. Compute $`j=i-t\bmod n`$ and erase $`t`$ reversibly using $`i,j`$ before measuring $`j`$. Send $`j`$ using $`\lceil\log_2 n\rceil`$ classical bits, then encode $`t=i-j\bmod n`$ on $`b`$ scratch bits. Copy those bits with $`b`$ CNOTs. The receiver reconstructs $`i`$ from $`j,t`$. After using the reconstructed value, uncompute it, measure the received offset in $`X`$ and return the $`b`$ correction bits. Reverse the offset encoding at the sender. At each fixed $`j`$, all surviving labels have distinct offsets, and the copy correction leaves the Kraus operator for that outcome proportional to $`P_j`$.

For a diagonal phase $`U`$ compiled exactly within each reported window, the channel has Kraus operators $`U P_j/\sqrt h`$. Rotate the family so its first operator is the uniform linear combination $`\sqrt{h/n}\,U`$. The channel then has half-diamond error at most $`1-h/n`$ by convexity. A uniform superposition of representatives for the $`n`$ labels attains that error for this protocol: the projector onto the target pure output accepts with probability $`h/n`$. Both calculations include all reported outcomes.

For an isolated two-gate edge, root on the larger side so the residue on the small side has $`n=6`$ on a leaf cut and $`n=8`$ when both sides have several modules. Use $`h=4`$ only on that edge and run the exact three-gate routine on all other edges. The parent decodes the residue for its local arithmetic and erases the decoded value before measuring the received offset. The error is $`1/3`$ or $`1/2`$, respectively. The flat witness on each cut gives the same lower bound.

On the $`1+1`$ cut, a stronger witness gives each even residue probability $`a=1/(4+2\sqrt2)`$ and each odd residue probability $`b=\sqrt2 a`$ on each side. Every residue is paired by a shift of four. Applying the two-point Fourier transform in each pair gives squared Schmidt weights $`8a^2`$ twice, $`8ab`$ twice, and $`4b^2`$ once after dropping the zero sector. The tail beyond rank four is the smallest weight, $`3-2\sqrt2`$. The same window construction with six labels gives the upper bound $`1/3`$.

## Two address bits on a four-module path

### Exact link profile

Each leaf copies its two address and four table basis labels into six zero scratch bits at its neighboring interior module. Applying diagonal phases to the copies is valid because they remain coherent with the corresponding original inputs. At the end, measure the leaf receive records in $`X`$, send six correction bits to each leaf, apply the matching $`Z`$ gates to the original leaf input bits, and reset the receive records. This uses six CNOTs per leaf link.

Each interior module now has its side's input labels. Let Alice's totals be address $`a`$, XOR table $`z`$ and weight residue $`r`$, with Bob's counterparts $`b,t,v`$. Weight phases internal to each side can be computed locally from its exact total weight before reducing it modulo eight. The remaining phase is

```math
F((a,z,r),(b,t,v))=\zeta^{rv}(-1)^{(z\oplus t)[a\oplus b]}.
```

For the central exact upper bound, Alice computes the class $`i=(a,r,[z])`$, where $`[z]=\{z,z\oplus1111\}`$ and the all-ones table has four coordinates. Fix one representative $`z^\circ`$ per class. If $`z=z^\circ\oplus1111`$, the sign differs from the one using $`z^\circ`$ by a factor $`-1`$ independent of the selected address, which Alice applies locally. Bob can compute the remaining phase using his local labels and $`i`$.

Two local tables with XOR $`z`$ can have total weight $`|z|+2s`$ for every $`0\le s\le4-|z|`$. Reducing modulo eight, residue zero only admits $`z=0`$. Every nonzero residue admits all four complement classes of its own parity. For odd residues the four singleton XOR tables already meet each odd complement class. Residues two and six admit the zero table and all six XOR tables of weight two, which meet all even complement classes. Residue four admits every even table. There are thus $`4(1+7\cdot4)=116`$ distinct classes, including the four address choices.

Alice copies the class index coherently into zero scratch at Bob with seven CNOTs. Bob applies the phase with his own totals and his decoded copy. After uncomputing his decoder, Bob measures his seven receive bits in $`X`$ and returns the seven outcome bits for source $`Z`$ corrections. Alice reverses her local encoding and both modules clear their leaf receive records. Local reversible lookups can be synthesized as finite truth tables on the original or copied registers, using Toffoli gates for basis predicates and local phases for the table values. This establishes the hard profile $`(6,7,6)`$ with all costs of the link gates and classical feedforward explicit.

For a leaf lower bound, group the other three modules and fix one to zero. On a $`1+2`$ subcut choose one basis representative for each attainable pair $`(z,r)`$ and each address. A normalized address Walsh transform gives four blocks, with entries indexed by weight and table pairs,

```math
F_\chi[(z,r),(t,v)]=\zeta^{rv}\sum_g\chi(g)(-1)^{z_g+t_g}.
```

Evaluating these blocks over $`\mathbb F_{17}`$ at $`\zeta=2`$ gives four ranks $`13,13,13,13`$. This is a lower certificate over the complex numbers because a nonzero evaluated minor comes from a nonzero cyclotomic integer before reduction. The [finite verifier](../verification/verify_fused_phase.py) performs the modular elimination on the fully specified support. The certified rank of at least 52 exceeds $`2^5`$, so both leaf cuts need six. The central cut requires seven by the witness below.

### Six central gates give error at most $`13/29`$

Keep the leaf procedure. Apply the cyclic-window instrument to the 116 central classes with $`h=64`$. Alice uses six Hadamards, measures a seven-bit window index and sends those seven bits to Bob. Six native CNOTs copy the coherent offset. Bob recovers the class and applies the phase with his own labels. Following local decoding in reverse, Bob measures the six offset bits in $`X`$ and returns six classical correction bits.

The leaf copies and their cleanup are unchanged. The total native profile is therefore $`(6,6,6)`$, with seven forward and six reverse classical bits on the central edge and six reverse bits on each leaf edge. The modular register arithmetic uses fixed-size reversible local circuits. By the Kraus argument above the unconditional error is exactly $`1-64/116=13/29`$ for this protocol. This is an upper bound on the optimal six-gate error.

### Six central gates give error at least $`329/841`$

For the converse, use an identical product witness on the two sides of the central cut. At each aggregate address choose a uniform amplitude over its four values. For the pair $`(z,r)`$ choose one computational-basis representative for every item in the following distribution, and use amplitudes given by the square roots of their probabilities.

| Weight residue $`r`$ | Total probability | Conditional XOR table |
| --- | --- | --- |
| Zero | $`1/29`$ | The zero table |
| Odd | $`4/29`$ per residue | Uniform over the four singleton tables |
| Even and nonzero | $`4/29`$ per residue | The zero table with probability $`1/4`$ and each two-element table with probability $`1/8`$ |

Every support pair is attainable by the formula $`|z|+2s`$. At a fixed residue $`r`$, form the four columns with coordinates $`\sqrt{p(z,r)}(-1)^{z_g}`$ for $`g\in\{0,1,2,3\}`$. Their Gram matrix is $`J/29`$ at residue zero, where $`J`$ is the all-ones matrix. For every nonzero residue it is $`4I/29`$. For odd residues, two singleton choices agree and two disagree on the parity of any distinct coordinate pair. For nonzero even residues, the zero table and two matching pairs give total positive probability $`1/2`$, and four differing pairs give the other half.

Apply the address Walsh transform to the weighted coefficient matrix of the ideal output. For each address character $`\chi`$, the resulting block is $`1/4`$ times the phase Fourier matrix on residues coupled through the weighted table columns, with diagonal multiplication by $`\chi(g)`$ between their coordinate sectors. The factor is $`1/4`$ because the two uniform address amplitudes contribute $`1/4`$. On both sides the trivial table-character sector retains residues $`0,\ldots,7`$, and all three nontrivial sectors retain $`1,\ldots,7`$. Each nonzero table-column norm after that change of basis is $`\sqrt{4/29}`$. Multiplying by $`\chi(g)`$ permutes the table characters by XOR, so all resulting Fourier blocks have amplitude factor $`1/29`$.

There is one full-by-full Fourier block, six full-by-restricted or restricted-by-full blocks, and nine restricted-by-restricted blocks. The full matrix has eight squared singular values equal to eight. Keeping seven rows or columns gives seven copies of eight. Keeping seven rows and seven columns gives six copies of eight and a single value of one by the row Gram matrix $`8I-J`$ on the seven indices. The complete nonzero squared Schmidt weights are therefore

```math
104\ \text{copies of } 8/841,\qquad 9\ \text{copies of }1/841 .
```

They sum to one and give rank 113, proving that the central exact budget needs seven gates. At six gates the projector onto the ideal output captures at most $`64\cdot 8/841`$ from any admissible state, so the error is at least $`329/841`$. The witness is a product across the cut. Its inputs can be entangled within each side, which the channel norm permits.

## Reproduce the finite checks

Run `python3 verification/verify_fused_phase.py` from the repository root. It checks the one-bit phase and cleanup on all 32,768 basis-input and readout combinations of a rooted three-module path, evaluates the small cut-rank certificates modulo 17, recomputes the central witness with exact rational arithmetic, and checks the label and offset encoding in every cyclic window. The finite checks accompany the tree and channel arguments above.
