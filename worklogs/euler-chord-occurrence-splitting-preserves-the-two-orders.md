# Splitting an Euler chord into two cubic belts

The Euler-cut construction admits an actual relative stabilization that
reduces every four-crossing private-chord belt to two belts with at most
three crossings each. It preserves the original pairing and both endpoint
orders after collapsing adjacent two-seat blocks. The construction costs
a constant per original chamber. It introduces no new arbitrary matching
of the two feet.

## The local oriented replacement

Let a chord tube be a genuine product D^2 x I between its two station
balls. On its lateral annulus the old complementary disk boundaries have
at most four longitudinal passages, counted with physical multiplicity.
Choose two consecutive passages for one group and the remaining two for
the other. If some of the four possible passages are absent, use the same
four-lane template with those lanes empty. Transport this partition by
the actual tube product to the other foot. The boundary orientations on
the two feet are opposite; this is not an independent choice of a second
partition.

Replace the old tube by two parallel subtubes, keeping the station balls.
At each foot put the two new spot disks in the old spot, with their old
passage leads on the outward sides. The two groups are consecutive, so
these leads can be kept disjoint. Join the inner sides of the two spots
by one seam. The seam and its transported mate, together with the two
longitudinal sides, bound a rectangle delta in the region between the
subtubes. It is a properly embedded disk in the new complementary
handlebody. Its boundary misses all the old disk boundaries.

More intrinsically, the cross-section left between the two subtubes is a
pair of pants. Cutting it along the seam joining its two inner boundary
circles gives an annulus. Consequently cutting the new exterior on delta
recovers the old exterior with a product collar. Lift the old disk system
through this identification. Cutting on these old disks and delta gives
exactly the old cut-open ball, with collars. Thus this is a genuine
Heegaard stabilization of the same oriented sphere, relative to the
exterior of the local chart. No normal-generation-only argument is used.

Orient both new tubes from the old source to the old target. The delta
boundary goes once forward on one and backward on the other; its word is
x_0 x_1^{-1}, up to the common base path and orientation. Every old signed
passage keeps its sign. Each daughter belt therefore meets at most two
old disk passages and delta once. Its total unsigned intersection count
is at most three. Repeated passages of the same old disk cause no change:
they are separate lanes in this construction.

This is the two-group version of the
[occurrence-splitting construction](wirtinger-normal-generation-and-spotted-sphere-geometry.md).
Its pair-of-pants, seams and four lanes have bounded triangulated charts.
All replacements can be performed simultaneously in the disjoint
private-chord neighbourhoods.

## Why the Euler chart supplies exactly these hypotheses

In a tetrahedron, an Euler visit partition divides its four facet ports
into two pairs. The private chord joins the two resulting trivalent
stations. Its transverse disk is the quadrilateral separating those two
pairs. The quadrilateral crosses exactly the four tetrahedral edge
occurrences between the two pairs. Hence the boundaries of the retained
primal co-core disks cross the chord belt at most four times. The four
possible passages have the cyclic order of this quadrilateral and are
longitudinal in the private-chord product.

The chosen two groups of beta passages do not have to encode the original
two pairs of facet ports. The latter already determine the two station
locations. We may choose any consecutive two-and-two split of the four
product lanes. This distinction avoids a spurious nonconsecutive-foot
registration requirement.

The four facet ports and all their exterior identifications remain fixed.
The replacement is made in each parameter tetrahedron, so repeated true
vertices or edges and self-glued exterior facets do not identify its
private supports. The total added mesh and disk stock are O(N) for an
N-chamber Euler construction. Each split raises the handlebody genus by
one and adds exactly the one complementary disk delta; completeness and
balance are preserved. Any distinguished bridge belt remains subject to
its previous bound, not to the new ordinary-belt bound of three.

## The two endpoint readings

At either old station, arrange the two new seats consecutively in a small
interval of its visiting rim. This is a bounded local chart relative to
the ends of that interval and to the old four-lane leads. Do this at both
ends of every chord. It replaces an old source occurrence i by a block
(i,0),(i,1), and an old target occurrence by the corresponding adjacent
two-seat block. The actual product may reverse the internal order in the
target block. A single binary local flag records this, if the reading
convention does not already fix it.

Collapsing every such block gives exactly the two old cyclic orders and
the old chord pairing. There is no movement of one old station past
another. If the original permutation is pi, the new permutation has
the block form

    (i,e) -> (pi(i), rho_i(e)),  rho_i in S_2.

For an unoriented matching the maps on the two ends of a chord are mutual
inverses, so the inflated matching is again an involution. The original
matching is recovered by the prescribed local block collapse; at most a
bounded number of local flags per old chamber are required.

There is a more economical reading for the actual Euler source, pointed
out independently by Receipts. For a chord joining stations i and j,
orient one daughter i to j and the other j to i. Every old station then
has precisely one source seat L_i and one target seat R_i. Put these in
the local rim order L_i,R_i. The 2N daughter strands directly realize the
original involution sigma on the 2N Euler stations: L_i joins
R_sigma(i). No further tube duplication is needed. Each of these strands
already has the three-crossing certificate proved above. The ordinary
two longitudinal surface tracks on each tube, when forming the closed
Hamiltonian dipole, are surface edges rather than additional tubes; they
do not require a second occurrence-splitting operation. Both prescribed
Hamiltonian readings are therefore retained at the original station
scale, with only fixed local charts.

This proves a linear-cost transfer of the Euler source to a certificate
with ordinary belts of degree at most three. It does not provide new
low-cost permutations beyond those already realized by the original
sphere.

Receipts independently checked the Euler-specific issue: the facet-port
partition imposes no additional nonconsecutive beta-lane partition, and
the internal order of adjacent daughter seats is only a local reversal.
