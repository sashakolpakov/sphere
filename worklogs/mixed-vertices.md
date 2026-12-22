# Mixed vertices in the reduced cubic registration

Use the [minimum crossing rank reduction](minimum-prefix-rank.md)
for $p=b>0$ and $\operatorname{rank}X=p/2$. Assume $u,w$ each have
one fixed point. Thus $k=3p+1$. There are $m$ moved names and
$a=m-p$ nonsingleton cycles of $P$. On the $2m$ reduced slots,
$F$ has $p+1$ cycles. The matching $J$ pairs opposite signs,
$JAJ=A^{-1}$, and $F,J$ give a connected plane pair.

Write $\mathcal D$ for the graph with $F$ cycles as vertices
and $J$ pairs as edges. A vertex is mixed if it contains slots
of both signs and pure otherwise. Let $d$ count mixed vertices,
$R$ count edges with two pure ends and $\beta$ be the cycle rank
of the subgraph induced on all pure vertices. A pass satisfies
$$
                 \boxed{R+\beta\ \le\ p-a+d.}                       \tag{1}
$$
At given parameters the number of named passing actions is at most
$$
                     C^p d!\,R! .                                   \tag{2}
$$
In particular the bound is exponential if
$d+p-a=O(p/\log(2p))$. When $P$ has only pairs and singletons
we have $p=a$ and at most $d$ edges miss the mixed vertices.
For one mixed vertex at most one edge misses it, regardless of
its degree or the number of loops there.

## Signed sums on the $FJ$ cycles

Call the $a+1$ cycles of $FJ$ faces. In the inverse of the
reduction each face is expanded to a tree of signed vertices,
trivalent except for two degree-one vertices globally, one
of each sign. An edge of a tree uses one slot of each sign.
Consequently the sum of the signs on a face is congruent
modulo three to the signed count of degree-one vertices in
its tree.

The two degree-one vertices are on **different** trees. Otherwise
give every retained edge value one over $\mathbb F_3$, with
positive incidence at the positive end and negative at the
other. The zero signed sums on the trees allow completion by
values on their internal edges to make a flow, by successively
balancing at leaves. This is a nonzero switched flow constant
on each $P$ cycle, impossible by the
[switched rank argument](minimum-prefix-rank.md#three-plane-pairs-after-the-switch),
valid over this field as well.

The two exceptional faces therefore have nonzero sign sums
modulo three. Each other face has a zero sum modulo three
and two consecutive slots of equal sign. For the latter assertion,
a tree with just one trivalent vertex has three equal signs.
In a larger tree a leaf of the tree of trivalent vertices has
two external slots of the same sign consecutive in the contour.
Count adjacencies cyclically, including a slot adjacent to itself
on a face of length one. A cyclic sign word has sign sum equal
to the number of consecutive $++$ minus the number of consecutive
$--$, since the directed sign changes occur equally often in both
directions. Thus every ordinary face has at least two equal-sign
adjacencies. Every exceptional face has at least one.

On a face step $x\mapsto FJx$ equality of signs means that
$Jx\mapsto FJx$ changes sign at an $F$ vertex. This requires a
mixed vertex. Hence every face visits a mixed vertex, and
$d\ge1$.

## A graph of segments

Let $L$ be the number of edges between mixed vertices, including
loops. Make a bipartite graph $H$ with the faces on one side.
The other side has one node per component of the pure subgraph
and one separate node for each of the $L$ edges. Split the face
walks at every visit to a mixed vertex. A segment starts with a
slot at a mixed vertex and includes all subsequent face slots
up to but excluding the next one at a mixed vertex. It traverses
either a single edge with both ends mixed or a sequence of
edges through a single pure component. Put one edge of $H$
from its face to the corresponding node.

This graph is connected. Two faces adjacent across an edge
of $\mathcal D$ are joined through its node if both ends are
mixed, and through the component of a pure end otherwise.
The face adjacency graph is connected since $FJ,J$ generate
the same orbits as $F,J$. Every node is used, as the pure
components all have an edge to a mixed vertex. Counting slots
at mixed vertices and then pure components gives
$$
 \begin{aligned}
    e(H)&=m+L-R,\\
    v(H)&=(a+1)+(p+1-d-R+\beta)+L,\\
    e(H)-v(H)+1&=d-1-\beta=:\ell .
 \end{aligned}                                                     \tag{3}
$$

Give each segment the sum of the signs on its slots. Within
a segment the signs alternate, since $J$ reverses sign and
each intermediate vertex is pure. Thus the sum is $0,1$ or
$-1$. At a node on the nonface side these sums add to zero.
Indeed for a pure component the two traversals of each edge
within it or from it to a mixed vertex occur in its segments,
with opposite signs at departure. For a direct edge between
mixed vertices there are just the two opposite traversals.

Retain the edges of $H$ with nonzero sums, discarding isolated
vertices. Write $z$ for the number of retained edges, $q$ for
the number of retained nonface nodes and $n$ for the number
of retained faces. Then $q\ge L$ and $z\ge2q$. Both exceptional
faces are retained, so the retained graph is nonempty. Its
cycle rank is at most $\ell$, hence
$$
                    n\ge z-q+1-\ell\ge L+1-\ell .                  \tag{4}
$$

An ordinary face retained here has degree at least **three**
in $H$. Indeed a degree-two ordinary face would have the two
sign repetitions precisely at its two visits to mixed vertices.
They must be one $++$ and one $--$ by its zero sum modulo
three. Each segment therefore has opposite signs at its first
and last slots and alternating signs throughout. Both segment
sums would be zero.

There are $a-1$ ordinary faces of degree at least two, and
the two exceptional faces of degree at least one. The preceding
paragraph adds a further $n-2$ to the degree sum. Thus
$$
             m+L-R\ge 2a+n-2\ge 2a+L-1-\ell ,
$$
giving (1) by (3).

## Registering the two copies of the vertices

Supply $(F,A)$ and a separate anonymous plane pair $(F,J)$.
Each costs $O(p)$ bits by the [plane reduction](minimum-prefix-rank.md#what-the-plane-data-determine).
Use fixed representatives of the two records. Give the signs,
the mixed vertices, and a marked origin at every vertex in both
records, chosen to correspond. This costs $O(p)$ bits since
the sum of the degrees is $2m$. Register the mixed vertices by
a bijection at cost $d!$. Registering a vertex identifies all
its slots by cyclic order and the origins.

In the anonymous plane pair take a vertex cover of the
pure subgraph, for instance all positive endpoints of the $R$
edges there. Mark these vertices and their images in the other
record and supply the correspondence. At most $O(p)$ bits and
$R!$ choices suffice. Every edge now has at least one registered
end.

Whenever both ends of an anonymous edge have been registered,
the actual two slots of that edge are known. The equation
$JAJ=A^{-1}$ specifies the actual slots of the entire matching
block, by moving along $A$ in opposite directions. For each
newly specified pair at least one of its actual endpoints is
registered. It therefore identifies the anonymous edge too,
and we can register the vertex at its other end. Iterate to
exhaustion.

If any vertex is unregistered, put binary value one there and
at every other unregistered vertex, zero elsewhere. The sum at
the ends of an edge is zero on a registered block. On any other
block each edge has exactly one registered end, so its sum
is one. This gives a nonconstant solution of the
[reduced group equations](minimum-prefix-rank.md#a-necessary-group-on-the-reduced-data)
over $\mathbb F_2$, after subtracting a common constant for the
pin. Thus the registration is complete. The exponential cost
of the tree expansions and naming the full cycle is absorbed
in (2).

In fact the same proof gives $C^p \tau!$ with $\tau$ the size
of any vertex cover of $\mathcal D$, using that cover for the
initial registration instead. The improvement in (1) is that
a small number of mixed vertices in the matching case guarantees
a small cover, without assuming any particular matching of the
other slots.

## A second bound from the leaves of the component tree

Use the [minimum crossing rank comparison](minimum-prefix-rank.md)
with $p=2h>0$ and $P$ containing only pairs and singletons.
In particular $m=2p$ moved names remain. The two projections at
the cycles of $F$ have rotations given by first returns of $F$
to the two shores and matchings given by the restrictions of
$A$. Write $G,H$ for these plane graphs, including all isolated
vertices on either side. They have the same $p+1$ vertices and
$p$ edges each. Their components form the two shores of a tree
with $p+1$ edges, one per common vertex. Let $\ell$ count leaves
of this tree.

Let $C_G,C_H$ count the **distinct unordered pairs of different
vertices** joined by edges of each projection. At given parameters
the number of named cubic group passes is at most
$$
                 K^p (C_G+C_H-p)! .                               \tag{5}
$$
In particular
$$
                   0\le C_G+C_H-p\le 2(\ell-2)
$$
so $\ell=O(p/\log(2p))$ gives an exponential bound. The proof
only requires binary rank and uses the
[parallel class argument](parallel-classes-in-the-four-list-count.md)
in the opposite registration, with $F,J$ supplied and $A$ unknown.

### A forest of projection classes

The relation $JA=AJ$ matches each edge of $G$ to one of $H$.
The $p$ binary rows on the vertices of $F$ are sums of the
endpoint vectors of the two corresponding projection edges,
where the endpoint vector of $xy$ is $e_x+e_y$. These are
exactly the additive [reduced group rows](minimum-prefix-rank.md#a-necessary-group-on-the-reduced-data)
before pinning. They are independent.

Use a vertex per distinct nonloop class on each side and a
single extra vertex standing for all loops on both sides.
Join the two classes of each matched pair of edges. The graph
is a forest. A cycle would sum its rows to zero since a loop
contributes the zero endpoint vector. Thus the number of
components missing the extra vertex is $C_G+C_H-p$.

### Recovering the two matchings

Supply the connected plane pair $F,J$ with signs. It remains
to recover the two restrictions of $A$. At each vertex on
each shore mark all loop slots and pair them by noncrossing
chords. Partition the other slots by the opposite vertex,
without identifying that vertex. These local partitions are
noncrossing. Indeed two interlacing classes at one vertex
would already violate planarity upon retaining two edges of
each class there. Within each class the cyclic orders at the
two ends are reverse, by restricting to its two vertices.
These are the [local order properties](all-parallel-classes.md#orders-visible-from-either-side)
of plane multigraphs. The marks and partitions cost $O(p)$ bits.

Knowing any one match of $A$ gives the corresponding match
on the other side by $J$. If a nonloop match is known it identifies
the two local classes and fixes the entire reversed bijection
between them. Thus all components touching the loop vertex
are recovered. Mark the slots used there.

On the remaining local classes draw one edge for each $J$ pair.
Each component of the previous forest lifts to **two** connected
components in this available graph. Indeed each nonloop class
has two local copies, and each matched pair of projection
edges connects these copies by a bijection. Over a tree these
bijections propagate from either choice at one vertex without
ambiguity. The lifted components must be paired. With
$r=C_G+C_H-p$, this costs at most
$(2r-1)!!\le 2^r r!$ choices, with cost one if $r=0$. In each
paired component specify the image of one distinguished slot.
The product of the sizes available is at most exponential.
The two propagation rules recover $A$ throughout, proving (5)
after the tree expansions and naming.

Finally a component of either projection on $n$ vertices
contributes $n-1$ to the sum of the two graphic ranks, which
is $p$. The excess of distinct nonloop edges over this rank
is zero for $n=1,2$, and at most $2(n-2)$ for $n\ge3$ by the
plane simple graph bound. The number $n$ is exactly the
degree of this component in the component tree. The sum of
$(n-2)_+$ over its vertices is $\ell-2$, as required.


[Checks of the segment graph, degree savings and both registrations](verify_mixed_vertices.py)
