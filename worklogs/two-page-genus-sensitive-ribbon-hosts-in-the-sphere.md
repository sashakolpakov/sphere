# A genus-sensitive sphere host for the full ribbon graph

The two-page filling has a positive version that already supplies a
sphere-count inverse. It realizes the original map as a marked ribbon
graph in S3, without requiring a disk cap for its ribbon boundary.
The separate-first-return completion remains a stronger requirement.

## Precise constructive statement

Let H be an orientable one-face map of genus g with O(g) edges. Choose a
spanning tree T and contract it in the ribbon sense. The resulting core
B has one vertex, one face, and 2g edges. Let C be its dual: a one-vertex
chord map whose rotation is the face order of B. Partition its edges
between two pages E_+,E_-, and let h_s be the genus of the subdiagram
C_s with its inherited vertex order.

There is a triangulated S3 carrying H with its actual cyclic orders and
an embedded oriented ribbon neighbourhood, using

    O(g+h_+ log(h_++1)+h_- log(h_-+1))                              (1)

tetrahedra. Fixed finite marks recover H up to oriented map isomorphism;
a root can be marked too. The cost includes both three-dimensional
fillings and all chart transitions. A fixed derived subdivision gives
an honest simplicial pair if required.

## Audited ball construction and interleaving

The actual ball construction is written in
[two-bank matching hosts](two-bank-matching-hosts-without-a-ribbon-cap.md).
For each page, cap its disk-and-bands surface and use the
[surface-map Heegaard realization](../surface-map-heegaard-embedding-cost.md).
The resulting triangulated S3 contains the entire capped page chart.
Insert a fresh product collar of that final O(g)-size surface chart and
remove a small regular neighbourhood of the original central disk D_s.
This neighbourhood is a ball and its complement is a ball. Its frontier
has an explicit O(g) sphere chart with the ordered feet on one circle.
The fresh collar avoids charging high degrees in the older flip layers.

Independently auditing this construction, the important points are:

* The removed object is a neighbourhood of the marked DISK, not of the
  whole positive-genus page. Its complementary closure is a ball.
* The boundary circle retains the original cyclic order, including the
  unused sites reserved for the other page.
* Each hemisphere chart can be bridged to a common fan by coning the
  boundary of a disk-times-interval ball. This costs the sum of the
  two chart sizes and does not require a potentially large overlay.
* The two complementary balls glue on their matched sphere charts to
  give S3. Cross-page interleaving costs only the common ordered rim;
  the two sets of strips occupy opposite ball interiors.

These steps preserve all physical endpoint assignments. In particular
there is no independent permutation of the ports on either bank.

## Retain the bands, giving the full ribbon surface

The same construction can retain the trimmed band RECTANGLES rather than
only their centre arcs. They are marked subsurfaces of the original final
page chart. At the removed disk frontier they end in disjoint intervals
in the common circle; the collar transition extends them by rectangles.

Let D be one hemisphere disk of the gluing sphere. Attach all positive
page strips on one side and all negative page strips on the other. This
gives an embedded orientable surface

    F = D union all band strips.

Its graph spine is exactly C, with the full prescribed rotation and
edge pairing. The inherited cyclic order on each page is its subsequence
of the full circle order. Corners can be rounded in a fixed collar
template per interval. F has genus g and one boundary component because
C has one face. Its marking costs only a finite palette on the existing
linear-size chart.

No claim about the knot type of boundary(F) follows. In particular no
disk disjoint from F is added, and no closed source surface is assumed
to be present.

## Put the original graph H into this host

For counting alone, C already determines B by abstract cellular duality.
The plane tree T and its ordered expansion then recover H with only
exp(O(g)) additional ambiguity. There is no factorial port assignment.

One can instead draw B physically inside F, with O(g) extra chart size.
The single characteristic face of C is now a punctured disk, or annulus.
Place the dual vertex in that annulus and join it by a fan to all the
edge-side ports in their known boundary order, leaving the annulus hole
in one fan sector. Complete each dual edge by a transverse passage
across its primal band. This is the usual cellular dual drawing with
the puncture chosen in a sector disjoint from the drawing. The legs
are disjoint apart from their common dual vertex; each band is crossed
once. The annulus and all strip crossings admit O(g) cells.

Replace the dual vertex disk by the specified plane tree T, keeping
the ordered outside legs. The old and new disk charts have O(g) cells
and the same boundary order, so a coned disk-times-interval transition
realizes the replacement in O(g) tetrahedra. This produces H with the
original rotations on an embedded oriented ribbon surface. Marking its
original vertices and subdivided edges recovers H directly.

Thus (1) is a genuine ambient construction for the ribbon map, not just
an abstract encoding of two unrelated fillings. It is sufficient for a
sphere-count transfer: a sphere with n tetrahedra has only exp(O(n))
possible finite markings of this kind.

## Exact entropy audit: this cost alone does not give a gain

The complete source class with these two page genera has at most

    exp(O(g+h_+ log(h_++1)+h_- log(h_-+1)))                          (2)

possible maps. This sharper form matters when the page genera grow
slowly compared with g.

For a chord diagram with e edges and genus h, dualize to a rooted
one-face map and contract a spanning tree. Its core has 2h edges, so
its pairing has at most (4h-1)!! choices, costing O(h log(h+1)) bits.
The plane tree with its marked port leaves has exp(O(e)) possibilities.
The core rotation fixes their order, so the expansion has no factorial
port-registration factor. The h=0 case is just a plane tree.

For two pages, choosing their flag subsets in the full circle order
costs exp(O(g)), and the preceding code applies to each. Expanding T
adds exp(O(g)). This proves (2), even before imposing the full one-face
condition. Rooting and orientation choices change only these harmless
factors.

The positive cost (1) therefore matches an upper bound on the entire
available input information. Taking h_s small or slowly growing does
not by itself produce a thin superexponential lower bound. Even the
looser expression h log g cannot produce such a margin, since
h log(g/h)<=g/e for 0<h<=g; the exact code already charges h log h.

A new lower-bound gain needs a saving below the small-core filling cost
on a sufficiently rich recoverable subfamily, or a construction that
shares work across independently registered page instances. Neither
saving is established here.

## Remaining cap problem

For a closed-surface or separate-first-return completion one must still
give an actual cheap disk capping boundary(F), or build another closed
surface carrying the same source chart. The individual page Heegaard
embeddings and their ball gluing do not establish such a disk. This
additional issue does not invalidate the sphere host and ribbon-map
inverse proved above.
