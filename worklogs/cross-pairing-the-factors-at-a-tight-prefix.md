# Cross-pairing the factors at a tight prefix

Use [the product test in the free mother](multiplying-two-factors-at-a-tight-prefix-in-the-free-mother.md).
Take a transitive plane pair $U,V$ on an arbitrary finite set.
Put $k=c(U)+c(V)-2\ge1$. Take two lists of factors. Each $W$
must have $U^{-1}W,V^{-1}W$ connected plane and its positive
group $\mathcal P(U,V,W)$ trivial. Two factors $\alpha,\beta$
are compatible if on **each** bank $P=U,V$ the bipartite graph
with one edge per $P$ cycle between its $\langle P,\alpha\rangle$
and $\langle P,\beta\rangle$ orbits is a tree.

The type of $W$ is the simultaneous class of the first returns
of $U,V,W$ to the support of $W$, with one type for empty support.
The type forgets the positions of all unused names.

**Lower bound.** Suppose there are $m$ compatible pairs
$(\alpha_i,\beta_i)$ with pairwise distinct first types and
pairwise distinct second types. Only these $m$ pairs need to
be supplied. At least
$$
                              m^2/2^k                            \tag{1}
$$
of the cross-pairs $\alpha_i,\beta_j$ are compatible. Write $T_s$
for contracted passing classes of the six-return mother $F_3$
on $s$ names. Then
$$
              \sum_{s=k+1}^{2k} T_s\ \ge\ \frac{m^2}{8^k}.       \tag{2}
$$
Only transposition lengths enter this cost. The common set can
be arbitrarily large. If every compatible cross-pair uses at most
$d$ sites in the union of its supports, one may replace $2k$
by $d$.

More generally draw any random compatible pair on the fixed $U,V$
and let $X,Y$ be the two types. With natural logarithms,
$$
             \log\sum_{s=k+1}^{2k} T_s
                   \ \ge\ H(X)+H(Y)-k\log 8 .                   \tag{3}
$$
The original distribution can be concentrated on a deterministic
correspondence. Only its two marginal entropies matter.
Both bounds apply to unmarked counts via $T_s\le48S_{2s}$ by
propagation of the colours and shores. They do not assert that
unbounded entropy per $k$ is attained.

## A signed matrix

For a bank with $s+1$ cycles root the cycle set. In each part
of the partition induced by a factor choose an oriented tree
on the cycles in that part. Make a matrix of the incidence columns
of all these trees with the root row omitted. For two factors
concatenate the two matrices and use its determinant, with value
zero for a nonsquare matrix. This is $0,1$ or $-1$. The
concatenated columns give a tree exactly for the compatibility
test at this bank. Connectivity is equivalent to connectivity
of the bipartite graph in the test, and the edge counts correspond.
Leaf deletion computes a unit determinant on a tree.

Take the product of the two determinants to form $K$. Its entries
are $\pm1$ on compatible pairs and zero elsewhere. On one
bank expand by the rows used by the first matrix. One term per
subset of the $s$ rows suffices, declaring the term zero unless
both column counts agree with its sizes. Each term is a function
of the first factor times a function of the second. Therefore
$$
                       \operatorname{rank}_{\mathbb R}K\le2^k.
$$
For the specified $m$ pairs multiply rows by signs to obtain
diagonal ones. If $Q$ projects orthogonally onto the column space
then $K=QK$, hence
$$
            m^2=(\operatorname{tr}QK)^2
                     \le \operatorname{rank} K\ \sum_{i,j} K_{ij}^2 .
$$
This proves (1).

## Removing even a variable set of unused names

Fix a compatible pair. Let $S$ be the union of the two supports.
The product calculation gives $|\alpha|+|\beta|=k$. Spanning trees
on the cycles of the two permutations together form a forest on
sites. In each component the product $\beta\alpha^{-1}$ is a single
cycle, since multiplying its tree transpositions always joins
two components. Thus its support is exactly $S$, and $|S|\le 2k$.
Every $U$ and $V$ cycle meets $S$, since a missed cycle would be
an isolated joint orbit with both factors and $S$ is nonempty.

Take first returns of $U,V$ to $S$ and restrict the factors.
The two partitions of each bank are unchanged, as are both tree
tests. For either factor the omitted letters were killed by
singleton relations. Both positive systems, the one with $U,V$
and its opposite, still present the trivial group. First return
commutes with multiplication on the right by a permutation fixing
the deleted names. By the
[component calculation for a restriction](pricing-both-halves-of-a-tight-cut-in-the-free-mother.md#why-each-factor-gives-smaller-contracted-passes),
each restricted factor preserves every joint orbit of the restricted
$U,V$. The opposite pair has exactly the same components.
The restricted $U,V$ must be transitive, since even the restricted
$U,\alpha,\beta$ are transitive by their tree test. Plane equalities
persist by restriction. Consequently the product test applies
on $S$ itself.

Write $U',V'$ for the first returns there. The contracted pass has
arrows
$$
           I,\quad A=U'\alpha^{-1},\quad B=V'\alpha^{-1},
                  \quad C=\beta\alpha^{-1}
$$
on $|S|\ge k+1$ names, with $\alpha$ a prefix of $C^{-1}$.
From a representative of the pass choose this prefix. It recovers
$U'=A\alpha,\ V'=B\alpha$ and $\beta=C\alpha$. Taking first
returns again on the individual supports gives both types.
There are at most $4^k$ choices, since a cycle of length $a$
gives $\mathrm{Cat}_a\le4^{a-1}$ noncrossing prefixes. No matching
of roots or old names needs to be recorded. This proves (2).

## Arbitrary marginals

Restrict to the rows and columns of positive marginal probability.
Among all couplings on compatible pairs with those same marginals,
let $P$ maximize joint entropy. The maximum exists by compactness.
We claim
$$
                       I_P(\alpha;\beta)\le k\log 2 .            \tag{4}
$$
First assume there is a coupling positive on every compatible pair.
Then $P$ is also positive there. Mixing in a small proportion of
that coupling would otherwise increase entropy since $-x\log x$
has infinite right derivative at zero. On this support $\log P_{ij}$
is a sum of a row and a column function by stationarity under
variations with all row and column sums zero. The orthogonal
complement of the kernel of the row and column sum map is exactly
the image of its transpose.

With marginals $p_i,q_j$ the signed matrix
$R_{ij}=K_{ij}P_{ij}/\sqrt{p_i q_j}$ thus has rank at most $2^k$
by diagonal scaling. It has operator norm at most one since the
absolute value of its bilinear form is bounded by
$\mathbb E_P[|u_i|\,|v_j|/\sqrt{p_i q_j}]\le\|u\|_2\|v\|_2$.
Jensen's inequality gives
$$
            I_P(\alpha;\beta)\le
                \log\sum_{ij}\frac{P_{ij}^2}{p_i q_j}
               =\log\|R\|_F^2\le k\log 2 .
$$
For the general case perturb the given coupling by mixing in a
positive fraction of the uniform law on compatible pairs. Apply
the argument to the perturbed marginals and pass to a convergent
subsequence as that fraction tends to zero. Continuity of entropy
on finite probability simplices gives (4) for a coupling with the
original marginals, hence also for the maximizing coupling.

Passing to the two types cannot increase mutual information by
the log-sum inequality. Their joint support therefore has size
at least $\exp(H(X)+H(Y)-k\log2)$. Each compressed class accounts
for at most $4^k$ type pairs by the prefix argument. This proves
(3).

[Checks of the determinants, support removal and type decoder](verify_cross_pairing_tight_factors.py).
