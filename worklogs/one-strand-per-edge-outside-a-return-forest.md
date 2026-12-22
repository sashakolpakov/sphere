# One strand per edge outside a return forest

Take the [full numerical cycle](a-full-numerical-cycle-for-two-positive-lists.md)
with $d=2m$, perfect $h,p$, $Ap=hA$ and $B=A D^{-1}$.
On its doubled order $C$ use $E,M$ and the two banks as in
[the block comparison](crossing-components-of-the-full-positive-cycle.md).
In particular $E$ is known. Each of the $m$ four-sets of
$E,M$ has two strands of $M$, both from $P$ to $H$.
Each strand $P_i,H_{Ai}$ specifies the other by $p,h$.

On the cycles of $A$ put one edge for every $p$ pair, joining
the cycles containing the two first ends of its strands. This
gives a graph $X$, including loops. One may alternatively use
the cycles of $B$ and the $h$ pairs at the other ends.
Choose any spanning forest of $X$. For every edge outside
that forest take **just one of its two strands**, independently.

**Bound.** Fix any nonempty permutation pattern $\pi$. In
the numerical order read the partial permutation $i\mapsto Ai$
of the selected strands. Suppose one can make the choices so
that deleting at most $k$ entries of this partial permutation
leaves a permutation avoiding $\pi$. The number of such $A$ is
at most
$$
                              C_\pi^d k! .                      \tag{1}
$$
The same bound holds if one instead reads the partial matching
as pairs of **earlier and later** endpoints in the doubled order,
using their relative orders. One may pick either bank and any cyclic origin for the reading.

In particular one has an exponential bound for
$k=O(d/\log(2d))$. One need not demand that the selected strands
be noncrossing. A bounded number of noncrossing lists suffices
as well, by recording their endpoints and parentheses separately.
No condition on the positive group is used in (1).

## Recovering the missing forest

We give a direct proof. Use one of the two known turn matchings
$T$ on all the slots. For the first graph take
$H_i\leftrightarrow P_i$. Then the alternating $T,M$ circuits
read the $A$ cycles on $P$. For the second take
$P_i\leftrightarrow H_{Di}$. Then the circuits read the inverse
$B$ cycles on $H$. In both cases the graph $X$ has these
circuits as vertices and one edge per four-set, joining the
circuits of its two strands.

Supply the selected strands. Supplying one determines a whole
four-set with its matching, including its two $E$ incidences.
The other incidences are free. Make a known matching $M_*$ by
keeping the supplied $M$ pairs and using $E$ within every free
incidence instead.

To understand the new $T,M_*$ circuits start from $M$ and
erase forest edges in any order. At an edge join the ends
within each incidence by $E$ in place of the two $M$ pairs.
This joins two circuits, since the edge connects two different
components of the forest erased so far. Thus in reverse, **every
order of restoring these edges splits at every step**. The
two free incidences of any one edge must lie on the same known
circuit. On each such circuit the pairs of incidences cannot
interlace, since restoring the first of two interlacing pairs
would separate the other pair. Parentheses on the free
incidences and an alignment bit per pair therefore recover
the whole matching. No schedule, component names or map of
forest vertices is needed.

More generally, for any partial record let $e$ be the cycle
rank of the graph formed by the unsupplied edges of $X$. One
can complete at cost $C^d e!$ by first supplying one strand per
edge outside a spanning forest there. Mark the two endpoint
subsets and give their bijection. In particular $e$ can be
used in place of $k$ if the supplied partial record already
avoids the pattern.

## Counting the partial record

Here is a proof of the permutation avoidance estimate used in
(1), by the block argument of Marcus and Tardos. A zero-one
matrix contains a pattern if it has ones at the prescribed
ranks in some increasing subsequences of rows and columns.
Additional ones are allowed. Let $s$ be the pattern length,
and assume $s\ge2$, since for length one only the zero matrix
avoids it. Let $f(n)$ be the maximum number of ones in an
avoiding square of side $n$.

Take a fixed integer $a>(s-1)^2$, with $a\ge s$. At powers of
$a$ partition the square into blocks of side $a$. Contract
each occupied block to one. The contracted matrix still avoids
the pattern, so at most $f(n/a)$ blocks are occupied. Among
blocks with at least $s$ occupied columns, at most $s-1$ in
any one vertical strip of blocks can have the same chosen
$s$ occupied columns. Otherwise use these columns in pattern
order, choosing one entry in each of $s$ successive selected
blocks. The transposed argument bounds blocks with at least $s$
occupied rows. Every remaining block has at most $(s-1)^2$
ones. Thus
$$
 f(n)\le(s-1)^2 f(n/a)+2(n/a)(s-1)\binom as a^2 .
$$
Iteration gives $f(n)=O_s(n)$, with padding for other sizes.

Pad now to a power of two and contract by two repeatedly.
To expand, store four bits for each occupied cell at each
scale. There are $O_s(n)$ such cells in total by summing the
geometric series of side lengths. This proves an exponential
bound on all avoiding matrices and hence on the partial record.
Mark both endpoint sets of the deleted entries and supply their
bijection at cost at most $C^d k!$. The preceding reconstruction
proves (1).

## What unbounded growth would force

For a fixed pattern $\pi$ let $w_\pi(A)$ be the minimum, over
both graphs, all spanning forests, and every choice of one
strand per omitted edge, of the maximum number of pairwise
entry-disjoint copies of $\pi$ in the partial permutation.
A maximal disjoint collection meets every copy, so deleting
at most $s w_\pi(A)$ entries suffices for the minimizing record.

It follows that if $\log(1+S_N)/N$ is unbounded, there is a
sequence of passing actions with
$$
         \frac{w_\pi(A)\log d}{d}\longrightarrow\infty
                    \qquad\text{for every fixed pattern }\pi .
$$
Indeed for any finite list of patterns the union of the exceptions
$w_\pi(A)\le Ld/\log d$ has at most exponential count for fixed $L$.
There are only exponentially many choices of the fixed coefficients.
Now use the full-cycle comparison and take successively all
patterns of length at most $L$, sending $L$ to infinity.
In particular this conclusion requires simultaneous abundance
of every pattern even with the choice of **which occurrence**
of every omitted edge to use. No uniform bound on the minimum
for all passing actions is proved here.

[Two-bank decoding checks](verify_return_cotree.py)
