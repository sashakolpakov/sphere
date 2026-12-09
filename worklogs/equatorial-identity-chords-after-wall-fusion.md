# Equatorial identity chords in a fused wall

This is an actual relative mesh restoring the bin decoder after
[wall-axis fusion](wall-axis-fusion-by-splitting-the-bin-vertex.md).
It does not yet have the required linear row count. Its purpose is
to put the missing identities into mixed-row material, with all
external face maps retained, and to isolate the collective saving.

Retain every closed wall row until postprocessing, as in the
[laminar-cut construction](laminar-wall-fusion-cuts-in-bin-links.md).
First split all eligible bin bigons, retaining their material
degree-two identity bridges. Next flatten those bridges, fusing all
the chronological axes of each original working wall into one
parameter bipyramid

    (lr) * C.

Here C is the resulting blue boundary circle. The red guard tips
l,r are still distinct: no guard-axis forest contractions have
been performed. Record each removed bridge by its two daughter
corner occurrences on C, with its original identity mark.

## The bridge pairs have a noncrossing disk realization

For one chronological wall path, begin with one abstract blue disk
for each original axis circle. A fusion cuts each of two circles
at its station and concatenates their complementary paths. Join
their two disks along the new daughter-to-daughter chord. The
joined object is a disk, with that chord separating the two old
disk regions. Iterating over the chronological axis path gives
one disk D with boundary C. Its interior chords are precisely the
deleted bridges, and their interiors are disjoint.

This argument works in any fusion order: contracting a proper
subset of path edges leaves different components at every unused
edge. At each join, the two disks being joined are therefore
different components. Distinct cuts of this one wall are at
different original bins, so their chord endpoints belong to
different bin families. Repeated true names elsewhere on the
boundary are handled by retaining the parameter corner
occurrences and restoring the original exterior maps afterward.

Let q be the length of C and h the number of bridge chords.
There are h+1 complementary disk regions. Each has a polygonal
boundary made of original blue boundary edges and new blue
chords. Put one fresh RED center z_F in each region F and fan its
boundary to z_F. The total number of these disk triangles is

    q + 2h.

## The relative three-ball exchange

Replace the original bipyramid (lr)*C by

    (l*D) union_D (r*D).

These are two three-balls glued along their common disk D. Their
union is a three-ball, and its entire boundary is exactly
l*C union r*C, with the original vertex, edge and face maps.
All extra boundary identifications of the supplied sphere are
restored using those same maps. In particular, no non-wall bank
or protected source incidence is reidentified by the replacement.

For each polygon region F the tetrahedra form TWO mixed rows,
with respective red cores l-z_F and r-z_F and common blue rim
boundary(F). They have literal matching banks across D. Each
new identity chord is a blue edge, incident to the two region
fans on both sides. Its endpoints are the same two true bin
daughters that were incident to the deleted bridge.

The output has exactly

    2(q+2h) tetrahedra and 2(h+1) mixed rows.

Identity chords belonging to different original walls are
different interior edges of different replacement balls. Their
endpoint equalities are the old endpoint equalities of the
material cut-dual tree. Marking precisely these chords therefore
restores exactly that tree's partition of the protected sources.
No original blue boundary edge is implicitly marked. One fixed
palette bit distinguishes the new identity edges.

Thus this supplies actual BLUE identity edges to which the
[component-preserving shortening lemma](shared-turn-shortening-preserves-blue-identity-components.md)
can apply when its remaining row/interface hypotheses hold.
It does not claim that those global hypotheses have already
become linear merely because the identity graph is a forest.

## The collective target is still necessary

The direct mesh charges two rows per chord-created polygon.
There can be O(m log g) such chords even though the essential
source-joining trees have only O(m) maximal degree-two paths.
Consequently this local construction alone does not improve
the current raw O(m log g) bound.

It gives a specific horizontal/vertical factorization to seek:
join equatorial chord disks through the original-bin-link
annular regions along one source-free degree-two identity path,
retain its actual boundary and source maps, and suppress the
long chord chain before choosing the red fan centers. Such a
joining is not automatic. The disks lie in different current
wall supports; their guard pairs differ, and the link annulus
is initially a parameter guide rather than one existing
relative three-ball. A construction must supply that support
and account for all of its inherited banks. No saving for
this joining is included in the counts above.

## Independent root review

Root checked the disk induction against the chronological axis path.
Each unused path edge joins different disk components, so inserting its
chord joins two disks to a disk and creates no crossing or handle.
Distinct fusion bins on one wall keep the chord's parameter endpoints
separate; later true-name coincidences are restored only on the boundary.

Every boundary side contributes once and every internal chord twice to
the polygon perimeters, giving exactly q+2h fan triangles. Coning these
to l and r gives the stated 2(q+2h) cells and the same complete boundary
l*C union r*C. Fresh chord edges are internal to the replacement and
are not identified with old edges merely by equal endpoints. Their true
endpoint graph is precisely the split bridge graph, so the marked-component
decoder is restored. This validates the local material construction and
its cost. It does not reduce the number h+1 of region centres or supply
the subsequent collective annular support.
