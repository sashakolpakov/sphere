# Trivalent one-face universality and modular subgroup classes

This independently audits the trivalent corollary of the
[native-surface completion reduction](audit-of-native-surfaces-and-separate-first-return-completions.md).
The topology, exponential inverse, modular peripheral convention and
unfiltered asymptotic count all check. As before, the completion retains
the three separate permutation first returns, not returns of products.

## Replacing a tree inside its actual disk neighbourhood

The native genus-g map H has g+2 vertices, 3g+1 edges and one face.
Choose a spanning tree T. There are exactly 2g edges outside T,
so its regular disk neighbourhood has 4g outside dart attachments,
with their actual cyclic order.

Replace T in this disk by a plane trivalent tree with these 4g
boundary legs in the same order. The tree has 4g-2 internal
vertices and 4g-3 internal edges. Restoring the 2g outside edges
and suppressing the temporary boundary port points gives a
trivalent map K with

    V(K)=4g-2,   E(K)=6g-3,   F(K)=1.

Contraction of either old or new tree gives the same embedded
2g-edge bouquet, so genus and the one-face property are unchanged.
The replacement is in an actual disk, with O(g) cells on either
side and the same boundary ports. The disk-times-interval coning
construction therefore realizes its ambient chart change in O(g)
tetrahedra. No planar drawing of the full positive-genus map is
being assumed. Outside edges may be represented by short polylines
in the intermediate chart; their total complexity is O(g), and
the subsequent cut-disk collar gives the required final chart.

For the inverse, mark the 4g-3 internal edges of the new tree in K,
contract it to the bouquet, and specify the old rooted plane tree
with g+2 vertices and the ordered allocation of its 4g incident
outside darts among its corners. The tree types and allocations
each cost exp(O(g)), and marking a subset of O(g) edges does too.
This recovers H up to exp(O(g)) possibilities. Combining with the
previous native decoder preserves that same ambiguity bound.

## The exact permutations and the peripheral product

Subdivide every K-edge once before applying the three-colour face
cone construction. There are

    n=2E(K)=12g-6

edges after subdivision, and 2n surface triangles. Label the n
ORIGINAL K-darts in the order of its unique face, and write
R=(1 ... n) for face successor. Let pi reverse each original edge.
Then pi is a fixed-point-free involution. At the end of a dart,
reversing that edge and turning at the vertex gives the face
successor, so the vertex rotation is

    b=R pi,     a=pi,     ba=R.

Every b-cycle has length three. In the subdivided face boundary,
each original dart contributes an odd half-edge followed by an
even half-edge. Its odd occurrence is matched to the even
occurrence indexed by pi. Thus this pi is exactly the permutation
in the earlier odd-even matching D_pi, rather than a new encoding.

The transitive action a,b defines an index-n subgroup of

    Gamma=<a,b | a^2=b^3=1> = PSL(2,Z).

It is torsion-free: a and b have no fixed points, and every torsion
element in this free product is conjugate into one of its two
finite factors. The peripheral element ba has exactly one cycle,
so the subgroup has one cusp, of width n. For an explicit matrix
convention take a=S and b=TS; then ba=T in PSL(2,Z).

Its compactified quotient has genus g, since
2-2g-1=-n/6. Equivalently its free rank is 1+n/6=2g.
The standard permutation/map correspondence is stated in
[Sebbar--Besrour, Modular Groups and Planar Maps, Section 1](https://mysite.science.uottawa.ca/asebbar/publi/planar-maps.pdf).

These are subgroup CONJUGACY classes, not abstract subgroup
isomorphism types; all groups at this genus are abstractly F_(2g).
Once R is fixed, an isomorphism of the a,b actions must commute
with R, hence is a power of R. Therefore labelled pi modulo cyclic
rotation is exactly the subgroup-conjugacy quotient. There is no
factorial relabelling loss. Rooting changes the count by at most n;
allowing orientation reversal introduces at most another factor two.

## Number of unfiltered classes

Let B_g count rooted one-vertex, one-face orientable maps with 2g
edges. The Harer--Zagier recurrence gives

    B_g=(4g-1)!!/(2g+1).                                   (1)

For clarity this follows directly by taking n=2g in

    (n+1) epsilon_g(n)
      =2(2n-1)epsilon_g(n-1)
       +(n-1)(2n-1)(2n-3)epsilon_(g-1)(n-2).

The first term vanishes because a genus-g unicellular map cannot
have fewer than 2g edges. Induction from epsilon_0(0)=1 gives
(1). See [Chapuy--Feray--Fusy, Harer--Zagier recurrence](https://dmtcs.episciences.org/articles/3033/download#page=9).

Expand each bouquet vertex by one fixed plane trivalent tree with
4g boundary legs. This produces a trivalent unicellular genus-g
map. Marking its new tree recovers the bouquet, so forgetting the
mark loses at most exp(O(g)) possibilities. Conversely contracting
any spanning tree in a trivalent unicellular map gives such a
bouquet. A rooted plane tree and ordered allocation of the 4g
outside darts reconstruct it at exp(O(g)) cost. Thus both bounds
have the same leading logarithm:

    number of unfiltered conjugacy classes
       = exp(2g log g + O(g))
       = exp((n/6) log n + O(n)).                           (2)

The rooted-to-unrooted factor is only polynomial and is absorbed
in (2). Nothing in this count asserts that most or even a
superexponential subfamily has a cheap sphere completion.

## Exact meaning of the entropy equivalence

Let L_g(C) count these conjugacy classes whose associated S_pi
has a marked separate-return completion by a sphere with at most
Cg tetrahedra. Constants are uniform in g. The preceding native
construction, tree replacement and inverse give constants C0,c0
such that

    S_(g-1) <= exp(c0 g) L_g(C0).

Conversely the marked slot subset, four colours and bipartition
recover pi up to the cyclic quotient. A sphere on O(g) tetrahedra
has only exp(O(g)) such markings, so for every fixed C there is
c_C with

    L_g(C) <= exp(c_C g) sum_(M<=Cg) S_M.

Therefore unbounded logarithmic sphere count per tetrahedron is
equivalent to superexponential growth of cheap, recoverably distinct
classes in this one-cusp torsion-free modular family, for some
fixed completion constant C. Formula (2) supplies the large
unfiltered reservoir; the quantitative completion restriction
still carries the sphere problem.
