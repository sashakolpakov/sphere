# A bottom disk and a wall disk give a genuine spine surface

The literal cheap outer-excursion half has a useful geometric product
structure different from its original incoming/outgoing pages. The
surface formed by ONE bottom end disk and D_X is a spine surface.
Consequently the two cheap halves glued only at D_X have an actual
shared-fan spine. This supplies a geometric starting spine for the
[orbit repair](incompressible-cheap-pages-and-their-normal-quotient.md),
but does not yet identify the repaired embedded graph with that spine
or supply an S^3 cap.

## The half-product certificate

Let H be either of the two cheap halves for a minimal word on k active
sites. Let B be its bottom end disk. Its k-1 lifted bridge co-cores
Delta_i are disjoint and cut H into a ball. Their wall traces on D_X
are the tree chords of the
[separated-slot chart](incompressible-cheap-pages-and-their-normal-quotient.md).

Round the corners of

    Sigma = B union D_X,

where the disks meet along the k disjoint bottom-slot intervals.
This is an embedded connected subsurface of boundary H. It has Euler
characteristic 2-k and rank k-1. It need not be planar.

Each Delta_i meets Sigma in exactly ONE proper arc: its D_X chord.
It misses B because its event occurs away from the end level. Cutting
all these arcs cuts D_X into k disks, each containing one bottom slot.
Each of those disks is attached to B along its one slot interval.
Their union is therefore a disk. Thus the same co-core cut changes
the pair (H,Sigma) into (a ball, one boundary disk).

Reverse the cuts. Each paired co-core foot meets that boundary disk
in one interval. Reattaching the three-dimensional handle is exactly
thickening the corresponding two-dimensional band attached to the
disk. This reconstructs

    (H,Sigma) = (Sigma times I, Sigma times {0}),

up to a PL homeomorphism of pairs. This is a relative handle
decomposition, not merely the assertion that Sigma generates pi_1(H).
In particular H is a regular neighbourhood of Sigma.

This statement uses the actual co-core intersections. It would not
follow for an arbitrary boundary graph carrying a free basis. Nor does
it give a free straightening of every other marked boundary face into
chosen product coordinates; those faces retain their existing charts.

## A common fan before the remaining wall gluings

Draw a single fan T in D_X joining its reference slot to all other
slots. In each bottom disk draw a star to the k slots. Small collar
adjustments make all endpoints and shared portions literal. The union
of its bottom star with T is a graph spine of Sigma: collapse each
complementary disk sector onto the indicated star and fan. By the
half-product certificate it is also a geometric spine of that half.

Now glue the two halves at D_X only. Choose the SAME fan and the same
disk-sector collapse on that shared disk. The two regular-neighbourhood
descriptions agree there. Hence

    H_X = H_A union_(D_X) H_B

has an actual spine G_X consisting of the two bottom stars and the
shared fan T. Its rank is 2k-2, as it should be for this boundary
connected sum of the two genus-(k-1) handlebodies.

There is a linear-size physical realization of G_X. Its two stars
and one fan each use O(k) edges. If the existing wall chart has a
different triangulation, use the already-established disk collar to
put the fan on a separate middle copy of D_X. No overlay with the old
co-core chord mesh is required to retain this graph.

## A full-fan spine of W

The original W is obtained from H_X by the two remaining disk
gluings, at D_E and the singleton wall disk. Equivalently attach two
one-handles to H_X at those four disk feet. Take one core for each
handle and one leg from each foot to the existing spine. The legs
can be taken through the bottom disk collars, using a single chosen
slot on each foot. They are dangling, boundary-parallel legs before
the handles are attached. Shrinking a disk foot to a neighbourhood of
its chosen slot in its boundary collar gives the standard regular-
neighbourhood description of the handle attachment.

This yields a genuine spine G_0 of W, consisting of the full shared
D_X fan, the bottom stars, and the two chosen core paths. Its rank is
2k and its graph size is O(k). For a rotated D_E gluing, the chosen
core path uses the actual two slot feet selected by that gluing; the
same statement holds. The other incoming E-slot spokes may remain as
marked material, but they are not asserted to be part of this spine.

## The exact remaining exchange problem

The linear repaired graph keeps all incoming f paths, retains all but
one g path per P-orbit, and replaces most full-fan edges by those g
paths. Its rank and fundamental-group basis have already been checked.
To identify this PARTICULAR embedded graph with a spine, one still
needs geometric edge exchanges from G_0: for each of the k-d retained
g paths, exchange an appropriate fan edge across an actual disk whose
interior avoids the current graph, in a compatible orbit-forest order.

Equality of the corresponding free words does not itself provide
such a disk with the required boundary and avoidance. The signed
reflection gives useful homotopies inside a half, but their simultaneous
attachment across the remaining wall is precisely what must be checked.
No such global exchange sequence is proved here.

Even a proof that the repaired graph is a spine would concern its
position INSIDE W. A triangulated S^3 exterior, or a common boundary
page with a cheap sphere cap, is a further construction. No estimate
for that exterior follows from the present regular-neighbourhood
certificate alone.
