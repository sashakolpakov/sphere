# Splitting permutation cycles in a mother-group chart

Fix two permutations a,b on n named sites. For a third permutation w assume each of the two permutation maps (a,w),(b,w) is planar in every orbit. The cycle test for (a,w) is

    c(a) + c(w) + c(aw) = n + 2o(a,w),

and similarly for b. Here c counts cycles including singletons and o counts common orbits. Products act from right to left.

Starting from w, repeatedly multiply the remaining permutation on the left by a transposition of two sites in one of its cycles, ending at the identity. The resulting chords form trees on the blocks of the cycle partition of w. In the a-reading initially identify sites on the same a-cycle, and after each chord identify its two endpoints. Make the same identifications independently in the b-reading. Let j(w) be the minimum, over these splitting sequences, of the number of chords that join different components in *both* readings at insertion.

**Theorem.** There is an absolute C such that, for any fixed a,b, the number of named permutations w satisfying the two planar tests and j(w) ≤ k is at most

    Cⁿ k!

Cycle lengths of all three permutations are unrestricted. For k at most a fixed multiple of n/log(n+1) this is exponential in n.

## Recovering the permutation from a matching

Fix one witnessing splitting sequence. On a cycle of w draw the sites on the boundary of a disk in cycle order. The first chord divides the sequence into two intervals, the supports of the two remaining cycles. Each contains one endpoint of the chord. Subsequent splits take place within those intervals, recursively. The resulting tree is noncrossing and spans this block. Singletons give isolated sites.

Replace each site i by a consecutive group of max(1,deg(i)) copies in each of the two fixed rotations, with the degree taken in its tree. The total number of copies is at most 2n. The degree vector and singleton flags have exponentially many possibilities. The tree edges now specify a partial matching on named copies, in which the dummy at a singleton is unmatched.

Both expanded maps are planar with this same matching. In the bipartite permutation map for (a,w), draw the tree inside its w-vertex disk, putting its sites at their incidence bands. Spread the strands at each site out in disk order and carry them down parallel copies of its band to the old a-vertex. This leaves the expanded a-rotation with the matched strands as edges. In (b,w) use the identical tree drawing and copy numbering. The order at each w-vertex was the same in the two maps, hence the copy orders agree. All copies of a site belong to the same old rotation vertex. At each chord the component test in either expanded graph is exactly its original test.

Apply the [named planar matching bound](an-exponential-bound-for-all-neutral-schreier-switch-orders.md#several-arbitrary-fixed-rotations) to the two expanded rotations. For each recorded degree vector there are at most exp(O(n)) k! matchings. Collapsing the copies at each site recovers the trees. The consecutive copy order supplies the rotation at each tree vertex, allowing a reversal bit per site if needed. Mark the corner facing the boundary of its original disk. The number of ways to mark these corners is at most the product of max(1,deg(i)), bounded by exp(O(n)). Walk once around each tree and read the sites at the marked corners. This recovers the original circular order up to one orientation bit per block. Indeed there are disjoint arcs in the annulus outside a thin tree neighbourhood joining those corners to the original sites. Their endpoint orders agree. This proves the theorem.

## The class with no simultaneous joins

Make a bipartite graph L with one black vertex per a-cycle, one white vertex per b-cycle and one edge per site. Quotient L by identifying, with their endpoints, the edges belonging to each w-cycle. Call the resulting graph I and the map q. Its two vertex sets are the orbits of (a,w) and (b,w). An ordinary fold identifies two distinct edges of the same target label sharing an endpoint. Under the two planar tests,

    j(w) = 0   if and only if   q can be completed by ordinary folds.

For connected L this is equivalent to surjectivity from the free group of L to that of I. A splitting sequence with no simultaneous joins gives folds in its chord order. Within each w-block the chord graph is a tree, so every step identifies two still distinct edge classes. The component test supplies a common endpoint.

For the converse, ordinary folds are surjective on fundamental groups and preserve components. Once all available folds have been performed the graph map is an immersion. An immersion that maps components bijectively and surjects on each fundamental group is injective. In a component, a reduced path between two vertices with equal image has as image a reduced loop. Lift that loop from the first vertex using a source loop representing its class. Uniqueness of reduced lifts forces the endpoints to coincide. Local injectivity then gives edge injectivity. The quotient is onto its target edges and vertices. Hence complete folding is equivalent to this component and subgroup test.

Suppose q folds completely and w is nontrivial. Choose sites i,j in one w-cycle whose edges share an a- or b-endpoint, as they must at the first fold. Put s=(i j) and replace (a,b,w) by (as,bs,sw). Both products aw,bw stay fixed. On a side where the two old rotation cycles are different, they merge, the w-cycle splits, and the orbit partition stays unchanged. The merged rotation joins i to j and restores the old orbit identifications. On a side where the old rotation cycle is the same, it splits as well. The new orbit partition refines the old and rejoining i to j restores it. The component count increases by at most one. The Euler characteristic increases by two, forcing exactly one additional component and genus zero throughout. The two new w-blocks belong to distinct side orbits in this case.

Write L',I',q' for the new graphs. Identifying site edges i,j with both endpoints in L or in L' gives the same graph D. At each endpoint this just identifies the sites of the old cycle or cycles involved. Likewise I is obtained from I' by identifying the two split w-block edges with their endpoints. There is a commutative diagram from L' → D over I' → I. Since L → D is an ordinary fold, D → I still maps components bijectively and surjects on their fundamental groups.

If the old edges shared exactly one endpoint, L' → D and I' → I each identify edges sharing exactly one endpoint. These rank-preserving folds are homotopy equivalences. Thus q' has the required component and subgroup property.

If the old edges shared both endpoints, the two edges being identified in L' are disjoint, as are the two in I'. Identifying two disjoint edges in a graph has, up to homotopy, the effect of adjoining a connector between their midpoints. Collapse that connector and fold the two half-edges on either side into one, in each case a rank-preserving fold. This description commutes with q'. If the target connector joins distinct components, the source connector does likewise. Exactly two source components lie above these two target components because D → I is bijective on components and q' covers every target edge. The free product normal form implies surjectivity on each original component, taking the midpoints as basepoints. If the target connector stays inside a component, the source connector must do so too. A connector between distinct source components would have total exponent zero on every image loop, whereas the target contains a loop of exponent one. In this case take the first midpoint as basepoint and choose a path between the midpoints in the source before the connector is added. Use its image as the target path. The two new free generators defined by the path and the connector map to one another. Surjectivity after adjoining this generator implies surjectivity on the old free groups by the retraction killing the generator. Other components are unaffected. This proves completeness for q'.

Continue by induction on n−c(w). A shared current rotation cycle lies inside a common component in the corresponding original reading with the earlier chords adjoined. The resulting splitting sequence has no simultaneous joins.

## The sphere predicate and the lower bound

In the [flag mother group](mother-group-permutation-coordinates.md) spherehood is normal generation of the flag stabilizer by its edge returns. The four-colour specialization with matchings (1,t,x,xw) has a=x and b=t⁻¹x. Suppose the anchor (1,t,x) is connected and planar. Then L, with opposite rotations on its two shores, is its graph before filling the t-return circuits. Its faces are the t-cycles. The two side tests are precisely planarity of the (1,x,xw) and (t,x,xw) residues. The [graph description of their union](two-planar-permutation-maps-and-the-remaining-sphere-relators.md#where-more-entropy-can-enter) identifies its fundamental group with the free group of I. The common filled circuits are exactly the w-blocks. The image of an old site edge is its w-block. Attaching the missing (1,t) returns kills the images of the face walks of L. These normally generate the free group of L because the anchor is connected and planar. Hence the exact condition is that the **normal closure of the image of π₁(L) in π₁(I) is all of π₁(I)**. This uses the [native sphere criterion](sphere-tables-from-peripheral-quotients-of-four-corner-covers.md). This group test depends only on the set partition into w-blocks. The two planar tests also depend on the cyclic order in each block.

For a fixed connected planar anchor and any collection of block partitions satisfying the normal test, let M count all cyclic orders on them satisfying the two planar tests. The native table gives

    S_{2n} ≥ M/(48n).

The common centralizer of the two fixed anchor permutations acts freely on sites because the anchor is transitive. An unmarked connected table has at most 24 choices of colours and two shores. These allowances account for the loss.

All partitions with surjective q together contribute at most Cⁿ orders, even if the fixed anchor changes with n. The same exponential estimate holds for all orders with j(w)=O(n/log(n+1)), regardless of normal generation. Thus unbounded normalized entropy in this construction requires proper normally generating images and enough simultaneous joins to escape that estimate. A [six-site proper immersion](proper-normally-generating-folds-and-the-small-barbell.md#a-sphere-with-a-proper-immersed-image) already separates normal from ordinary generation.

## Linear simultaneous joins in sphere actions

For each r≥1 take r six-site copies. In copy i name the sites 0ᵢ through 5ᵢ. The old a-rotation uses (0ᵢ 1ᵢ 2ᵢ) and (3ᵢ 4ᵢ 5ᵢ), with the first triples concatenated into one cycle across all copies. Set

    b = ∏ᵢ (0ᵢ 1ᵢ)(2ᵢ 3ᵢ)(4ᵢ 5ᵢ),
    w = ∏ᵢ (0ᵢ 3ᵢ)(1ᵢ 5ᵢ)(2ᵢ 4ᵢ).

The anchor and the a-side rotation graphs are obtained from the one-copy planar graphs by identifying a single vertex across copies, with consecutive sectors. The b-side consists of cycles. In L and I this identifies just one black vertex across copies. The two digons in each source copy identify all three of its target edges under normal closure. Thus q normally generates, and the native charts are spheres with 12r tetrahedra. In a fresh copy every w-transposition joins distinct b-cycles and crosses from the common a-vertex to its own private a-vertex. Earlier transpositions outside that copy can change neither fact. After the first such join in each copy its other two chords already close on the a-side. Consequently **j(w)=r**. In particular j can grow linearly on sphere charts even when every cycle of w has length two.

## The exact group after permuting the copies

For π in the symmetric group on the r copies, replace the three pairs in copy i by

    Aᵢ = (0ᵢ 3₍πi₎),    Bᵢ = (1ᵢ 5₍πi₎),    Cᵢ = (2ᵢ 4₍πi₎).

The a-side remains plane because its private three-site vertices have merely been permuted. The b-side is a union of alternating cycles. I has one black vertex. Following w and b from 0ᵢ visits in order 3₍πi₎, 2₍πi₎, 4₍π²i₎, 5₍π²i₎, 1₍πi₎ and 0₍πi₎. Thus it has one white vertex per π-cycle and its edges Aᵢ,Bᵢ,Cᵢ all go to the π-cycle of i. The digons at sites (0ᵢ,1ᵢ) and (4ᵢ,5ᵢ) are a normal generating set of the source group, using base paths to each digon. The rest of the source is a tree once one edge per digon has been removed. Their images impose Aᵢ=Bᵢ and Cᵢ=Bᵢ for every i, up to conjugating base paths. This identifies parallel edges in I and gives exactly the graph with r edges Bᵢ, one black vertex and c(π) white vertices. The group after imposing all edge returns is therefore

    F_{r−c(π)}.

For an involution with h transpositions this is F_h. Killing its abelianization already requires at least h further relations. The formula is exact for every registration, including those with small moving support. For a fixed-point-free involution the logarithm of the available count is (r/2)log r + O(r). A uniform repair retaining that registration and costing o(r log r) tetrahedra would suffice. A free basis of the residual group in this last case consists of one difference of B-edges per matched pair.

The [split verifier](verify_permutation_cycle_splits.py) compares minimum simultaneous joins with ordinary folding, calculated independently. It also builds the native tables and recognizes the first four members of the wedge family as spheres. On all 33 registrations through four copies the native simplified presentations have no relators and exactly r−c(π) generators.
