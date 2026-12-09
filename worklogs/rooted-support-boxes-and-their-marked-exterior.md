# Rooted support boxes and their stationary-strand exterior

This supplies the topology of the proposed point-push assembly.
It does not supply its short marked complementary disks or its
linear bank-interface certificate.

## Supports in one thickened planar tree

Let D be a disk, p an interior root, and q_1,...,q_g distinct
interior leaves of an embedded planar tree T rooted at p. No
root-to-leaf path contains another leaf. Choose disjoint small
vertex pads and thin edge rectangles. The support disk D_j is
the union of the pads and rectangles along the path from p to q_j.
Choose the branch-pad cuts consistently. Then D_i intersect D_j
is exactly the disk around their common initial path, with its
terminal branch pad cut on the prescribed sides. In particular
it is a disk containing the same small root pad. Their union is
also a disk. Supports stay away from boundary(D).

For a request sequence b_1,...,b_m, place

    B_i = D_(b_i) x [t_i,t_(i+1)]

in consecutive slabs of D x I. Add small root-only initial and
final slabs if desired; these ensure that none of the leaf strands
meets the support union at the outside top and bottom faces.
Nonconsecutive slab interiors are disjoint. A new box meets the
preceding union in its actual common-prefix disk on the current
top plane. Gluing a ball to a ball along a boundary disk preserves
ballhood. Therefore V=union B_i is a PL three-ball, with corners.

This statement is about full physical support disks. It does not
identify their adapted fan triangulations on an overlap for free.

## Relative unknottedness of the unmarked support union

Ballhood alone would not identify the complement. Here V has
additional planar-level structure. At a slab transition round the
corners by shrinking the old support disk to the common-prefix
disk and then expanding to the new support disk. These nested
disk changes can be made in an arbitrarily small time collar.
They are ambient isotopies supported in the union of the two
planar support disks. The root remains inside every intermediate
disk. This rounds the original disk-attachment boundary without
changing the ambient pair up to a boundary-compatible isotopy.

Choose a small side arc delta from boundary(D) to a common rear
boundary arc of the root pad, avoiding all outgoing tree corridors.
All support disks have the same rear boundary there. The planar
disk isotopies can fix delta and that rear arc. A continuous
family of ambient disk homeomorphisms, fixing boundary(D) and
delta, now carries the rounded support slices to one fixed root
disk R. Extending level by level gives a homeomorphism

    (D x I, V) -> (D x I, R x I).

Thus the unmarked exterior is an annulus times I, hence a solid
torus. The actual rectangle delta x I is a properly embedded
meridian disk of that exterior; cutting there gives a ball.
Its two long sides are the fixed outer and rear-root rails.
This conclusion uses the planar slice isotopy, not ballhood
alone. The isotopy does not preserve the stationary leaf strands.

## Retaining the stationary leaf arcs: still a handlebody

There is also a topological statement with all stationary arcs
retained, although it does not give a short relative mesh.
Cap the outside of D x I by a ball O in S^3. Let A be a regular
neighbourhood of O, V, and all vertical leaf arcs q_j x I.
Use the root-only initial and final slabs just described. Merge
consecutive identical requests into runs, and let b be their
number. The complementary manifold S^3 minus int(A) is a
handlebody of genus g+1+b.

Here is a direct unknottedness proof. The pair consisting of V
and its intersection intervals with the leaf arcs has a spine
given by the root vertical arc and one horizontal tree-path
finger for each run, at a distinct height in that run. The leaf
vertical arcs restore the same marked incidence graph. This
spine description follows by collapsing each thickened path
rectangle to its root rail and one central finger; consecutive
copies in one run collapse together. Taking regular neighbourhoods
recovers A, up to the usual small collars.

Start with O and the g+1 vertical root and leaf arcs. Their
regular neighbourhood is the standard unknotted genus-(g+1)
handlebody. Add the fingers in increasing height order. The
new finger at height s follows one simple path P_j from the
root to leaf j. The rectangle

    P_j x [s,1]

has interior disjoint from all older fingers, which lie below s,
and from all other vertical leaf arcs, since P_j avoids their
leaves. Its remaining three sides run along the root rail, the
top cap O, and the selected leaf rail. After a small push to the
existing boundary it is a boundary-parallelism disk for the new
finger. Adding its tube to A therefore drills a boundary-parallel
proper arc from the complementary handlebody. Both sides remain
handlebodies and their genus increases by one. Induction proves
the assertion and the stated genus.

The initial and final idle slabs matter only to the displayed
genus formula. Without them, leaf intervals reaching the outside
end faces are absorbed into O and the corresponding redundant
fingers are omitted.

## What is and is not paid

The boundary-parallelism rectangle for a finger is disjoint from
OLDER fingers. It can meet later fingers along common prefixes.
Thus these rectangles are not a simultaneous final complementary
disk system. Making the inductively supplied disks disjoint can
introduce additional bands and long boundary traces. No short
disk-system estimate is inferred from the handlebody proof.

The local corridor fan meshes remain available, with O(1) rows
per request and O(log g) sectors when the tree has logarithmic
depth. The new topology allows the exterior to be treated as one
marked handlebody rather than a presumed collection of separately
fixed tetrahedra. A useful next step must price its ACTUAL
stationary-arc registration and its compatible bank maps, or give
short final complementary disks. The solid-torus simplification
cannot be used after silently forgetting those stationary arcs.
