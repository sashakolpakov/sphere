# Balanced disk charts avoid quadratic initial chord weight

This is a local carrier-coordinate observation. It does not put all
identity chords on a simultaneous surface carrier in the sphere, or
transport them through a shared-turn exchange.

## A canonical balanced triangulation of a row disk

Let a parameter wall disk have q ordered boundary sides, a chosen root
side and orientation. It need not inherit the fan triangulation of the
tetrahedral edge star. Triangulate the abstract q-gon as follows: choose
the triangle with the root side and the middle opposite boundary vertex;
recurse on the two remaining boundary intervals. Its dual tree has depth
O(log(q+1)) and diameter O(log(q+1)). There are q-2 triangles for q>=3.
Digon end cases have a bounded separate chart.

Map the disk to a convex polygon, retaining the cyclic order of all arc
ports. A supplied noncrossing chord matching has simultaneous straight
representatives. Perturb ports in their prescribed boundary collars when
needed, so a chord avoids triangulation vertices and is not a diagonal.
A straight chord crosses each convex triangle at most once, and its
triangle sequence is a simple path in the dual tree. Hence it meets only
O(log(q+1)) chart triangles.

For h identity chords the total initial coordinate incidence is therefore

    O(h log(q+1)).

Unlike a fan from one interior point, this is not quadratic in q when
h is proportional to q. The balanced chart is determined by the boundary
order and the root; its internal diagonals need not be geometric edges
of the sphere. It is legitimate as auxiliary carrier data ONLY when its
embedding and gluing are specified by the supplied parameter disk.

## Consequence for the present uncompressed wall family

Each initial fused-wall circle has length at most 2g+O(1), and there
are O(m) walls. Their total lengths and chord counts are O(m log(g+1))
on the harmonic family. The sum of the displayed local coordinate
incidences is consequently

    O(m (log(g+1))^2).

The raw disk charts still have O(m log g) triangles at this stage.
This estimate only supplies a feasible INITIAL weight for a future
compressed carrier. It does not assert O(m log log g) final slots.

Selecting one root flag per wall takes a bounded local mark when the
initial/end chart supplies that flag. Even if a separate choice among
q boundary locations is needed, its logarithmic cost is bounded by
sum_walls O(log(2+q)), hence O(m log log(g+4)) by the total-length bound.

## Punctures and gluing are separate obligations

For a proposed rim push, a point in a complementary region of the chord
disk can be chosen and punctured. A containing chart triangle and a rank
among its parallel arcs would require only O(log(q+h+2)) bits. But the
actual punctured-disk-to-rim map and all blue-vertex joining arcs still
need a SIMULTANEOUS surface realization. Other-bin pass-through arcs can
obstruct independent joins on a punctured vertex sphere.

Similarly, bounded local counts do not record an unspecified permutation
at a many-page blue edge. A future carrier must give actual surface
edge maps and canonical normal-arc matching before the integer-enrichment
forgetful estimate can be applied. No such gluing or transport result
is inferred from this balanced triangulation lemma.

## Independent receipts review

The root-side/middle-vertex recursion has the claimed balanced dual
tree: each child polygon has at most half the remaining boundary
interval, up to a constant. A normal representative of a chord crosses
exactly the diagonals separating its endpoint ports, hence follows the
unique dual path. The disjoint family can be normalized simultaneously
without changing endpoint pairings. Three nonnegative arc-type counts
per triangle and the prescribed boundary-port order then determine the
disk arc system; adjacent triangles use the order-preserving matching.

Receipts independently obtained the same O(h log(q+1)) bound and checked
the wall-length estimate: a partial visit contributes one sector, a full
visit contributes two to the total chronological wall inventory, and
there are at most g visits. Thus the stated O(m log-squared g) initial
weight follows from the already proved harmonic traffic bound.

This review also retains both scope restrictions. Separate disk charts
do not supply a simultaneous global surface carrier. A many-page stack
can require pagewise av/vc interval concatenations, which are not
automatically one global av block followed by one global vc block in a
single helper triangle. Its actual page order or an equivalent priced
interval transport must be specified before using normal-coordinate
weights as a complete final decoration.
