# The extra return q′x⁻² on a sextuple schedule

Use the [four-role schedule](factorial-registrations-at-three-interior-corners.md) with m=6k sites on the exterior clock c. A zero-based f-pair has sites (2j,2j+1). Write s(j)=j+1 modulo 3k and let γ be a product of k disjoint 3-cycles on the pair indices. On the even sites τ acts by γ and on the odd sites by γ⁻¹. Take h=q′p and x=pu⁻¹ with left function composition. Assume the six pair differences on 1,h,p,x are already filled.

**Adding the first returns of q′x⁻²** (equivalently x²q′ up to inversion) gives a presentation on 3k generators Aⱼ. Its relators are just the cycle products of the Aⱼ, in traversal order, for the three permutations

    γ,        γs,       γs⁻¹.

In particular only partitions with c(γs)+c(γs⁻¹)≥2k can have finite group under this one addition. This follows from rational abelian generator rank. It is a necessary condition on the two permutations for this repair.

To prove the formula use plus-bank paths as a base, collapsing the exterior cusp, and write Xᵢ for the interior cusp edge. The p,u,x steps then have unit weight. The q′ step from i to j has weight V(i)⁻¹V(j), where V=1 on the exterior and V=Xᵢ on the three interior roles at i. Concatenate weights in traversal order. This is the change from the plus base to minus paths across the common cusp, followed by the change back. The square rows read X_(fτi)=XᵢX_(τi). The existing presentation gives X_(fi)=X_(τi)⁻¹ and XᵢX_(τi)X_(τ²i)=1; Aⱼ=X_(2j).

The x arrows take the four roles eᵢ,Lᵢ,Rᵢ,Mᵢ to L_(c⁻¹i),R_(fi),eᵢ,M_(fi). Thus a step of q′x⁻² preserves the R role, advancing i to τ c f i with weight X_(τ c f i). On the other roles the three successive steps from eᵢ go through M_(τ⁻¹i), L_(fi) to e_(τ⁻¹ c f i). The product of weights simplifies to X_(cf i)⁻¹: the three factors preceding that inverse are X_(fi)⁻¹, X_(τ⁻¹i), Xᵢ, which multiply to one. Consequently the two row families on all pair sites are the orbit products of Xⱼ for τ c f and of X_(τj)⁻¹ for τ⁻¹ c f, with the cyclic choice of starting point irrelevant.

On odd sites c f is identity, so both sets contribute only old triple rows. On even sites c f=s and τ=γ. The first family gives γs. In the second, after inverting the entire relation and relabelling positions by γ, one reads the positive cycle products for γ(γ⁻¹s)⁻¹γ⁻¹=γs⁻¹. This yields the claim.

The other candidate h x p x⁻¹ supplies just the γs family. The intermediate matching x p x⁻¹ interchanges eᵢ with Mᵢ and Lᵢ with R_(f c i). On e,M the resulting returns vanish by the sextuple identities (the index map is fτ). On L the full step advances by fτ c with weight X_(τ c i); the R cycles give inverse conjugate rows because the two matching involutions have their own square returns filled. Relabel by f to read the τ c f cycles above. Also x² alone adds no relation once x is filled.

## The adjacent-pair family

Suppose every γ-triple has a selected adjacent pair along s; adjacent pairs may appear in either orientation and the locations of the third members are arbitrary. This allows a factorial inventory of input triple partitions before the extra word is tested. The quotient above has a simpler exact description.

Write (a,b) for the selected dimer in forward s order and t for its third member. If γ(a)=b, the γs⁻¹ row at b is a singleton, so A_b=1 and A_t=A_a⁻¹. Call this sign positive. If γ(b)=a, the γs row at a is a singleton, so A_a=1 and A_t=A_b⁻¹. This sign is negative. Place one chord between the dimer (collapsed to one retained position) and its third position, separately for each sign in the inherited cyclic clock order.

In the γs cycles a positive triple disappears completely. The transition from the predecessor of a lands at b, whose value is one, then continues beyond b. The transition from the predecessor of t lands at a, then t, whose values cancel, then continues beyond t. Equivalently, γs locally connects the incoming and outgoing ends of the whole dimer, and those of its singleton, without exchanging them. This shortcut argument is literal for consecutive deleted packets too: an incoming transition means the arrow to γ(a) or γ(t) that used the indicated successor step; the paired internal arrow a→t uses s(a)=b. A cycle made up entirely of shortcuts has trivial word. On a negative triple the singleton a was already removed, and the two remaining ends b,t are exchanged by the successor-of-mate rule: coming to the dimer along s one goes to t, and coming to t along s one goes to b. Their labels are inverse to one another. The resulting γs relations are exactly the face words of the one-vertex chord diagram on the *negative* chords. Reading s backwards proves the corresponding assertion for the positive chords and γs⁻¹. The two alphabets are disjoint.

Thus the full residual is the free product of the two closed oriented surface groups of these chord diagrams. Algebraically each presentation has one oriented edge per chord and one boundary relation per cycle of the mate-following successor, the standard one-vertex map presentation. Interchanging successor and mate shifts the dart marking within a boundary step; the two possible label conventions differ by consistently inverting every edge if necessary. The group is finite precisely if the chords of each sign form a noncrossing matching. In that case both groups are trivial. A crossing pair already supports a positive-genus ribbon subsurface, and noncrossing chords can be removed recursively from the circle. Hence the successful adjacent-pair inputs are only exponential in k: mark dimer slots and the two signs with O(k) bits, and specify the two noncrossing matchings with O(k) further bits. Crossing chords of opposite signs are permitted. In particular the additional word can kill the entire residual; this adjacent-pair implementation spends its factorial entropy in the two same-sign planarity conditions.

## Exact answer for every oriented triple partition

In fact the two face systems together admit a single rotation system. Form a directed graph with one vertex for each triple and an edge from the triple of i to the triple of s(i), indexed by i. Loops and multiple edges are allowed. At each vertex let I(j) be the incoming end indexed by the arrival site j, and O(j) the outgoing end indexed by its departure site j. Specify the cyclic rotation by the following successor rules.

    I(j) → O(γj),           O(j) → I(γj).

They give one six-cycle at each vertex. Taking these rotations gives a connected orientable combinatorial map. A positive face successively follows a clock edge and the transition I(j)→O(γj); a negative face goes backwards along a clock edge and takes O(j)→I(γj). Consequently there are c(γs)+c(γs⁻¹) faces. Write C for the directed tour through all edges in clock order and write Σ for the associated closed surface.

The repaired group is isomorphic to π₁(Σ)/⟪C⟫. To verify the presentation, replace each vertex by a star with three tips, labelled by its sites. An edge of the clock attaches to its two original tips, so all clock edges form one cycle. Lift each original face through the stars by its specified tip-to-tip transitions. Collapsing the stars returns the original face complex. Instead, collapse the clock cycle, which divides the fundamental group by the normal closure of its tour. One now has three edges from the clock base to each triple centre. Their pairwise transitions γ⁻¹j→j, named Aⱼ, give two free generators per triple, subject only to its cyclic three-term product. For example, root the spokes at the centre and write their coordinates as zⱼ, with one z set to one per triple. Then Aⱼ=z_(γ⁻¹j)⁻¹zⱼ. Each face reads in its forward traversal as the corresponding cycle product for γs or γs⁻¹. This proves the isomorphism.

The integral homology class of C on Σ vanishes. In the oriented edge basis its chain is the sum of the boundary chains of all positive faces, as these use each edge exactly once in the forward direction. The quotient therefore has free abelianization of rank

    2 + 2k − c(γs) − c(γs⁻¹).

The repaired group is finite exactly when this integer is zero. In that case the map is planar and the group is trivial.

There are at most exp(O(k)) successful oriented partitions of the cyclically ordered 3k sites. Encode the rooted orientable planar map with k vertices and 3k edges, and the orientation of each edge. At each vertex the clock successor takes an incoming end to its unique outgoing end opposite in the six-cycle; the two other choices are its adjacent ends. Thus the distinguished tour and root recover the cyclic site labels and the triples. The rotation at each arrival end recovers γ. For an elementary bound on map codes, take a spanning plane tree, record the cyclic positions of the excess edge ends among its contour corners, and record the noncrossing matching of these ends in the complementary disk. With O(k) corners and ends these three records have respectively Catalan, stars-and-bars, and Catalan counts, all exp(O(k)). The root and edge orientations also cost O(k) bits.

## Allowing arbitrary representatives in the f-pairs

Every regular S₃ sextuple has two τ-triples exchanged by f. One can choose their three representative parities separately. Put D=cf; it advances the even sites by the global pair clock and fixes every odd site. The all-site row calculation above, before specializing to parity-preserving τ, gives the cycle products of X for τD and τD⁻¹. Indeed the second family initially runs over τ⁻¹D cycles with negative X_(τj). Invert each row and change the site names by τ to obtain traversal by τD⁻¹.

Assign one variable z per f-pair, so zᵢ=z_(fi), and use Xᵢ=z_(τ⁻¹i)⁻¹zᵢ, taking one z equal to one per sextuple. The triple and opposite-site identities hold by fτf=τ⁻¹. These are free coordinates for the original two generators per sextuple because differences around either of its τ-triples determine all three z up to common left multiplication.

On a τD or τD⁻¹ cycle compress a path from one even site i to the next even site j. The first step uses D or D⁻¹ at i, and any intervening odd sites are fixed by D. Its entire contribution, weighting the successive arrival sites by X, telescopes to z_(D^{±1}i)⁻¹zⱼ. Its two z values belong to even representatives of the same τ-triple. A cycle containing no even site lies in one τ-triple and has trivial weight.

In a mixed sextuple one τ-triple contains two even representatives; the other contains one. The reduced rows see differences only within each of these two sets. Give all z within one set the same new free letter and give all z within the other set value one. Do this independently on the mixed sextuples and set every other z to one, choosing one base z in the identity set in each sextuple. Every compressed factor is now trivial. The original z coordinates generate the resulting free group, so the quotient surjects a free group of rank equal to the number of mixed sextuples. Finiteness forces every sextuple to have its three even sites in a single τ-triple. Applying the map criterion above therefore classifies **all** successful regular sextuple registrations under this additional word, even when the representatives vary.

## Arbitrary subgroup cycle lengths in the same three-return presentation

Fix an n-cycle s and any γ in the symmetric group on its sites. Use one generator Aⱼ per site, and fill the positive cycle products of γ, γs and γs⁻¹. The number of γ giving a finite group is at most Cⁿ for an absolute constant C. No bound on the number or lengths of γ-cycles is required.

Construct the same graph of directed clock edges with vertices the γ-cycles. At a block of size d the prescribed rotation R again satisfies R(I(j))=O(γj), R(O(j))=I(γj). For odd d these 2d ends form one R-cycle. For even d they form two R-cycles of size d each. Split every even vertex according to those two cycles. The new graph with its rotations gives a disjoint union of connected orientable maps with closed surfaces Σ₁,…,Σₐ, and the faces remain exactly the two signed clock families. Identify the two split vertices again at each original even block. Let T be the multigraph with one vertex per Σ and an edge for each identification, including a loop for an identification internal to one surface. The full clock tour traverses every original edge, so T is connected.

As above the tip-star presentation identifies the three-return group with the fundamental group of the resulting face complex modulo the one clock tour. That tour is still zero in integral homology by the chain identity using all forward faces. Identifying pairs of vertices is homotopy equivalent to joining the points by disjoint new intervals; contracting their interiors with endpoints to points recovers the identified space, and each individual interval is contractible with disjoint endpoints. A maximal tree of T joins the components. Its remaining edges add one free generator apiece. The abelianization is therefore free of rank

    2 ∑ genus(Σᵢ) + |E(T)| − |V(T)| + 1.

Finiteness holds exactly when all the maps are planar and T is a tree. When this holds the original group is trivial.

To bound the successful inventory, insert a marked bridge joining the two split vertices associated to each even block. The tree T allows the planar pieces with their prescribed rotations to be joined as a single oriented planar map. Choose a root and record the directed signs of the nonbridge edges. There are at most 2n edges in total, which gives exp(O(n)) records by the plane-tree and complementary matching count above, including the bridge flags.

Deleting marked bridges recovers the split vertex rotations R, and contracting them identifies the original blocks. The routing H that continues the original clock from I(j) to O(j) is an involution commuting with R. At an odd block it is Rᵈ. At an even block it exchanges the two d-cycles; after choosing the image of one end in the other cycle, commutation and the involution property determine it. This costs at most d choices per even block, with product at most 2ⁿ. Now H and the root recover the clock tour, hence all site names. The product HR sends incoming end I(j) to I(γj), recovering γ. Thus the displayed count bounds actual permutations on the fixed cyclically ordered set.

This argument applies to a presentation that fills all three specified cycle families with the same positive site generators. Applying it to a larger mother-group filling requires a reason that further relators preserve the computed first homology, or a comparable estimate on how many independent classes they kill.

## Further return families of bounded homology rank

Suppose additional relators are now allowed, possibly depending on γ. If the subgroup spanned by their images in rational abelianization has rank at most r, then the number of γ for which the resulting group is finite satisfies

    count ≤ Cⁿ (2r−1)!!,

where the empty matching factor is one. In particular this remains exponential when r=O(n/log(n+1)). For a final group with first Betti number at most b the same formula holds with r+b in place of r.

Indeed write G for the sum of the split-map genera and t for the cycle rank of T. The preceding rank calculation gives 2G+t≤r for a finite final group. Insert bridges only along one spanning tree of T, leaving the two ends of each of its t excess identifications at distinct vertices. The resulting connected orientable map has genus G, as each bridge joins two previously distinct components in their chosen orientations. Flag the 2t unjoined vertices and record their pairing in (2t−1)!! ways. Each original split vertex belongs to only one identification, so the flags use one bit per vertex.

A connected orientable genus-G map on O(n) edges has at most C₀ⁿ (4G−1)!! rooted descriptions. Keep a spanning tree and the 2G edges outside both this tree and a disjoint dual spanning tree. These retained edges have one complementary disk: the original faces join along the tree of removed dual edges. Insert the 4G excess ends in the plane tree's contour corners, then specify their arbitrary pairing. The corner positions, recorded in order within each corner, cost O(n) bits by stars and bars. The deleted edges give a noncrossing matching in the single complementary disk, with their positions in its corners again costing O(n) bits. The one-vertex tree uses a distinguished initial corner, and marking the root in the recovered map costs O(log(n+1)) bits. This is the same [tree and dual-tree encoding](multicurve-piece-registration-and-the-refined-genus-budget.md) used elsewhere in the mother-group counts.

The two matching factors multiply to at most (2(2G+t)−1)!! by placing their slots in disjoint consecutive intervals. Bridge flags, edge orientations and the even-block rotation phases are still exponential. The O(n²) choices of G and t fit into the exponential factor. The identical argument with 2G+t≤r+b gives the bounded-Betti variant.
