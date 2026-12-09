# Size-preserving rho-two exchanges in the reduced sphere stock

Fix a connected rooted three-colour sphere anchor with matchings a,b,c and a fourth matching D. All addresses are fixed by the rooted anchor. A state is called primitive here when it is a contracted sphere graph and every nontrivial edge cut has size at least six; singleton shores are excluded from “nontrivial.” The two-chamber exception is omitted below. Thus a primitive graph is simple and has no two-edge cut.

The construction gives actual sphere endpoints at unchanged size. It does not establish an orbit with superexponentially many endpoints.

## A split followed by any compatible cross-bank reconnection

Let p=(u v) be a rho-two pair in D: its two edges share their aD and bD circuits, and occupy different cD circuits. Put D_1=Dp, with permutations composed on the right. The [rho-two switching theorem and reverse test](one-colour-sphere-switch-action.md) prove that this is a sphere. Precisely the a,b,D residue splits into two sphere components L and R. Every other omitted-colour residue remains connected. The two old cD circuits merge into one circuit C in D_1.

For any i in L intersect C and k in R intersect C, the pair (i,k) shares its cD circuit alone, since different a,b,D components cannot share an aD or bD circuit. The reverse test therefore applies. The table

    D_2 = D (u v) (i k)

is a sphere, and all four omitted-colour residues are connected again. In each of the three palettes involving D, one split and one merger have occurred, so its cycle count is exactly the original count. In particular this move preserves contractedness and the full normal-generation condition, rather than only the abelianized sphere test.

For fixed p, different unordered cross-bank pairs give different rooted output tables: multiplication by Dp is injective. There are |L intersect C| |R intersect C| choices, including the original undoing pair. The rooted anchor has no nontrivial colour-preserving automorphism, so this is a physical inverse, not a choice of sheet names. Forgetting the root and the four colour names costs at most 48n on 2n chambers.

For the quantitative statements below require {u,v} and {i,k} to be disjoint. They then change exactly four D-edges. The nontrivial same-size outputs are still genuine even if a later test rejects them from the primitive subclass.

## The exact small-cut obstruction

Write a shore as (X,Y), where X consists of black chambers and Y of white chambers. Its boundary is

    sum over t in {a,b,c,D} of |t(X) symmetric_difference Y|.

For a single target swap (r,s), its change is in {-2,0,2}. It is -2 exactly when the two black sources lie on opposite sides, their old white targets also lie on opposite sides, and both old matching edges cross the shore. Equivalently, the swap creates one internal D-edge on each side. For two disjoint swaps add their changes.

Consequently a nontrivial cut of size at most four in D_2 must have had size six or eight in the primitive input. An old eight-cut is bad only if both swaps decrease it by two. An old six-cut is bad only if their total change is at most -2. This is an exact filter on actual cut shores; no free boundary registration is implicit. It is the graph form of the subset criterion in the [four-edge reduction](cyclic-four-edge-cuts-and-the-sphere-registration-clock.md).

## Distant paired sources automatically pass in an expanding input

Suppose the input graph has edge expansion h>0 in the convention

    |boundary S| >= h min(|S|, |V minus S|).

If

    dist_G(u,v) > 8/h,       dist_G(i,k) > 8/h,

then D_2 has no nontrivial cut of size two or four. Thus the preceding sphere move stays in the primitive class.

To prove this, suppose such a new cut exists. Choose its smaller shore S in the original vertex set. Its original boundary has size six or eight, so |S|<=8/h. If G[S] is connected, either swap can decrease the boundary only if it creates an internal edge x--D(y) in S from paired old sources x,y lying on opposite sides. A path within G[S] from x to D(y), followed by the old matching edge to y, has length at most |S|. This contradicts the required distance for that swap. Thus the cut cannot decrease.

If G[S] is disconnected, each component has boundary at least four. At total boundary at most eight there are exactly two components of boundary four. Primitivity and the choice of the smaller shore force each to be a single vertex. There was no old edge between them. Since only one matching changes, at most one edge can be created between these two vertices. Their new boundary is therefore at least six, again a contradiction. This proves the claim, including exclusion of newly parallel edge pairs.

The output also has expansion at least h/2. A shore of size at least 8/h loses at most four boundary edges and therefore retains at least half its old expansion bound. A smaller shore has boundary at least four and hence also satisfies the h/2 bound. This is a one-step estimate; iterating it by itself gives no uniform expansion constant.

For fixed h, a radius floor(8/h) ball in a degree-four graph has at most

    1 + 4 sum_{j=0}^{floor(8/h)-1} 3^j

vertices. Thus, after selecting a distant rho-two buffer pair (u,v), all but a constant number of partners k in the opposite bank satisfy the distance condition for a fixed i. The constant depends on h, not on the number of sheets. Large banks therefore give large families of certified primitive endpoints without a size cost.

## A recoverable bounded-support entropy target

For each address i one may prescribe a buffer pair p_i=(u_i,v_i), disjoint from i, as a function of the fixed anchor alone. At a sphere state use it only if it is a rho-two pair, i lies in the merged circuit C, and the selected cross-bank partner k is disjoint from the buffer and passes the cut filter. The new i-value is D(k), so different k give distinct new values.

For a target state and a prescribed old i-value, there is at most one incoming move of this form: the old i-value now occurs at k, which identifies k in the target; then undo (i k) and the prescribed p_i. This proves reverse multiplicity one without recording a history. Applying the [bounded-support entropy lemma](permutation-sphere-switch-entropy.md) with support at most four gives

    log |U| >= (1/16) E_{D in U} sum_i log(1+d_i(D))

for any finite family U containing the selected source and target states. Here d_i is the number of selected valid partners. The moves need not be reversible under the same buffer convention; the verified reverse-multiplicity bound is what the entropy proof uses.

The remaining positive target is precise. One needs a sequence of primitive sphere families in which an unbounded number of such distant cross-bank partners is available for a positive proportion of state-address pairs (or another configuration making the displayed average superlinear). A single high-degree state, the one-step expansion estimate, or the number of possible switch histories does not prove that target. No such family is asserted here.

## Independent cut audit

Routing independently checked the distance-protected conclusion. A new
nontrivial cut of size at most four comes from an old six- or eight-cut and
therefore has a smaller old shore of at most `8/h` vertices. In a connected
shore, a swap decreasing its boundary produces an internal new edge; its
endpoints, followed by the old matching edge, give a path of length at most
the shore size between the two old sources. In a disconnected shore the old
boundary bound and primitivity force exactly two singleton components; one
matching can add at most one edge between them, leaving boundary at least six.
These arguments also justify the stated `h/2` one-step expansion bound. They
do not give a uniform expansion bound for an unbounded sequence of moves.
