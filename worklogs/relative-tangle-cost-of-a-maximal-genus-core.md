# Relative tangle cost reduces to a maximal-genus core

Let D be a pairing of 2l ordered sites on one marked circle, whose
orientable disk-and-band surface has genus h. Let b(D) be the minimum
size of a triangulated ball carrying the circle on its boundary and
the paired disjoint proper arcs as a finitely marked subcomplex.
Subdivisions are allowed; the circle order and every endpoint pairing
are fixed. Internal knotting and ribbon framings are not prescribed.

Choose a spanning tree of the dual cellular map of D, and delete the
corresponding chords. The retained diagram D0 has 2h chords, genus h,
and one boundary component. For EVERY such choice,

    b(D) is comparable to l+b(D0)                                  (1)

with absolute constants. In particular the constants do not depend on
the genus, on the number of deleted chords, or on the knot type of a
chosen tangle realizing D0.

## 1. Where the deleted chords actually lie

Cap the abstract ribbon surface of D in its characteristic face disks.
Contracting a dual spanning tree merges those face disks along a tree.
Equivalently, delete its primal chords. The resulting D0 has one face,
and the merged characteristic face is a disk. The deleted chords are
disjoint proper arcs in this disk, ending in the original vertex gaps
along its boundary. Thus their matching is noncrossing in the FACE
order of D0. That order need not be the original vertex-circle order;
it is computed from the retained pairing and that vertex-circle order.

Choose an endpoint-free boundary interval I of the face disk. Choose
a small hole and a seam from the hole to I inside the complementary
region adjacent to I. All the deleted arcs avoid this hole and seam.
They therefore lie in an annulus whose marked outer boundary is the
entire boundary walk of the D0 ribbon surface. This is the relative
annulus that will be used below; no disk filling is needed geometrically.

The interval can be reserved in advance on a core band's long side,
where no deleted-chord endpoint occurs. When h=0, reserve a gap in the
rooted circle between consecutive marked endpoints. The empty diagram
is handled by an ordinary marked disk.

## 2. Realize the core and attach the actual annular collar

Start with any registered ball tangle for D0 using t tetrahedra. Cap
its boundary by a second ball at O(t) cost, making S3. One hemisphere
disk bounded by the marked circle, together with thin orientable strips
around the proper arcs, is an embedded ribbon surface F0 realizing
the prescribed D0. A fixed derived refinement and chosen ribbon frames
cost O(t). The original vertex disk and every band attachment remain
marked. No assumption that boundary(F0) is an unknot is made.

Every embedded orientable PL surface has an outward annular extension
along its boundary, inside a sufficiently small regular neighbourhood.
Attach such an annular collar to F0. Its old boundary has the ACTUAL
face order of D0, including the actual vertex gaps and the two sides
of each band. Map the annulus from Section 1 to this collar, fixing
that boundary order. Install the missing arcs, and thicken them to
disjoint strips in the collar. Their feet lie in the prescribed gaps
of the ORIGINAL vertex disk. The old bands are untouched, and the
resulting disk-and-band surface realizes D with all original endpoint
assignments intact.

The knot type of boundary(F0) is irrelevant: an annular collar exists
for a knotted curve, and the construction never caps it by a disk.

## 3. Linear relative meshing, including all new rim sites

Before adding sites, insert a fresh product neighbourhood of the marked
surface chart. New sites are placed on a fresh copy of its vertex rim,
and the old and new rim charts are joined by polygonal product panels.
Over each old face the bottom chart and subdivided top chart bound a
ball; cone its boundary. The total is O(t+l). This avoids subdividing
every old tetrahedron incident to a high-degree rim edge once for each
new endpoint.

Cut the new annulus on the supplied seam. It becomes a rectangle with
the missing arcs as disjoint proper arcs. Their endpoints and the old
frontier have O(t+l) total complexity. Cut along them, triangulate the
resulting polygons, and use the supplied product collar to extend the
chart into the ambient triangulation. Each arc is charged a bounded
number of times. Total cost remains O(t+l), retaining the outside frame.

Finally remove a small closed regular neighbourhood of the ORIGINAL
vertex disk. It is a ball and its complementary closure in S3 is a
ball. The trimmed old and new band cores are proper disjoint arcs in
this complementary ball. Their endpoints occur in the original full
vertex-circle order of D. The explicitly marked disk and its fresh
product collar give a linear frontier chart, as in
[the ball-tangle transfer](two-bank-matching-hosts-without-a-ribbon-cap.md).
This proves b(D)<=C(t+l), and hence the upper bound in (1).

Conversely, forgetting the deleted arcs in any D tangle gives a D0
tangle in the inherited subsequence order, so b(D0)<=b(D) up to the
fixed conventions for subdivisions. There are 2l distinct physical
endpoint sites, forcing b(D)>=c l for an absolute c. Combining these
two bounds proves the other direction of (1).

## 4. Parallel copies share the core geometry

There is an additive batching version. Suppose D_1,...,D_r have the
SAME registered core D0, with arbitrary independent planar decorations,
and l_j chords in their respective full diagrams. Their consecutive
block matching on one rim has a realization of size

    O(b(D0)+sum_j l_j).                                            (2)

Here the core is paid once, not r times. In a fresh product neighbourhood
of F0, bridge its existing chart once to the coarse O(h)-size disk-and-
bands chart. Put r parallel copies of that coarse chart in the product,
at cost O(rh), and bridge the outer charts back once. These are actual
parallel ribbons, with the same registered core feet; their internal
order is the product order.

Give each copy its own annular collar decoration. Reserve one common
endpoint-free seam. Each noncrossing decoration can be placed off that
seam because the hole and seam can be chosen in the region adjacent to
the same reserved interval. After cutting at the seam, the slab between
consecutive annular charts is a rectangle times an interval. Coning
its boundary costs the sum of the two chart sizes. The total is
O(sum_j l_j), since l_j>=2h. No overlay of decorations at different
levels is required.

The new foot subdivisions on each copy's vertex rim are extended
through its coarse face prisms by the same sum-of-boundaries coning
construction. They need not be propagated to every parallel level.
Thus independently subdivided rims do not hide a common-refinement
cost or an extra factor of r.

Reserve a small gap on the vertex-disk rim as well. Join the parallel
vertex disks by narrow untwisted bands in that gap, avoiding every
core and decoration strip. A tree of disks joined by such bands is
one disk. Use two subintervals of the reserved gap at intermediate
copies. Its boundary lists the copies as consecutive blocks, with the
chosen root fixing their order; orient the connecting bands to give
the stated reading. Drilling a neighbourhood of this single disk gives
the one-ball, one-rim realization in (2). All additional stock is linear.

This batching statement shares IDENTICAL registered cores. It does not
permit an independent permutation of the core feet on each copy.

## 5. Entropy scope

For a fixed registered core, the number of l-chord decorations is
exp(O(l)): choose the positions of its retained feet in the full rim,
then choose the noncrossing matching in its known face order. Hence
the simultaneous-copy family has logarithmic count at most

    log(number of shared core choices)+O(sum_j l_j).

The batching is a genuine geometric saving when the same expensive
core is repeated, but those repeats do not independently reproduce
its entropy. Independent core permutations or independent core types
would require a new relative registration construction. Neither (1)
nor (2) supplies that extra operation.

The reduction concentrates the lower-bound task on maximal-genus
registered cores. It does not settle their minimal tangle cost, and
does not establish a superexponential sphere lower bound.

The words agent independently audited both the core transfer and the
batching. In particular the one-time coarse-chart transition, sum-cost
annular slabs, and tree of vertex disks in the reserved gap pass with
the actual endpoint orders retained.

## Independent words audit

The relative construction and batching costs pass. The annulus uses the
actual boundary of the embedded ribbon surface, so neither a disk cap
nor an unknot assumption is hidden. Coarsening inside a fresh product
collar is essential: it pays the original O(b(D0)) chart only once,
after which r levels cost O(rh). At each level, new rim-foot subdivisions
can also be extended across the adjacent coarse surface-face prisms by
coning their boundaries. Side rectangles are triangulated once with the
prescribed subdivisions on their two level rims; the cost is the sum
of those subdivisions, not a common overlay. This supplies the relative
interface used by the independently decorated annular slabs.

The reserved gap permits a chain of disjoint connecting bands, with
two private attachments on each intermediate disk. Its regular
neighbourhood is a disk, and the chosen orientations give consecutive
block order. The source pairing on each level is exactly the common
registered core pairing. The construction supplies no freedom to
reorder that pairing independently between levels.
