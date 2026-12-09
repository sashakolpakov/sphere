# Immediate refund of a two-edge link merger

Consider the two-edge path P-Z-Q in the link of K used by the
[polygonal link merger](polygonal-link-slits.md). The endpoints have
the same colour but distinct true names. The middle and pole have
the other two old colours. Install the balanced digon: its interior
vertex s has the fourth colour, and the two cones on its two
triangles add four tetrahedra. They merge P and Q into one true
name R while retaining the old true Z.

The edge Zs can immediately be collapsed. This removes exactly the
four newly added tetrahedra, preserves the sphere and every old
tetrahedron, and preserves the merger P=Q. It also identifies the
two old physical ZP and ZQ edges into one ZR. The two new KZ
directions remain separate. This is stronger than just deleting
an unused helper from a size estimate: it changes the physical
contacts available for later operations.

## Actual collapse conditions

All tetrahedra at the fresh true vertex s are precisely the four
new cone cells, and all contain Zs. Its endpoints are distinct
ordinary vertices. Write R_1,R_2 for the two boundary RZ edges
of the digon, which come from the previously different true
endpoints P,Q. They are distinct physical edges before the
collapse. The new Rs is one physical edge.

For the bigon test at Zs, the faces with third vertex R give the
path

    ZR_1 -- sR -- ZR_2.

The two cone poles have the same true name K but distinct Ks
edges. Their two faces with Zs give the two separate edges

    (ZK)_1 -- (sK)_1,       (ZK)_2 -- (sK)_2.

The two ZK directions are the split middle direction of the
working K-link. These graphs are disjoint by their other true
endpoint colours and together form a forest.

For the triangular-pillow test, in each cone the two cells have
the same face opposite Z, namely the internal KRs face. Their
faces opposite s are the two cut flanks KRZ. Thus each cone
gives a length-two path between two distinct old flanks. The
four flanks are distinct physical faces; the original two cut
faces had different true P,Q endpoints and occur on four
distinct coloured tetrahedra. The two new middle faces belong
to different cone-pole occurrences. This graph is also a forest.

These are the ordinary closed-manifold edge-collapse tests used
in the [private bridge refund](radial-child-groups.md). They
show that the collapse is legal on every instance of the stated
two-edge merger, not merely on an initial join. No previously
existing vertex is merged with another by this collapse; only
the fresh s is absorbed into Z. The old end-name merger already
occurred in the digon insertion.

Each flattened two-cell chain reconnects two original faces missing
the centre's colour, with their colour-preserving corner map. The
old four-colouring therefore remains valid after the refund, which
is needed for the subsequent coloured path and cycle operations.

In the link of the merged endpoint R, the exterior path

    (RZ)_1 -- Rs -- (RZ)_2

is identified to one direction. In particular the final hub
broadcast of [batched separators](batched-hub-separators.md)
can refund each of its four-cell digons immediately. Its two
contacts R_0,R_i then become the SAME physical direction in
the restored hub link. Subsequent broadcasts still have distinct
true hub endpoints until joined, so the same local argument
applies successively.

## Repeated writes using only the separating caps

The first two-edge station merger in the three-stage write can
also be refunded immediately. Let eta be a simple old path of
length d between the selected U-to-station directions in
lk(U) minus the working K direction. The refund identifies
its endpoints and preserves all its edges and other vertices.
It becomes a simple properly coloured cycle of length d.

This cycle separates the two current K directions. Before the
refund the new quadrilateral had boundary P_1,K_1,P_2,K_2,
and eta lay in its complementary disk between P_1 and P_2.
The refund removes the quadrilateral and pairs its two boundary
edges at each K_i, identifying P_1 with P_2. The two disks cut
off by eta close on their respective K_i sides. This gives the
required separation in the new sphere link.

Split U along this cycle using the ordinary balanced disk caps.
There are now two distinct true hubs, each still adjacent in
the K-link to the one working representative of the newly
merged station. Join those hubs by another refunded two-edge
merger through that representative. All original unused
stations again have contacts to one actual working KU edge.
The passive V-link remains untouched throughout.

Only the middle caps add cells. The disk construction has at
most d triangles, so this version costs at most 2d tetrahedra
per write. In particular the existing repeated arbitrary-pair
and shared-class construction continues to work with its usual
marked inverse. Its controlling quantity is still the total
length of the chosen exterior paths; the refund alone gives
no subentropy estimate on that sum.

## Verification and limitation

Root derived the collapse test from the four actual cone cells.
The [native verifier](verify_refunded_hub_write.py) independently
checks each private star and legal edge collapse, the physical
ZR identification, the closed eta cycle after the first refund,
and all later working contacts. One deterministic history has
six crossing pairs followed by three mergers of existing
classes. It gives nine complete writes, 96 to 178 tetrahedra,
with the exact passive readout and a single working hub after
every write. All outputs are recognized as spheres. This is a
local and iterative consistency check, not a growth experiment.

Earlier consolidated contacts can be split by a later separator
passing through them. The lemma does not identify arbitrary
equal-name physical directions, nor does it remove a separator's
cost or its effect on other archived classes. Any application
to a persistent common exterior centre must prove that custody
separately.

## Caps rooted at the merged physical contact

After the first refund the simple eta cycle has one distinguished
boundary vertex R, the coalesced endpoint direction. There is a
balanced cap disk with this SAME boundary, at most 2d triangles,
and every vertex at graph distance at most two from R.

For d>=3 start with the formal polygon fan from R. A boundary
vertex v of the same colour as R is not adjacent to another such
vertex. Replace the two formal fan triangles at v by a triangulation
of the quadrilateral R,a,v,b, where a,b are its boundary neighbours.
If their colours differ, use the diagonal ab. If they agree, cone
the quadrilateral from a fresh point of the third colour. The first
case has two balanced triangles and the second has four. All other
fan triangles already use three different colours. The quadrilateral
interiors are disjoint. A same-colour v reaches R through a or the
fresh cone point; every other boundary vertex is adjacent to R.
Each added cone point is also adjacent to R. The triangle bound
follows by charging at most twice the original fan size. For d=2
use the two-triangle balanced digon; its two boundary vertices
are already adjacent.

Use identical copies of this disk on the two sides of the U split.
The last refunded merger identifies the two R contacts physically.
Thus EVERY vertex of both cap copies is within two exterior edges
of one actual UR direction. This yields the following distance
bound. For an old exterior direction x and any surviving old
occurrence x' of it,

    dist_new(x', R) <= dist_old(x, eta) + 2,

where both distances avoid the working K direction. Stop an old
shortest path at its first encounter with eta. Its interior misses
the separator and stays intact on one side. The cap supplies the
last two edges, and the final refund joins its endpoint to the
single common R. The argument applies to every daughter of a
separator vertex as well. It does not require distinct true names
at different boundary positions; the cycle and the paths use
physical directions.

This choice costs at most 4d cells for the two caps. It is an
alternative to the smaller <=2d arbitrary balanced-cap bound,
with a stronger rooted distance guarantee. The native verifier's
--rooted option carries the same nine crossing/shared-class writes
to a 192-cell sphere. After every write it checks the inequality
on ALL old direction occurrences and radius two on ALL new cap
directions, excluding the actual working K germ throughout.
All native source records and future working contacts also pass.

The distance bound compresses the path of one completed write.
The sum of future path lengths, and which old common contacts
are split by later paths, still need a separate global estimate.

There is also a nonexpansion statement for this chosen root:

    dist_new(x', R) <= dist_old(x, R).

To prove it, stop an old shortest path from x to R when it first
hits eta at u. Let ell be the length of its remaining suffix to R.
If ell>=2, the new cap route has length at most ell. If ell=1,
u has a different colour from R, and the rooted cap has a direct
Ru edge. If ell=0 it is R itself. The old prefix survives on its
appropriate side. This applies to every daughter when x is cut
by eta. The native --rooted check now verifies this stronger
inequality for every old direction occurrence as well.

Consequently a whole single-bin batch can consume an exterior
connector tree S at cost at most 4|E(S)|+8t, where S contains
the root and t distinct true classes to be merged into it. This
gives a sequential version of the earlier batched-tree construction,
with one common physical root contact and radius two on the used
tree. Keep the unused part of the original S as a forest. Its
components attach to the used subtree at one vertex each. Choose
an as-yet unmerged target and follow its component to its attachment,
using a current path of length at most two from that attachment
to R. Initially the used subtree is just R. After a write the
newly traversed original tree edges become used; all their daughter
vertices are within two edges of R. Previously used vertices retain
that bound by nonexpansion. Witness paths to them can be kept
inside the used edges and cap material, so they do not cut an
unused original-tree component except at its attachment.

Each original edge of S is traversed as unused at most once.
The sum of path lengths is at most |E(S)|+2t; each cap operation
costs at most four times its path length. If some chosen target
name has already joined R, skip it. A path may be shortened at
the first required terminal it encounters. These choices preserve
the rooted-forest induction without requiring unused terminals
to be leaves of S. Source readout still uses the untouched V-link.
Using the same root throughout the batch is essential. The
argument does not price all bins or preserve distances to each
of their different roots simultaneously.

## Independent review of the refund and separating curve

The independent inverse review checked both flattening tests in the
four-coloured face table. The two pre-slit cut faces have different
true vertices of the same colour. No old tetrahedron can contain
both, and a coloured tetrahedron has just one face missing the fourth
colour. Opening the faces therefore gives the four separate flanks
used in the triangular-pillow forest. Within each cone the middle
face KRs joins only its two flanks. In the bigon forest the two
old ZR ends are distinct before flattening, the new Rs joins them,
and each Ks is a separate leaf in the other colour class. The
collapse removes the four new cells and sews surviving faces by
their corresponding old colours.

At the first merger the old path eta avoided the unique old K germ
in the U-link. On the complementary disk of the quadrilateral it
therefore meets the quadrilateral only at P1 and P2. Its two sides
cut that disk into disks containing the K1 and K2 boundary arcs,
respectively. When the boundary edges at each K germ are paired by
the refund, eta closes to a Jordan curve with those two germs on
opposite sides. Length two is allowed: the two surviving edges of
eta are distinct physical edges. In the final broadcast the same
four-cell test identifies the two selected exterior contacts while
the split working-link directions at the middle station stay
distinct. These incidence checks justify iteration. They leave the
sum of separating path lengths as a separate cost.

The inverse agent also independently checked the rooted caps,
nonexpansion and sequential tree batch. For a same-colour boundary
vertex the two replaced fan triangles have disjoint interiors from
all other replacements; the unchanged boundary edges include the
ones needed when an old root distance is one. For the batch,
remove the closed used subtree from S: each unused component has
one attaching original edge, whose endpoint follows a particular
daughter after a split. The at-most-two-edge certificates to used
daughters can be updated entirely inside used edges and new caps.
Traversing an unused branch only as far as its first required
terminal leaves every other component intact. This prices each
original tree edge once and each actual class union once, proving
the stated 4|E(S)|+8t bound with the common-root hypothesis.
