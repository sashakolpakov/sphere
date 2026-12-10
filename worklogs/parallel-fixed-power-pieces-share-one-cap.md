# Parallel fixed-power pieces share one cap

Let k=d*l, l>=2, and fix P as d consecutive l-cycles in the active
site clock. Fix a full cycle tau on the d blocks. For any R roots
Y_1,...,Y_R with

    Y_i^d=P,

all inducing the same tau, their full marked cheap handlebodies W_(Y_i)
can be retained, with disjoint interiors and in a rooted order, in one
triangulated S^3 of size

    O(p(tau)+Rk).                                         (1)

Here p(tau) is a supplied ordinary two-bank permutation-tangle size.
The phase choices of the R roots are independent. The expensive block
tangle and its sphere exterior are paid once.

This is an actual amortization, but phases alone cannot give the
desired superexponential count while the full W pieces are retained.
For a fixed tau there are exactly l^(R(d-1)) root tuples, and any
bounded-overlap material realization of all those handlebody records
already has Omega(Rk) cells. Thus this independent phase information
is at most exponential in the mandatory retained size.

## One actual page and its parallel copies

The [boundary-product construction](a-boundary-product-and-sphere-fillings-for-fixed-power-roots.md)
gives a connected repaired page F_(Y) on the boundary of W_(Y), with
W_(Y) a product on that page. Its ribbon decomposition consists of a
fixed incoming part of rank 2k-d, the outgoing two-disk part of rank d,
and one connecting rectangle. At fixed tau all these pages have the
same registered coarse disk-and-band decomposition. The phase changes
which fine clock positions supply the selected outgoing bands; it
does not change their two coarse orders.

Embed one such coarse page in S^3 using the supplied tau tangle and
the linear three-stream incoming chart. Its mesh has O(k+p(tau))
size. In a fresh regular-neighbourhood collar bridge this chart ONCE
to the O(k)-size named disk-and-band chart. Cut along those specified
piece sides; the transitions are disk prisms with the same side maps,
so their cost is the sum of the two charts. This is the same relative
coarsening used in the
[parallel-core batching lemma](relative-tangle-cost-of-a-maximal-genus-core.md#4-parallel-copies-share-the-core-geometry).
It is not a free change of the registered band permutation.

In the resulting coarse product put R parallel pages and small
disjoint slab neighbourhoods around them. Their total product cost is
O(Rk), independent of the original tangle length. At level i supply
the literal fine page chart of F_(Y_i). Its extra clock subdivisions
are extended through that level's end-disk and band prisms at O(k)
cost. Fine unused station marks need not be copied through all the
other levels. The coarse band-side and cuff maps remain fixed.

Write Q_i for the closure of the other boundary page of W_(Y_i),
including the rounded cuff collars. Glue W_(Y_i) to its mirror
identically along Q_i. By the actual product-pair theorem the result
is a regular neighbourhood of F_(Y_i); its remaining boundary is the
literal double of that fine page. Replace the corresponding slab by
this doubled piece, with the previously supplied page collars.
Each replacement is relative to its whole boundary. Consequently the
ambient manifold stays S^3, and the R replacements do not interact.
This proves (1), including the full original incoming/outgoing marks
inside every W piece. No straightening of the other page Q_i is paid
for or assumed.

## The tuple is actually retained

Reserve a free boundary interval beside the common connecting
rectangle, away from all source edges. In the outside collar of that
cuff, retain its transverse level path and one short twig to each
slab seam. The path lies outside the substituted W pieces. Its
rooted order is the order of the product levels, and its chart costs
O(R). The neighbouring outer collar subdivisions cost at most O(Rk),
already paid above. Thus no short path through an unstraightened W_i
is assumed, and no arbitrary ordering of disconnected pieces is
supplied for free.

Use finite cell roles to mark the slab seams, distinguish the original
W_i side from its mirror, and retain the source clocks and band roles
used by the single-piece decoder. Cutting at the marked seams reads
the ordered list of W_i, and the existing source decoder recovers
each Y_i. The same finite palette is used at every level; no R-colour
labelling is needed. Forgetting the roles has only the usual
exp(O(N)) multiplicity at ambient size N.

## Exact phase entropy and the mandatory retained size

For fixed P and fixed rooted block cycle tau, successive block
transports are cyclic shifts. Their sum is one modulo l. Thus each
root has l^(d-1) possibilities, independently at every level, giving

    number of ordered tuples = l^(R(d-1)).                 (2)

If tau is also allowed to vary once, the total becomes

    (d-1)! * l^(R(d-1)).                                  (3)

It does not become ((d-1)! * l^(d-1))^R: parallel copying of one
registered top page copies its two disk orders literally.

There is also a construction-independent limitation on phase-only
amortization in this full-record format. Each W_i is a handlebody
with first Betti number 2k. If its material triangulation has t_i
tetrahedra, then 2k<=6t_i, since it has at most 6t_i physical edges.
For disjoint interiors the sums t_i are at most the ambient tetrahedron
count N. More generally overlap bounded by b gives sum t_i<=bN.
Consequently

    Rk <= 3bN,
    log(l^(R(d-1))) <= (log l/l) Rk <= 3bN/e.              (4)

Only the absolute constant matters. This assumes the W_i are literal
codimension-zero material records, as in (1), or are made such by one
bounded-cost refinement. It does not cover arbitrarily overlapping
semantic readings of one set of cells.

Thus even a completely free common exterior would add only exp(O(N))
phase records to a fixed master block cycle. If a set T_d of master
cycles is used, the corresponding bound is |T_d|*exp(O(N)); no upper
bound on the possible master family is asserted. With the currently
available uniform p(tau)=O(d log(d+1)), the displayed construction
budget is O(d log(d+1)+Rk), while the logarithm of (3) is at most that
same scale. The repetition does not independently reproduce the
master factorial information.

## What would escape this limitation

Independent block cycles tau_i require a new joint registered-page
construction. A combinatorial identification of the same connected
rooted disk-and-band map cannot supply that independence: fixing one
oriented band flag determines the whole map isomorphism. Even without
that root there are only O(k) such identifications of a fixed coarse
map. Moving the selected fine slots gives precisely the already
counted phase choices.

Alternatively one could retain a smaller intrinsic record than the
entire genus-2k handlebody for each root, or devise an actual unbounded
overlap construction with a finite-role decoder. The rank estimate
(4) deliberately makes no claim about either possibility. The present
result is a positive common-cap theorem and a precise limitation of
amortizing its phase fibres, not an upper bound for sphere counts or
for arbitrary shared geometric constructions.
