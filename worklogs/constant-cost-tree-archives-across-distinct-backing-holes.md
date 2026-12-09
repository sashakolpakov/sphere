# Constant-cost tree archives across distinct backing holes

This is a repeatable, conditional access lemma for the native
[tree-slit register](two-cell-class-tethers-and-tree-slit-successors.md).
It uses the receipt-backed polygon archive derived there. It supplies
constant cost per fixed-arity request when the requested ports lie on
different boundary components of one homogeneous backing region. It
does not construct new independently registered holes after this supply
is exhausted.

## The relative region and its allowed recharting

Let R be a connected, triangulated, genus-zero surface with h boundary
components, embedded in the actual working link lk(U). The working
tetrahedra and their backing tetrahedra must be
the actual two parameter cones

    U*R union_R z*R.

Their internal face maps are the cone maps. All boundary face
occurrences and their outside identifications are fixed. Boundary
occurrences are allowed to have inherited identifications, including
identifications between two backing boundary faces. This is a
parameter-complex assertion, not an inference from equal true names of
the backing tips. The cones need not form an embedded ball when R has
holes. No arbitrary U-side boundary aliases are allowed: the embedded
working-link chart is what makes different hole boundaries physically
disjoint. The generated charts below retain this property; their
additional self-pairings are on the backing side.

There is no protected data in the interior of this parameter region.
The marked slot edges, their helper faces, and all previous receipt
faces under discussion are on its fixed boundary or outside it.

Any replacement triangulation of R, with the same triangulated boundary
and the same number of unmarked interior vertices, gives a relative PL
replacement of the two-cone complex. A boundary-fixed homeomorphism of
R extends conically on each side, so it descends through every unchanged
boundary identification. Consequently the ambient S^3 is unchanged.
The number of triangles is also unchanged: if b is the total number of
boundary edge occurrences and v is the number of interior vertices,

    f_2(R) = 2v + b + 2h - 4.

Thus the replacement has zero net tetrahedron cost. Interior diagonals
and interior vertex positions are not retained data. If a required
helper occupies an interior face of this two-cone complex, this lemma
does not permit erasing it.

## One request on distinct holes

Suppose r >= 2 requested private-needle edges e_i=K_i m_i lie on
distinct boundary components of R. The m_i are distinct private true
vertices. The K_i may have the same true name but are different working
directions because the boundary components of R are disjoint. Each
needle has its actual fixed helper and slot readout as in the preceding
note.

There are r-1 pairwise interior-disjoint arcs in R joining m_1 to the
other m_i, with no other boundary contacts. Choose them successively.
Cutting an arc joining two different boundary components leaves a
connected genus-zero surface and merges those components. At the next
step the as-yet unvisited boundary component is still different from
the merged root component. A fresh germ at m_1 therefore extends the
star without crossing its previous arcs. The other h-r boundary
components are avoided.

Include these arcs as single edges in a new triangulation of R. A
triangulation extending these noncrossing arcs and the old boundary
exists without new interior vertices; any already present unmarked
interior vertices can be placed in complementary triangles. The
zero-net two-cone replacement supplies this actual chart, not merely a
combinatorial drawing of it.

The r needles and r-1 new arc edges form a tree F with

    s = 2r-1

edges. The new arc edges have true endpoints m_1,m_i, so their selected
working faces have three distinct true corners. They are distinct
fresh physical edges in the relative region. The needle edges are
distinct by their private m_i. Thus this particular F also supplies the
distinct-opposite-edge condition of the material tree-slit theorem;
no arbitrary forest-extension argument is needed.

Perform the s-edge U-tree slit, adding 2s tetrahedra and one fresh
receipt w. Mark precisely the r needle cap faces as DATA. The cap faces
at the r-1 connecting arcs have a different role, so they cannot be
decoded as additional class incidences.

## Archiving the new route

The 2s new cap tetrahedra are the entire parameter star

    (Uw) * C_(2s),

where the rim circle records the two banks of each tree edge. Replace
this ball, relative all its boundary face occurrences, by

    U*D union_D w*D,

where D is any triangulated 2s-gon. The old and new parameter boundaries
are U*C_(2s) union w*C_(2s). In particular every rim receipt face w*e_i
retains its exact boundary pairing, and the old helper faces remain
outside the replaced cap interior. The new polygon is an actual
working region uniformly backed by the receipt w. It can subsequently
be re-triangulated by the same relative two-cone rule.

The cap replacement changes 2s tetrahedra to 2(2s-2). Combined with the
write, its exact net addition is

    4s-4 = 8r-8.

This calculation is for r >= 2. It does not try to triangulate a
two-edge rim as a polygon without interior vertices.

## What remains available for the next request

The original U*R tetrahedra and their z-backed partners were not
deleted. Viewed in the new working link, R has been cut along the
r-1 connecting arcs. It is a connected genus-zero surface R' with

    h' = h-r+1.

The selected boundary needle edges remain boundary occurrences of R'.
All other ports remain there as well. The new arc banks are also
boundary occurrences. Their backing z-cone faces retain their actual
old pairings to one another; these are now fixed boundary
identifications for the next relative rechart. They are not erased or
mistaken for internal cone adjacencies. The retained backing cells
therefore supply precisely the relative two-cone chart required above
for R'.

We may repeat the construction whenever the next requested ports lie
on distinct current boundary components. For requests of arities r_j,
the total added size is exactly

    sum_j (8r_j-8),

apart from any separately paid needle initialization, and the old
backing region has h-sum_j(r_j-1) boundary components. The DATA/helper
physical-edge decoder survives every step. The source arcs and
connecting arcs are geometrically supplied by this proof, not charged
only by an abstract graph distance.

## Remaining issue for the lower bound

The theorem consumes boundary components. It gives no unlimited reset:
ports joined by an earlier request now lie on the same old-region
boundary component, and connecting them again can separate that
region. Preparing a new hole is not enough by itself; its port must
carry a paid, recoverable class identity. A protected identity path
from an old class port to a new hole may cut the very homogeneous
region whose free recharting was used above. Such paths cannot be
silently discarded as unmarked diagonals.

This is therefore a constant-cost batch construction under an actual
distinct-hole condition, not a superexponential sphere count or a
general constant-cost selector. The independently derived archive
removes one local obstruction: receipts can be retained while a fresh
uniformly backed access polygon is created. A sufficiently rich,
cheaply registered supply of holes remains unproved.

## Independent check

The receipts agent independently checked the relative two-cone
homeomorphism for multiply connected R, the embedded connector tree,
and the change h to h-r+1. That check explicitly distinguishes this
parameter-complex replacement from a claim that the two cones form an
embedded ball, and retains the requirement that the ports belong to
actual different boundary components.

The words agent independently checked the repeated R' chart and exact
8r-8 cost, and identified the working-link embedding hypothesis made
explicit above. An abstract surface with arbitrarily aliased U-side
boundaries would not suffice.
