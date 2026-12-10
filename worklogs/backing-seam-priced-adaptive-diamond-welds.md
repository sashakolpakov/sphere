# Adaptive diamond welds priced by actual backing seams

The [balanced polygon construction](balanced-polygon-access-for-repeatable-diamond-welds.md) admits a more flexible repeatable version. Its cost can be charged to the number of actual backing-apex regions crossed in each donor, rather than to the number of triangles in a fixed chart.

For donor A and donor B let q_A,q_B be the minimum number of such regions on a path from the requested first rim vertex to the second. There is a sphere-preserving repair, retaining the same exterior station register, with net increase at most

    4(q_A+q_B)+2                                             (1)

tetrahedra. Its working charts again satisfy the same region invariant. All triangulation changes before the repair have ZERO net size and fix the external faces. No logarithmic bound, or sublogarithmic amortized bound, on the evolving q's is inferred.

## Physical region invariant

A working sector is a cone X*T, where T is a triangulated polygon with the prescribed station rim and no interior vertices. Each triangle of T has an actual tetrahedron on its core side. Partition the triangles into connected regions P with one common backing-cone direction z, retaining the actual facet identifications. Require each whole local region to be precisely

    X*P union_P z*P,

a relative two-cone ball with no protected data in its interior. The diagonals internal to P are unprotected. Its outer rim, the seam faces, outside core attachments and exterior station records are fixed.

This is stronger than labelling each triangle by a true vertex name: the backing tetrahedra must really be the cone z*P, including their internal face pairings. In the construction below the property holds by induction. At initialization every working triangle has the one private core apex z. When a repair introduces its fresh core apex c, the new working patch is an actual face disk of that core cone. Each retained piece of an old region remains the corresponding actual subcone of its old z*P.

Connected triangle regions in a polygon triangulation are polygonal disks, as their triangle duals are connected subtrees. Contracting each connected region in the triangle-dual tree gives another tree, the REGION DUAL. Every seam is one physical polygon diagonal, and adjacent regions meet there in their whole diagonal edge.

For a region P with m_P boundary vertices, both cone triangulations together have 2(m_P-2) tetrahedra. Any other triangulation of P with the same rim has exactly that number and the same external two-cone boundary. Thus we can choose new diagonals inside any collection of regions independently at zero net size, preserving all seams and outside maps. This changes the working chart and its actual backing chart together.

## At most two triangles per traversed region

Choose a path in the region-dual tree from a region incident to the first requested rim vertex a to a region incident to the second requested rim vertex b. It has q regions. Each intermediate region has one entry seam edge and a different exit seam edge.

If these two polygon edges share a vertex, triangulate their three endpoint vertices as a triangle. It contains both seam edges; triangulate the remaining polygon on its other side arbitrarily. If the edges are disjoint, their four endpoints occur in cyclic order. Insert the quadrilateral on those four vertices, retaining the two seam edges as opposite sides, and triangulate it with one diagonal. Its two triangles form the desired connection. The remaining complementary polygons can again be triangulated arbitrarily. These are legal diagonals in the polygon and do not cross its fixed boundary or seams.

At an endpoint region, join its requested boundary vertex to both endpoints of the one seam edge, producing one connecting triangle. If that vertex is already an endpoint of the seam, choose an incident triangle. If q=1, a fan from a contains a triangle incident to b, so one triangle suffices.

Perform these choices using the free two-cone moves. The selected triangles in successive regions meet along their specified seam edges and form a path in the NEW triangle-dual tree. Their union is therefore a route disk R with

    r <= 2q.

Every omitted component meets R along exactly one diagonal, so its working cone attaches to the changed region on one whole triangle. No ordering or arbitrary permutation of its other attachments is needed.

## Different donor charts and the possible bigon

Do this independently in the two donors, giving R_A,R_B with r_A<=2q_A and r_B<=2q_B. The donors need not have matching diagonal triangulations. The two-triangle slits cXa,cXb have the same parameter chart and the same requested endpoint correspondence.

Cross-welding produces the two old base disks and two mixed apex disks. A mixed rim is the a-to-b arc of one route polygon together with the b-to-a arc of the other. Every route polygon inherits the outer cyclic vertex order, so these arcs cannot repeat another vertex within that mixed rim. There is, however, a possible DIGON: both arcs may be separate physical copies of the diagonal ab.

There can be at most one such mixed digon, since the two original polygons have total boundary length at least six. When it occurs, the donor route polygons lie on opposite global sides of ab. The edge ab is an interior diagonal, since a boundary edge has only one global polygon side. Enlarge one donor route disk by the single triangle across its boundary edge ab. This triangle attaches along that edge and has a third vertex outside the old route polygon. It changes the problematic mixed rim to a triangle and leaves the other mixed rim nondegenerate. The enlarged donor disk is a connected dual subtree; all omitted components still attach by one diagonal. This adds at most one triangle to r_A+r_B and introduces NO interior polygon vertex.

The last restriction matters: filling a mixed digon with a new interior vertex would not preserve the polygon-dual-tree invariant.

## Repair, cost and iteration

Triangulate the two now nondegenerate mixed polygons with their actual boundary labels. If s=r_A+r_B after the possible one-triangle enlargement, their total triangle count is s. Cone the sphere formed by the two old route bases and the two new working bases. Its boundary has 2s triangles. Attach the two new working cones, with s triangles in total. The final patch has 3s tetrahedra, replacing the old s working tetrahedra. Its net increase is 2s, proving (1).

Every retained outside component is reassigned on its whole single diagonal-cone face, with the native side assignment. Its own base and exterior maps are kept. Every new working triangle is backed by the fresh core apex c. Each old surviving region, if split by the route, leaves connected polygon pieces with their unchanged backing cones. Thus the physical region invariant is restored, although its dissection and region-dual tree may have changed.

All protected source data remain outside the two-cone interiors and the working patch interiors. In particular the exterior positive-disk triangles, station vertices, completed station receipts, caps and old base attachments have precisely the same maps as the original curtain weld. The global ball induction and the fixed-palette cyclic-distance inverse are consequently the same as in the balanced construction. Matches and pole visits are allowed whenever their two requested rim endpoints are distinct.

## The quantitative lower-bound target now isolated

Let Q be the sum of q_A+q_B over all donor-pair hub visits of a fresh-station full-period history. Initializing the sector stock costs O(B p0 k), and there are B p0 J/2 visits. Therefore the adaptive sphere has

    O(B p0 k + B p0 J + Q)

tetrahedra, with its actual station register retained. For fixed p0 and J of order k, the full source has logarithmic count Omega(B k log k). A subfamily of that entropy with

    Q = o(B k log k)

would prove the requested superexponential sphere lower bound after the existing finite-mark inverse accounting. In particular an average o(log k) region count would suffice.

No such source estimate has been proved here. A local repair paints its new working patch with a fresh backing apex and can split old monochromatic polygons. It is not a union operation merging every traversed region. Independent donor-side swaps and free re-fans are now allowed geometrically, but their actual seam evolution must still be controlled while respecting fresh anchors and the source inverse.

## Independent checks and scope

The receipts agent independently checked the entry/exit quadrilateral construction, the endpoint triangles, the disk property of the resulting dual path, and r<=2q. That review explicitly requires the actual unprotected two-cone regions; it is not a claim that arbitrary equal-name backing tetrahedra can be re-triangulated. The words agent independently checked the different-donor mixed-rim construction and its outside attachments in the preceding polygon-access note. The source-custody argument here uses the existing placement of the station register outside hub-filling interiors; no interior source spokes or marked diagonals are silently discarded.
