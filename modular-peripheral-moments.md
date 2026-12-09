# Positive sphere upper counts from ordinary wreath moments modulo primes

Let $\mathcal I_N$ be the set of actual free index-$12N$ subgroups with integral-homology-sphere completion, and let $s_N$ count the sphere subgroups. Write $r=N+1$. Use the common detecting group $Q_N$ with $\log|Q_N|\le e^{C_0N}$, so that $W_H=|\operatorname{Hom}(\Pi_H,Q_N)|$ equals one exactly on spheres. Let $A_N$ be an integer upper bound on $|\mathcal I_N|$, for instance $\lceil C_1^N N^{181N/570}\rceil$ for a sufficiently large constant. Each $W_H$ lies between one and $|Q_N|^r$. Put $L_N=\max(1,r\log|Q_N|)$. The constants in $A_N,L_N$ can be replaced by larger explicit upper bounds without affecting the conclusions below. [Common detecting target](universal-simple-sphere-detector.md) · [Conditioned ordinary moments](homology-conditioned-wreath-counts.md) · [Available bound on the ensemble](joint-four-slot-meridian-packing.md)

For a prime $\ell>A_N$ define $M_\ell$ to be the least nonnegative residue modulo $\ell$ of
$$
 \sum_{H\in\mathcal I_N} [1-(W_H-1)^{\ell-1}].
$$
Fermat's theorem identifies $M_\ell$ with the **integer number** of inputs for which $\ell\mid W_H-1$. All spheres contribute; the count is at most $A_N<\ell$. It follows that each $M_\ell$ is a positive upper bound on $s_N$, even though the displayed integer before taking the residue is signed. Its evaluation uses only ordinary conditioned wreath moments of order at most $\ell-1$. Each monomial $W_H^j$ is the homomorphism count to $Q_N^j$. Normalize raw wreath counts to the integer actual-subgroup moments before reduction modulo $\ell$ or $\ell^b$, since $\ell$ may divide a gauge or labelling factor.

For $X\ge3$ let primes be uniformly distributed in $[X,2X]$. Each nonsphere has at most $L_N/\log X$ prime divisors in this interval in its nonzero value of $W_H-1$. The number of primes in the interval is at least $cX/\log X$ for large $X$, by the prime number theorem. Hence
$$
 0\le\mathbb E[M_\ell]-s_N\le C A_N L_N/X\qquad(X>A_N).
$$
Choose $X$ a sufficiently large absolute multiple of $A_N L_N$. More than half of the primes return the exact sphere count, so both the minimum and the median of these residues are $s_N$. The maximum required target-power order is $O(A_N L_N)\le C_2^N N^{181N/570}$. For comparison, the size of the integer $W_H$ can be doubly exponential, and the positive real Bonferroni truncation for the two-simple-quotient selector has a doubly exponential depth obstruction. Taking the residue *after* the ensemble sum is what gives the smaller order here. No estimate of the time needed to evaluate a constrained wreath count is used. [Real truncation comparison](simple-quotient-sphere-sieve.md)

## A tradeoff at smaller primes

For any prime $\ell$ let $b$ be the smallest positive integer with $\ell^b>A_N$ and put
$$
 F_b(x)=x^b\sum_{k=0}^{b-1}{b+k-1\choose k}(1-x)^k .
$$
This integral polynomial is divisible by $x^b$ and is congruent to one modulo $(1-x)^b$, by the Taylor expansion of $x^{-b}$ at one. Therefore the least residue modulo $\ell^b$ of
$$
 \sum_{H\in\mathcal I_N} F_b\big(1-(W_H-1)^{\ell-1}\big)
$$
recovers the same nonnegative count of $\ell\mid W_H-1$, now without assuming $\ell>A_N$. Its ordinary moment order is at most $(2b-1)(\ell-1)$. Denote this recovered integer again by $M_\ell$. The average-surplus estimate $C A_N L_N/X$ continues to hold at every sufficiently large $X$.

In particular, write $\alpha=181/570$ and fix $0<\beta<\alpha$. At $X$ of order $N^{\beta N}$ the required precision exponent $b$ is bounded in terms of $\beta$, and the averaged positive upper count exceeds the sphere count by at most $C_3^N N^{(\alpha-\beta)N}$. At $\beta=\alpha/2$, both the maximum moment order and the additive uncertainty are bounded by $C_4^N N^{\alpha N/2}$. These are reductions of the off-sphere error and of the order of the input moments. Bounding the value of the positive upper count itself by $e^{O(N)}$ still requires information about the sphere mass. Neither calculation improves the unconditional sphere-count exponent.

The divisor argument works just as well with any nonnegative integer statistic vanishing precisely on spheres in place of $W_H-1$, using the appropriate upper bound on its logarithm and taking integral moments before reduction. For example, the normalized simple-quotient count in the prime-field two-target construction removes a large common factor from the raw homomorphism count. The order of its common splitting prime has no comparable upper bound in that construction, so the numerical resource estimates above use the order-controlled target $Q_N$.
