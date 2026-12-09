# Opposite-signed twin insertions on a one-face seed

Start with a connected one-face oriented drawing of h disjoint oriented alpha curves and h disjoint oriented beta curves on a closed surface of genus h. Crossings between the families are ordinary transverse double points. The alternating-path seed in sparse-dual-port-seed-for-two-lane-enrichment.md is an example with 2h−1 crossings. Select one actual segment, between successive crossings, on each curve.

Replace each curve by two oriented parallel copies in its own narrow band. At each old crossing use the complete 2-by-2 grid of parallel arcs. Along each selected old segment mark one slot on each of its two lanes. On the exterior of the band these slots have exactly the two old side occurrences, in the same order around the large complementary face. This follows by retracting the band and its small crossing rectangles to the old drawing on the exterior. On the interior of the band the opposite two slot sides lie together on a private strip rectangle between consecutive crossing grids. This includes a loop segment at a curve with one crossing. The two short sides of its private rectangle then use opposite ends of the same crossing grid. Strip faces of distinct selected segments are distinct. Central rectangles at the crossing grids and unselected strips contain no slots.

Fix a bijection from alpha indices i to beta indices j. For each assigned pair put two new crossings into the corresponding oriented curve words. Insert one crossing on each alpha twin and one on each beta twin, pairing the lanes either straight or in exchange order, and give the two crossings opposite signs. Topologically, make a new oriented ribbon graph using these chosen local cyclic orders, then cap all of its boundary components with disks. This operation need not be realizable by drawing on the old surface. The genus of the NEW capped surface is part of the criterion below. There are 2h curves of each family after the insertions.

## Trivial group and the genus test

Use one group letter per alpha lane. The two parallel beta lanes of j have identical old cyclic words in those letters. Indeed their passages across every pair of alpha lanes have the same order and orientation. Base both words at the corresponding new crossings in their old selected segment. Their relations therefore take the form W_j X_i and W_j Y_i^{-1}, possibly exchanging X,Y and reversing both displayed exponents. These two relations imply X_i Y_i=1. The pairs partition ALL alpha lanes. In every old beta word W_j the alpha letters come in consecutive pairs X_k Y_k or Y_k X_k, or their inverse words, so all W_j become trivial. The remaining relations kill all individual generators. This is an elementary presentation argument and does not require geometric triangularity.

In particular the square signed intersection matrix of the enlarged diagram is unimodular, by abelianizing this trivial square presentation. The new genus is at least 2h. If its genus is exactly 2h, the disjoint curves of either family are an independent half-basis of its homology. Their complement is connected: otherwise the oriented boundary of a union of complementary components gives a nonzero relation among them. Cutting all of them then gives a connected planar surface. Thus both are complete disk systems; the Heegaard 3-manifold has the displayed trivial group and is an oriented closed 3-sphere.

There is a useful partial variant. Double only s original rows and s original columns, and match EVERY doubled row to a doubled column. The identical word argument again implies the redundant row-pair relations. After they are imposed, the undoubled column relations on just the undoubled row letters must present the trivial group. This is a concrete extra hypothesis on the complementary subpresentation. It then kills all unpaired letters, after which the matched column relations kill the rest as before. The target genus is h+s. In the path seed with the same subset of indices doubled on both sides, its complementary principal subdiagram is triangular with unit diagonal. Its relators present the trivial group by primitive cancellation. Arbitrarily discarding unrelated unmatched rows and columns does not have this guarantee.

## Exact exterior-flag permutation

Only the large face F and the two private strip faces per matched index can change. Let p be the cyclic permutation of the 4s exterior slot flags in the positive face boundary order. Inactive slots can be omitted. For one pair call the two outside flags on its alpha lanes a,b and their private counterparts A,B; call its beta flags c,d and C,D. Before insertion the local private permutation is (A B)(C D).

At a positive transverse new crossing the four old side continuations are permuted cyclically. In a consistently oriented naming they give k=(a c A C); reversing the crossing changes k to its inverse. This follows by following the boundary through the ordinary crossing disk, whose incident oriented edge ends alternate between alpha and beta. Swapping the side names on both curves conjugates k to itself. Thus the second twin crossing, for which both outside sides are reversed and the crossing sign is opposite, uses the inverse of the analogous 4-cycle. Pairing the twins in the other order just exchanges c,d and C,D. If the initial choice of first lanes reverses one of the two orientations, the two available signs still supply the same two choices after that naming adjustment.

For example take k1=(a c A C), k2=(b D B d), using cycle notation with actions right-to-left. Follow first k1 k2 and then (A B)(C D), which fixes exterior flags. There is one private cycle (A D). The first return to the four exterior flags is

    t = (a c d b).

The other handedness and lane pairing give the corresponding inverse and/or c,d exchange (changing the handedness exchanges the primary endpoint roles). In particular the two alpha endpoints are consecutive in t and the two beta endpoints are consecutive in t. The four permitted cyclic orders are precisely the four orders with those two adjacencies. No other matched pair uses these private flags. Consequently the total number of changed-region face cycles is exactly

    s + cycles(p product_j t_j).

Before insertion this number was 1+2s. Since the number of crossings increases by 2s and the old doubled drawing is on the original genus-h surface, the necessary and sufficient genus test is

    cycles(p product_j t_j) = s+1.                         (1)

The complete final permutation may be used, even when intermediate unused slots have moved onto different faces. Together with the group hypothesis this is an all-size sufficient condition for a sphere.

Equivalently construct an auxiliary bipartite ribbon graph with one central black vertex (rotation p), one white vertex of degree four per matched pair (rotation t_j in the compatible convention), and one edge per exterior flag. It is connected with 4s edges. Its faces are the cycles in (1), so the test asks for auxiliary genus s. This graph is a computational reduction, not an additional triangulation cost.

## Size and input recovery

If the original drawing has d crossings the doubled one has at most 4d, followed by 2s new crossings. The signed surface map, its oriented curve components and its two meridian fillings have a joint triangulation of O(d+s) tetrahedra. For the fillings use a triangulated surface collar on each side, thicken the disjoint meridian circles to annuli, attach triangulated disks on their inner ends, and cone the resulting cut-open boundary sphere. Every disk and collar is charged to actual edge occurrences of the drawing. This is the same linear construction as in triangular-cylinder-origamis-give-linear-sphere-records.md; its topology here follows from the group plus genus test above.

For the path seed mark the two curve families, primary versus second lane on each participating curve, old crossing-grid squares, fresh insertions and traversal orientations using a finite palette. The smoothed primary tracks and their old primary/primary crossings reconstruct the base incidence path, with its matched diagonal and one distinguished starting end. An old twin is assigned to its primary by an old diagonal crossing grid (mark its local grid adjacencies, all of bounded size). Every inserted crossing now reads one pair of base indices. Full and partial assignments are recovered as sets of pairs; no order of writing is needed. The finite marks cost at most exp(O(d+s)) as choices on an unmarked output.

The genus condition is restrictive enough to close this particular
fixed-seed counting route, as proved next. The construction and its
sphere certificate remain valid; they do not provide factorially many
spheres on one fixed seed.

## The fixed-seed selector reduces to a planar matching

In the auxiliary ribbon graph, expand each degree-four white vertex
into two degree-three vertices joined by an edge. Put its two alpha
flags at one of these vertices and its two beta flags at the other.
Their adjacency in every allowed cyclic order t makes this a ribbon
expansion: it does not change the thickened surface. Delete all s
new joining edges and suppress the resulting degree-two vertices.
What remains is a FIXED bouquet of 2s loops, with rotation p at its
one vertex. Its loops pair the two selected alpha side flags and the
two selected beta side flags of the original seed. It is independent
of the proposed alpha-to-beta matching.

In the full case the intersection matrix of this bouquet is the
unimodular dual matrix -J^{-1} from the sparse-port note. Its genus is
s, and its Euler characteristic 1-2s forces exactly one boundary
component. This conclusion does not require the special sparse seed;
any fixed one-face sphere seed with the stated curve basis has the
same conclusion.

In the partial case write R,C for the selected alpha and beta index
sets. The selected off-diagonal block of the dual intersection matrix
is, up to sign and transpose, (M^{-1})[C,R]. The hypothesis on the
untouched complementary presentation implies
det M[R^c,C^c]=+1 or -1. The inverse-minor identity gives

    det (M^{-1})[C,R]
      = +/- det M[R^c,C^c] / det M.

For nonsingular complementary block this follows immediately by
forming its Schur complement in M; signs merely record index order.
Thus the selected dual form is again unimodular, and the restricted
bouquet also has genus s and one boundary component.

Restoring a deleted joining edge attaches an oriented band at one
chosen corner of each of its two degree-two vertices. There are two
corners per endpoint, accounting for at most 4^s total corner choices.
The final auxiliary surface has genus s exactly when these joining
bands can be embedded disjointly in the disk capping the fixed
bouquet's boundary. To see necessity, cap the final surface and
remove the interior of the genus-s, one-boundary bouquet neighbourhood.
Its complement is a disk, and the disjoint joining edges lie in it.
Conversely disjoint bands in that disk cannot increase genus.

Once all corners are specified, their 2s attachment positions have a
fixed boundary order. Their pairings must therefore be noncrossing.
There are at most Catalan_s such pairings, even before imposing the
alpha/beta bipartition. Consequently the number passing (1), on a
fixed seed and fixed selected subsets, is at most

    4^s Catalan_s = exp(O(s)).

Allowing the subsets to vary adds at most 4^h choices. The argument
therefore closes the proposed fixed-seed opposite-signed twin
selector, including its stated partial variant. It is not an upper
bound on sphere triangulations or on unrelated enrichment operations.
Root independently checked the static agent's ribbon expansion,
one-boundary conclusion, complementary-minor argument and disk
matching count. Work is redirected to constructions that change
this fixed genus-carrying bouquet instead of merely joining its
ports by additional bands.
