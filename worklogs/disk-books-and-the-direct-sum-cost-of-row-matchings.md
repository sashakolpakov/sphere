# A disk book gives an exact direct-sum reduction for row matchings

Closing many row balls around one binding does not, by itself, amortize
their registered tangle costs. There is an exact two-way geometric
reduction when the intervening pages remain actual disks. This identifies
why a punctured interface is a different positive target, rather than
assuming that a shared binding pays its matching automatically.

Let t_q(pi) be the minimum tetrahedron count of a marked three-ball
containing q disjoint proper arcs with permutation pi between two ordered
q-site banks. The two actual bank charts and their roots are included in
the size. Knotting and framing of the arcs are unrestricted. Marked
subdivisions and a fixed finite role palette are allowed, as in the
[registered permutation-port convention](component-permutation-cylinders-and-the-sphere-cap-cost.md).
In particular t_q(pi)>=c q for an absolute c>0.

## The geometric disk-book hypothesis

In a triangulated S3 of size N, suppose r>=3 marked embedded PL disks
D_0,...,D_(r-1) have pairwise disjoint interiors and their boundaries are
the same embedded circle K. They are material subcomplexes, with actual
incidence maps; equality of vertex names or an abstract ordering is not
enough. The disks have a cyclic order along K. Each D_i carries q distinct
ports in a prescribed material order, with the total page and port-chart
stock included in O(N).

In the open gap from D_i to D_(i+1), retain q disjoint arcs joining the
two banks with permutation pi_i. Their interiors avoid every page. Marks
distinguish page facets from passage facets but do not give separate
names to rows, ports, or paths. Subscripts here describe a chosen cyclic
registration, not extra unbounded labels in the output.

The original circle-join row construction meets these hypotheses: K is
the b-cycle, each D_i is its cone from a_i, and the original q triangular
facets of a page specify its q cyclically ordered gate sites.

## Every gap is an actual ball

Two consecutive disks D_i,D_(i+1) have union an embedded PL two-sphere.
The collars of their common boundary select the angular sector between
them. Every other page lies on the other side: its interior is connected,
disjoint from this sphere, and its boundary collar begins in the other
angular sector. Three-dimensional PL Schoenflies therefore says that
the selected gap closure is a ball. These r ball interiors are disjoint
and cover the complement of the disk book.

This argument does not suppose that the disks are geometrically flat or
that an earlier chart isotopes to a fixed model at no cost. It applies
to the actual embedded disks supplied by the host. The boundary circle
is necessarily an unknot because it bounds one of those disks.

Cutting at all the page facets leaves these actual balls. Every old
tetrahedron belongs to exactly one gap; every page facet is copied
twice. Binding edges and vertices may receive many copies, but the
number of their resulting corner and face occurrences is bounded by
the original tetrahedron incidence count. Thus the sum of all cut-ball
mesh sizes and boundary-chart sizes is O(N), not rN.

## Direct-sum theorem

Let B(pi_0,...,pi_(r-1)) be the minimum size of a sphere disk-book host
with the stated ordered banks and matching readout. There are absolute
constants, independent of q,r and the row permutations, such that

    sum_i t_q(pi_i) <= C B(pi_0,...,pi_(r-1)),
    B(pi_0,...,pi_(r-1)) <= C sum_i (t_q(pi_i)+q).

For the first inequality cut the pages as above and turn each retained
passage into a proper arc. A fixed derived chart realizes the marked
dual paths or subdivisions at linear total cost. The existing ordered
port charts on the two boundary disks give the two banks. In the
cone-page model, take private inward collars of the two hemispheres,
cut their cyclic charts at the chosen common rim gap, and carry the
facet gates to two ordered diameters. This uses the size of those
boundary charts; it supplies no permutation. All row balls together
therefore give the left-hand side at O(N) cost.

For the converse start with C_r*C_q. Each row-edge star is a ball with
two cone-disk hemispheres. Replace it by the supplied pi_i tangle ball.
Match the two bank orders to the two hemisphere facet orders, and use
the ordinary framed disk collars to retain the entire old suspension
boundary. The collar cost is O(t_q(pi_i)+q); the order-preserving side
maps are supplied, so no arbitrary port reordering is hidden there.
All replacements agree with their old boundary maps. They consequently
give S3, with its marked disk book and all row pairings, at the stated
sum of costs. This is the same relative boundary convention as the
[pairing-ball lemma](euler-pattern-pruning-by-unmarked-ball-replacements.md).

Since t_q(pi)>=c q, the two displayed expressions are comparable up to
absolute factors. The result concerns material disk pages. It does not
assert that arbitrary simultaneous tangle hosts have such a disk book.

## A positive extraction criterion for an amortized construction

Suppose, for arbitrarily large q, there is a family F_q of r=r(q) row
tables with

    log |F_q| >= c r q log q,
    B(table) <= r q a(q),       a(q)=o(log q).

Then there is already a one-row family A_q of exp(Omega(q log q))
permutations satisfying t_q(pi)=O(q a(q)). This conclusion uses no
uniformity or independence of the rows.

Indeed the direct-sum inequality gives sum_i t_q(pi_i)<=C r q a(q)
for every table. Fix L>2C/c and let

    A_q = {pi : t_q(pi)<=L q a(q)}.

At most (C/L)r rows of a table lie outside A_q. Record their positions,
their arbitrary permutations, and the remaining cheap permutations.
Using |A_q|^r as a harmless overcount gives

    |F_q| <= 2^r |A_q|^r (q!)^((C/L)r).

Hence log |A_q| >= (c-C/L)q log q-O(1), which is at least
(c/2)q log q for large q. Every member of A_q has the claimed subentropy
cost. Cyclic row and rim registrations lose only O(log(rq)) bits and
do not alter this conclusion in the factorial regime.

Thus an unusually cheap, nonuniform family of globally meshed disk books
would still be useful, but it would solve a genuine single-tangle saving
at the same time. The shared binding itself supplies no separate
amortization of arbitrary row registrations.

## What puncturing the pages changes

If a page has holes, its union with its neighbour is no longer the
two-sphere used above. The cut pieces can have handles and can share
passages through those holes. The direct-sum proof then does not apply.
This is exactly the remaining global construction target: a sphere
certificate and decoder on the jointly filled pieces, with the port
matching still material, but without retaining a cheaply completable
full disk book.

There is a useful paid completion test. Suppose an actual relative
modification adds A tetrahedra, preserves every row matching and its
ordered port charts, and completes such a punctured host to a material
disk book. Applying the theorem after this modification gives

    sum_i t_q(pi_i) <= C(N+A).

No estimate for A is implicit. In particular, independently asserting
that each hole can be capped, or that each page is abstractly planar,
does not provide a simultaneous cap or a bound on its chart size.
An economical punctured-page route must address that simultaneous
geometry rather than use those existential disk fillings as free data.

## Actual meridian holes admit one linear joint filling

There is a constructive case where the preceding completion cost is
linear, including all the page caps simultaneously. Let S be a
triangulated torus with k>=1 pairwise disjoint marked essential curves
c_0,...,c_(k-1) of the same unoriented slope. Include the curves as actual
subcomplexes and count their chart in s. There is a solid-torus filling
of S with O(s) tetrahedra that keeps all these curves as boundaries of
disjoint meridian disks and retains a core circle meeting the disks
once each in their cyclic order.

Cut S on the curves. The pieces A_i are annuli, in cyclic order. Cone
each c_i to a disk E_i with a private centre x_i. For each annulus take
the sphere

    A_i union E_i union E_(i+1)

and cone it from a private point z_i. This is a ball. Glue consecutive
balls on their identical E_i disks. The resulting cycle of balls is a
solid torus with exactly the old outer boundary S. The arcs
x_i--z_i--x_(i+1) form a material core. For k=1 use two parameter copies
of E_0 on the ball boundary before identifying them. All identifications
retain their actual face maps. The sum of annular chart sizes is O(s),
and each meridian disk is used twice, so the total cost is O(s).

This statement includes the chosen filling slope: it is the actual
marked c_i slope. It does not allow a numerically specified large slope
without its boundary chart. Nor does it assert that filling an arbitrary
exterior in this way gives S3.

Apply this construction to an actual punctured disk book in an exterior
X. Assume its boundary components at the holes are tori, all page
boundary curves on each torus are disjoint parallel meridians for a
supplied sphere filling, and the page pieces together with the meridian
disks are the required full disks. The newly filled cores encode the
successive port pairings. In particular, on a core carrying row
permutations, its crossings follow the cyclic row order, with one
interval between consecutive page levels. Filling every torus by the
displayed balls preserves this ordered matching and all outside data.
It gives the same meridional filling as the supplied sphere certificate,
and therefore gives S3. The total added cost is linear in the existing
boundary charts.

Consequently this meridional-hole model also satisfies the direct-sum
comparison. It cannot obtain a saving just by drawing the existing row
strands as holes and deferring their filling. The conclusion does not
cover nonmeridional attachments, interfaces which do not become disks,
or shared routes whose intersections do not remain in consecutive row
gaps. Those are genuinely different global access targets.

## Independent review

Words checked the gap topology and additive cutting cost independently.
The cyclic germ order is constant along the binding; connectedness of
each other page interior fixes which side of an adjacent-page sphere it
occupies. Summing the actual cut incidences gives O(N) total stock,
without copying unrelated tetrahedra once per page. The review does not
extend this argument to punctured pages.
