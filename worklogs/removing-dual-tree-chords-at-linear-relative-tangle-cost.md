# Restoring a dual spanning tree of a chord matching in an annulus

Let D be a matching of 2l stations on a circular port. Its disk and l
oriented bands have genus h. Cap their boundary circles and use the
resulting one-vertex cellular bouquet on the closed surface. Pick a
spanning tree of the dual graph and erase precisely the primal edges
it crosses. Write D0 for the resulting submatching, in the induced
cyclic order. Write b for the minimum registered ball tangle size,
allowing knotted proper strands, with the rim and all stations charged.
Then, with absolute constants,

    |D0| = 2h,       b(D) is comparable to l + b(D0)       (l >= 1).

Here b(empty) can be taken to be the size of a fixed ball. Each dual
tree edge merges two distinct faces if removed before its contraction
in the dual tree. The remaining bouquet has one face in the same
closed surface. Its complementary characteristic disk contains the
erased arcs as disjoint proper arcs after trimming the vertex disk.
Their feet lie on the surviving vertex-rim intervals between the core
bands. The circular order of these feet on the *face* boundary can
differ from their order on the *vertex* boundary.

From any tangle ball for D0, cap the terminal sphere and add an
oriented vertex disk and 2h bands following the strands. This gives
an embedded surface S0 with one boundary circle K. Its existing
triangulated neighbourhood costs O(b(D0)+h), including a choice of
framing for the bands. Subdivide the vertex-disk intervals to mark
the omitted feet, in their original order within each interval.
The order along K is the order on the boundary of the face disk of
the core, up to simultaneous reversal. This is determined by the
ribbon chart and is independent of how the tangle is knotted.

Attach a thin annular collar extending S0 outward across K in the
ambient sphere. Transfer the trimmed missing arcs to that annulus:
in the abstract complementary disk choose a tiny open disk in a
region cut out by the arcs and remove it. Choose this region incident
to a boundary gap disjoint from the feet. A seam from that gap to
the hole misses every arc. After cutting along the seam, the missing
arcs form a noncrossing diagram in a parameter disk. This procedure
uses only an annulus in the ambient sphere, even if K is knotted.
Place each restored chord along its arc and each core chord along its
band, ending at distinct stations on the original vertex disk.

The annulus has a product collar on one side. Cut at the seam and
use the two disk charts on opposite ends of a prism. Match their
boundary subdivision and triangulate the prism by coning its boundary
from an interior point. This changes the old chart to the noncrossing
diagram using O(b(D0)+l) tetrahedra and allows the seam to be glued
again. A second prism can change back to the exterior chart. Each
arc ends on the specified old rim gap, where a thin collar of the
vertex disk registers the ordered stations. Drill a ball about the
vertex disk and trim the strands. Its exterior is a ball in the
ambient S³ and carries the matching D with the claimed cost. The
reverse bound follows by forgetting tree strands and coarsening the
port by a collar. Each distinct original station already costs a
bounded fraction of a tetrahedron by the total incidence count.

In particular a partition into two pages can first discard a dual
tree on each page independently. The [mirror-bridge extension](mirror-bridge-modular-subgroups-and-registered-tangle-cost.md)
then costs, up to absolute factors, the total number of stations plus
the two actual core tangle costs. This prices all the erased chords
in a single operation, without a filling disk for K. The remaining
maximal-genus cores can still carry factorially many cyclic orders.
