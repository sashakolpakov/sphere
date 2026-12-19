# The optimal tree cost of a minimal positive tour

Take the cyclic list of positive return permutations
$P_0,\ldots,P_{k-1}$ in the
[tree construction in the flag mother](compressing-positive-returns-on-a-tree-in-the-flag-mother.md),
with $k\ge 3$ and $n\ge 1$ sites. Use rightmost-first composition.
Write
$$
  U_j=P_j^{-1}P_{j+1},\qquad \ell_j=|U_j|=n-c(U_j),\qquad
  L=\sum_j\ell_j=2n-2 .
$$
Assume the $U_j$ generate a transitive group. Define
$$
                    T=\sum_{j:\ell_j>0}\ell_j\log_2(L/\ell_j),
$$
taking an empty sum as zero. For a rooted trivalent tree with
these leaves in their cyclic order, each nonroot internal vertex
$v$ costs the number $d_v$ of sites where the successor varies
among the phases below $v$. The root costs $n$. Let $M_*$ be the
least possible total cost.

**Theorem.** Uniformly over all such tours,
$$
               \frac{n+T}{7}\le M_*\le n+2T.                    \tag{1}
$$
A weighted median construction attains the upper estimate. The
group test is independent of the tree. Consequently for a fixed
tour $P_j=V_j\sigma$, if $F$ choices of $\sigma$ pass the positive
word test, the tree construction transfers them at an unbounded
logarithmic rate whenever $\log F/(n+T)$ is unbounded. Indeed the
differences are conjugates of $V_j^{-1}V_{j+1}$ by the same
permutation, and the tree and cost can be fixed before choosing
$\sigma$. The transfer gives $F\le 48n\,4^M S_{2M}$ at that cost.

## The weight inside an interval

Use any consecutive string of $t$ differences starting at $a$,
allowing $0\le t\le k$ and wraparound. Let $w$ be their total
length, $Q=U_a\cdots U_{a+t-1}=P_a^{-1}P_{a+t}$, and $D$ the
union of their supports. Then $d=|D|$ counts precisely the sites
where the successors in $P_a,\ldots,P_{a+t}$ are not all equal.
This follows from $U_j i=i$ if and only if $P_{j+1}i=P_j i$.
For $d>0$ we have
$$
                       \frac d2\le w\le 2d-2-|Q| .             \tag{2}
$$
If $d=0$ then $w=|Q|=0$, which includes every empty string.

For the left inequality, every nontrivial cycle of length $b$
moves $b\le 2(b-1)$ sites. For the right inequality let $h$ be
the number of joint orbits of the complementary string. An empty
complement has $n$ singleton orbits. Every one of these orbits
meets $D$ when $d>0$. Otherwise it would be fixed pointwise by
the selected differences and invariant under the whole group,
contrary to transitivity. The complementary product is $Q^{-1}$
since the cyclic product of the differences is one. Thus each
orbit meets $D$ in a nonempty union of $Q$ cycles. The number of
these cycles on $D$ is $d-|Q|$, giving $h\le d-|Q|$.

Append $Q$ to the complementary string to get product one with
the same $h$ orbits. A list with product one and $h$ joint orbits
has total transposition length at least $2(n-h)$. Indeed factor
each cycle minimally into transpositions on its own letters,
so the graph of transpositions has $h$ components. In reading
this product at least $n-h$ transpositions join previously
distinct components of the graph built so far. Each such step
joins cycles of the running permutation, since that permutation
preserves the components already built. Returning to the identity
requires equally many splits as joins. Hence
$$
         L-w+|Q|\ge 2(n-h),\qquad
         w\le 2h-2+|Q|\le 2d-2-|Q|.
$$
For the full string and $n>1$ we have $d=n$, $Q=1$ and equality
on the right. For a subtree of $b$ leaves use its $b-1$ internal
gaps only. Neither exterior gap is included.

## From gaps to tree cost

Give the root depth zero. Assign each gap between consecutive
leaves to the vertex separating the leaves, their lowest common
ancestor. The three gaps between the three root branches go to
the root, including the closing gap when the linearization starts
at a branch boundary. Each nonroot internal vertex receives the
one gap between its two children. Write $h_j$ for the assigned
depth and $D_T=\sum_j\ell_j h_j$. The gap occurs in the internal
gap lists of exactly $h_j$ nonroot subtrees, the one at its
assigned vertex and its nonroot ancestors if $h_j>0$.
Summing (2), including the zero-weight case separately, gives
$$
               \tfrac12 D_T\le M-n\le 2D_T .                   \tag{3}
$$

For $n=1$ all successors are constant and $M=1$ on every tree.
Suppose $n>1$. At depth $h\ge1$ there are at most $3\cdot 2^{h-1}$
assigned gaps, so
$$
       \sum_j 2^{-2h_j}\le 3+\sum_{h\ge 1}3\cdot 2^{h-1}4^{-h}
                         =9/2 .
$$
Put $p_j=\ell_j/L$ on the positive gaps. Concavity of the
logarithm yields
$$
  \frac{T-2D_T}{L}
   =\sum_{p_j>0}p_j\log_2(2^{-2h_j}/p_j)
   \le \log_2(9/2)<3 .
$$
Therefore $T\le 4(M-n)+3L\le 6M$ and $n\le M$, proving the
lower estimate for every tree.

## Choosing the tree

Cut the cyclic list at any gap. Among the remaining $k-1$ gaps,
choose a weighted median, meaning a gap with at most half the
total remaining weight strictly to either side. For positive
weight take the first gap at which the cumulative sum reaches
half. For zero weight take any gap. Choose one more distinct
interior gap, possible since $k\ge3$. These three boundaries
give three nonempty root branches, each with internal weight
at most $L/2$. A single leaf needs no further division.

In every other interval of two or more leaves split at a weighted
median of its internal gaps. Each child has at most half the
parent's internal weight, including when the weight is zero.
Thus a positive gap assigned at depth $h$ has
$\ell_j\le L2^{-h}$, also valid for a root gap. It follows that
$D_T\le T$. Equation (3) proves the upper estimate in (1).
This also covers $k=3$, when all three gaps are at the root.

In fact duplicating an adjacent phase leaves the exact optimum
unchanged. Replace its leaf by two siblings. The only added cost
is zero. Conversely remove a duplicate and suppress its parent
if that parent is nonroot, which can only decrease the cost. If
the deleted leaf was at the root, suppress that root and choose
as new root one of its two remaining neighbours that was internal.
Such a neighbour exists when at least three leaves remain. The
other surviving subtrees keep their leaf intervals and the new
root no longer pays its former nonroot cost. This argument works
also across the cyclic cut. Repeated phases separated by other
phases are covered by (1) with their actual gap lengths.

[Exact intervals, all small tours and optimal ordered trees](verify_minimal_tour_cost.py)
