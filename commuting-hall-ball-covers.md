# Exact ball count for commuting translates in the pretzel tangle

Fix the full-cycle slice of the free tangle in its original exterior marking. Root the sheets so that a(i)=i+1 on Z/d, let t be the other generator, and let R=at⁻¹ata⁻¹t. Write tᵃ=ata⁻¹. Among all actions satisfying [t,tᵃ]=1, the completed source is a ball exactly when the support of t contains no cyclically consecutive sheets and t⁻¹ is a noncrossing permutation in the cyclic order of a. The separated-support theorem proves sufficiency by computing the full fundamental group. Here we prove necessity. [Separated-support theorem](separated-support-hall-ball-covers.md) · [Tangle and exterior marking](nontrivial-free-tangle-ball-covers.md)

For d≥2 the exact number of actual index-d exterior subgroups in this sector giving balls is

$$
 \sum_{m=0}^{\lfloor d/2\rfloor}
 \frac{d}{d-m}\binom{d-m}{m}
 \sum_{j=0}^m(-1)^j\binom mj\,\mathrm{Cat}_{m-j}.
$$

The identity cover is the sole degree-one case.

## A tree and its directed polygons

Writing conjugation as a superscript, there is an exact identity R=(tᵃ)⁻¹ t^(a²) tᵃ a. If t and tᵃ commute, their translates tᵃ,t^(a²) do too. Thus R=t^(a²)a, with c(R)=c(ta), where c counts cycles. A ball must satisfy c(t)+c(R)=d+1 by the meridian handle attachments. Put B=t⁻¹ and W=ta. The bipartite graph with one edge per sheet and vertex stars the cycles of B,W is connected, since BW=a is transitive. The Euler test gives d+1 vertices, so the graph is a tree. Give the black and white vertices the cyclic orders B,W. Its single face has order a, so the cycles of B are the blocks of a noncrossing partition in cyclic order. [Plane-tree normalization](nontrivial-free-tangle-ball-covers.md#the-hall-slice-over-individual-plane-trees)

Since a=BW, the commutation condition is equivalent to B commuting with D=WBW⁻¹. Build a directed graph on the black vertices. For each tree edge e place an arrow from its black vertex to the black vertex of W(e). Each white vertex of degree k contributes a directed k-gon in the order of its neighbours, using a loop at k=1 and two opposite arrows at k=2. The underlying undirected multigraph is a cactus. Starting at any black vertex, attach one polygon for each new adjacent white vertex, along the previously reached black vertex. All other black vertices of that polygon are new because the incidence graph is a tree. In particular every simple cycle with at least three distinct vertices is one whole white polygon and has coherent cyclic orientation. Two distinct black vertices have at most one arrow in each direction between them, since they have at most one common white neighbour.

## Rectangles of commuting cycles

Temporarily split the black vertex names into two copies, source names and target names. A source star at b lists the sheets W(e) for e at b, one D-cycle. A target star at b′ lists the sheets at b′, a B-cycle. Each edge is therefore one sheet, incident to its D- and B-cycle. On each connected component the abelian group ⟨B,D⟩ acts transitively on the sheets. Identify its orbit with translations of the quotient by the point stabilizer. The two kinds of stars are the cosets of two cyclic subgroups generating this quotient. Every coset on one side meets every coset on the other in the same positive number λ of elements.

Suppose t and tᵃ move a common sheet. Since Bᵃ=BDB⁻¹=D here, its component has a source and a target star of degree at least two. If λ>1, every source name must equal every target name, because different names have at most one directed arrow. The component has a single black name b on both sides and all its arrows are loops. Every edge at b then meets a white leaf. By connectedness the whole tree is this star. Consequently W=1 and t=a⁻¹.

If λ=1, the source set S and target set T both have at least two names. If |S∪T|≥4, one can choose two elements of S and two of T with all four distinct, by Hall's condition for the four slots. Their rectangle gives an undirected four-cycle with both arrows pointing out at each chosen source, impossible in the directed cactus. If |S∪T|=3, take two-element subsets meeting in exactly one name, say sources b₁,b₂ and targets b₂,b₃. The arrows b₁→b₂, b₁→b₃, b₂→b₃ similarly violate the coherent orientation of their triangle. Thus S=T={b,c}. Their four arrows comprise two loops and the two opposed arrows between b and c. Those opposed arrows use their unique common white vertex, necessarily of degree two. Each of b,c has degree two in the original tree and its other neighbour is a leaf. These vertices and edges exhaust the connected tree, so d=4.

For d>1 the star t=a⁻¹ has R=1 and cannot give a ball by the one-arc trefoil test. In the four-edge configuration t=t⁻¹ is a fixed-point-free noncrossing matching. Its possibilities are (0 1)(2 3) and (0 3)(1 2), precisely the odd reflection offsets in degree four. Both have completed-source group C₃. This eliminates all overlap. [Star obstruction](hall-tangle-star-and-near-star.md#the-fixed-star) · [Even-degree offset computation](nontrivial-free-tangle-ball-covers.md#computation-for-every-degree)

Conversely, disjoint supports commute and the separated-support theorem gives a ball for each noncrossing choice. The number of cyclic independent m-subsets is the first factor in the displayed sum, by separating according to whether sheet zero is chosen. For a fixed m-set the number of noncrossing partitions with no singleton block is the inner inclusion–exclusion sum. Each determines one entire permutation with that exact support. Rooted a-cycle names distinguish all choices as actual subgroups.

## The Euler test near commutation

For arbitrary t passing the Euler test, let g be the genus of the one-face map defined by B,W. Euler gives 2g=c(R)−c(ta). A transposition changes cycle count by one. The quotient comparing R with t^(a²)a has the transposition length k of [t,tᵃ], by the word identity and invariance under conjugacy and inversion. Hence 2g≤k.

A rooted bipartite one-face map of genus g on d edges has at most exp(Cd)(d+1)^(2g) records. Record a rooted plane spanning tree on the map's vertices and place the 4g unused half-edges in its cyclically ordered corners. Placements cost exp(O(d)) since 2g≤d. Match the half-edges in at most (4g−1)!! ≤ exp(O(d))(d+1)^(2g) ways. These records recover the rotation system, with the root and vertex colours costing exponentially at most. Face traversal recovers the full-cycle sheet labels. Thus at most exp(Cd)(d+1)^K actions pass the Euler test with k≤K. The range k=O(d/log(d+1)) has exponential count even when both meridians move linearly many sheets on long cycles. At k=0 the exact ball result uses the full fundamental group in the two excluded configurations.
