# Removing all unmarked gaps from the two full orders

Start with the [two full orders in the modular mother](two-full-orders-and-three-involutions-in-the-modular-mother.md).
Here $P$ and $Q=PX$ are full cycles on $4g$ gaps, $X$ is a perfect
matching and products of permutations act rightmost first. The count
$T_g$ forgets the marks. We give a reversible reduction of the
**marked** test. All the removed choices are ordered trees, with an
exact multiplicity when a marked gap is distinguished.

## Test on the marked gaps alone

Take $2g+1\le m\le4g$ and set $t=m-2g$. Use two full cycles
$\alpha,\beta$ on $m$ gaps. Each gap contains a nonempty ordered
list of marks. There are $g$ red and $g$ blue pairs, each colour
separately noncrossing in both orders, with unchanged lists inside
the gaps. The pairs give edges of a forest $F$ on the gaps. Require
$$
       \gamma=\alpha^{-1}\beta\quad\text{to have exactly }t
          \text{ cycles, all of length at least two}.              \tag{1}
$$
The forest has $t$ components. Use one group symbol per component,
writing $h_i$ for the symbol at gap $i$. Pin one symbol to the
identity. For each $\gamma$-cycle $C$ impose the single relation
$$
                  \prod_{i\in C} h_i^{-1}h_{\beta i}=1,            \tag{2}
$$
in forward order around $C$. The test asks whether these relations
force all symbols to the identity in every group.

Write $D_g$ for the number of passing records summed over $m$, up to
simultaneous naming of the gaps. Then
$$
             D_g\le 2^{16g}T_g,\qquad T_g\le 2^{6g}D_g.           \tag{3}
$$
In particular this is another equivalent lower-bound target. Its
only potentially superexponential choice is a bijection of the
components of two copies of the forest.

## The unmarked columns

In the original orders the equation for an $X$ pair $i,j$ is
$$
                     h_i^{-1}h_{Qi}\,h_j^{-1}h_{Qj}=1.
$$
All these equations and the mark equalities are unchanged by
multiplying every $h_i$ on the left by the same element. Thus we can
pin a **marked** gap. Before identifying any symbols use the binary
matrix on the other $4g-1$ gaps, with $2g$ pair rows and $2g$ mark
equalities. A pass forces full column rank by testing the group of
order two. The sum of the pair rows is zero, since every gap occurs
once negatively and once positively. This accounts for the whole
one-dimensional space of row dependencies. In particular all mark
equalities are independent, giving the forest on the marked gaps.

Form a graph $J$ with one vertex per pair row. Each unmarked gap $w$
gives an edge between the row containing $w$ as a start and the row
containing $Q^{-1}w$ as a start. The column of $w$ has no entry on
the mark rows and is exactly the binary incidence column of this
edge. A loop would give a zero column. A cycle, including two parallel
edges, would give a zero sum of columns. Full **column** rank
therefore makes $J$ a forest. This also guarantees that after
contracting any subset of its edges every remaining edge still has
distinct ends.

There are $2g$ vertices and $4g-m$ edges in $J$, so it too has
$t=m-2g$ components. In particular $m\ge2g+1$.

## Elimination without commutations

Think of a pair row as a cyclic list of negative and positive
occurrences in alternation. Each gap occurs once with each sign in
the whole set of lists. At a negative occurrence of $i$ the next
positive occurrence is $Qi$ and the preceding one is $Pi$.

Eliminate any unmarked $w$ by rotating its two distinct lists to
$h_w^{-1}U$ and $h_w V$. The two equations say exactly $h_w=U$
and $UV=1$. Thus we splice the lists at the two occurrences, erasing
both. The result still alternates. Every solution on the remaining
symbols extends uniquely, in every group. The preceding and following
positive neighbours of negative occurrences give precisely the two
old permutations with $w$ skipped. Indeed the negative occurrence
just before the positive $w$ now sees the old successor of the
negative $w$ as its following positive neighbour. The rule with
preceding and following exchanged works identically. This is a
literal word operation, before cancellations or mark identifications.

Eliminating all unmarked gaps leaves the first-return orders
$\alpha=P|_U,\ \beta=Q|_U$ on the set $U$ of marked gaps, where
the vertical bar means skip all other gaps. From negative $i$ the
next negative in its list is $\alpha^{-1}\beta i$. This proves (2).
A tree of $v$ pair rows in $J$ starts with $2v$ negative occurrences
and loses $v-1$, leaving a cycle of length $v+1\ge2$. Thus no fixed
point is possible. The forest $F$ and its within-gap orders have not
changed.

## Exact inverse

For a cycle $C$ of length $\ell$ choose any starting gap and write
its alternating cyclic list in (2) with separate occurrences. Use a
tree with $2\ell$ external ends and $\ell-1$ internal vertices of
degree four, with a cyclic order at each internal vertex. Root it at
one external end. Equivalently use an ordered ternary tree with
$\ell-1$ internal vertices, putting the root end back above its
first vertex.

Think of each internal vertex as a cyclic list of four ports.
Splicing these lists along the internal edges, deleting the two
ports of each such edge, gives the cyclic order of the external
ends. It is independent of the order of splicing. To see this,
follow a successor in its local list and, whenever it is an internal
port, cross that edge and again take the successor. Contracting an
edge preserves this rule on surviving ports, and contracting a tree
leaves just one list.

Give the root port negative sign and alternate signs around every
vertex, with opposite signs on the two ports of each internal edge.
The tree gives exactly one such assignment. The external signs
alternate since each splice preserves alternation. Place the list
(2) around the external ends, starting at the root with the chosen
negative occurrence. Give the two ports of each internal edge one
fresh unmarked gap name. Do this independently on all cycles.

Pair the two negative ports at every vertex to define $X$. For a
negative port define $P$ and $Q$ by its preceding and following
positive neighbours, respectively. Every name occurs exactly once
with each sign, so these are permutations, and $Q=PX$ since opposite
negative ports exchange the two neighbours. Contraction restores
$\alpha,\beta$. At every contraction the deleted name has its two
signs on distinct current vertices, so it is fixed by neither current
permutation. Skipping it preserves both cycle counts. Thus both
expanded orders are full. There are
$\sum_C (|C|-1)=m-t=2g$ pair rows and $4g$ gaps. No marks were added,
so noncrossing holds in both orders, and the group test is unchanged.

Conversely each successful expansion gives exactly the trees just
described, using the pair rows with their signed cyclic lists and
the forest $J$. Its internal edge names are immaterial. For fixed
named marked data, modulo renaming unmarked gaps, the number of
expansions is therefore
$$
             \prod_{C}
             \frac{1}{2|C|-1}\binom{3|C|-3}{|C|-1}.              \tag{4}
$$
Indeed the ordered ternary trees with $v$ internal vertices have
series $L=1+xL^3$, so the coefficient is
$\binom{3v}{v}/(2v+1)$ by coefficient inversion. There is no
choice of initial occurrence in (4) since we fixed it on each
cycle. The same formula holds up to isomorphism if one marked gap
is distinguished, as its full return order then fixes every name.

## Counting the registrations

The product (4) is at most $2^{3\sum_C(|C|-1)}=2^{6g}$. Each
original matching counted in $T_g$ has at least one passing
decoration and hence comes from some compressed record. This gives
the second inequality in (3) even when the compressed data have
automorphisms. Conversely, for one representative of an original
matching, distributing $4g$ marks among $4g$ ordered gaps costs at
most $2^{8g}$, specifying their colours costs at most $2^{4g}$, and
the two noncrossing pairings in $P$ cost at most $2^{4g}$ together.
Every passing compressed record is recovered from such a decoration
of some matching, proving the first inequality.

Finally display the two orders separately, each with all its marks
and noncrossing pairs. Each display costs $2^{O(g)}$ choices by the
same count. The missing identification is an isomorphism of their
forests preserving colours and the order of marks inside every gap.
After matching their $t$ components in at most $t!$ ways, the image
of one gap per component determines the rest by propagation through
the ordered incidences. This costs at most the product of the component
sizes, hence at most $2^m$. In particular $t=O(g/\log(g+2))$ permits
only exponentially many records.

[Splicing, exact inverse and signed-word checks](verify_modular_gap_compression.py)
