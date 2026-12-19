# The cost of arbitrary output transpositions in a cubic template

A cubic presentation has $n$ variables and $n$ cyclic rows.
Each row has three signed letters and each variable occurs three
times, counting multiplicity. Its incidence graph $B$ is bipartite
with an edge for every occurrence. Put $N=3n$.

Mark any $m$ occurrences in **one fixed template**, with row ends
$r_i$ and variable ends $v_i$. Rewiring by $\pi$ retains the row
ends and reattaches them to $v_{\pi(i)}$. Every other incidence
is fixed. The marks can share row ends or variable ends. For each
rewiring separately one may choose the signs, cyclic orders and
rotations. For a pass require

* a connected plane turn graph as defined below,
* no nonzero binary character of the presented group.

These are necessary conditions in the cubic two-shore construction.
The template can grow arbitrarily with $N$. There is no restriction
on the number or types of internal gadgets.

**Theorem.** If every collection of disjoint transpositions of the
$m$ marked occurrences gives a pass, including the empty collection
and collections with fixed sites, then
$$
                        m\log(m+1)=O(N) .                         \tag{1}
$$
In particular even $m!$ output assignments together with all local
signs and cyclic orders give only $\exp(O(N))$ possibilities on
this template. The theorem concerns direct rewiring of occurrences.
A family requiring correlated changes at other incidences or
accepting only a restricted set of permutations needs a separate
argument.

## The cubic turn graph and the component construction

Use two vertices $x^+,x^-$ per variable. For a succession of
signed letters $x^\epsilon,y^\eta$ in a row, put an edge between
$x^\epsilon$ and $y^{-\eta}$. Include last-to-first successions.
Call the resulting graph $K$. It has $N$ edges. A turn projects
to the two-step walk in $B$ through the corresponding row vertex,
retaining the occurrence names even at a repeated letter.

Here is how the cubic specialization of the
[component construction](incidence-equations-on-the-components-of-the-double-star.md#conversely-start-with-any-connected-plane-chart)
gives such rows. In its quotient graph $L$ take three edges at
each vertex. In the chart of a left vertex, its three edges are
three parallel links on two vertices. In the chart of a right
vertex they form a triangle. Each edge of $L$ lifts twice.
Suppressing degree-two vertices in the right fibres gives a
plane cubic graph on the two vertices of each left fibre.
In the incidence test $h=g f$, the two lifts of an edge give
the equality of a left and a right difference. Pin one $h$ in
each left fibre. Each left difference now gives a variable with
a sign. Integrating the three corresponding right differences
around a triangle requires that their product in cyclic order
be one. Each corner of the triangle joins the terminal vertex
of one left difference to the initial vertex of the next. After
choosing which copy is positive this is precisely the turn
description. The argument below only needs that description.

## Projection of short walks

All cycle spaces in this note use $\mathbb F_2$. A pass forces the
projection of $K$ onto $B$ to be surjective on cycle spaces.
Indeed, suppose an edge labelling $\lambda$ of $B$ sums to zero
on every projected cycle. Pull back each label sum along a turn.
These sums are vertex differences of values $p(x^+),p(x^-)$ on
$K$, by integration from a root. Summing the turn equations round
any row gives zero on the incidence side, since every occurrence
appears twice. On the other side the sum is that of
$$
                           p(x^+)+p(x^-)
$$
over the letters of the row. This would be a binary character,
so the two values agree for each $x$. Denote their common value
by $p(x)$. Now $\lambda_e+p(x)$ has the same value on consecutive
occurrences $e$ of a row and hence on the whole row. Assign this
value to the row vertex. Then $\lambda$ itself is a vertex
difference, proving surjectivity by duality.

In particular $B$ is connected, since $K$ is connected and every
row is incident with a variable. The faces of the plane graph
$K$ span its cycle space. This follows, for example, because only
the full collection of faces gives a nonempty zero sum, by
connectedness of the dual, and the plane equality gives the
dimension. The face walks have total length $2N$ with both sides
of every edge counted. Consequently $B$ has spanning closed walks
of total length at most $4N$. Compare the
[cycle lattice argument for two Schreier incidence graphs](the-two-schreier-incidence-graphs-and-neutral-rows.md#transporting-the-integral-cycle-lattice).

## Choosing independent marked occurrences

Let $b$ count components after **all** marked edges are removed
from the identity template, retaining isolated vertices. When
$b>1$ each component meets at least three marked half-edges.
Indeed it meets at least one by connectivity. The difference
between its numbers of marked row and variable ends is three times
the difference between the two vertex counts, by cubicity. One
marked half-edge is impossible. With exactly two there is one
of each type, and they belong to two distinct marked edges by
connectivity. Transposing just these two assignments isolates
the component, a contradiction.

Thus $b\le 2m/3$ when $b>1$. Retain $b-1$ marked edges connecting
the components as a tree. Among the other marks choose an even
set of size $q$, the largest even integer at most $m-b+1$.
We have
$$
                         q\ge m/3-1.
$$
Deleting just those $q$ edges leaves a connected graph.
All remaining marks are fixed from now on.

Choose a uniform perfect matching on the $q$ selected indices
and perform its transpositions. The cycle space of the rewired
graph projects onto $\mathbb F_2^{q/2}$ by counting the combined
parity of the two switched edges for each pair of indices.
Indeed, for each pair one of its edges and a path in the connected
remainder give a cycle with precisely its unit vector.

## Exposure of a short cycle

Subdivide each selected **original** edge by a new vertex bearing
its index. Call this fixed graph $H$. It has maximum degree three
and every selected vertex has degree two. Add the uniform matching
between selected vertices to give $H^+$. Every vertex still has
degree at most three, even with parallel edges in the template.

An unselected edge of the rewired graph is still present in $H$.
A switched edge of the pair $i,j$ maps in $H^+$ to
$$
                      r_i,\ i,\ j,\ v_j
$$
or the corresponding path with $i,j$ exchanged. Thus the parity
projection above is exactly the projection to the matching edges
in $H^+$. For **every** matching, the face walks give a spanning
set for those $q/2$ coordinates of total length at most $12N$
in $H^+$. The choice of face walks may depend on the matching.

Let $Z_L$ count the simple cycles of length at most $L$ in $H^+$
that use a matching edge. For $q\ge4L+2$,
$$
                           \mathbb E Z_L=O(3^L).                  \tag{2}
$$
To see this, choose a selected vertex $i$ and describe a walk of
length at most $L-1$ from $i$ by local port numbers. There are
at most $\sum_{j=0}^{L-1}3^j$ instruction strings. At a selected
vertex reserve the third port for the matching, so the numbering
itself reveals no partner. Expose only the matching edges actually
traversed by the instructions. Seek a simple path ending at a
different selected vertex $j$ whose closing edge is the matching
edge $ji$, unused on the path. If either end has already been
exposed, such a closing edge is impossible. Otherwise, conditional
on the exposures the remaining matching is uniform, so the
probability of the closing edge is at most
$1/(q-2L-1)$. Every counted cycle is seen by omitting one of its
matching edges. Summing the bound over the $q$ starting vertices
and the instruction strings gives (2).

A closed walk of length at most $L$ is, modulo two, a sum of
simple cycles of length at most $L$. This includes digons on
parallel edges. Hence all the short face images together have
projected rank at most $Z_L$. There are at most $12N/L$ longer
images. Taking expectations gives
$$
                         q/2\le O(3^L)+12N/L .
$$
For large $q$ take $L=\lfloor \tfrac12\log_3 q\rfloor$. It follows
that $q\log q=O(N)$, proving (1). Bounded $q$ gives bounded $m$
directly. The conclusion is uniform over all sizes and fixed
templates.
