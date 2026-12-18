# Superexponentially many permutations with connected pairwise disagreement

The [exponential order bound for subgroups](exponential-order-of-subgroups-preserving-support-components.md) uses closure under multiplication. For infinitely many $k$ there is one graph $G$ on $k$ vertices of uniformly bounded maximum degree, and a set $\mathcal A\subset S_k$ of size at least $k^{(1/4-o(1))k}$, such that **for every two different $P,Q\in\mathcal A$, the induced graph on $\operatorname{supp}(P^{-1}Q)$ is connected**. Thus the support-component condition, even with a common fixed graph and applied to every pair, cannot by itself give an exponential upper bound for arbitrary collections of candidate pole bijections. This is an example for the permutation condition only. The construction has no claimed realization as a fixed marked plane map.

## A bounded-degree check system

Let $k=2^r$, $r\ge2$, and take $m=3k/4$ parity checks. Give each variable 300 sockets and each check 400 sockets. Match all sockets by a uniformly random bijection, allowing repeated incidences. We first choose a support pattern in which every set $S$ of $s\le k/16$ variables has at least $3s$ neighbouring checks and every set of $k/16\le s\le k/2$ has at least $5s/4$.

For a fixed $S$ and a fixed set of $b$ checks, the probability that all $300s$ sockets from $S$ land in those checks is at most $(b/m)^{300s}$ by sampling without replacement. In the small range take $b=3s$ and union-bound over both sets. Using $\binom{n}{j}\le(en/j)^j$, the probability at this size is at most
$$
 \binom{k}{s}\binom{m}{3s}(3s/m)^{300s}
 \le \left[e^4 4^{297}(s/k)^{296}\right]^s
 \le \left[e^4 4^{-295}\right]^s.
$$
The sum is less than $1/4$. In the larger range use $b=\lfloor5s/4\rfloor$. Here $b/m\le5/6$ and the probability at each size is at most $4^k(5/6)^{300k/16}$. Summing at most $k$ such terms tends to zero. The required support pattern therefore exists for large $k$.

Place an independent uniform coefficient from $\mathbb F_k$ in each occupied variable/check cell and zero elsewhere. Since $k$ is a prime power this field exists. For a fixed nonzero vector supported exactly on $S$, all neighbouring checks give independent uniform linear evaluations. Each has at least one nonzero input and uses coefficients disjoint from the other checks. The probability that any vector with this support belongs to the kernel is at most $k^{s-|N(S)|}$. The expected number of nonzero kernel vectors supported on at most $k/2$ positions is bounded by
$$
       \sum_{1\le s\le k/16} k^{-s} +k\,2^k k^{-k/64}=o(1).
$$
Indeed $\binom ks\le k^s$ in the first range and $|N(S)|-s\ge k/64$ in the second. Therefore one choice of coefficients gives a linear code $C$ with distance greater than $k/2$. It has dimension at least $k-m=k/4$ by rank-nullity.

## From codewords to pole permutations

Join two variables in $G$ if they share a check. This graph has maximum degree at most $300\cdot399$. A nonzero codeword has connected support. Otherwise restrict it to any one connected component of its support and set the other components to zero. Every check meets at most one support component, so this restriction is again a nonzero codeword. Two such disjoint codewords contradict distance greater than $k/2$.

Identify the variables and the alphabet separately with sets of size $k$. Each vector whose $k$ symbols are distinct is a permutation. A uniform translate of $C$ contains, in expectation,
$$
                |C|\frac{k!}{k^k}\ \ge\ k^{k/4}e^{-k}
$$
permutations. Fix a translate attaining this bound and let $\mathcal A$ consist of its permutations. Their pairwise differences as field vectors are nonzero codewords. The nonzero coordinates of $Q-P$ are exactly the moved points of $P^{-1}Q$, identifying the common index set in the usual way. The support is connected in the same bounded-degree graph for every pair, as claimed.
