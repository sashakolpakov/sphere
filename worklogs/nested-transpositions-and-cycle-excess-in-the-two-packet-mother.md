# An exact surface test and a cycle budget in the two-packet mother

On packets 0,1 of size m use the swapping convention (f,g): 0ᵢ goes to 1_{f(i)} and 1ᵢ goes to 0_{g(i)}. Let ζ be the numerical full cycle and let α be a product of distinct disjoint transpositions noncrossing in that circle. Fixed sites and arbitrarily long nested chords are permitted. Set

    x=(1,α),   b=(ζ,ζ⁻¹),   w=(p,τ),
    c=τp,      ν=p⁻¹ζ,      δ=αζ.

These are the three comparison permutations of the [four-matching table](splitting-permutation-cycles-in-a-mother-group-chart.md#the-sphere-predicate-and-the-lower-bound) (1,xb⁻¹,x,xw). Its original anchor is connected and planar: after suppressing the degree-two b vertices it is the numerical circle with i and αi identified. It is a cactus. Its simple cycles are exactly the cycles of δ on the numerical directed edges i→ζi. Indeed following a piece at a pin uses the other visit, i.e. follows α after ζ. A single pin splits the circle into two directed cycles, and successive noncrossing pins split one remaining region at a time. The resulting directed cycles give an edge-disjoint free basis up to base paths.

For c=1 the exact filled stabilizer quotient is a free product of closed orientable surface groups and a free group, explicitly determined by α,p. In particular rational first homology alone detects spherehood under the side planar tests. For general c, write l=m−number of cycles(c). Across all α,p,τ with l≤k, the number of passing named charts on the fixed numerical circle is at most

    Cᵐ m^{O(k)}.

In particular the transposition length of τp must exceed every fixed multiple of m/log m along a subsequence with unbounded log count per site.

## The surface group and the incidence graph

The w-block of 0ᵢ is the c-cycle [i], and that of 1ⱼ is the c-cycle [p⁻¹j]. The two shores of the target graph I_c are the orbits of (α,p,c) and of (ν,c). This follows on the left by using x to identify the two copies with equal indices, and on the right by using b to identify 0ᵢ with 1_{ζi}. Write e_[i] for the oriented edge of I_c, from its left shore to its right. The contracted source edge i→ζi reads

    Dᵢ = e_[i] e_[νi]⁻¹.

At c=1 each right vertex is a ν-cycle. Replace its star by the polygon with boundary D_i, D_{νi}, … successively. This is the same homotopy type relative to the left vertices: put the right vertex in the polygon centre, draw the spokes e_i and use the triangles to exchange D_i with the displayed two-spoke path. Thus the native group has a graph presentation on left vertices only, with the natively directed D_i as edges from the (α,p)-orbit of i to that of ζi. There is one polygon word per ν-cycle and one per δ-cycle. The first family replaces the stars. The second kills precisely the directed cactus circuits. This argument as a group calculation also works when the side planar tests fail.

Now sew the actual ν and δ polygons along each identically named edge, using opposite face orientations for the two systems. This gives closed orientable surfaces. At the starting ends of edges, the sewing equates the start of νi with the start of δi, both being the end of edge i. The cyclic edge links therefore have vertex set the cycles of θ=δν⁻¹=αp. The connected surfaces are the orbits of (ν,δ). Equivalently they are the oriented hypermaps with rotations δ and ν⁻¹ and face permutation of cycle type θ.

To obtain the preceding native complex from these surfaces one identifies all their vertices associated with the same (α,p)-orbit. Let J have one vertex per surface component and one per (α,p)-orbit. Join the two appropriate vertices by an edge for every θ-cycle. The graph is connected since its quotient complex contains the numerical directed cycle traversing all its edges. Replacing each point identification with a star of intervals and applying the free product formula along a spanning tree proves

    Q₀ = (* surface groups) * F_{b₁(J)},
    b₁(Q₀;ℚ) = 2 sum of surface genera + b₁(J).

At c=1 the first side condition is planarity of (α,p), and the second is automatic since it corresponds to (ν,1). Thus both surface systems being plane and J being a tree are a complete certificate at c=1.

## What identifying c-cycles can repair

There is a map I₀→I_c identifying edges of each c-cycle together with their endpoints. Its edge-chain map over the rationals has kernel of dimension l. Consequently the map on first homology of the graphs has kernel of dimension at most l. Since the source L is unchanged and q_c is the composite of q₀ and I₀→I_c, the induced map from H₁(I₀)/q₀H₁(L) to H₁(I_c)/q_cH₁(L) also has kernel of dimension at most l. A class mapping into q_cH₁(L) can have a preimage from q₀H₁(L) subtracted to give a representative already in the graph kernel. These two quotients are precisely the abelianized filled stabilizers. For a passing registration it follows that

    2 sum of surface genera + b₁(J) ≤ l.

The auxiliary map (α,p) is planar even when c is nontrivial. Starting at c=1, write the chosen c by a succession of transpositions each joining two current cycles, and left-multiply w by these transpositions on packet 0. Each step joins two w vertices in the (x,w) map and either joins two components or stays in one. In two components the total orientable genus is preserved by the vertex join. In one component the vertex count drops by one, and the face count changes by one in either direction, so the genus stays the same or increases. At c=1 the Euler test for (x,w) is exactly that for (α,p). Hence planarity at the final c gives the claim.

## Counting the repairs

Use two component records on the common set of sites. The first is the planar permutation map with ordered rotations α,p, and the second has rotations δ,ν⁻¹. Both read the very same product θ. A port is one θ-cycle. Encoding each individual rooted planar map takes O(number of sites) bits. For a map of genus g on d sites, there are at most Cᵈ d^{O(g)} rooted possibilities. One direct code chooses a spanning tree and a disjoint dual spanning tree. Removing the dual-tree edges leaves a one-face ribbon map with 2g surplus edges outside the primal tree. Record the plane tree, surplus dart positions, and their pairing, at cost at most Cᵈ d^{O(g)}. Inside the remaining face the removed edges form disjoint arcs, restored by a noncrossing pairing of marked slots. Ordered vertex roles in the bipartite permutation maps are included.

Give J a rooted spanning tree. Mark each component's parent port and its tree-child ports, order the latter by their first sites in a fixed traversal of the rooted map, and store component records in that order. This determines the pairs of tree ports. The other r=b₁(J) ports on either side can be matched in at most r! ways. Every aligned θ-cycle can be matched by a cyclic shift, with a product of at most 2ᵐ choices. This reconstructs both permutations on the common sites. It recovers ζ from αδ, so fixing its given numerical reading costs at most m choices. The budget on the sum of the genera and r now bounds the records by Cᵐ m^{O(l)}. Finally a permutation c of transposition length l has at most m^{2l} descriptions by transpositions, and τ=cp⁻¹. This proves the claimed estimate, including the case k=0.

The [native checks](verify_nested_two_packet_cycle_budget.py) compare the exact free rank of the abelianization at c=1, the complete sphere predicate there, and the l-budget on planar deformations.
