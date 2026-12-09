# Periodic copies of true seed names on one open binding span

For g,t≥3 there is a generalized triangulated 3-sphere of size
O(gt), with absolute constant, and distinct true vertices A,B and
M_0,…,M_(g−1). A single physical AB edge has a designated consecutive
span of its link whose direction names are

    M_0, M_1, …, M_(g−1), M_0, …, M_(g−1)

with t complete periods, up to rotation of the seed names. Consecutive
occurrences are joined by a tetrahedron on that physical edge. A
direction is an actual ABM_j triangle there. The different occurrences
of one name need not share an AM_j or BM_j edge. Marking the two
ends, orientation and first period specifies the seed identities;
even allowing finite masks on all O(gt) flags costs only exp(O(gt)).
This is a *static* supply theorem. Allocating an entire period per
free selector would cost Θ(g) cells per selector.

The [earlier cyclic branched-cover initializer](../two-address-octahedral-mutation.md#a-repeated-alphabet-in-a-cyclic-branched-cover)
already gives t repetitions of a prescribed true alphabet on one
physical binding at O(gt), allowing bounded extra stations in each
period. It also poses routing them in independently permuted rounds.
The construction here gives the displayed *unbroken open span* by
a different relative construction. The spoke obstruction below
applies to any construction having the displayed span.

## A helical track with private radial edges

At each of g levels take a disk triangulated as the cone from M_j
over a t-gon, with boundary vertices x_(i,j). Form the product
prisms between levels and glue the last level to the first by the
rotation i↦i+1. This mapping torus of a disk rotation is a solid
torus. Each triangular prism takes three tetrahedra compatibly:
order the two radial edges from the centre outwards and orient each
rim edge forward. These rules linearly order the three vertices of
each triangle, agree on shared edges and commute with the final
rotation. Each x_(i,j) has an actual radial edge to M_j.

On the boundary torus the vertical grid edges form ONE simple
cycle of gt edges, traversing all x_(i,j) with seed names in the
displayed order. In grid coordinates (s,z), the lattice generators
are the longitude (g,−1) and meridian (0,t). The vertical track in
the level direction has lift (gt,0); it meets a longitude of slope
(g,−1) once. Delete the interior of the single crossing edge from
the track to obtain an embedded open path J with all gt sites.
Choose the parallel longitude λ so the crossing is strictly inside
that edge. Its straight representative traverses O(g) boundary grid
triangles and is disjoint from J.

There is a narrow disk strip D on one side of J, with J as a full
boundary arc, disjoint from λ. The boundary grid has bounded local
valence. It can be subdivided off J to include D and λ in O(gt)
pieces: run the strip boundary through the incident triangles in
order, with small end returns; the parallel tracks in any triangle
come from its own bounded number of corners and sides. The longitude
visits O(g) triangles. Choose the strip thinner than its separation
from λ. Subdivide each affected old face and cone from within each
incident old tetrahedron, matching on shared subdivided faces.
Keep J and all radial tree edges unsplit (the longitude can subdivide
the deleted boundary edge). These operations do not change their
incidences or the linear size.

Replace D in the boundary of the solid torus by the fan from a new
interior point A over its boundary. This has an elementary relative
implementation: the old D and the replacement disk joined on their
common boundary give a sphere; fill it with a cone and attach this
ball to the solid torus along the old disk. The result is still a
solid torus. Now attach the parameter ball [A,B]*J along A*J to
this new boundary, with B fresh. This second ball attachment also
preserves the solid torus. The tetrahedra ABxy on the successive
edges xy of J are its protected binding span. They meet each original
radial tree only at some of its tip vertices x_(i,j). The curve λ
is outside both attachment disks.

Attach a two-handle along a narrow annulus about λ on the torus
boundary and cap the resulting 2-sphere by a ball. This fills the
old solid torus by a solid torus whose meridian is λ. Its intersection
with the old meridian is one, so the result is S³ (equivalently,
the longitude two-handle cancels the one-handle before the final
ball). These attachments have O(gt) cells. Use a bounded-width
collar along the triangulated λ, two polygon disks spanning its
parallel copies and triangulate the two-handle as a ball by coning
its complete boundary. Cone the remaining triangulated 2-sphere.
All protected interior faces and core-to-tip edges survive.

This already gives the claimed ordered link with *distinct* tip
vertices x_(i,j), each carrying an actual edge to its global bin.
The following extra operation gives the bin name itself on the link.

## Coalescing the radial trees relative to the binding tetrahedra

For each j the union F_j of its t radial edges is an embedded
tree. These g trees are disjoint. In the triangulated sphere take
disjoint small closed regular neighborhoods of them, using one ball
per graph vertex and a thin tube along each graph edge. A regular
neighborhood of a tree is a ball by adjoining its leaf tubes and
balls one at a time. Each protected tetrahedron meets the union of
these neighborhoods only in truncated vertex corners at its two
end sites; the tree edges all approach those sites from outside the
protected span. Each such corner section is a triangle. The sectors
from all the protected tetrahedra at a single x are a disk on the
boundary of its tree neighborhood. Different x give disjoint disks
even when they lie on the same neighborhood.

This truncation has linear total mesh. Use fixed vertex truncations
and thin edge rectangles in each old simplex, subdividing faces
consistently and triangulating the bounded number of resulting cells
by face and cell cones. Each old tetrahedron has at most four corner
and six edge truncations. High degree in a tree increases the number
of incident old simplices, already included in O(gt); it does not
require a table of pairs of incident edges. Retain the labels of the
protected truncated faces and corner triangles.

Replace each entire neighborhood ball by the cone of its boundary
sphere from one fresh vertex M'_j. This is a relative ball replacement.
Inside a protected old tetrahedron, take its central truncated part
and its two corresponding corner cones. This is a parametrized
tetrahedral ball with its original four macrofaces, now triangulated,
and the two old tips replaced by M'_j and M'_(j+1). Its corner cones
meet other tip cones from the same tree only at the common vertex
unless their footprint triangles share a face, exactly as determined
by their old tip germ. Since adjacent seed names differ, no individual
protected tetrahedron acquires a repeated vertex. Consequently the
whole protected piece is the original parameter ball [A,B]*J with
these subdivided macrofaces and boundary vertex identifications at
the repeated bin names. Its interior face incidences are unchanged.

Restore literal ABM'_jM'_(j+1) tetrahedra as follows. Work first in
the parameter ball with boundary occurrences separated. Start with
the desired unrefined [A,B]*J. Interpolate between its coarse
outer boundary and the existing triangulation of the same outer
boundary **fixing all coarse vertices**. For each subdivided boundary
edge place a polygon disk between its single inner edge and its
subdivided outer path, with their two endpoints identical. On an
unsubdivided edge keep the same edge. For each subdivided boundary
triangle place a ball bounded by its inner triangle, its three edge
interpolations and its subdivided outer disk, coning that sphere;
a completely unchanged face is simply retained. Share the edge
disks between their two incident boundary faces. This adds a
collar of variable thickness, collapsed along the coarse vertices
and the unchanged edges/faces. In the parameter ball this is still
a ball: take an outward collar with continuous thickness positive
on the open cells that have layers and zero on the fixed subcomplex,
and decompose it into these face and edge pieces. The outer boundary
map is exactly the prescribed one. The total number of added cells
is linear in the subdivided outer boundary. In particular there
is no new separate copy of a seed vertex on an inner collar level.

Graft this relative ball back using every old outer face occurrence;
the identifications of the M'_j are restored by the surrounding
cone sectors. The actual AB span contains the original consecutive
series of core tetrahedra, with no layer on its internal faces.
Any extra sectors at its two ends are outside this designated span.
The replacements preserved S³ and used O(gt) cells. Rename M'_j
as M_j.

The argument supplies a linear number of periodic seed occurrences
with shared true names. It neither gives every free proxy simultaneous
access to all g names nor merges different receipt occurrences on
arbitrary already split rails.

## How many shared spokes can the periodic bank have?

The following restriction applies to *any* realization with this
periodic span, not only the construction above. At the A end, group
its gt positions by equality of their actual AM_j edge. This gives
a noncrossing partition in the circular order on the displayed span.
Indeed, in the sphere link of A every displayed ABM_j face is an
edge from the same B direction to its actual M_j direction. These
edges are distinct: the three true vertices on the face are distinct,
so a single face has only one AB occurrence. Two parallel edges
to the same end direction form a circle. Two edges to another
common end direction cannot leave the B direction on opposite
sides of that circle. Thus two different blocks cannot alternate.
The argument also applies when there are other ports beyond the
two ends of the designated span.

Abstractly place its m=gt positions on a polygon in order. Join
the positions of each block by a disjoint chord tree; noncrossing
ensures that the block trees can be chosen simultaneously. Every
chord joins equal residues modulo g, since a physical AM edge fixes
the true other end. The union is a forest. Each face of the chord
dissection must therefore have an original polygon boundary edge,
as otherwise its boundary would contain a cycle of chords. In
the positive boundary of a face, each such original edge advances
by one modulo g, including the closing edge between the last and
first positions. Chords advance by zero. The number of original
boundary edges of the face is consequently a positive multiple
of g. There are at most t faces, hence at most t−1 chords.
It follows that the number of DISTINCT actual A-to-seed spokes
over all gt positions is at least

    gt − t + 1.

The same bound holds independently at B. The combinatorial
noncrossing bound is sharp by joining all t copies of one residue
and leaving all other positions singleton. This count does not
rule out operations using other binding edges, changing the
periodic stock, or paying for additional structure through other
vertex links. It shows precisely why equality of true seed names
is insufficient to grant a common working spoke for each name.

## Independent review of the relative construction

Root independently checked the all-size construction, including the
following points where true vertex names and physical occurrences have
to be distinguished.

The boundary lattice has generators (g,-1) and (0,t). The displayed
Hamiltonian track has lift (gt,0), and its intersection with (g,-1)
is one in absolute value: both determinants have absolute value gt.
Deleting its crossing edge therefore leaves an embedded interval J
disjoint from a filling longitude. Each boundary triangle meets only
boundedly many local pieces of the thin strip about J, and the
longitude crosses O(g) triangles. The refinements, both disk ball
attachments, the longitude two-handle and the sphere cap consequently
have O(gt) total size. The two-handle uses the longitude, not an
arbitrary primitive slope: it cancels the original solid-torus handle.

The radial trees F_j have disjoint vertex sets, and no edge of any F_j
belongs to a protected ABxy tetrahedron. A sufficiently small regular
neighborhood therefore cuts that tetrahedron only at its tip corners.
At one tip x, the corner sections from consecutive protected cells
form a disk; sections at different tips are disjoint on the boundary
of their tree neighborhood. Coning that entire neighborhood identifies
the intended tips through one new true vertex. The protected pieces
still have disjoint interiors and their prescribed interior face maps.
Their only additional meetings occur at their boundary vertices. Thus
their union has the same parameter-ball description with those
boundary identifications; no assertion of an embedded boundary after
coalescing is needed.

The boundary interpolation also admits a direct topological model.
Take a collar of the parameter ball, with nonnegative thickness on
its boundary, zero on all coarse vertices and every unchanged edge
or face. It may be positive on the open cells requiring interpolation.
Adding this tapered collar preserves the parameter ball. Its pieces
over coarse edges are the stated polygon disks; its pieces over
coarse triangles are balls bounded by the inner face, its edge
disks and the outer subdivided face. Coning their boundary meshes
uses a number of cells linear in the refined boundary size. Work
with boundary occurrences separated, then restore the original
external face identifications. In particular thickness is zero on
AB. The literal core cells around AB and their internal ABx pairings
remain a consecutive span; collar cells can enter its link only at
the two ends. This verifies the claimed physical edge, rather than
only a list of equal true endpoint names.

The whole construction can retain distinct true vertices in each
individual tetrahedron. Initial product cells have this property for
g,t>=3. Outside the protected pieces, neighborhood truncations and
cones use distinct boundary vertices and fresh cone points. In each
restored protected cell the two seed names are adjacent residues,
hence distinct. A boundary collar face belongs to one such coarse
face and introduces no equality within that face. Thus the result
is a regular simplicial cell complex, even though different cells
can have the same vertex set. Its barycentric subdivision is an
abstract simplicial sphere with 24 times as many tetrahedra. The
usual rank colouring of its flags recovers the old face poset; at
most 24 rank colourings are possible once one maximal flag is
chosen, by propagation across the connected facet-adjacency graph.
This preserves the linear-size statement under the simplicial
convention as well.

Root also independently checked the spoke count. The actual AM
directions give a noncrossing monochromatic partition of the gt
ports in the sphere link of A. A chord forest for its blocks has
one more region than chords. Every region has a positive number
of original boundary edges, divisible by g; hence there are at
most t regions. This gives at least gt-t+1 distinct AM directions,
and the same argument holds at B. It limits shared-edge access in
this stock; it does not limit sphere counts or other pooling
constructions.

The reviewed result is therefore a supply of periodic, genuinely
shared seed vertices at linear cost, with literal common-AB pages.
It supplies neither arbitrary assignments to those seeds nor a
cost bound for pooling the exported local receipts.
