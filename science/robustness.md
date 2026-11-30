# Finite-error guarantees

A cut's exact Schmidt rank can change discontinuously with the angle. Its finite-error behavior depends on the Schmidt weights of a suitable output, including how many weights can be made comparable. This section gives a uniform small-error theorem at finite order, using a family of product inputs across the cut.

## A flat witness at finite order

Let $`\theta=2\pi p/d`$ with $`p,d`$ coprime and $`d\ge2`$. Assume $`N\ge2(d-1)`$. Select a cut with $`s\le t`$ data qubits on its two sides and set $`r=\min\{s+1,d\}`$. The first side prepares a uniform superposition of one computational-basis representative at each weight $`a=0,\ldots,r-1`$. The second side prepares the analogous superposition at weights $`b=0,\ldots,d-1`$, possible because $`t\ge d-1`$.

Remove the two internal phase factors by local unitaries after the target. The coefficient matrix between these weight representatives is

```math
\frac{1}{\sqrt{rd}}\big(e^{2\pi i p a b/d}\big)_{a,b}.
```

These rows are mutually orthogonal and have squared norm $`1/r`$. Thus the target output is maximally entangled on a support of Schmidt rank $`r`$.

With at most $`g`$ link CNOTs or CZs, every refined output branch from that cut-product input has Schmidt rank at most $`2^g`$, as in the exact converse. The squared overlap of any normalized rank-$`k`$ vector with the flat target is at most $`k/r`$, obtained by projecting the target onto the best rank-$`k`$ subspace of one side. The bound survives mixing of branches. A two-outcome measurement onto the target therefore proves the channel lower bound

```math
\frac12\|\mathcal E-\mathrm{Ad}_{U_\theta}\|_\diamond
\ge \max\{0,1-2^g/r\}.
```

Only the budget on the chosen edge enters this bound. The witness need not be prepared by the compiler.

## An exact discrete-gate example

At $`\theta=\pi/4`$ the phase order is eight. For $`N\ge14`$, the nontrivial cut ranks range from two to eight. If a protocol saves one CNOT or CZ relative to the exact budget, the bound above is at least $`1/5`$. This minimum occurs at $`r=5`$ with a two-gate budget in place of three. Thus every exact per-edge count is also necessary for any half-diamond error strictly below $`1/5`$. The [discrete circuit](resources.md#discrete-gate-specialization) attains the counts using exact local Clifford+T. The bound is a threshold for the link cost. It does not assert that the best smaller-budget channel attains the lower bound on error.

## Nearby angles

At $`\theta=2\pi p/d+\eta`$, use the same cut-product input and remove the two actual internal phase factors. In Euclidean norm the resulting target differs from the flat witness by at most $`|\eta|(r-1)(d-1)`$, using $`|e^{it}-1|\le |t|`$ on every matrix entry. This also bounds the trace distance between the two pure states. The same projector test gives

```math
\frac12\|\mathcal E-\mathrm{Ad}_{U_\theta}\|_\diamond
\ge \max\{0,1-2^g/r-|\eta|(r-1)(d-1)\}.
```

The result preserves a lower bound associated with the nearby denominator. For an upper bound, running the compiler at a known nearby angle $`\theta_0`$ changes every unitary diagonal entry by at most $`|\theta-\theta_0|\binom N2`$. The half-diamond error is bounded above by that quantity, capped at one. This exhibits a finite precision window for using the reduced link counts of a low denominator.

The [irrational-angle analysis](approximate-irrational.md) gives an additive-constant link bound at fixed half-diamond error for badly approximable angles. The optimal approximate edge profile for general irrational angles remains open.
