# Triangle-propagation seeds and a genuine obstruction to a sublinear budget

The [vertex-sweep upper code](lower-link-sweeps-and-simplicial-counts.md) is valid, but a universal sublinear seed count on the original sphere triangulation is false. This follows by identifying the seed parameter with a restricted discrete Morse parameter and applying a known linear-size family of knotted spheres. It does not disprove an exponential counting bound: large seed sets can still have short descriptions or admit a different geometric compression.

## A seed graph supplies an acyclic matching

Let K be an honest finite connected closed simplicial three-manifold, with N tetrahedra, V vertices, E edges and F=2N triangles. Let Z be a connected spanning subgraph of its one-skeleton. Assume triangle closure from Z recovers all edges: whenever two sides of a triangle are known, its third side may be installed. Write k=|E(Z)|−V+1.

Choose a spanning tree T in Z and root it. Pair each nonroot vertex with its edge towards its parent. These are V−1 distinct pairs and have no closed gradient path. The k other edges of Z will remain unmatched.

Fix an actual successful triangle propagation order. For each newly recovered edge e_i, choose the triangle τ_i that first supplies it, and pair them. The other two edges of τ_i belong either to Z or to an earlier step. No triangle is used twice, since after its first use all its edges are known. Any gradient path through these edge-triangle pairs has strictly decreasing propagation indices. Hence this part of the matching is acyclic. There are

    m = E−|E(Z)| = N+1−k

such pairs, using Euler characteristic zero.

The boundary columns ∂₂τ_i are linearly independent over F₂: restrict them to the rows e_i in their propagation order. The resulting square matrix is triangular with unit diagonal. Remove the dual edges corresponding to these m triangles from the tetrahedral dual graph. The remaining dual graph is connected. Indeed, otherwise the mod-two boundary of the tetrahedra in one of its proper components would be a nonzero two-cycle supported entirely on the τ_i. This contradicts their boundary-column independence.

Choose a spanning tree T* of this remaining dual graph, root it at one tetrahedron, and pair every other tetrahedron with the triangle on its edge towards the root. None of these triangles was used in an edge-triangle pair. A gradient path in dimensions two and three follows the dual tree away from its root, so it cannot be closed. Closed gradient paths have a fixed dimension, hence the three matchings together are acyclic.

Exactly one vertex and one tetrahedron are critical. The critical edge count is k. The critical triangle count is

    F−m−(N−1) = 2N−(N+1−k)−(N−1) = k.

Thus the same triangulation admits a discrete Morse function with vector (1,k,k,1). This construction does not require that Z came from a vertex sweep.

Conversely, an acyclic matching with vector (1,k,k,1) supplies such a seed graph. The vertex-edge pairs form a spanning tree, since their gradient paths all end at the unique critical vertex. Add the k critical edges. For each edge paired to a triangle, direct its dependency towards the other paired edges on that triangle. The absence of closed gradient paths makes this dependency graph acyclic. Installing its edges in dependency order is exactly triangle propagation from the chosen tree and critical edges. Consequently the minimum rank of a triangle-propagating seed graph equals the minimum k admitting such a Morse vector.

## Linear seed counts occur on spheres

Ibarra, Mathews, Purcell and Spreer construct simplicial three-spheres S_t with at most 24²(48t−19) tetrahedra such that every discrete Morse function has at least t−3 critical triangles. We use their statement only for large positive t. [Corollary 1.3, and its knot obstruction in Theorem 1.2](https://users.monash.edu/~jpurcell/papers/KnottedEdge.pdf#page=3)

For these spheres every triangle-propagating seed graph therefore has

    k ≥ t−3 ≥ N(S_t)/(48·24²)−3.

In particular no choice of vertex order, and no more general choice of triangle-propagating seeds on the original triangulation, can universally ensure k=o(N). The stronger target k=O(N/log N) needed to remove the factorial in the present code is likewise impossible. The family grows unboundedly, since k≤E−V+1=N+1 already forces N(S_t)≥t−4.

The next upper-bound step must instead price the registrations of a large seed graph, split it into pieces with independent exponential dictionaries, or perform an exponentially recoverable geometric replacement before counting. A bare appeal to simple connectivity cannot shrink this seed parameter. The obstruction says nothing by itself about the number of non-isomorphic spheres in the constructed family and is not a superexponential lower bound.
