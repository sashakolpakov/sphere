# Two cheap braid halves have a wall-reflection kernel

There is a precise obstruction to replacing BOTH halves of a registered transposition-braid product by the proposed outer-excursion handlebodies. It does not depend on using the same minimal transposition tree on the two sides. The actual two wall disks have a reflection exchanging their indexed bottom slots. Every proposed cheap co-core reads the same partition through that reflection. This supplies an explicit kernel in the endpoint homology map.

This statement is about the specified outer-excursion fillings. It does not obstruct the original registered product, other handlebody meridians, or a replacement that changes the retained wall/outer-strip charts.

## The registered boundary, in t,b coordinates

Use the [isolated-support row family](a-cayley-graph-of-maximum-genus-rows-with-linear-product-transitions.md). Let c be a q-cycle with q odd, let X have m sites with X∩c⁻¹X empty, and first take Y to be a full m-cycle on X. Put E=c⁻¹X. At the initial end the matching slots are

    e_i = [t_i,b_(ci)].

The outer A-strips join t_i to b_i. The outer B-strips join b_(ci) to t_(c⁻¹i). These are ACTUAL retained strips, not arbitrary identifications of the two endpoint lists. At the final end the matching is a_Y=Y⁻¹cY. Thus its active slots have ends

    on X:  t_x, b_(cYx),
    on E:  t_(c⁻¹Yx), b_x.

Consider a minimal word of ℓ=m−1 transpositions for Y. Its entry wall graph on X is a tree. Its exit graph on E is also a tree: the exit transpositions are the c⁻¹-shifts of prefix conjugates of the entry transpositions; minimality makes each new edge join different current components. The whole lifted separating wall is therefore a disjoint union of disks. There is one disk D_X on X, one D_E on E, and q−2m singleton-sheet disks, so

    D = q−2ℓ

wall disks in total. A tree component on s sheets has s−1 simple branch points, connected boundary, and Euler characteristic one, which gives its disk topology.

The bottom slots on ∂D_X occur in Y⁻¹ order. Indeed, starting on e_x, its b_(cx) side rises to the final end, whose matching leads back to t_(Y⁻¹x), and then descends to the next bottom slot. On ∂D_E the bottom tags x, meaning slot e_(c⁻¹x), occur in Y order: the final matching joins b_x to t_(c⁻¹Yx).

Consequently there is a boundary-respecting orientation-reversing homeomorphism

    r:D_X → D_E

with the following maps on the labelled vertical sides, preserving their time parameters:

    t_x ↦ b_x,
    b_(cx) ↦ t_(c⁻¹x).

It sends bottom slot e_x to e_(c⁻¹x). It also matches the actual top arcs: the arc t_x—b_(cYx) maps to b_x—t_(c⁻¹Yx). This establishes the reflection from both end tables, not just from the abstract fact that each wall component is a disk. The construction is independent of the chosen minimal transposition factorization.

## What the cheap co-cores actually read

An outer-excursion A-half fixes a full branch strand and makes each simple branch excursion boundary-parallel to an arc around its outer side. The two active lifts of its bridge disk form a co-core. Its boundary meets the wall in two proper chords, one on each of D_X,D_E. Its remaining two boundary arcs run in the retained A-strips. Hence its wall-chord endpoints have the form

    on D_X: t_x,t_y;       on D_E: b_x,b_y.

For the analogous cheap B-half they have the form

    on D_X: b_(cx),b_(cy); on D_E: t_(c⁻¹x),t_(c⁻¹y).

In both cases r identifies the endpoints of the two chords. Any two proper simple arcs with the same endpoints in a disk are isotopic relative to its boundary and separate the same boundary slots. Thus each cheap co-core gives the SAME bipartition of the two bottom tag sets under x↔c⁻¹x. This remains true for an arbitrary independently chosen minimal tree on the other side. Raw sheet labels at different crossing times are not this common bottom registration.

The hypothesis here includes the actual two-lift bridge disks, their complete co-core systems, and the indicated outer-strip banks. A meridian with extra wall passages or a different outer registration is outside the statement.

## The explicit endpoint kernel

Each half is a connected genus-ℓ handlebody. One way to see the genus is boundary Riemann–Hurwitz: its boundary cover has the two full q-cycle end branch points and 2ℓ simple wall branch points, giving Euler characteristic 2−2ℓ. The bridge disks cut the cheap half to the ball over its remaining full branch strand.

Glue the two cheap halves along the D wall disks, with their literal boundary registration, and call the resulting manifold W. It is a handlebody, with

    rank H₁(W;F₂) = ℓ+ℓ+(D−1) = q−1.

The initial page F is the union of its two disk halves and its q matching bands. It retracts to the theta graph with its q edges e_i, and H₁(F;F₂) has the same rank q−1.

Choose x₀∈X. For each x≠x₀ put

    v_x = e_x + e_(c⁻¹x) + e_(x₀) + e_(c⁻¹x₀).

These are cycles in the theta graph. They are independent: for x≠x₀ the edge e_x occurs only in v_x. Every v_x maps to zero in H₁(W;F₂).

Here is the latter assertion directly in the graph of spaces. Its projection to the graph with two handlebody vertices and D wall edges is zero, since v_x uses each of D_X and D_E twice. Join the two slot points in D_X by a path p and use r(p) in D_E. These paths separate the remaining cycle into a loop in each handlebody. The portions in the old bottom disk halves meet no co-core. A co-core's remaining mod-2 intersection count is the sum of its crossing counts with p and r(p). The paired-chord bipartition shows these counts agree and cancel. A complete co-core system detects all of a handlebody's H₁, so both loops are null-homologous. Equivalently this is the kernel calculation in the Mayer–Vietoris graph-of-spaces sequence.

Therefore

    dim ker[H₁(F;F₂) → H₁(W;F₂)] ≥ m−1,
    rank[H₁(F;F₂) → H₁(W;F₂)] ≤ q−m.

For m>1 this inclusion is not a homology isomorphism. In particular the supplied boundary pair is not a product, although W itself is a handlebody of the correct abstract genus. It also cannot satisfy the outgoing fundamental-group surjectivity criterion of the [shared-cap product theorem](normal-generation-chains-share-one-cap-but-are-products.md).

If, as in the literal sheet-cut implementation, one half's wall co-core arcs cut D_X into m regions containing exactly one bottom slot each, their slot partitions have rank m−1. Then the bound is exact: the D−1 graph-of-spaces coordinates and those m−1 independent side coordinates give rank q−m. The kernel obstruction does not need this additional exactness statement.

## Several cycles, sparse supports, and the single event

For general Y, apply the same reflection on the two wall disks belonging to each cycle C of Y|X. Choose one reference x_C per cycle and take

    e_x + e_(c⁻¹x) + e_(x_C) + e_(c⁻¹x_C)

for x∈C\{x_C}. These give ℓ=m−c(Y|X) independent kernel classes. Singleton wall components and arbitrarily many unused sheets do not change them. Thus the general rank bound is

    rank[H₁(F;F₂) → H₁(W;F₂)] ≤ q−1−ℓ.

Already one transposition gives a nonzero mod-2 kernel. A proposed explanation of that literal replacement as a page-framed ±1 surgery, which would produce a product, is therefore incompatible with these actual outer-bridge charts. This mod-2 argument alone does not distinguish zero surgery from an even slope, nor identify a preferred longitude. The original split/fuse half has different meridians and is not covered by this obstruction.
