# Dynamic portal fillings and their persistent boundary intervals

For every portal order π there is a green-side handlebody filling in which the portals can be processed in **any** order. The marked positive ends keep their exact π order throughout. The daughters of each compression partition those marks at a specific interval of π. Processing in increasing natural order makes all these intervals nested, even for arbitrary π. The interval also detects an actual nonzero element in the completed handlebody, which matters when attempting to reuse a cap chart across a compression.

## One side suffices

Use the orientable green-cut ribbon surface D with two vertex disks. Its positive rotation is

```
0, b₁, …, bₕ, a_{π(1)}, …, a_{π(h)}
```

and its negative physical rotation is the reverse of (0,a₁,b₁,\ldots,aₕ,bₕ). It has one boundary and genus h. The red filling in the [portal construction](paired-registers-with-a-planar-portal-model-for-the-second-cut.md) gives (C₂*F_h) downstairs. A passage through an aᵢ band contributes xᵢ to the free word, and the b and 0 bands contribute none. On the orientable double, compress the full lifted green axis first. The green-cut complement consists of the two oriented copies of D with their boundary now capped. The leaf disks omitted in the ribbon description only extend the old chart by collars. Use the following identical schedule on each copy.

Start with the two vertex disks and the 0 band between them, forming one disk. For a used set I take the ribbon subsurface consisting of these pieces and the aⱼ,bⱼ bands for j∈I. Restricting the two rotations to I gives exactly the same portal model on |I| letters. In particular this subsurface has genus |I| and a single boundary. First adding the b bands gives a planar surface with |I|+1 cuffs and each used a band then joins the common outer cuff to a distinct inner one.

Maintain a disk cap on the current single rim. For any i outside I attach a 2-handle around the aᵢ band closed by a strip through the cap. This gives two daughter caps. The bᵢ band joins the two into one disk again, because adding both bands must restore one rim. This is the disk split and strip merger of the [polygon-cap construction](complementary-band-fillings-with-polygon-caps.md). Each new relation kills xᵢ modulo earlier xⱼ. Its cap route can be read along the old rim, which visits only the 0 band and earlier a,b bands. Thus the completed green and red fillings together kill the entire free factor. Attaching green handles sequentially is permissible: van Kampen at a later stage reads a representative of its word in the old surface modulo the preceding relations, by pushing its cap-disk arcs to their boundaries. The sphere conclusion follows upstairs by normal generation and sphere capping as in the [separate fillings proof](separate-disk-fillings-of-one-face-maps.md).

In the green handlebody itself the bⱼ bands, closed through the original 0 disk, give a free basis. On the surface D before capping its boundary, the a and b edges relative to the 0 band give a free basis of rank 2h. Each new relation contains its own aᵢ exactly once and otherwise uses only previously used band generators. Eliminating them leaves a free group on the b letters. The final rim lies in the final disk cap, so the initial boundary-of-D relation is already trivial in that group. This proves the basis assertion also for the capped green surface. Both green halves after the green-axis compression have this description individually.

## Exact live order in a single rim

Distinguish the endpoint occurrences (a_i^+,b_i^+) in the positive disk and (a_i^-,b_i^-) in the negative disk. At every positive a slot put a mark gᵢ immediately **after** its attaching interval. Add a sentinel mark g₀ just after the positive b section and before the positive a section. These are points of the original surface, carried by the actual rim between attachments. They can all be buffered in the original O(h)-size chart.

The packet indices are the used labels together with 0. Read these indices in the π order, with 0 at its end. For each packet index j let (O_j) be the unused indices strictly between its preceding packet index and j in the cyclic order ((0,\pi(1),\ldots,\pi(h))). Let (L_j) be the unused labels between its preceding used natural index and j in the cyclic order ((0,1,\ldots,h)). In each list start immediately after that preceding index. Up to cyclic start, omitting the marks, the surviving feet on the rim are the following packets in π order.

```
{aₓ⁺ : x in Oⱼ in π order}
{bₓ⁻, aₓ⁻ : x in Lⱼ in decreasing natural order}
{bₓ⁺ : x in Lⱼ in increasing natural order}
```

To trace one packet, advance through the positive outer gap to the used aⱼ band. Traverse the band, then go back in natural order in the negative disk until the preceding used natural b band. After going through that band to the positive disk, run forward in the same natural gap to bⱼ. Its negative end is immediately before aⱼ in the physical negative rotation. Traversing aⱼ again now starts the next positive outer gap. At either section boundary the 0 band plays the role of the missing predecessor or terminal, giving the same circular word. The empty used set gives just one packet by inspection. This trace also shows that every gⱼ, including the used marks, appears in its original π order. The sentinel g₀ follows the positive tail of neutral b bands and precedes the first positive a gap.

Suppose i is next and nᵢ is the least used natural index greater than i, or 0 if there is none. Its positive foot is in a π gap and its negative foot in the natural gap of the nᵢ packet. The fixed marks on the boundary interval from aᵢ⁺ to aᵢ⁻ are exactly those from gᵢ inclusive to g_{nᵢ} exclusive in the π order including g₀. The chord of the 2-handle splits the old cap along these two feet, so this gives the two daughter cohorts. When i is added, its outer prefix comes from the old π-gap owner and its natural prefix from the old natural-gap owner. All earlier packet indices keep their relative order.

In particular, for increasing natural processing all nᵢ are 0. The corresponding guard intervals are nested in π, one for each stopping point. The negative feet bᵢ⁻,aᵢ⁻ and the positive foot bᵢ⁺ are consecutive in the list of remaining feet. For i>1 the interval from aᵢ⁻ to bᵢ⁺ passes only the adjacent old sectors and the side of the previous bᵢ₋₁ band; for i=1 it passes through the 0 band. Only the positive aᵢ⁺ attachment is remote. These facts hold independently of how often the original π changes direction.

More generally draw the edges i→nᵢ above the natural line, putting the sentinel at h+1. They form a noncrossing tree with every arrow pointing right. If i<k<nᵢ<nₖ, k was still absent when i was inserted but nᵢ was already present, preventing nₖ from being the first present label to the right at k's insertion. Conversely each right-pointing noncrossing tree to the sentinel occurs. Each subtree is an interval of the line ending in its root. To see this, points strictly between a child and its parent must reach the parent through intermediate vertices in that interval, by noncrossing, and the same argument applies recursively. Visit the root first and then each child subtree from left to right, always installing a parent before its descendants. Between a new child and its parent are only vertices of later sibling subtrees, so that parent is its first previously used label to the right.

## Flexible neutral bands realize every natural-order noncrossing tree

The neutral band in the merger need not have the same index as the freshly compressed a band. Suppose the already used a indices are i₁<⋯<iₜ and the used b indices are j₁<⋯<jₜ. Their ribbon subsurface has a single rim exactly when

```
0 < i₁ ≤ j₁ < i₂ ≤ j₂ < ⋯ < iₜ ≤ jₜ ≤ h .
```

Indeed the used b bands and 0 band first give a planar surface. Its private cuff between the previous and the current b indices has its negative a feet at precisely the indices in (jₗ₋₁,jₗ], with j₀=0. If such a cuff has no used a foot it remains a separate boundary component (the outer boundary still has the positive segment between attachments). If all have a used foot, there is one each, and each a band merges a new private cuff with the common outer one. The terminal interval (jₜ,h] belongs to the sentinel. Now every index belongs either to this tail or to a unique interval with a single owner p, the used a index in it.

The π packet ending at gₚ includes all the unspent negative a feet of that owner's natural interval. Starting at the used aₚ, trace the negative disk backwards to bⱼₗ₋₁, then the positive disk forward to bⱼₗ, then the negative disk backwards to aₚ. These two negative traversals together collect its other a feet, including aⱼₗ when p<jₗ. The intervening positive portion visits only neutral sites. The analogous sentinel packet collects the tail. Thus for an unused i the guard partition at the aᵢ split is exactly [i,p) in π order with its previous interval owner p, or the sentinel in the tail.

To keep one rim after this split, in a regular interval choose any new bⱼ satisfying min(i,p)≤j<max(i,p). The daughter natural intervals each get one owner. In the terminal tail choose any j≥i, giving the new owner i its prefix and leaving the sentinel its suffix. These cases exhaust the interlacing condition. The green group argument still works because the new relation uses aᵢ and earlier bands, and the same sphere conclusion holds for every such history.

The arcs i→p are exactly the rooted noncrossing trees on the natural line with the root at h+1. At each insertion there is no previously active vertex strictly between i and p. An old arc therefore cannot cross this new arc. Conversely, the descendant set of a nonroot vertex in such a tree is an interval. One proof removes the edge to its parent: the two resulting disjoint connected plane subtrees cannot have alternating boundary vertices, since arcs joining alternating pairs must meet in a disk. Their boundary vertex sets are consequently circular intervals, and the component missing the terminal root is a linear interval. To realize a given tree, give each new vertex precisely its descendant interval on insertion. At a parent, install its furthest uninstalled child interval on either side, splitting off the entire interval from its outer end. Its inner cut is between child and parent as required. At the terminal root take the leftmost remaining child interval as a prefix. Induction realizes the tree at all sizes. The number of different allowable owner trees is the coefficient of zʰ in F=1+zF³: a nonroot vertex has an ordered list of child subtrees to either side, giving T=z/(1−T)², and the sentinel has one list, giving F=1/(1−T). This counts schedule choices; different schedules of the same portal input supply no extra factor in the number of spheres.

## What a persistent physical chart must carry

Compare a path inside the old cap between two unspent rim marks with a path between the same marks in the new cap after joining the daughters by bᵢ. Take the closed difference in the completed green handlebody and apply the exponent homomorphism χᵢ on its free b basis which counts bᵢ. The old route is homotopic relative to its ends to a path around the old rim. Neither that path nor routes through an individual daughter use bᵢ: their new cap disks can be pushed to their boundaries, adding at most aᵢ and earlier bands. Eliminating aᵢ uses only earlier b generators. Across the joined cap the sole bridge between the daughters is the strip bᵢ. Hence

* marks in the same daughter have difference of χᵢ equal to zero,
* marks in opposite daughters have difference of χᵢ equal to +1 or −1.

With the base mark in one daughter, all old-to-new path changes in the other daughter are the **same left factor** in the fundamental group. In each daughter the portions of the old disk cut along the attachment strip supply common paths between any two surviving marks on that side. In particular if a cohort is updated together, only the two ends of its interval can change the successive relative path words in the permanent π order. At an end a newly formed relative word still involves bᵢ once, up to factors using earlier bands. This accounts for the change as a group operation without requiring one separate generator per old mark.

Suppose an actual chart kept the same backed hub and an individual spoke to each of two marks. Compare their paths through the hub before and after the move. When both paths are homotopic to the corresponding old and new cap routes, the unchanged spokes make their difference null. Thus the two marks must be in the same daughter. This tests literal spoke reuse even in the final handlebody. The nested interval description permits a shared update per cohort at the algebraic level. A bounded-cost three-dimensional chart performing all these interval updates has not been established. The polygon-cap cost still charges the number of ready tiles on each actual route, and the packet word does not bound that number by itself.

## The two geometric path bases and their permutation braid

Use the increasing schedule, base paths at g₀, and close each path from g₀ to gₓ by a fixed return in the **initial** disk. Let wₓ be its resulting group element using the current cap for the outward path. Initially every wₓ is trivial. In step i the interval factor above left-multiplies all wₓ starting at i in the π order, stopping before the sentinel. Denote that factor Kᵢ. It has the form U bᵢ^{±1} V, with U and V words in earlier b letters. The new cap path crosses its single bᵢ strip exactly once; the paths in each daughter and all old base and return paths use only earlier bands after eliminating aᵢ. Thus K₁,…,Kₕ is another free basis by induction.

Orient every band from positive to negative and use the 0 band as the tree edge. Write b₀=1. From the last positive π guard back to g₀, the cap rim passes through the 0 band, goes back through the last used b band, then passes only unused positive b feet. Consequently the path word to that last guard is bᵢ after step i. It is one of the updated guards at every step, giving the exact basis change Kᵢ=bᵢ bᵢ₋₁⁻¹. In the ribbon subsurface with the neutral bands alone these are the peripheral classes of the consecutive private cuffs, with the indicated basing and orientation.

Writing dⱼ for the π position of j, the final path word wₓ is the descending-natural-order product of Kⱼ for dⱼ≤dₓ. Define Yᵢ as w_prev⁻¹ wᵢ for the immediately preceding guard in π, starting at w₀=1. The two products denoting w_prev and wᵢ differ by the insertion of Kᵢ. Their common leading part cancels, giving

```
Yᵢ = Wᵢ⁻¹ Kᵢ Wᵢ,     Wᵢ = product of Kⱼ over j<i and dⱼ<dᵢ, in descending j.
Y_{π(1)} ⋯ Y_{π(h)} = Kₕ ⋯ K₁ .
```

The original portal letters also have explicit images in the green handlebody. Just before installing i the cap path to its positive foot has word Wᵢ because the adjacent positive guard has precisely the earlier π-prefix updates. From the negative foot back to g₀ the rim goes through bᵢ₋₁ backwards and then only through unused positive b sites (at i=1 it uses the tree edge). The attaching circle identifies the band with the path in the cap from its positive foot to its negative foot. Thus **aᵢ=Wᵢ⁻¹ bᵢ₋₁**. Within Wᵢ each maximal interval [l,r] of indices j<i with dⱼ<dᵢ contributes the two letters bᵣ bₗ₋₁⁻¹ by telescoping. These formulas compute the entire boundary inclusion on generators. In the K basis the word Wᵢ lists the earlier indices preceding i in π, so the based words also retrieve every pairwise comparison of π.

This identifies the geometric statistic K of the original portal routing with a literal word length. For i≥2 put εⱼ=1 if dⱼ<dᵢ and 0 otherwise, for j<i. The freely reduced b-word of aᵢ has one letter at each change εⱼ≠εⱼ₊₁ and one additional letter if εᵢ₋₁=0. Indeed the two ends of each run produce precisely those changes, with b₀ trivial and the last bᵢ₋₁ cancelling when the last bit is 1. A change at j<i−1 means dᵢ is strictly between dⱼ and dⱼ₊₁. Therefore, writing des for the usual number of adjacent descents,

```
Σᵢ |aᵢ| in the b basis = K + des(π⁻¹).
```

The explicit planar route bound K+O(h) is therefore within additive O(h) of this fixed-basis word mass. A simultaneous disk chart that reads these exact based words with the original tree edge uncut must pay at least their reduced lengths. The identity makes no lower-bound claim on the tetrahedron cost of a handlebody using a different chart or basis.

In particular the consecutive guard differences form a free basis and preserve each corresponding individual conjugacy class. There is an exact braid implementing this relationship on the two ordered free bases. At insertion i prepend Kᵢ to the previous π-ordered list, then move it to the right to its correct place using the Hurwitz move (X,Z)↦(Z,Z⁻¹XZ). The crossed earlier entries keep their values, and their product telescopes to Wᵢ by the same formula on the restricted earlier list. This gives precisely the stated Yᵢ. Every pair of letters is exchanged at most once and all exchanges use the same sign. Thus the basis change is the action of a simple permutation braid, up to the choice of sign convention for a positive half twist. This computation identifies the action on the based paths; a relative triangulation of its action on the original marked boundary requires an additional geometric construction.

The verifier traces both original rotation disks, including band directions. It recomputes the a relations successively from the old rims and compares the resulting literal b-words to all formulas above. Through six handles it tests every order and every used subset, including 46,080 matched frontiers, 132 matched schedule trees and 1,428 flexible schedule trees at six handles. [Rim and free-word verifier](verify_dynamic_portal_packets.py)
