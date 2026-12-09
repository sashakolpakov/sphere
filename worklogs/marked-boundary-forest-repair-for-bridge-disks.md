# Preserving marked disks in a boundary-forest contraction

This is a conditional refinement of
contracting-a-working-colour-forest-with-linear-exceptions.md.
It prices the marked-pair repair once the required mixed mesh
already exists. It does not construct the global stationary-rail
mesh or bound the traffic on its unselected edges.

## Hypotheses and conclusion

Assume the hypotheses of the colour-forest contraction theorem:
h exceptional tetrahedra, r physical opposite-colour edges in
ordinary tetrahedra, and a selected physical colour forest F.
Keep also disjoint embedded triangulated disks S_j, with p total
marked triangles. Every selected edge lies in the boundary of
one S_j. Its components are proper boundary subarcs, not a whole
boundary circle. The marked disk triangulations are genuine as
embedded surfaces; occurrences of their physical edges and faces
are retained. Mark all their boundary arcs, including the intended
stationary gaps and outside arcs.

Other fixed marked pieces, such as the outside ball, may be
included with their boundary triangles in the marked stock. Their
triangles contain no selected edge. Each component of the selected
forest meets their union in at most its one specified endpoint
vertex, so different outside vertices are never merged. A marked knot K has
no selected vertex. Its prescribed transverse intersections with
the S_j are retained vertices of the marked disk charts. All this
initial marked stock is assumed to have size O(h+p).

There is a refinement of the forest repair, with O(h+r+p) added
cells, for which the induced map on each marked disk is the
intended boundary-forest quotient S_j/F. The result is again an
embedded disk, with its unselected boundary edges still distinct
physical edges. The marked outside pieces and the knot retain
their incidence data; the signed disk crossings are unchanged.
The final tetrahedron estimate is

    T - sum_(e in F) q_e + O(h+r+p).

Here q_e counts the original ordinary sectors on e, as in the
unmarked theorem. The theorem's native legality tests remain part
of the construction; a topological boundary-arc quotient alone
does not replace them.

## Make surviving marked faces immune to flank pairings

Flag every tetrahedron incident to a marked triangle, in addition
to the unmarked repair's flagged stock. Centre these tetrahedra,
then stellar-subdivide every marked triangle at its own private
face centre. This uses O(p) cells and retains every original edge,
including every edge of F.

If a marked triangle has original vertices a,b,c and new centre w,
its three children are wab,wbc,wca. Each child and each of its two
incident tetrahedra contains just its one indicated ORIGINAL edge,
ab, bc or ca. The other corners are private face and cell centres.
If that original edge is selected, the child is a selected page;
otherwise neither adjacent tetrahedron contains a selected edge.
In particular a surviving marked child face can never be a flank
of a selected-edge tetrahedron. Later collapses do not turn an
unselected physical original edge into an edge of F. Endpoint-name
aliases are not physical-edge identifications.

This argument also covers a triangle whose two original vertices
belong to F but whose joining physical edge is not selected. It
is the presence of a selected EDGE, not the number of selected
vertex names, that matters.

## Keep distinct old marked radial edges distinct

The remaining possible unwanted change is an identification of
two old marked edges by radial pairings of unmarked pages.
In each old opposite-colour vertex link, take the radial graph
used in the original forest proof. Designate as terminals its
vertices representing distinct surviving old marked edge
directions. The sum of the numbers of these terminals is O(p+h).

First break the ordinary cycles as in that proof. In each
resulting tree, remove at most k-1 further graph edges so that
its k terminals lie in different components. For example, take
the minimal subtree containing the terminals and cut it to
separate them one at a time. This is an existence statement
about the actual finite radial tree, not about endpoint labels.
Across all graphs the extra number of removed pairings is
O(p+h).

Every such pairing is an actual page on a selected edge. Centre
its two incident tetrahedra and star that page, exactly as in
the original radial repair. It no longer pairs the old radial
directions at that old vertex. The new private-centre pairings
are subforests of F, as in the original proof. These additional
pages are unmarked: all desired marked pages were already
replaced by their private-centred versions. Thus this repair
does not erase a desired marked identification.

At a private marked face centre w, the selected pages pair the
directions wa,wb,wc along precisely the selected original edges
of its triangle. Those edges are a subforest of F. These are
the desired identifications, and there are no other selected
pages at w. All the original radial and flank legality proofs
therefore still apply. Surviving marked faces never enter a
flank-pair graph, by the preceding section.

## Identify the resulting marked pair

An original marked disk triangle has zero, one or two selected
boundary edges; three would be a cycle in F. After its private
fan is inserted, the selected pages disappear and the prescribed
private spokes are paired. The surviving patch is respectively
a triangle disk, a two-triangle bigon disk, or a one-triangle
monogon disk. Parallel physical edges and distinct occurrences
are retained. These patches realize the original triangle's
quotient by its selected edges, relative to all unselected old
edge occurrences.

No two surviving marked old edges are identified accidentally,
no two surviving marked faces are paired together, and the only
old vertex identifications are those of F. Gluing the private
patches consequently gives exactly S_j/F. Contracting proper
boundary subarcs of a disk gives a disk. The components for
different S_j remain distinct, and the retained stationary gap
and outside arc are never identified as physical edges.

The same face protection keeps the marked outside-piece charts
as their prescribed subdivisions. K has no selected vertex, so
its edges are neither selected nor radial-pair edges. Its marked
intersection vertices remain fixed and interior to the disk
quotients. In the link of such a vertex, the marked disk circle
is not pinched: the extra radial separation prevents two distinct
marked directions being joined, and the marked face subdivisions
retain its arcs. The two K directions remain on their original
sides. Thus the local relative disk/half-ball map retains the
transverse signed crossing, not only the abstract disk topology.
If desired, a bounded subdivision of each surviving private
patch restores a conventional transverse marked chart; its
cost is O(p), including bigon and monogon patches.

The total exceptional and feedback stock added to the original
proof is O(p+h), establishing the displayed surcharge. This does
not bound p in a prospective construction. In particular, if the
initial bridge disks require a high-degree collar with many marked
triangles, this lemma charges those triangles. A stationary-rail
application still needs its simultaneous ordinary mixed mesh,
O(m+g) marked stock, nonselected-traffic bound and compatible row
inventory.

## Independent routing review

Routing checked the auxiliary-graph extension and the marked patches.
After centring the marked-face incident cells and the marked faces,
each descendant touching a marked child contains only that child's
one original edge and private centres. The correct condition is that
this physical edge is not selected; two of its endpoint names may
belong to F without creating a selected edge. Hence surviving marked
faces do not occur among any later selected-edge flank pairs.

Old marked radial edges are the remaining possible edge aliases.
After cycle breaking, a radial tree with k marked directions can
be cut into components containing at most one of them by at most
k-1 further cuts. There are O(p+h) such directions. Private marked
face centres are separate: their desired pairings use only the
selected boundary edges of their own original triangle, hence are
subforests and need no terminal separation. The page stars replacing
the extra old-vertex pairings introduce fresh directions and do not
reinstate an old marked-edge alias. This gives the stated linear
surcharge without counting an entire high-degree star as one cell.

The local surviving patches have the advertised triangle, bigon and
monogon forms before the global F-vertex identifications. When a
boundary path identifies two other corners of a patch, those corner
occurrences must remain distinct; their global gluing is precisely
the boundary quotient S_j/F. It must not be simplified by endpoint
names. Proper boundary subarc contraction makes the full result a
disk even when an individual cell has repeated corner names.

At a marked crossing vertex of K, the selected link forest has no
K direction. The extra radial separation prevents one of its
components from joining two different directions of the marked
disk link circle. Link contractions therefore keep that circle
embedded and retain the two K directions on their respective
sides. This verifies the local signed-intersection assertion in
addition to the abstract disk quotient. The ordinary native
legality theorem supplies the ambient manifold statement.

This review is conditional on the supplied coloured mesh and its
actual p marked faces. It does not make p small in the proposed
stationary-rail source, and it does not establish the global
outer-foot registration or the nonselected-traffic bound.

## Independent root review

Root checked the extra stock against the original two auxiliary-forest
proof. A marked face star retains its original boundary edges, so it
does not subdivide a selected forest edge. A surviving marked child
and either adjacent cell contain only that child's one unselected
original edge, plus private centres. Such a face cannot become a
selected-cell flank. At old opposite-colour vertices, separating the
marked radial terminals requires at most k-1 cuts in each radial tree;
the total number of terminals is O(p+h). New private centres belong
to one old cell or face, so their selected pairings remain subforests
of F and cannot reconnect distinct old marked directions.

The resulting private disk patches retain every unselected physical
old edge, including a boundary edge whose endpoints become equal.
Only prescribed F vertex identifications occur. Their assembly is
therefore the boundary quotient, rather than a quotient inferred from
coincident endpoint names. At a K crossing, the selected link graph
contains no K direction; terminal separation keeps the marked disk
circle embedded. Its complementary sides retain the two K directions,
which is the needed signed-crossing condition. This audits the stated
conditional theorem, not existence of its prospective global mesh.
