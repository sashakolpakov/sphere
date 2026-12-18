# Geodesic completions of opposite Schreier layers

In the fixed mother F(P,Q) let P advance four cyclic layers on d indices and Q act in them by p,b,t,c, in that order. Assume transitivity on the 4d sites. The words are P,Q,[P,Q]. Write |a|=d−c(a) for transposition length, counting fixed points in c, and D(a,b)=|a⁻¹b|.

Form the bipartite incidence graph of the cycles of p,t, with one edge per index. If this graph is a tree, the four-layer action passes **exactly when**

    D(p,b)+D(b,t) = D(p,c)+D(c,t) = d−1.

For fixed named p,t there are exactly Cat(d)² ordered choices of b,c, including coincidences. The total number of passing actions in this class up to simultaneous conjugacy is at most Cat(d)³. The degrees of the vertices in the incidence tree may grow.

## The two independent tests

Fill and contract the P-cycles. At the d sites the pure Q-returns fill the individual permutation cycles. The commutator returns compare consecutive rows. For rows a,b they trace cycles of a⁻¹b, taking a b-arrow forwards and an a-arrow backwards. Inverting or shifting the whole word leaves its return normal closure unchanged.

Fill the pure p,t rows first. Their subcomplex has the group of their cycle-incidence graph: split each coset into two vertices joined by a connecting edge and contract each filled monochrome cycle. When this graph is a tree the subcomplex contracts for the group calculation. The b and c arrows now have separate generators and relations. We calculate for b.

Denote the b-arrow at i by eᵢ. The pure b-returns impose one word per cycle, leaving abelian dimension |b|. The p,b comparisons give one cyclic product of eᵢ per cycle of p⁻¹b, each arrow occurring once among these words. Similarly the t,b comparisons use cycles of t⁻¹b with the same arrow indices. On each orbit of ⟨p,b⟩ the sum of the abelian comparison rows equals the sum of its pure b rows. These comparisons contribute at most c(p⁻¹b)−o(p,b) independent rows, where o counts joint orbits.

The incidence rotation of p⁻¹,b has d edges, one face per cycle of p⁻¹b and o(p,b) components. Its Euler characteristic is at most 2o(p,b). Rearranging gives

    c(p⁻¹b)−o(p,b) ≤ (|p|+|b|−D(p,b))/2.

Apply this also to t. Killing the |b| dimensions requires D(p,b)+D(b,t)≤|p|+|t|. For an incidence tree |p|+|t|=d−1 and p⁻¹t is a full cycle, since the contour of the incidence tree with the p rotation reversed has a single face. The triangle inequality gives the reverse bound.

Conversely, put u=p⁻¹b, v=t⁻¹b. Their incidence graph is connected since uv⁻¹=p⁻¹t is a full cycle. At equality it has c(u)+c(v)=d+1 vertices and d edges. Every leaf relation from the two comparisons forces its unique arrow eᵢ to be one. Deleting edges successively kills every eᵢ in the full group. The pure b-returns are redundant in this direction. The same applies independently to c.

A choice of b is equivalently a length-additive two-factor decomposition of the full cycle p⁻¹t. Its incidence rotations and root give a rooted ordered tree, with labels recovered from the full cycle and its specified first letter. The contour correspondence counts Cat(d). The same holds for c. The initial pair up to conjugacy is an unrooted bipartite rotation tree. Selecting an edge and rooting at its p-end bounds this inventory by Cat(d).

## Arbitrary opposite rows

Suppose the opposite-row incidence graph has k components and total cycle rank s. Then |p|+|t|=d−k+s. Every passing chart satisfies, for each of its other rows b,

    D(p,b)+D(b,t) ≤ |p|+|t|+2(k−1).

In particular the number of passing action classes with k+s≤h is at most exp(O(d)) d^{O(h)}. This gives an exponential bound if k+s=O(d/log(d+1)), including for unbounded component sizes.

To prove the inequality, kill the groups of all opposite-row components and contract each to a point. Triviality of the original full group implies triviality of this quotient. Now identify the k distinct resulting points. Identifying k points of a connected complex adds a free factor of rank k−1: attach k−1 edges joining them as a tree, then contract the added tree. Hence the abelianization after identification has rank k−1. At this single point the two other rows have independent presentations. The b part alone has dimension at least

    |b| − (|p|+|b|−D(p,b))/2 − (|t|+|b|−D(t,b))/2.

It cannot exceed k−1. This proves the inequality.

For the inventory, a rotation graph on d labelled-by-incidence edges, up to isomorphism, with at most h components and total surplus O(h) has at most exp(O(d)) d^{O(h)} possibilities. Encode a rooted ordered spanning forest, the vertex types, and add the surplus edges in order, specifying the two insertion corners each time. Each added edge has O(d²) choices. The forest with an order of its components has an exponential code. Isolated vertices, if present in the forest, have a single possible corner until the first insertion.

This encodes p,t up to conjugacy. Let f=p⁻¹t. The incidence rotation of p⁻¹,t on each component has at most one more face than its cycle rank, hence c(f)≤k+s. To encode b for this fixed opposite pair, use u=p⁻¹b and v=b⁻¹t, with uv=f. Their incidence graph has at most c(f) components and cycle rank |u|+|v|−d+o(u,v)≤O(k+s) by the inequality just proved. Encode that rotation graph with the forest bound. Naming its face permutation uv as the specified f costs at most |Z(f)|≤d^{c(f)} ways, since the image of one letter per cycle determines a commuting map. This determines b. Encoding the other row in the same way proves the estimate.

The four-layer format itself contains a universal subfamily. In the [three-layer flag encoding](pure-triple-origamis-encode-sphere-triangulations.md) repeat one of the three rows immediately next to itself. Its identity comparison identifies corresponding arrows, and the repeated pure cycles become redundant. The group is unchanged, and specifying the phase of one coset recovers the three original rows. Universality of the format does not impose the bound on k+s. For example, repeating one row can put the two fixed-point-free involution rows opposite one another, but each common orbit is a cycle in their incidence graph, so s=k and k can grow linearly.

For a bipartite four-colour manifold diagram the criterion has a direct form. Suppose there are d black and d white sites, joined by four named perfect matchings. Choose a reference matching and contract it. Choose two other matchings for the permutations p,t, and write b for the last. The three-row diagram imposes all six two-colour returns and recovers the matchings by splitting the reference edges. Repeat t immediately after itself to use the four-layer test. In the component rotation with vertices the p⁻¹- and t-cycles, the faces are the (p⁻¹t)-cycles. These rotations are planar: the subdiagram on the three colours reference,p,t is the union of vertex links, and its three bicoloured cycle families are precisely its vertices and faces in this rotation. Thus c(p⁻¹t)=s+k by Euler's formula component by component. This is exactly the number of two-colour cycles of the chosen p,t matchings in the original diagram. Any of the six colour pairs can be chosen. Consequently the number of such sphere diagrams with at most h cycles of **some one colour pair** is exp(O(d)) d^{O(h)}. This is exponential for h=O(d/log(d+1)).

For the standard flag recoding, the two involution rows are obtained by changing rank 2 or 3 and returning along rank 0. Their common orbits on black flags correspond exactly to original edges: all three changes preserve rank 1, and the residue of the three remaining colours at an original edge is connected. On its black flags the even words are generated by the two displayed rows. Hence k is exactly the number of original edges. For a closed sphere face pairing with N tetrahedra and V vertices this is N+V by Euler's formula, whereas d=12N. In this recoding s=k. The sparse-colour conclusion therefore needs a different recoding to apply to unrestricted spheres through these particular rows.
