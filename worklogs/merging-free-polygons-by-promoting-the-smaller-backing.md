# Merging free polygons by promoting the smaller backing

Two genuinely free working polygons can be merged while paying only for
the perimeter of the smaller one. This is a relative three-ball
replacement with the old data boundary fixed. It produces one actual
common backing cone, rather than merely equal names on the backing
tetrahedra.

## Hypotheses and exact operation

Let R1 and R2 be polygonal disks in the actual link of U. Their closures
meet in exactly one whole edge e=ab, and their union is an embedded disk.
The two actual free blocks are

    B1 = U*R1 union_R1 z1*R1,
    B2 = U*R2 union_R2 z2*R2.

Their working boundary triangles Ue are paired. Extract the parameter
support using this pairing: two balls glued on a boundary triangle form
a ball. Every other face pairing on its boundary is retained by its
actual occurrence and corner map. In particular the backing faces z1e
and z2e are not assumed to be paired to one another. Protected data may
be in the exterior or on these retained boundary faces, but not in the
interiors that the replacement will discard.

Write C for the outer rim of R=R1 union_e R2. Begin the new filling with
the two-cone ball

    U*R union_R z1*R.

Add the edge-join ball

    J = (z1 z2) * boundary(R2).

Glue J to the preceding ball on the entire disk

    z1 * (boundary(R2) minus the open edge e).

This is the cone on the complementary rim path from a to b, so it is a
disk on both ball boundaries. The result is again a ball. On its
boundary, the attached disk has disappeared and J instead exposes

    z1*e union z2*boundary(R2).

Together with the unaltered part of the first ball, its complete
boundary is exactly

    U*C union z1*boundary(R1) union z2*boundary(R2),

with the same two occurrences at e and the same old vertex and edge
maps. This is the old parameter boundary. Reinstall all of its original
external identifications. Thus the ambient three-sphere and every
retained boundary data incidence are unchanged.

The whole working polygon R now has the actual common backing cone
z1*R. The old boundary occurrence z1e has moved to the exposed face of
J; the new internal z1e pairing between the two portions of z1*R is a
different physical face. Keeping these occurrences separate is
essential. No old data boundary face is silently used as that new
internal pairing.

If p_i is the perimeter of R_i and t_i its triangle count, the old
support has 2(t1+t2) tetrahedra. The new two cones still have exactly
that many, while J has p2 tetrahedra. The exact net cost is p2. Reversing
the roles of the polygons gives the bound

    min(p1,p2).

The proof is in parameter balls, before reinstating outside boundary
identifications. Consequently equal ambient true names z1=z2 do not
invalidate it: J then has an actual loop edge after descent, rather
than a degenerate parameter edge. This does not identify distinct
physical edges by name.

## Scope for later routing

After this operation all unprotected diagonals of the merged polygon
can be re-triangulated with zero net size using its two actual cones.
No data or old outer registration is lost. The number of working-link
directions does not change.

The single-edge disk condition is substantive. Two polygons that also
meet at other working directions can have an aliased outer rim, and a
larger union may be an annulus or the entire link sphere. Extracting a
parameter ball by temporarily ignoring such identifications still
proves a relative replacement, but does not by itself make the output
an embedded free polygon in the routing model.

Likewise, laminating a sparse interior subpolygon can leave several
large complementary pieces. Promoting its backing across one edge
merges it with one such piece. It does not automatically cohere its
backing with the other pieces, even when their old backing tips have
the same true name. The new edge-join ball retains the intermediate
boundary incidence that must be dealt with at those other interfaces.

This is therefore a positive small-region merge rule, not an amortized
sublogarithmic access bound. A useful schedule must still bound the
sum of the perimeters of the sides it promotes.

## Pulling one corner across a seam costs three cells

There is a useful sparse form of the merge. Suppose a current free
polygon F meets another free polygon R in just the edge ab, with the
same clean disk hypotheses as above. Let c be any other corner of R.
Re-triangulate R for free so that abc is a triangle. Merge only that
triangle into F by promoting its backing. Its perimeter is three, so
the exact added cost is three tetrahedra, independently of the
perimeter of R and the location of c on its rim.

The one or two nonempty complementary polygons of R retain their old
backing cones. Each meets the enlarged F on one whole new diagonal,
ac or bc. All working directions, data faces and outside maps are
unchanged. Thus c has become cofacial with every corner of F without
slitting the U link or copying a source direction.

More generally, to pass through R from one interface edge to another,
use one triangle when the edges share an endpoint. For disjoint edges,
use the quadrilateral on their four endpoints and its two triangles.
Its promotion costs four tetrahedra. The complementary polygons again
attach by whole single diagonals. Consequently a simple route through
q such clean polygon regions can be absorbed into an initial free
polygon for at most 4q additional tetrahedra, including access to the
final requested corner. Every later traversed region is approached on
its actual next interface edge; no abstract reassignment of its ports
is used.

This can improve a retained fan-tree route: a two-edge turn through
the fan centre of one free polygon is not an unavoidable branching
charge. The fan may be re-rooted, or a thin patch may be promoted, while
its unvisited ports stay in the adjacent complementary polygons.
However, a subsequent data lamination can partition the enlarged free
polygon and increase the distance to older untouched components.
The present statement does not bound that cumulative effect.

## Independent audit

The receipts agent independently checked the two ball gluings, the
exposed boundary disks, the exact perimeter cost, and descent when the
two backing poles have the same ambient true name. The clean
working-link disk hypothesis is retained above for future free-face
access. No native run is claimed for this general merge rule.
