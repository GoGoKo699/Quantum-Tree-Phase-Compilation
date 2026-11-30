# Link cost at irrational angles

An exact Schmidt rank can grow even when most Schmidt weights are small. A fixed-error lower bound needs a well-conditioned portion of the phase matrix. A rational convergent of the angle supplies such a portion through physically available Hamming weights.

## A finite-error cut bound

Write $`\alpha=\theta/(2\pi)`$. Fix one edge and let $`s`$ be the number of data qubits on its smaller side. Take a continued-fraction convergent $`p/Q`$ of $`\alpha`$ with $`32\le Q\le s+1`$. Define $`h=\lfloor Q/32\rfloor`$. If the circuit uses at most $`g`$ link gates on that edge in each branch and its half-diamond error is at most $`\epsilon`$, then

```math
2^g\ge \frac{(1-\epsilon)h}{2}.
```

This bound uses the same initialization and allowed link gates as the [exact lower bound](exact-compiler.md). The input witness is a product across the cut, and local operations within either side are unrestricted for the bound.

### Construct the weight grid

Use the $`h`$ weights $`0,\ldots,h-1`$ on the smaller side. For each $`j=0,\ldots,h-1`$, pick an integer $`b_j`$ from $`0,\ldots,Q-1`$ on the larger side. Multiplication by $`p`$ permutes residues modulo $`Q`$. Choose the residue nearest $`jQ/h`$ on the circle, and use its inverse image as $`b_j`$. A convergent satisfies $`|\alpha-p/Q|\le 1/Q^2`$, so the residual angle $`\delta_j`$ obeys

```math
\alpha b_j=j/h+\delta_j\pmod 1,
\qquad |\delta_j|\le 3/(2Q).
```

The $`b_j`$ are distinct since target grid points are $`1/h`$ apart. Both sides have enough data qubits to realize the chosen weights. On each side prepare an equal superposition of one computational-basis representative per chosen weight. Phases from pairs on the same side can be removed by separate unitaries when analyzing the output.

### Control the output Schmidt weights

Let $`F`$ be the normalized discrete Fourier matrix of size $`h`$, with entries $`F_{aj}=e^{2\pi i a j/h}/\sqrt h`$. The coefficient matrix of the cut output is $`F'/\sqrt h`$, where $`F'_{aj}=F_{aj}e^{2\pi i a\delta_j}`$. To bound its largest singular value, expand the last exponential. With $`D_a`$ and $`D_\delta`$ the diagonal matrices of row labels and residual angles, this gives

```math
F'=\sum_{k\ge0}\frac{(2\pi i)^k}{k!}D_a^k F D_\delta^k.
```

The operator norm of $`F`$ is one. Since $`h\le Q/32`$, the series gives $`\lVert F'\rVert\le e^{3\pi/32}`$. Here the norm is the operator norm on Euclidean vectors. The largest squared Schmidt coefficient of the target cut output is at most $`e^{3\pi/16}/h<2/h`$.

Any protocol with the hard link cap $`g`$ produces a data state of Schmidt number at most $`2^g`$ on this input. A state of Schmidt number at most $`k`$ has overlap with a pure target at most the sum of its $`k`$ largest squared Schmidt coefficients. The test projecting onto the target output has acceptance probability at least $`1-\epsilon`$ for the implemented channel. Hence $`1-\epsilon\le 2^{g+1}/h`$, which gives the claimed bound.

## Uniform approximation at badly approximable angles

Suppose the continued-fraction coefficients of the fractional part of $`\alpha`$ are bounded by $`A`$. Consecutive convergent denominators obey $`Q_{j+1}\le(A+1)Q_j`$. The largest denominator $`Q\le s+1`$ is therefore greater than $`(s+1)/(A+1)`$. For $`Q\ge64`$, the chosen grid has $`h\ge Q/64`$. Consequently, at every cut,

```math
g\ge \log_2(s+1)-\log_2\!\left(\frac{128(A+1)}{1-\epsilon}\right).
```

For $`Q<64`$ the right side is negative, so the same inequality follows from nonnegative gate count. At fixed $`\epsilon<1`$ and fixed badly approximable angle, the exact compiler's link count is within an additive constant of the approximate optimum on every edge. Approximating the local rotations to an allocated gate-operator tolerance maintains the link counts. The [resource accounting](resources.md) explains the precision charges.

For example, the fractional angle $`\sqrt2-1`$ has all continued-fraction coefficients equal to two. The result applies at any data placement and to all tree cuts for that one physical angle. For unbounded continued-fraction coefficients, the convergent bound still applies where a sufficiently large denominator is available. The optimal link cost across the gaps between widely separated convergents remains open.
