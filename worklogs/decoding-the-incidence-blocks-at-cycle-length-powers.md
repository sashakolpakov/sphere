# Decoding the incidence blocks at cycle-length powers

Use the [variable powers in the mother](variable-powers-in-the-two-coefficient-mother.md)
with $e_i$ equal to the length of the $P$ cycle at $i$. The coefficients
are $K$ and $R=PKP^{-1}$, with $P$ unknown. Work on $n$ sites.

Build the bipartite multigraph with the $K$ and $P$ cycles as vertices
and with edge $i$ between its two cycles. Write $B$ for its biadjacency
matrix, including multiplicities. Suppose only that $B$ is square
and nonsingular over the rationals. This holds for every pass by
the integral determinant test. Mark the set $E$ of all edges that
occur in **some** perfect matching. In the graph with just these edges,
let the components have $r_1,\ldots,r_t$ vertices each on the $K$
side. The same counts hold on the $P$ side.

**Bound.** For any fixed coefficients on named sites and any fixed
multiset of sizes, the number of $P$ is at most
$$
                           C^n\prod_i r_i! .                         \tag{1}
$$
The same holds up to renaming when the transitive plane pair is allowed
to vary. In particular **unique perfect matchings give exponential
growth at most**, with no bound on the degrees or on the excess of
the incidence graph. This also holds if there are multiple perfect
matchings and the $r_i$ are bounded, or more generally if
$\sum r_i\log r_i=O(n)$. The cost includes all possibilities for the
incidence graph itself.

## The diagonal blocks

Choose one perfect matching for the proof. Contract it, directing every
edge from its $P$ vertex to its $K$ vertex. Its strongly connected
components give exactly the stated blocks. Indeed a nonmatching edge
occurs in some perfect matching just when it lies on an alternating
cycle, by taking symmetric differences or switching around the cycle.
Such a cycle is exactly a directed cycle after contraction, allowing
a parallel edge to give a loop.

Consequently the matrix $B$ is block triangular after ordering the
components, with invertible diagonal blocks $B_i$. Each vertex has
some edge of $E$. Write $K_0=[K]_E,\ P_0=[P]_E$ for first returns.
Their joint orbits are exactly the blocks on $E$, and on a block they
have incidence matrix $B_i$.

We need that the two permutations
$$
                        K_0,\qquad P_0 K_0 P_0^{-1}                 \tag{2}
$$
are transitive together on each block. To see this let a rational
function $f$ be constant on their joint orbits. Both $f$ and $fP_0$
are constant on each $K_0$ cycle. Their difference sums to zero on
every $P_0$ cycle. Thus the vector of its values on the $K_0$ cycles
is killed by $B_i^\top$. It vanishes, so $f$ is also constant on
$P_0$ cycles, as required.

## Identifying the next block without specifying its names

Record just $E$ and $H=P(E)$ as two subsets. We know $K_0$ and
$R_0=[R]_H$ numerically, with $R_0$ the conjugate of $K_0$ by the
unknown bijection $P:E\to H$. Thus every cycle of $K$ or $R$
has at least one marked site on its respective side.

Consider the disjoint paths in the unknown $P$ starting at each
$h\in H$ and stopping at the first $e\in E$, allowing zero steps.
These paths partition the sites. They define a bijection $d:H\to E$
and $P_0=d(P|_E)$. The configuration of interest is the bipartite
graph on the $K_0$ and $R_0$ cycles, with one link for each path,
joining the cycles at its end and start respectively. Transporting
the right side by $d$ gives exactly the two permutations (2).
Thus the full connected components of the path graph are the
diagonal blocks.

Initially suppose no arrows of $P$ are known. After each step the
decoder knows all $P$ arrows whose sources lie on the $K$ cycles
of the processed blocks. From every $h$ follow the displayed path
as long as possible, recording its link only when complete. A
connected component of the displayed graph with every incident
slot linked is necessarily a whole true component. Ignore already
processed components.

There is always such a new component while work remains. Take a
sink in the directed graph of remaining blocks. For a path in
this sink, the sources of its steps lie outside $E$ on $P$ cycles
of the sink. Their $K$ cycles must belong to previously processed
blocks, since each such source is an outgoing edge. Thus the path
is already complete. No block ordering needs to be transmitted.
Use the first available component by numerical names.

## Cost of specifying the arrows

The two shores of the chosen component exhibit its $r$ marked
$K$ cycles and the corresponding $r$ marked $R$ cycles. Specify
their actual correspondence at cost at most $r!$. For each matched
pair of cycles give the image of one site under $P$. All the other
images are then forced by $P K=R P$, including the images of sites
outside $E$. Continue until all arrows are known.

The product of the shift counts is bounded by $2^n$ since it is at
most the product of the $K$ cycle lengths. The two initial subsets
cost $2n$ bits. The ordered list of block sizes has total at most
$n$, so even explicitly specifying the lengths of all the records
costs at most exponentially many choices. This proves (1), using
the exponential inventory of transitive plane pairs in the anonymous
case.

[Verification with both unique and multiple perfect matchings](verify_incidence_power_blocks.py)
