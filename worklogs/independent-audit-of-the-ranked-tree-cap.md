# Independent audit of the ranked-tree cap

This checks the construction and counting in
[ranked-tree-ball-catalogue-and-sphere-growth.md](ranked-tree-ball-catalogue-and-sphere-growth.md).
It supplies no smaller-volume realization of the sparse-run family.

## The input cap has the required incidences

Draw the fixed ordered binary tree with its leaves in order along
one side of a disk. Take a thin plane regular neighbourhood of the
tree and open its boundary beside the root. The resulting contour
visits every internal vertex for the first time in preorder. At
each such first visit, place a rank station on the contour and join
it to the corresponding internal vertex within that vertex's
corner sector. These tethers are disjoint from each other and from
the tree away from their specified endpoints. No ordering on the
leaves is changed by this choice of corner sectors.

Continue the contour after its last internal rank station, through
the remaining part of the neighbourhood boundary, to an unused
rim gap beside the root. Each leaf-to-input stub crosses the
contour exactly once when it leaves the tree neighbourhood.
Choose pairwise disjoint small boxes at these d crossings and
lift the stub in each box. The two arcs then have no incidence.
The remaining contour pieces are subdivision edges of one rank
path, not additional rank stations. The internal tree and rank
path are disjoint, and all tether interiors are mutually disjoint.

There are O(d) drawn arcs, corners and crossing boxes. Triangulate
the planarized drawing and use a fixed-thickness prism mesh,
with one constant crossing template in each box. This has O(d)
tetrahedra before matching the prescribed port end. It does not
require a tetrahedral filling of a long sequence of changing
polygon triangulations.

The input sites already lie on a proper diameter of the port end
disk. The new cap diagram puts them on a boundary interval of its
drawing disk. Match these in the given order using the relative
half-disk prism collars in the disk-port convention. Their shared
diameter rectangle has the same ordered site edges on both
sides. Coning the prescribed boundaries of its two half-prisms
costs O(d + size of the input end). This is a relative mesh
construction; no free permutation of the input sites is used.

## Joining to the output rank stations

The opened contour exits through an unused input rim gap. A
simple spanning arc in the port's lateral annulus joins that gap
to the output rim with O(n) chart length. It meets no strand
endpoint. Add a narrow relative collar carrying this arc and
join its output end to the unused side of the output diameter.
Follow that diameter through the output sites in order. These
sites are exactly the last d rank stations. The leaf tethers are
the input stubs followed by the original port strands, so they
end at ranks d-1+pi(i), as required.

The port is a ball in the disk convention. Attaching the input
cap along its entire end disk gives a ball; relative refinements
and the thin lateral collar preserve this topology. All added
mesh sizes sum to O(n+d). The fixed internal preorder is a
min-heap order, since an internal ancestor has a smaller preorder
rank and every leaf rank exceeds every internal rank.

## The ambiguity is exponential, without a label factorial

The fixed palette distinguishes the tree root, left and right
incidences, the oriented rank path, rank stations, tether edges,
and subdivisions. A marked record determines d, the ordered
tree and the rank of each leaf, hence determines pi. Rank values
are read by traversing the path; they are not stored as an
unbounded alphabet on vertices.

Choose one witnessing ball for each catalogue pair. In its
double, mark the chosen half and the finite graph roles. There
are O(n) simplex flags, so both the chosen-half mark and all graph
roles have exp(O(n)) possible placements. If two such marked
doubles are isomorphic, reading their records gives the same
(d,pi). Thus forgetting the marks loses only an exponential
factor; there is no additional d! quotient.

The literal doubled size 2n is correct for triangulation tables,
the convention used for S_n in the port reduction. If both the
catalogue and target are required to be simplicial complexes,
the naive double can contain two simplices with the same vertex
set. A fixed derived subdivision before or after doubling removes
this issue at an absolute size factor. In that convention write
Cn instead of 2n. The growth equivalence is unchanged.

## Scope of the geometry

This cap adds linear cost to an already supplied permutation
port. It proves neither that arbitrary permutations have linear
port cost nor that the sparse-run readout balls admit subentropy
triangulations. In particular it does not convert the O(g+B)
tree-fibre event count into tetrahedral volume. A realization by
successive relative shellings from a shellable seed is a further
restriction, subject to the shellable-ball counting obstruction
recorded in
[terminal-working-trees-inside-one-readout-ball.md](terminal-working-trees-inside-one-readout-ball.md).
Whole-ball replacements with different embeddings remain outside
that restricted implementation.
