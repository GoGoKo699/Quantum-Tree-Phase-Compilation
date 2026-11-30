# From Watrous to tree phase compilation

Suppose three modules along a path hold one qubit each. You want to apply the same controlled phase to every occupied pair of bits in the computational basis. The two ends share no direct gate. The middle module can nevertheless learn their pair relation coherently by creating two temporary copies of basis labels. The key is to remove those temporary labels without removing the relative phases they helped create.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The section numbers below follow the author's publicly readable 2018 prepublication manuscript. The [author's page](https://cs.uwaterloo.ca/~watrous/TQI/) provides chapter PDFs. The [publisher record](https://doi.org/10.1017/9781316848142) identifies the published edition.

## Targeted reading

| Project use | Watrous sections | What carries over |
|---|---|---|
| Registers, coherent labels, and an untouched reference | [§§1.1.1–1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [§§2.1.1–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Basis vectors, linear action, composite registers, and reductions of entangled states. |
| Basis-change measurements and exact channel equality | [§§2.2.1–2.2.2 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Measurement outcomes as classical outputs and branch operators whose sum gives the overall channel. |
| The obstruction at a cut | [§1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) and [§§6.1.1–6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) | Schmidt decomposition, product maps on conditioned branches, and local operations with classical communication. |
| Fixed-error channel comparison | [§3.1.1 and §§3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | A measurement of the output gives an operational distance bound, and the channel error allows a reference. |

Watrous develops the state, channel, and entanglement formalism. The project supplies the tree counting identity, the phase-matrix rank calculation, the feedforward circuits, and the Fourier test state for robustness. The [milestone map](MILESTONES.md) connects each of those steps to its proof.

## Notation

| Symbol | Meaning |
|---|---|
| $`x`$ and $`w(x)`$ | A string of computational-basis labels and its number of ones. |
| $`U_\theta`$ | The unitary that multiplies the basis vector for $`x`$ by $`\exp(i\theta\binom{w(x)}{2})`$. |
| $`d`$ | Multiplicative order of $`\exp(i\theta)`$. Use $`d=\infty`$ when no positive power gives one. |
| $`s_e,r_e,m_e`$ | The smaller-side data count at link $`e`$, the number of distinguishable count labels $`r_e=\min(s_e+1,d)`$, and their binary width $`m_e=\lceil\log_2 r_e\rceil`$. |
| $`Z`$ | The one-qubit correction that leaves bit label zero unchanged and gives bit label one a minus sign. |

## A full circuit on three modules

Label the occupied modules $`A,B,C`$, in path order. Write a basis label as $`a,b,c`$. The goal is the phase with exponent $`\theta(ab+bc+ac)`$. The middle module initializes two receive qubits in zero. It receives $`a`$ and $`c`$ by one link CNOT each, using the endpoint data as controls. Conditioned on a basis label, the end bits stay in place, and their receive qubits now carry those labels. Linearity specifies the same operation on arbitrary superpositions, including ones entangled with a reference.

The middle module applies three local controlled phases. They use $`a`$ with $`b`$, $`b`$ with $`c`$, and $`a`$ with $`c`$, using the receive qubits wherever $`a`$ or $`c`$ appears. This creates a coherent relative phase while leaving the counts attached to the data.

In an $`X`$ measurement, receiving outcome $`y=0`$ means projection onto the positive superposition of zero and one. Outcome $`y=1`$ means projection onto their negative superposition. The overlap with a basis label $`a`$ is $`2^{-1/2}(-1)^{ya}`$. Measuring both receive qubits therefore adds $`(-1)^{y_A a+y_C c}`$ and multiplies every amplitude by $`1/2`$. The middle module sends $`y_A`$ to $`A`$ and $`y_C`$ to $`C`$. Each endpoint applies $`Z`$ to its data exactly when its received bit is one. This squares the unwanted sign to one, so every corrected branch implements the target phase with the same scalar $`1/2`$. All four outcomes have probability $`1/4`$ for every input. Summing the branches gives the required channel.

The circuit uses two link CNOTs, one per link, and sends two classical bits in total. It needs two initialized receive qubits at the middle module. For any nontrivial phase, both cuts distinguish endpoint labels zero and one, giving a rank-two phase matrix and imposing one link CNOT on each cut. For deeper trees the endpoint bit is replaced by a local binary register holding a subtree count or residue. [Measurement cleanup](../science/phase-readout.md) explains why these registers must be handled in dependency order in the binary protocol and how a cyclic Fourier measurement permits a parallel alternative.

## Why exact rank and fixed-error cost require different arguments

Across a cut with side weights $`a,b`$, removing phases confined to either side leaves the matrix $`\exp(i\theta ab)`$. For distinct values of $`\exp(i\theta a)`$, the leading square submatrix is a Vandermonde matrix. Its rank determines how many terms in a local product expansion are necessary. Applied to a suitably chosen product input, this rank becomes the Schmidt rank of the target state. One cross-cut CNOT can increase that rank by a factor of at most two, and local outcomes and feedforward cannot increase it within a fine-grained branch.

Robustness requires the target's Schmidt weights as well as their count. At finite order $`d`$, give the larger side orthogonal basis representatives of weights zero through $`d-1`$. Uniformly superposing them makes the distinct phase rows orthogonal. The resulting flat Schmidt spectrum limits the overlap of every smaller-rank branch, which gives a bound on the probability of accepting the ideal target. See the [robustness proof](../science/robustness.md) for the finite-size and error conditions.

For fixed badly approximable irrational values of $`\theta/(2\pi)`$, the [irrational-angle analysis](../science/approximate-irrational.md) uses a nearby rational Fourier witness. At fixed half-diamond error below one, the resulting lower bound puts the exact compiler within an additive constant of the optimum on every link.

## When a lookup also contributes a phase

The [combined addressed and collective phase](../science/fused-addressed-phase.md) acts on the same tables in both gates. With one address bit, the table weight and XOR address share a residue modulo eight. Use Watrous §§2.2–2.3 to follow the channel branch produced by copying and then measuring that residue.

The two-bit example uses a weighted product input to fill the Fourier modes of its cut matrix. Apply the singular-value decomposition in §1.1.3 and the projector test and channel norm in Chapter 3 to see how its six-gate converse differs from the earlier flat-spectrum argument. On the constructive side, compare the conditioned label copies with the scaled ideal Kraus operator that appears after the measurement outcomes are combined.
