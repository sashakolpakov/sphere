# Two-cell class tethers and a tree-slit successor

This continues the actual occurrences in
[the private r-way write](interleaved-register-resets-and-private-r-way-writes.md).
It gives a material class-identity edge and then a native successor move
on the resulting fragmented working chart. Neither step asserts a
sublogarithmic cost for arbitrary future requests.

## A physical identity edge at each source detachment

In a source's guard-pair b split, let b_in and b_out be the short and
long daughters, and let v be the fresh opposite centre. The four new
cap tetrahedra give one common physical Kv edge. Its link has one
direction b_in and one b_out. Before either guard switch, make a 0-to-2
move there using the actual Kv b_in and Kv b_out faces.

The two added tetrahedra have corner names K,v,b_in,b_out. Their new
degree-two edge is a real b_in--b_out edge. They contain no z, so neither
subsequent guard switch opens one of their faces. The two switches
still have distinct true tips and preserve S^3. They unite the U tips
and the zU radials, but they attach the two old KU radials to DIFFERENT
daughter Kv edges. Thus this identity edge costs exactly two tetrahedra
and one additional physical K working direction.

For an r-way write, keep this edge at each of its r-1 source resets.
The total added cost is 8r-6. At the end there is one true U, r physical
KU edges and one common zU edge. Both working b radials remain common.
The retained w receipt still has its original selected Kz faces.

The identity edges can be retained through later admissible writes.
A later U cut or guard switch opens only faces containing z, whereas
these pillow cells contain no z. A b split can distribute the old
identity edges incident to b among its two daughters, but it does not
delete their interiors. Adding the next identity edge reconnects those
daughters. Starting with a class vertex, this operation replaces a
vertex of its identity tree by two vertices joined by one new edge;
it therefore preserves a connected tree. Different classes are never
joined. The word 'admissible' here retains the actual lookup hypotheses:
the next selected U arcs must lie in the specified common chart, and
each guard pair must have the required b chart. Fragmented access is
not silently restored by the tree identity invariant.

At a selected source edge, the w face and the unique class-daughter b
face use the SAME physical Kz edge. Hence finite receipt/source roles,
the physical slot edge and the connected component of the marked
identity forest recover the source's class. No original ordering of
the detached source circles is needed for this readout. Several initial
classes can be formed by splitting b into prescribed contiguous sectors;
the fresh centre of that initial split and its retained boundary slots
give a fixed cyclic root chart for those classes. Source guard triples
are reserved strictly inside the sectors. This is a concrete initializer
for class roots, not a claim of unrestricted repeated access.

There is a precise scope limit. While every receipt has one common Kw
direction and all identity edges are these K pillows, the whole decoded
receipt--class incidence graph is a minor of lk(K). Contract each class
tree and the slot-to-class edges in that sphere. Such records are planar.
Here the common Kb radial invariant puts every source attachment in
the same link-connected class tree. An arbitrary true-vertex identity
tree without this germ condition would not justify the minor claim.
The successor below changes this hypothesis by giving one receipt many
distinct physical Kw directions. Symmetrically, a pillow at zv gives a
class edge with no K corner and exchanges the roles of the two radial
families.

## Cutting an embedded tree in the working link

Suppose selected working faces give the edges of an embedded tree F in
lk(U), with r edges. Its vertices are PHYSICAL directions at U, even
when several have the same ambient true name. No selected edge is a
loop in this link; each selected face has three distinct true corner
names. Require also that their opposite physical edges ab are distinct
when claiming those material edge identities are preserved. There is
a native replacement adding 2r tetrahedra
and one fresh true receipt w, keeping just one continuing true U.
Every selected old triangular face Ua b is replaced by two cap cells,
and w has the actual ab face on the same selected physical edge ab.

An elementary factorization proves the relative PL claim, including
the repeated boundary occurrences produced by cutting a tree. For its
first edge ab, insert a two-tetrahedron triangular pillow at the actual
Uab face. The two new Uab w tetrahedra are paired along their three
faces through w and attach on the two old Uab banks. This is a ball
inserted in a triangular-face collar; it introduces w and no new U.

Now add the remaining edges in a rooted leaf order. If ab is the next
edge, a is in the current tree and the physical b direction is new.
Cutting the current tree divides the old Ua direction into its actual
angular components. The selected Uab face belongs to one such component;
that same component has a boundary Uaw face from the current w cap.
Perform the native 0-to-2 move on that physical Ua edge at these two
face occurrences. Its two new cells extend the cap to b. The boundary
walk changes by replacing its a corner by a--b--a, precisely the boundary
walk of the enlarged tree. Induction gives the stated face table and
2r cost. All intermediate spaces are S^3 by these relative ball moves.
There is no need to assume that the cut disk's boundary maps injectively
back to the old sphere.

Equivalently, unjoin the r selected old faces and attach one cap
tetrahedron to every exposed bank. Pair caps across each selected ab
edge. Pair each of the other cap faces according to its actual Ua or
Ub edge component in the CUT complex. Every such component has two
exposed banks. These physical component keys, rather than equal true
endpoint names, determine the required identifications.

## The star successor and all untouched contacts

Apply this to r contacts having r distinct KU directions and a single
common zU direction. Their link edges form a star with centre z and r
K leaves. Cutting it leaves one U, preserves each of the r K directions,
and splits zU into r physical directions. The new receipt has:

* r distinct physical Kw edges, one for each K leaf;
* one physical zw edge;
* one physical Uw edge.

On the old zU link circle, the r selected face occurrences divide the
circle into r angular intervals. Each virgin contact goes to exactly
the zU daughter containing its old occurrence. Its KU edge is unchanged.
In particular, virgin contacts on the two sides of a selected leaf
contact have the same KU edge but different zU edges. The one-direction
z invariant has genuinely been consumed. When both sides at every leaf
carry virgin contacts, the resulting K/z bank incidence is the cycle
obtained from these consecutive angular intervals, not a common star.

All old receipt faces that omit U survive, as do the identity-edge
interiors above. In the explicit tethered input, neither the old
identity tree nor either working b radial changes. Therefore this is
a successful next operation with genuine class readout. A cheap way
to connect an arbitrary further set of requested contacts by an actual
tree in the updated U link remains a separate geometric requirement.

## Native verification

[verify_interleaved_two_hub_reset.py](verify_interleaved_two_hub_reset.py)
checks tethered writes of arities 2, 3 and 4. For each it verifies the
actual class edge tree, the selected slot-to-class face, and the exact
radial counts. It then performs the star successor with a virgin slot
on each side of every selected contact. The native 0-to-2 factorization
is also run independently of the simultaneous boundary-component
pairing implementation. Both implementations preserve S^3, the old
receipt faces and identity edges, and produce the stated physical
direction inventory. The archival tests below bring the total to
eighteen passing local fixtures.

## Private needles make the requested contacts a forest

There is a constant-cost preparation that removes cycles from the
REQUESTED contact set without claiming cheap access to it. Work in the
actual register above, where an actual working face UKz has two distinct
incident tetrahedra, each with four distinct true corners and with U
occurring once. Stellar-subdivide that face at a private new vertex m.
The two old tetrahedra become six, so the exact cost is four tetrahedra.
In lk(U), its old K--z edge becomes the path K--m--z.

The old physical Kz edge and its class-owner face Kzb are unchanged.
The subdivided face has ONE physical helper subface mKz, shared by the
two new tetrahedra that omit U. This is one face with two banks, not two
helper faces. It uses the same physical Kz edge as the old owner face.
Retain that actual helper occurrence with a fixed helper role.

For each requested slot choose the needle K--m, namely one actual UKm
face. Use distinct private vertices m within one request. The requested
needles form a forest in lk(U): every m direction is a private leaf,
even if several K directions have the same true endpoint name, or the
old K--z contacts formed parallel edges or cycles. Their opposite Km
edges are distinct physical edges. Thus the contact-cycle obstruction
has been removed at four tetrahedra per prepared slot.

Suppose an actual admissible link tree F containing those chosen
needles is supplied, with L edges and the physical-face hypotheses of
the tree-slit theorem above. Apply that theorem. Its new receipt w has
an actual face wKm at every requested needle, using the same physical
Km edge as the helper mKz. Mark these requested cap faces with a DATA
role; cap faces for connector edges are not DATA. The two-step physical
incidence

    DATA face wKm -- physical Km edge -- helper face mKz

recovers the exact old slot Kz. Its unchanged owner face Kzb and the
marked class identity forest then recover the class. This decoder uses
face occurrences and physical edges, not an equality of true vertex
names. A connector that happens to touch another prepared needle
cannot create a false bucket entry because its cap face lacks the DATA
role. The helper and DATA roles use a fixed finite palette.

If s slots are prepared once, initialization costs exactly 4s
tetrahedra. A later request costs exactly 2L for its supplied tree; if
its r slots are prepared only at that time, the cost is 4r+2L. No
Steiner-tree bound is asserted. In particular, the purely graph-theoretic
extension of a forest to a spanning tree does not silently certify any
additional physical-edge hypotheses required of its connector faces.

The preparation survives repeated U-tree cuts. The helper mKz, owner
face Kzb and every old DATA face wKm omit U, so those actual faces
survive. The opposite Km edge also survives under the stated material
edge hypotheses. A selected UKm lookup face is replaced by its two
old-bank cap attachments, each still an actual UKm face; an unselected
lookup face stays. Consequently at least one usable lookup occurrence
remains for each prepared m. A later request chooses one such physical
occurrence, and may reuse the same m used in an earlier request.
Different m's still supply different leaf directions, even after their
Um or UK directions have fragmented. This proves reuse of the slot
identity and its needle preparation, not reuse of a common working
bank or a bound on the next L.

This custody assertion is restricted to the later U-tree operations
just described and the already checked class identity moves. Any other
operation touching helpers or DATA faces needs its own relative check.
The exact four-cell preparation is likewise asserted for the checked
all-distinct register, not for an arbitrary self-adjacent triangular
face. The local face-star and physical helper count were independently
checked by the receipts agent; no extra native run is claimed here.

## Archiving a tree receipt as a uniformly backed polygon

The tree write has a further relative replacement. Let its tree have
s >= 2 edges and let w be its fresh receipt. There is one physical Uw
edge. All 2s new cap tetrahedra contain that edge, and they are its
entire parameter star (Uw)*C_(2s). The cyclic link has one edge for
every side of the tree boundary walk. Its distinct polygon corners
are occurrences; their true ambient names can repeat. In the working
U link these are the distinct sector copies of the tree vertices, so
their rim is a simple 2s-cycle there.

Choose any triangulation D of this polygon using its boundary vertices.
Replace the edge-star bipyramid by U*D union_D w*D. Both parameter
balls have the same boundary U*C_(2s) union w*C_(2s). Use precisely
the old boundary face maps, including the pairings of w-side rim
faces with other w-side rim faces. Thus the replacement descends
through every old ambient boundary identification. It is a relative
PL ball replacement even with repeated true names on the polygon.

Every old receipt face w*e is on the w-side rim, so its actual
identification with the selected physical edge e is retained. All
preexisting cells and faces outside the cap star retain their maps.
In particular, a private-needle helper mKz and every earlier DATA
face survive. No Uw edge remains. The new working region is literally
the polygon D, every triangle of which has the ACTUAL opposite core w:
the U cone and the w cone are glued along that very triangle.

There are 2(2s-2) new tetrahedra in place of 2s cap tetrahedra. Combined
with the tree write, the surplus is therefore 4s-4. For s=1, fill
the two-edge polygon with a private interior vertex and two triangles
instead; the same argument gives a fixed four-tetrahedron surplus.

For any other triangulation D' of the same polygon, replace the two
cones on D by the two cones on D', retaining every rim face map.
The tetrahedron count is unchanged and all rim DATA faces persist.
This does not authorize merging adjacent regions across a protected
helper or DATA face, or erasing their boundary registration.

The native archive verifier rebuilds the complement, walks the actual
Uw edge link, fans its 2s-gon, and copies every old boundary gluing and
corner permutation. It retains the cap boundary's self-pairings. For
s=2,3,4 the archive recognizes S^3, has no Uw edge, preserves the new
selected-slot faces and tested old receipts, and has the exact stated
size. These are the final three fixtures of the linked verifier.
Routing independently checked the relative-ball proof and cone backing.
The aggregate number of regions and interfaces crossed by later
requests still requires a bound; no such bound follows from this move
alone.
