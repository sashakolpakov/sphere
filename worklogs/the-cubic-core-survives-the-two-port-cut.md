# The full cubic sphere core survives the two-port cut

The two-port formulation in
[the free-tangle extraction](free-permutation-tangles-with-three-crossings-per-strand.md)
does not itself make degree-two propagation exhaustive. There is a
linear-size, reversible transfer of every complete fully cubic sphere
diagram to that formulation, with every ordinary tube still having
exactly three intersections. The exceptional bridge carries the new
intersections. In particular the all-size waveless sphere family below
remains a successful cubic registration after this transfer.

This is an obstruction to a specified decoding step, not an upper
bound for the full class or a superexponential lower bound.

## Splitting a complete cut ball

Let `(Sigma, alpha, beta)` be a complete genus-g Heegaard diagram. Both
systems have g curves; suppose every curve of both systems has three
raw crossings. Retain a cellular surface chart of O(g) cells carrying
the curves. The following construction preserves its manifold and
uses O(g) cells and arc incidences.

Cut the alpha handlebody on its complete disks. The result is a ball
D with two spots for each alpha_i, and the beta curves become a
disjoint arc system on its spotted boundary sphere. Choose one spot
from each pair. Triangulate the punctured sphere relative to its spots
and beta arcs, using O(g) cells. A tree in the complementary dual
chart, with a short finger to each chosen spot and no unchosen spot,
has a closed regular neighbourhood which is a disk after the chosen
spot disks are included. Its outer boundary eta is a simple circle
separating the chosen spots from their mates. Two contour lanes along
each tree edge give O(g) total intersections with the old chart. Small
disjoint adjustments make eta transverse to every beta arc.

The disk in D bounded by eta splits D into two balls. Retain a small
product neighbourhood of this disk as a distinguished bridge tube 0
between them. Every old alpha tube joins the two balls, since its two
spots lie on opposite sides of eta. Thus the same handlebody has the
dipole presentation with g ordinary tubes and bridge 0. Every beta
curve remains the same embedded curve. Its intersections with old
tube belts are unchanged, namely three on each ordinary tube. The
bridge belt has the O(g) intersections introduced by eta.

On either end sphere choose a plane tree connecting its spot disks,
using the O(g)-cell chart already present. The contour of a thin
neighbourhood, with a fixed local detour through each spot, supplies
one simple visiting circle. Each tree edge has two contour lanes, so
the two visiting circles have O(g) total crossings with the beta arcs.
These are actual Q and R port charts, not arbitrary freely prescribed
orders. Their induced orders and the bridge origin are retained.

The two end arc graphs are planar. They are connected when the
original diagram is a homology sphere: a proper end-graph component
would impose the additional signed coordinate-sum relation from the
finite certificate. The dipole cycle lattice has only its global
sum relation, and the complete beta classes span that lattice.

Mark the bridge, the two port balls, and the old curve charts with a
fixed palette. Erasing the visiting circles and merging the balls
through bridge 0 recovers the original alpha-cut sphere and its true
spot pairings. Finite subdivision tags recover the original chart.
Thus this transfer has an exponential inverse at its linear size.
No matching of ordinary tube ends has been discarded.

## A cubic core with no initial propagation or wave

The [cyclic unknot tower](../cubic-wave-free-unknot-tower.md) provides,
for every d>=1, a complete genus-4d sphere diagram with three crossings
on every curve and no returning wave on either cut sphere. For d>=2
its raw incidence graph is simple: the only doubled pairs in the
base use voltage differences +1 or -1, and hence separate in the
degree-d lift. Consequently its binary incidence matrix also has
exactly three nonzero entries in every row and column. It is
unimodular over the integers because the manifold is S3.

Apply the preceding transfer. The resulting dipole certificates have
exactly 4d ordinary tubes, all of degree three, 4d attaching curves,
normal generation, and O(d) total chart size. No ordinary degree-one
or degree-two tube or relator can start a propagation rule. After
the distinguished bridge is removed, the old returning-wave test
still has no available move. A bridge-aware change of the actual
diagram can of course create different moves; this statement does
not forbid them.

In the simple-incidence cases every relator uses three distinct
ordinary generators. There is no initial within-word free
cancellation, and no single Whitehead turn joins the two true spots
of one generator: such a turn would require consecutive occurrences
of that same generator. Thus the direct mate-by-one-arc queue also
has no initial successful request. This does not exclude longer
certificates connecting a pair of spots.

For the stronger issue of seeding after slides, the existing
[connected-support construction](../cubic-handleslide-rank-count.md)
already gives fully cubic sphere diagrams of genus a=11m whose
largest binary triangular nonsingular minor has deficiency at least
m/2. This is a statement about actual sphere diagrams, not merely
abstract matrices. Transporting those diagrams by the same bridge
cut leaves their ordinary intersection matrix unchanged. Therefore
normal generation and unimodularity do not force the
O(a/log(a+1)) triangular deficiency needed by that decoder.

## What rank and matroid information does not supply

For a complete pair of disk systems in S3, the m exponent columns in
H1(H;Z) form an integral basis. Their abstract column matroid is
therefore the free matroid U_(m,m): every subset is independent. A
rank oracle on subsets of these columns supplies no distinctions
between their m! registrations. It remains useful only together with
additional coordinate or planar information. The cographic
description of a redundant disjoint disk family does not alter this:
after choosing a complete cut system its disk-dual graph is a bouquet,
and the corresponding cographic matroid is again free.

There is also a quantitative warning against dropping geometric
planarity. The existing
[cubic presentation construction](../sphere-cubic-presentation-obstruction.md)
has factorially many distinct balanced trivial presentations with
three distinct letters in every relator, three occurrences of each
generator, determinant +/-1, and constant-area proofs of triviality.
It does not give factorially many plane certificates. Indeed its
[geometric short-proof count](../geometric-short-proof-count.md)
forces Omega(g log g) crossings for a factorial-size subfamily in
the retained basis. Thus even normal generation plus the entire
signed sparse unimodular matrix cannot replace the two actual planar
charts in an exponential argument.

These facts leave the desired cubic extension open. A successful
decoder must use a genuinely new consequence of the simultaneous
planar charts and their spherical gluing, beyond degree-two paths,
bounded triangular deficiency, or the uncoordinatized column matroid.

## A small positive-family filter

If both end arc graphs are stars with the bridge as centre, with no
bridge loops or non-star arcs, each closed relator crosses ordinary
tubes in one common direction. Orienting that relator makes its word
positive. The column sums of its exponent matrix are exactly the
ordinary tube degrees. If these degrees have a common divisor p>1,
the all-ones row vector annihilates the matrix modulo p, so the
certificate cannot be unimodular. In particular an all-degree-three
two-star construction never gives S3. Mixed degrees, non-star turns,
or bridge-loop excursions escape this particular test. No claim is
made that any such escape is sufficient for a sphere.
