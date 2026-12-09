# Minimal tree-branched balls and the erased global chronology

This is a precise test of a proposed multibranch shortcut. The sphere
certificate is automatic for a factorial source, and its inactive sheet
pieces can genuinely be discarded at linear cost. The resulting ordinary
marked ball, however, forgets a factorial amount of source information.
The statement concerns this particular compression, not arbitrary sphere
triangulations or all encodings of a covering projection.

## A factorial source consisting entirely of balls

Fix a tree T with d vertices and d−1 edges. Regard its vertices as sheet
names. Let a disk D have d−1 ordered interior branch values and fixed
nonintersecting access cuts from a boundary base point, in that order.
Assign each tree edge to one branch value bijectively. The corresponding
meridian acts by the transposition of that edge's two endpoints.

The resulting connected simple degree-d branched cover S→D is a disk.
One direct construction cuts open D along the access cuts, takes d sheet
copies, and performs the transposition gluings. After suppressing the
unramified slit detours, it is the oriented ribbon thickening of T: one
disk per sheet and one band per tree edge. Attaching these bands in any
order always joins two different components of the partially installed
forest, so the final surface is a disk. This also proves the boundary is
one component without relying only on Euler characteristic.

Taking the product with I gives a branched cover of D×I whose domain is
the ball S×I. Its branch set downstairs is a trivial (d−1)-string tangle.
Doubling the ball gives S³. Thus every one of the (d−1)! assignments has
an actual sphere certificate. There is no hidden sphere-selection event.

Two such covers over the same ordered branch chart are equivalent exactly
when their transposition tuples are simultaneously conjugate. A conjugacy
must carry the transposition graph T to itself. Consequently there are

    (d−1)! / |Aut(T)|

distinct cover records. The action on edge orders is free for d≥3: an
automorphism fixing every edge fixes the endpoints at any vertex of degree
at least two and then propagates across T. A tree of maximum degree three
has |Aut(T)|≤d·6^d, by fixing one image vertex and recording the permutations
of incident directions. In particular one fixed balanced binary shape
already supplies exp(d log d−O(d)) inequivalent cover records.

The boundary cover alone does not supply their order: every connected
oriented degree-d cover of a circle is equivalent to the same circle
cover. The ordered interior branch chart is essential to this count.

## Exactly what the compressed ribbon ball retains

At a sheet vertex v, retain the linear order in which its incident edges
occur in the branch sequence. Equivalently, retain its cyclic ribbon order
and the corner containing the old exterior boundary interval. The ribbon
disk, its tree, these exterior corners, and one root determine the reduced
upstairs product chart.

This chart has O(d) cells. Use a polygonal vertex disk with one band port
per incident edge, subdivide each edge band at its ramification midpoint,
and take the product with I. The ramification intervals are the products
of these midpoints. Vertex disks, bands, exterior corners, ramification
intervals and a root require only finitely many roles. A fixed prism
subdivision produces O(d) tetrahedra. This is an actual ball mesh; no
reference arc carrying the downstairs total order is included.

The following exact combinatorial statement identifies its fibres.

**Tree chronology lemma.** Two total orders of E(T) induce the same local
linear orders at every vertex if and only if one is obtained from the other
by successive exchanges of adjacent, disjoint tree edges. Moreover, every
independent choice of a linear order at each vertex is induced by at least
one total edge order. Hence the number of named local records is exactly

    product over v of deg(v)!.

For the first assertion, the local comparisons generate a partial order.
Its linear extensions are connected by swapping adjacent incomparable
elements: move the first element of the desired extension to the front,
then continue inductively. An incomparable pair cannot share a vertex,
since such edges were locally compared. Conversely a swap of disjoint
edges changes no local order.

For existence, orient the line graph of T according to the chosen local
orders. A shortest directed cycle would be chordless, since a chord in
either direction produces a shorter directed cycle. Every chordless cycle
in the line graph of a tree is a triangle whose three edges share a tree
vertex. Such a triangle cannot be directed cyclically in a local linear
order. The orientation is therefore acyclic and has a linear extension.

For maximum degree three the displayed product is at most 6^d. Therefore
one reduced marked product ball is the image of at least

    (d−1)! / (6^d |Aut(T)|) = exp(d log d−O(d))

inequivalent ordered cover records. The same loss persists after doubling
with the reduced roles retained. This is an explicit factorial fibre of
the proposed inexpensive compression, not merely a missing decoder.

The exchanges in the lemma are also literal commuting transpositions.
Thus the complete boundary return permutation cannot distinguish these
histories either. Keeping the upstairs ribbon structure and the final
return is insufficient to recover global branch chronology.

There is also an exact fixed-base limitation. Suppose the d−1 branch
values are grouped into r named values, and each grouped monodromy is a
product of disjoint transpositions. In the tree model this amounts to a
proper r-edge-colouring of T. For fixed r there are at most (4r)^d rooted
unlabelled records: choose a plane rooted tree as an upper code and then
one of r colours for each edge. The permutations are recovered by swapping
the endpoints of every edge of each colour. Thus merging many disjoint
branch events into finitely many base values is legitimate geometrically,
but erases the factorial chronology already at the monodromy level. This
is scoped to a tree transposition graph; extra edges or nontransposition
local monodromy are not covered.

## Consequence for a positive construction

The source has the desired factorial entropy and an unconditional sphere
certificate. To use it for a lower bound, a replacement must retain more
than the reduced ramified ribbon tree: it must carry the total order across
disjoint branch bands, or another invariant separating a factorial subset
of those interleavings. A finite list of independent local choices at the
tree vertices does not do this. The count does not rule out a cheap global
carrier, shared registration across several such covers, or a different
nonlocal invariant.

This differs from the [tree-band order construction](tree-band-orders-and-seifert-forms.md),
whose recovered data are the local signed orders themselves. Here the
additional factorial source resides in global interleavings that commute
locally. It is consistent with the existing [two-forest routing criterion](two-forest-sphere-count.md):
an additional global ordered rail creates a second registration problem,
which cannot be removed by discarding the inactive sheets alone.

The small independent verifier below checks the exact local-record count,
commuting-swap classes and one-cycle boundary return on a seven-sheet
binary tree. It tests the all-size combinatorial proof, not a sphere census.

Verifier: [verify_tree_branch_chronology.py](verify_tree_branch_chronology.py).
