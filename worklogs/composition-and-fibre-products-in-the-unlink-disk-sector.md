# Composition and fibre products in the unlink disk sector

This tests whether irregular sphere covers can amplify their count by
composition or by a Cartesian fibre product. It covers the substantial
sector obtained by doubling branched maps D²×I→D²×I with vertical branch
arcs. It does not classify arbitrary three-dimensional branched maps.

The outcomes are exact: compositions over the inherited unlink have a
uniform Fuss–Catalan count, and connected spherical Cartesian products of
two nonbinary involution-tree covers reduce to two-colour paths. The
general disk-product condition has a classical polynomial formulation.

## All sphere covers in this sector, with arbitrary cycle lengths

Fix r ordered branch values in a disk, with its based meridians fixed.
A transitive tuple (σ₁,…,σ_r) on d sheets gives a connected branched
surface cover S→D². Its product with I is a handlebody; doubling gives
the cover of the r-component unlink. Put

    Δ = sum_i (d−c(σ_i)).

Riemann–Hurwitz gives χ(S)=d−Δ. The handlebody has genus Δ−d+1, so the
double is S³ exactly when Δ=d−1.

For each nontrivial cycle of each σ_i make one coloured cycle-vertex,
joined to its sheet vertices in the cycle's cyclic order. The resulting
incidence graph is connected. Its cycle rank is Δ−d+1. Thus the sphere
condition is precisely that this incidence graph is a tree. At each sheet
the incident cycle-vertices have distinct colours; their order is fixed by
the order of the base access cuts. This supplies an actual plane hypertree,
with its cycle rotations retained. Fixed points require no cycle-vertex.

Let T_r(d) count sheet-rooted actions up to isomorphism, equivalently
actual index-d subgroups with this sphere property. An automorphism fixing
a sheet is trivial by transitivity. If B counts a sheet reached through one
specified colour, including that sheet, and A counts a root sheet, then

    B = x(1−B)^{−(r−1)},       A = x(1−B)^{−r}=B/(1−B).

For each available colour, a cycle contributes an ordered list of child
sheets, including the empty list for a fixed point. Lagrange inversion
therefore gives

    T_r(d) = (1/d) binom(rd,d−1)
           = binom(rd,d)/((r−1)d+1).                       (1)

This extends the two-meridian Catalan computation in
[cover-enumeration.md](../cover-enumeration.md); unlike the matched-involution
formula it permits every local cycle length. Uniformly in r,d≥1,

    T_r(d) ≤ (C(r+1))^d.                                  (2)

This is a count of rooted Schreier records, not a count of their sheet
labellings. The labelled transitive tuples number (d−1)! T_r(d).

## Slowly growing blocks do not amplify these compositions

For a spherical degree-a cover, the complete preimage of the original
unlink is again an unlink. In the disk model it is the double of vertical
arcs over points of the covering disk. Its number of components is

    r' = sum_i c(σ_i) = (r−1)a+1.

Its meridians form a free basis of the intermediate exterior group.
Spherical degree-b refinements over this entire inherited unlink therefore
have exactly T_{r'}(b) rooted records. Consequently the number of actual
two-stage subgroup chains with indices a,b is

    T_r(a) T_{(r−1)a+1}(b),

and counting final subgroups can only reduce this number. At fixed r its
logarithm is at most

    C_r a + b log(C_r(a+1)).                              (3)

For a,b→∞, (3)/(ab) tends to zero. In particular allowing the block size b
to tend to infinity arbitrarily slowly does not create an independent
factorial choice in each of the a quotient blocks. All compositions remain
inside the same T_r(ab) endpoint class. This is a topological constraint on
the refinements, not an assumption that their sheet labellings are fixed.

The geometric reason is a precise ramification budget. In a degree-b disk
refinement the sum of all cycle deficits is b−1. At most b−1 inherited
branch components can therefore act nontrivially at all. Moreover the total
number of moved-sheet occurrences over ALL inherited components is at most
2(b−1), since k≤2(k−1) for every nontrivial k-cycle. A slowly growing fibre
degree does not supply independent branching activity at all a old pieces.

Literal geometric lift cost is also explicit. A common fixed triangulated
base with t tetrahedra pulls back to exactly tab tetrahedra, apart from one
fixed refinement used to expose the branch arcs. Branch sets with varying
r require at least a constant multiple of r base edge occurrences, hence
the usual uncompressed pullback has size Ω(rd). Equations (1)–(2) then give
only a bounded logarithmic count per tetrahedron. A different compression
with a new intrinsic inverse is not ruled out; the
[minimal-tree chronology note](minimal-tree-branched-balls-and-erased-branch-chronology.md)
explains the information erased by the simplest such compression.

Independent conjugations of the b sheets inside quotient blocks are
coordinate changes, not new Schreier classes. In general, fixing a
transitive quotient action with stabilizer H, wreath lifts modulo those
blockwise changes are exactly actions of H on the rooted fibre, modulo
one remaining simultaneous conjugation. Tree-edge voltages can all be
gauged to the identity. Genuine parameters lie in the stabilizer holonomies;
in this sector their spherical subset is counted by (1), with r' in place
of r. Forgetting the block system does not introduce a new loss: the
existing [chamber-block inverse](variable-base-branched-cover-inverse-by-chamber-blocks.md)
already bounds the number of projections of a fixed source subexponentially.

For completeness there is a sharp rate for the entire imprimitive part.
For fixed r≥2 put

    λ_r = r^r/(r−1)^(r−1).

Let I_r(n) count actual spherical index-n subgroups whose action is
imprimitive. Then

    limsup I_r(n)^(1/n) = sqrt(λ_(2r−1)) < λ_r.           (4a)

Every intermediate surface of a disk cover is a disk: Riemann–Hurwitz
for D²→S gives 1=bχ(S)−ramification, hence χ(S)>0. Thus every imprimitive
endpoint is covered by a chain counted above, and

    I_r(n) ≤ sum_(ab=n; a,b≥2) T_r(a)T_((r−1)a+1)(b).

For fixed a, its rate per final sheet is
λ_((r−1)a+1)^(1/a), maximized at a=2. Indeed, with u=(r−1)a,
the derivative of [(u+1)log(u+1)−u log u]/u is
−log(u+1)/u². For fixed b the other endpoint rate is at most
λ_r^(1/b)≤sqrt(λ_r), and when both factors grow (3) gives zero logarithmic
rate. A maximizing-divisor subsequence and at most n divisors give the
upper bound in (4a). Fixing any degree-two spherical intermediate supplies
T_(2r−1)(b) distinct actual subgroups at n=2b and proves the lower bound.
The same decreasing function gives the strict inequality in (4a).

This is the arbitrary-cycle counterpart of the repository's
[three-involution calculation](../three-involution-sphere-trees.md).
It is not an upper estimate for other branched sphere constructions.

## A sharp restriction on full Cartesian fibre products

Now suppose both factors are involution-tree sphere covers of the same
r-component unlink, on d and e sheets. Let a_i,b_i be the numbers of
transpositions of their i-th meridians. Thus

    sum a_i=d−1,  a_i≤floor(d/2),
    sum b_i=e−1,  b_i≤floor(e/2).

The normalized Cartesian fibre product has sheet action σ_i×τ_i. It is
again an involution action. That meridian has

    e a_i+d b_i−2a_i b_i

transpositions, because it fixes (d−2a_i)(e−2b_i) pairs. Its graph therefore
has de vertices and

    E=e(d−1)+d(e−1)−2 sum_i a_i b_i                       (4)

edges. If it is connected, its completed manifold is
#^(E−de+1)(S²×S¹), and it is a sphere precisely when

    2 sum_i a_i b_i = (d−1)(e−1).                        (5)

**Classification.** For d,e≥3, a connected Cartesian product is spherical
if and only if both factor trees use the same two colours and gcd(d,e)=1.
Thus both factors are alternating paths. Arbitrary relative branching
cannot survive a full spherical product in this sector.

To prove the restriction, order b₁≥b₂≥… and put L=sum_(i≥3)b_i. If d=2k+1,

    sum a_i b_i ≤ k(b₁+b₂)=k(e−1−L).

Equality (5) forces L=0. If d=2k≥4, the corresponding maximum is
k b₁+(k−1)b₂. Equation (5) requires

    kL+b₂ ≤ (e−1)/2.

But b₂≥ceil(e/2)−1−L. For odd e this gives (k−1)L≤0; for even e it gives
(k−1)L≤1/2. Since k≥2 and L is integral, again L=0. If both d,e are even,
(5) is impossible by parity. Otherwise the two nonzero b counts of its
path are equal, or the two a counts must attain their equal odd-degree
maximum. In either case equality forces a_i=0 outside these same two
colours. A connected tree of maximum degree two is a path.

For two alternating paths, the product of their two reflections is a
full cycle in each factor. On product coordinates it translates by (1,1)
in Z/d×Z/e. Its orbits are indexed by Z/g with g=gcd(d,e), and a reflection
acts there by t↦c−t. If g=1 the product is connected and has E=de−1, hence
is a tree. If g>1 is odd there are at least two reflection orbits. If g is
even both degrees are even and (5) has already excluded a sphere. This
proves the assertion including connectivity.

There is one useful degree-two exception. The two-sheet factor swaps in
one colour j and fixes all other meridians. Gauge the other factor's tree
edges to remove their two-sheet transport. The product graph is two copies
of that tree joined at precisely its j-fixed vertices. If there are
f=e−2b_j such vertices, the product is connected exactly when f>0 and has
cycle rank f−1. It is spherical exactly when f=1. It can retain a branching
tree, but it is a determined double of one input, with no second independent
registration.

These statements concern the FULL Cartesian product. Selecting a proper
component changes the problem: the product of a rich sphere cover with
itself always has its diagonal sphere component. No restriction on all
such components is inferred from (5). Conjugating one factor's sheet names
also gives no relative parameter: it merely conjugates the Cartesian action
on its second coordinate.

## The polynomial comparison for general disk covers

There is a wider classification when local branch permutations need not
be involutions, with both degrees greater than one. Compactify a disk cover
by adding its exterior disk and
the totally ramified point over infinity. Pull back one complex structure
from the common target sphere and uniformize each source. Both compactified
maps become polynomials f,g. If their full normalized fibre product is a
disk, the boundary action of the two full cycles has one orbit, so
gcd(deg f,deg g)=1. Its compactification is a genus-zero normalization of
f(x)=g(y) with one point at infinity. Its two projections are polynomials.

Ritt's second theorem now applies. Up to affine changes in the two source
coordinates, a common affine change in the target and interchange, the
outer pair has one of the forms

    (z^n, z^s R(z)^n),        gcd(n,s)=1,
    (T_n, T_m),              gcd(n,m)=1.                  (6)

Here T_k is Chebyshev. The corresponding common composites are witnessed
by inner maps z^s R(z^n),z^n, or T_m,T_n, respectively.
[Pakovich, Theorem 2.4, with (21)–(22)](https://www.cs.bgu.ac.il/~pakovich/Publications/tri.pdf#page=9)

Thus a full disk fibre product does not combine two freely varying
irregular factors: in the first case one factor is cyclic; the second is
the rigid Chebyshev pair. The arbitrary polynomial R still belongs to one
input and must retain its own marked branch geometry. This is a restriction
on the doubled disk-product mechanism, not on general sphere-to-sphere
branched maps, nonproduct branch tangles, or proper fibre-product components.

The remaining possible gain must therefore use genuinely three-dimensional
branch placement, a different intrinsic compression of the projection, or
new stabilizer holonomy outside the inherited unlink sector. Composition
and product notation alone do not supply that data.

Verifier: [verify_unlink_tree_fibre_products.py](verify_unlink_tree_fibre_products.py).
