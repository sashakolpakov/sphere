# A single walk group in the three-layer action

For the [square systems](square-relations-in-the-seven-word-mother.md)
the first group test alone suffices for a lower bound. Keep the local
rotation conditions and drop the entire group on square letters.
There is also no need for complete incidence, a partition of the
stations or the equation fixing the number of squares.

More generally use a connected bipartite multigraph with specified
left and right classes. Give it nonempty cyclic walks of total
length $m$, using every edge. Walks are taken up to cyclic shift and
reversal. Give each edge a cyclic order of its occurrences, using
the same order at both ends. Parallel edges and repeated occurrences
are allowed. At a vertex make the following graph.

* Its vertices are the incident edge ends. Each turn of a walk at
  the original vertex joins the two involved ends.
* The cyclic order at an end is the prescribed order of occurrences.
  Require this local graph to be connected and plane. With $R$ the
  rotation and $J$ the involution reversing the turns, the check is
  transitivity and $c(R)+c(J)+c(RJ)=d+2$ on its $d$ slots.

Read each edge from left to right as its group letter, and in reverse
as the inverse. Pin any spanning tree to one and impose the products
of the walks. Let $B_m$ count systems with trivial resulting group,
up to renaming, retaining the orders and the two vertex classes. Then
$$
                              B_m\le48 S_{2m}.                 \tag{1}
$$
Thus the target is to make $\log(1+B_m)/m$ unbounded. The cost is
the total length including tree letters.

## The mother and the three blocks

Compose permutations rightmost first, and multiply arrow labels in
traversal order. Use the [two-conjugator mother](two-conjugators-of-one-permutation-in-the-mother.md)
$$
 \Lambda=\langle h,L,U\mid LhL^{-1}=UhU^{-1}\rangle,
 \qquad T=U^{-1}L .
$$
The relation is $[h,T]=1$. The returns are $h,L,U,C$ with
$C=UhU^{-1}h^{-1}$. Let $t,p,q$ be any jointly transitive permutations
of $m$ slots. On three blocks let $h$ advance the block cyclically
while preserving the slot, and take
$$
               T=(t,t,t),\qquad U=(p,q,1),\qquad L=UT .
$$
This action is transitive. Its point stabilizer modulo all based
first returns is isomorphic to the corresponding quotient for the
free mother $F(t,p,q)$ and six words
$$
                    t,\ p,\ q,\ pt,\ qt,\ qp^{-1}.              \tag{2}
$$

Indeed, label arrows in an arbitrary group with identity products on
defining relations and returns. Use the $h$ returns to set all $h$
labels to one. The $T$ labels now agree on all blocks. The fixed
$U$ arrows in the third block have label one. The $L$ products there
are exactly the $t$ products. On the first two blocks the $U,L$
products give $p,q,pt,qt$. The three readings of $C$ give $p$,
$qp^{-1}$ and $q^{-1}$, including their labels. All remaining changes
of coordinates use the same factor in the three copies of each slot.
These operations are reversible, and give the isomorphism by the
[based arrow criterion](dual-equations-for-the-commuting-registers.md#based-arrow-labels).

There is a direct count for (2). Use matchings $1,t^{-1},p,q$
from one shore to the other. The six two-colour returns give (2)
up to cyclic shift and inversion, after identifying the identity
matching. The [four-colour transfer](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations)
therefore costs $2m$ tetrahedra. At most 24 choices of colours and
two choices of shore are lost on forgetting this data. After those
choices the permutations are recovered up to simultaneous renaming.
The third block was used to calculate the group and does not enter
this cost.

## Elimination on two rotation pairs

Suppose $(t,p)$ and $(t,q)$ are plane in the product convention,
allowing several orbits. Make a graph $\Delta$ as follows.

* Left vertices are joint orbits of $t,p$ and right vertices are
  joint orbits of $t,q$.
* Each $t$ cycle is an edge between its two containing orbits.
  Write $x_i$ for its letter at slot $i$.

This graph is connected by joint transitivity. Pin a spanning tree
and take one relation per $qp^{-1}$ cycle $D$,
$$
            \prod_{i\in D}^{\longrightarrow} x_i^{-1} x_{p^{-1}i}=1 .
                                                                  \tag{3}
$$
These are closed walks starting on the right. The presentation is
exactly the return quotient for (2).

For the proof write the arrow labels on $t,p$ as
$f_i^{-1}f_{ti}, f_i^{-1}f_{pi}$ and on $t,q$ as
$g_i^{-1}g_{ti}, g_i^{-1}g_{qi}$. These potentials exist by the
[plane pair calculation](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
on each joint orbit. Explicitly, first choose potentials separately
on each cycle using the pure products. Their discrepancies are
labels on the cycle incidence graph. The mixed products are its
face products. After fixing a spanning tree the remaining edges
form a dual tree by the rotation count, and its leaves force the
discrepancies to be trivial.

The common $t$ labels make $x_i=f_i g_i^{-1}$ constant on each
$t$ cycle. Potential choices on an orbit multiply $x_i$ on the
left or right by the corresponding vertex factor or its inverse,
giving exactly the tree normalization. Set $f_i=1$ by slot changes
of coordinates. Then $g_i=x_i^{-1}$ and the $qp^{-1}$ product has
successive factors $x_{p^{-1}i}x_{qp^{-1}i}^{-1}$. A cyclic shift
gives (3). Conversely set $f_i=1,g_i=x_i^{-1}$ from any such
assignment. This recovers all labels modulo the same choices of
coordinates. Equivalently one can keep one vertex factor fixed
throughout to use based changes. No abelianization is involved.


## The two matchings

Take one slot per occurrence in the bipartite walks. Let $t$ rotate
the occurrences at each edge. Pair consecutive occurrences through
left turns by $p$ and through right turns by $q$. Both permutations
are fixed-point-free involutions. The two plane pair hypotheses
and the identification of the vertices of $\Delta$ follow exactly
from the local tests. The joint action is transitive by connectivity.

Each alternating component of $p,q$ is a single input walk. This
includes the double edge for a walk of length two. The two $qp^{-1}$
cycles on the component give the two opposite readings of its word in
(3), so just one is needed. Conversely the orbits recover the vertices,
the $t$ cycles recover the edges with orders, and the alternating
components recover the walks with their turns. This proves (1).

In particular in the previous square system put stations on the left
and colours on the right. Reverse all orders at stations of type $J$
before copying them to their colour ends. This simultaneously gives
the required colour rotations and reverses whole station rotations,
preserving their cycle counts. A square gives
$$
 x_{ic}^{-1} x_{ic'} x_{jc'}^{-1} x_{jc}=1
 \quad\Longleftrightarrow\quad
 x_{ic}x_{jc}^{-1}=x_{ic'}x_{jc'}^{-1}.
$$
Use $x_{ic}=V_{i,c}^{-1}$ on $I$ and $x_{jc}=V_{j,c}$ on $J$.
The result is exactly the first test there. For $E$ squares this
gives $8E$ tetrahedra. If the distinction of $I$ and $J$ is retained
in counting, allow two choices per connected component of the graph
on stations joined by squares. In the original full system this graph
is connected by any colour test, so the bound is $96 S_{8E}$.
The second presentation was needed for the previous choice of
permutations. This argument constructs a different action.

## Arbitrary words and triangles

Allow an arbitrary connected graph, including loops. For each edge
use opposite cyclic orders at its two ends. For group products orient
each edge arbitrarily. This orientation is a convention and is
forgotten in counting. Subdivide every edge once. The old vertices
are on the left, subdivision vertices on the right. Each old incidence
becomes its own edge with its prescribed order at both ends. At a
new vertex the two opposite orders make the graph of parallel edges
plane. At an old vertex the local graph is unchanged. The new walk
group is the old one, by setting one half of each edge to one and then
pinning the original tree. The left and right classes recover the
original graph and words including the orders, even for old vertices
of degree two. Thus total length $M$ costs $4M$ tetrahedra with
multiplicity at most 48. In particular triangular relations cost
12 tetrahedra each.

For an example on one vertex take the positive words $a^2 b$ and
$a^3 b^2$. Number occurrences of each letter separately from zero,
reading the two words in that order. Use the orders
$(0,2,4,1,3)$ on $a$ and $(0,2,1)$ on $b$ at the outgoing ends.
The incoming ends have the reverse orders. The local graph is
connected and plane. Neither word by itself has length one.
Together they give $b=a^{-2}$ and then $a^{-1}=1$.

The [checker](verify_single_group_walks.py) constructs the permutations,
reads both original sets of based returns and eliminates both
presentations on this example and a square system. It also checks a
cyclic group of order three and a rank-two abelian example at the
level of Smith factors. The group calculation applies to every size.
The remaining counting task is to construct a family with unbounded
logarithmic rate per occurrence.
