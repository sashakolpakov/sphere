# Cubic graphs with three- and four-strand cuffs

Let \(S_N\) count connected generalized triangulations of \(S^3\) on \(N\) tetrahedra up to isomorphism. There is a class \(\mathcal G_N\) of unlabelled cubic multigraphs on exactly \(2N\) vertices satisfying
\[
 3^{-N}|\mathcal G_N|\le S_N\le C^N|\mathcal G_N|.
\]
An orientation mark changes counts by at most a factor two. Membership asks for a perfect matching and one of a fixed finite set of local strand identifications for which the closed walks normally generate the graph fundamental group. The result works with every number of triangulation vertices. It extracts a counting criterion from the [split tetrahedral link previously used to preserve the embedded disk system](native-seven-cycle-rotations.md). The [balanced pants chart](balanced-pants-graph-sphere-count.md) has the additional property of a logarithmic-diameter spanning tree but uses variable strand widths.

Costantino, Frigerio, Martelli and Petronio already give the three choices of disk splitting a tetrahedral vertex ball into two solid pairs of pants, with intersection widths three and four. Their Theorem 0.1 proves that the minimum total intersection over meridional pants decompositions is exactly \(10N\). Here that published local geometry gives an unlabelled cubic graph predicate, a bound on the number of decorations, and the modular subgroup count below. [Theorem 0.1 and its proof at Figure 4](https://arxiv.org/pdf/math/0402339#page=12)

## The finite local rule

Take a connected cubic multigraph \(H\). Treat each end of a loop as a separate port. Choose a perfect matching \(A\) of nonloop edges. Place an oriented pair of pants at each vertex, with four strand endpoints on the matched cuff and three on each other cuff. Place one strand between the two three-port cuffs and two from each three-port cuff to the four-port cuff. These disjoint arcs are the usual three pants seams with two of them doubled. Use their cyclic orders at the boundary circles.

Sew the cuffs by orientation-reversing maps on the cyclic port sets. At a four-port seam require that each of its two three-port neighbours on one side connect through the seam *once to each* of the two opposite three-port neighbours. This local rule selects the all-one \(2\times2\) table and excludes the double connections. Neighbour names in this test are the four abstract holes; they can be paired globally. Follow the strands to obtain closed blue circuits in the surface, and project them to walks in \(H\) by recording the seams crossed.

Define \(\mathcal G_N\) by the existence of such data with
\[
 \pi_1(H)/\langle\!\langle\text{all blue walks}\rangle\!\rangle=1.
\]
A tree of \(H\) may be contracted to read free words. The circuit system traverses each unmatched edge three times and each matched edge four times, for total length exactly \(10N\). No bound on one particular circuit is imposed.

## Reconstruction

Thicken the dual graph of a tetrahedral table by one vertex ball per tetrahedron. At a vertex, the four punctures correspond to the four abstract faces. The native blue turns cap to a planar \(K_4\) on them: the turn joining two face ports follows the common primal edge of those faces. On each face seam the three endpoints continue by the given affine gluing. The resulting blue circuits attach the 2-handles of the table with all its vertices truncated.

Choose any of the three partitions of the four holes into pairs. Enclose the holes of one pair and their common \(K_4\) arc by the boundary of a small neighbourhood. That cuff crosses exactly the four strands between the two pairs. Choosing the complementary pair gives the same cuff up to isotopy in the four-holed sphere. The two cut pieces are exactly the pants above; the four-port seam satisfies the all-one condition. Splitting the four-valent dual vertex into two vertices gives an edge of \(A\). These choices give \(2N\) vertices, with at most \(3^N\) resulting graph types over each table.

Conversely, contract the matching. At each new vertex, sewing its two specified pants gives a four-holed sphere, and the all-one incidence condition says that the arcs cap to an embedded \(K_4\) there. This is the oriented chart of a tetrahedron, and the three ports on a hole specify the three sides of its triangular face. Gluing the three-port seams recovers the side bijections and hence the unique affine face identifications. The local use of four distinct face incidences allows two faces of one tetrahedron to be paired. Orientations agree because the gluings reverse the induced boundary orders.

The compact 3-manifold \(X\) obtained by truncating this orientable generalized face pairing has the balls-and-tubes thickening of \(H\) for its initial handlebody up to contraction of \(A\), and one 2-handle for each blue return. Thus \(\pi_1(X)\) is exactly the displayed quotient. If this group is trivial, \(H_2(X,\partial X;\mathbb F_2)=H^1(X;\mathbb F_2)=0\); exactness gives \(H_1(\partial X;\mathbb F_2)=0\). Every boundary surface is a sphere. Capping recovers a closed simply connected 3-manifold, hence \(S^3\). Conversely removing vertex balls from \(S^3\) preserves simple connectivity. This proves sufficiency with any number of blue returns. If \(c\) is their number, the resulting sphere has \(c-N\) vertices by Euler characteristic. The one-vertex condition is \(c=N+1\). [Truncation and absence of edge reversal](sphere-coxeter-quotient.md) · [Native dual handle presentation](sphere-subgroup-upper-bound.md)

Fix a representative of \(H\). There are at most \(2^{3N}\) matchings and \(6^{2N}\) choices even if its incident ends at every vertex are ordered afresh. Each seam contributes at most four orientation-reversing cyclic alignments. Twists with the same port alignment recover the same affine face map. Thus there are \(\exp(O(N))\) possible tables over \(H\), which proves the other inequality.

## Actual modular subgroups

Choose a cyclic ordering at each vertex of \(H\). On its \(6N\) darts let \(r\) rotate the three darts at a vertex and let \(s\) reverse an edge. This is a transitive action of \(C_3*C_2=\mathrm{PSL}_2(\mathbb Z)\) free on the two finite factors. Conversely such an action recovers the cubic ribbon graph, including all parallel edges and loops. Rooting at a dart defines an actual torsion-free subgroup \(K\) of index \(6N\). The Bass–Serre quotient is the subdivision of \(H\) with a new bivalent vertex at each edge centre. Its vertex stabilizers are trivial, so \(K\cong\pi_1(H)\), of rank \(N+1\). Each blue walk therefore determines a conjugacy class in \(K\) up to inversion, sufficient to define the normal closure. The graph rotations used for the modular action can be chosen independently of the pants decorations. [Classical modular subgroup and diagram correspondence, Kulkarni](https://doi.org/10.2307/2374900)

Let \(k_N\) count all actual torsion-free subgroups of that index whose underlying graph admits the specified finite decoration with normally generating blue walks. Then
\[
 |\mathcal G_N|\le k_N\le 6N\,2^{2N}|\mathcal G_N|.
\]
Each graph admits at least one rotation system and root; at most \(2^{2N}\) rotations and \(6N\) roots occur over it. Non-normal subgroups are included. Here the modular group is an auxiliary group for counting cubic graphs. In the [original tetrahedral flag group](sphere-subgroup-upper-bound.md) peripheral words are the lifts of its fixed edge word. In the modular group the blue circuits depend on the chosen matching and the seam phases; their words can differ from its usual parabolic returns.



For a positive class at exactly the original size, every cubic graph with a prescribed perfect matching whose contraction is planar and bipartite has a successful decoration. The [two-colour cap construction](matching-minors-of-sphere-graphs.md#exact-realization-for-planar-bipartite-four-valent-duals) produces the corresponding sphere with no additional tetrahedra. On the other hand, the same note proves that closing the full native class under the stated matching-preserving odd-subdivision reductions includes every cubic graph with a prescribed perfect matching. The operation does not preserve the native sphere predicate in general.
