# Uniform sphere thickenings with one trivalent tree factor

Let \(T,B\) be finite trees. At each vertex \(t\) of \(T\) choose a nonempty subtree \(B_t\subset B\). For each edge \(e=tt'\) choose a nonempty subtree \(H_e\subset B_t\cap B_{t'}\). Keep the actual cells in the square complex
\[
 X=\bigcup_t \{t\}\times B_t\ \cup\!\bigcup_e e\times H_e\ \subset T\times B .
\]
Write \(N\) for its number of cell flags. **If one factor has maximum degree three, there is a marked sphere triangulation of size \(O(N)\) from which \(X\) can be recovered.** The constant is independent of the degrees in the other factor. Subdivisions of the trees contribute to \(N\).

## Coherent orders at the handle feet

As in the [bounded-degree construction](bounded-degree-collapsible-expander-carriers.md), \(X\) collapses. At a leaf \(t\) of \(T\), prune \(B_t\) to its attaching subtree \(H_e\), pairing each removed leaf vertex with its edge. In the remaining strip, pair each top edge with its square and each top vertex with its vertical edge. Continue through \(T\), then prune the last fibre.

At a carrier vertex \(v=(t,b)\), let \(p_v,q_v\) count its incident edges in the \(B,T\) directions. Its link is a subgraph of \(K_{p_v,q_v}\). Choose cyclic orders once on the directions at each vertex of each tree. Use the join of two polygonal circles in the induced orders, padding either polygon to three vertices when necessary. This triangulated three-sphere has \(O(1+p_v+q_v+p_vq_v)\) tetrahedra. Each designated corner is a join edge of degree four. A direction vertex has a suspension link whose equator lists the opposite directions. Truncating the feet and preparing the corner strands takes a bounded subdivision. [Join charts at a vertex](variable-degree-theta-telescope.md#the-actual-three-dimensional-port-charts)

Along a horizontal edge \(vw=\{t\}\times[b,b']\), the actual strands correspond to those \(e\) with \([b,b']\subset H_e\). Their equatorial order at both ends is the restriction of the same order at \(t\). Subdivide the two equators to a common refinement, suspend, and use a product collar. The cost is \(O(1+q_v+q_w)\). One may open both circles at corresponding gaps between consecutive strands. With one strand fix its point, and with zero choose any origin. The two end lists then interleave in linear total length, including unused points. Foot orientation can be reversed by the suspension symmetry. Vertical edges have the analogous cost \(O(1+p_v+p_w)\) by the order at \(b\). The chosen plane embeddings of \(T\) and \(B\) also realize these orders globally in their product in \(\mathbb R^4\).

Summing over both types of cylinders charges \(\sum_v p_vq_v\) once for each type, plus linear terms. Square handles have bounded cost per corner. The [four-dimensional handle construction](cube-square-sphere-thickenings.md#boundary-of-a-four-dimensional-handle-construction) therefore costs
\[
                         O\!\left(N+\sum_v p_vq_v\right).
\]
Geometric cancellation in the collapse order gives a four-ball. A free edge carries just the remaining square's attaching strand across its belt sphere once. After these pairs cancel, the remaining tree of handles cancels to a ball. In the boundary, fixed roles distinguish connected interiors of vertex, edge, and square pieces and recover their incidences. Forgetting the roles loses at most an exponential factor in the mesh size.

If either factor has degree at most three, its bound on one of \(p_v,q_v\) makes the sum linear in \(N\). For unrestricted degrees, let \(c_v\) count the actual square corners at \(v\). Since \(\sum_v c_v=4f_2(X)\), the extra charge can equivalently be written \(\sum_v(p_vq_v-c_v)\). It counts the missing corners included in the join chart. In this model zero missing corners forces each \(H_e\) to equal both adjacent fibres. Starting at any vertex of \(H_e\), completeness propagates every incident fibre edge into \(H_e\), and each fibre is connected.

When local neighbour sets are circular intervals in coherent orders, [native interval charts](circular-interval-links-in-tree-products.md) give an alternative linear charge at arbitrary degrees.

## A graph and its unrooted neighbour hulls

Let a simple bipartite graph \(G\) with parts \(L,R\) have no isolated vertices. Choose a trivalent tree \(B\) with leaf set \(L\), allowing bounded subdivisions, and put \(H_y=\operatorname{Hull}_B(N_G(y))\) for each \(y\in R\). Take a star for \(T\), with root fibre \(B\) and a leaf fibre and strip on each \(H_y\). This gives a sphere containing a recoverable copy of the abstract incidence data at cost
\[
                 O\!\left(|B|+|R|+\sum_y |E(H_y)|\right).
\]
For a nonsingleton hull, put its terminal leaves, their vertical edges and the corresponding root leaves in the left vertex models. The remaining connected part of its leaf fibre is the right vertex model, with the terminal edges as contacts. One subdivision per tree edge suffices to keep a nonempty right model. For a singleton hull, use its existing leaf-fibre vertex as the right model and its vertical edge as the contact. Contracting the disjoint marked models recovers \(G\). A matching illustrates the scope of this inverse. Its hulls are singletons, and each chart sees at most one vertical direction. Recovering a prescribed order on the right vertices would require an additional ordering witness.

## The cost of an expanding input

Suppose \(G\) is \(d\)-regular on \(m+m\) vertices with edge expansion at least \(h>0\), in the convention \(|\partial U|\ge h|U|\) for \(|U|\le m\). For every chosen trivalent \(B\),
\[
       \sum_y |E(H_y)|\ \ge\ (h/d)\sum_{e\in E(B)} \min(a_e,m-a_e)
                           = \Omega_{d,h}(m\log m),
\]
where \(a_e\) is the number of names on one side of the cut. Indeed, for a set \(A\) of \(a\le m/2\) left names, at most \(a\) right vertices have all their neighbours in \(A\), by regularity. Apply expansion to \(A\) together with those right vertices. Its edge boundary ends at right vertices having neighbours on both sides, giving at least \(ha/d\) such vertices. Precisely those hulls use the corresponding tree edge. Rooting the tree at a leaf-weight centroid identifies the sum of the smaller side sizes with the sum of leaf depths. The root has at most three children and other vertices at most two. The average leaf depth is at least \(\log_2(2m/3)\) by the tree prefix-code inequality, for \(m\ge3\).

The full degree-product charge for this star construction also satisfies \(\sum_v p_vq_v\ge(h/d^2)m\log_2 m\) when \(B\) has arbitrary degree and its leaves are exactly the left names, for \(m\ge3\). At an internal node \(b\) of the centroid-rooted tree let \(s_b\) be its descendant leaf count and \(Q_b\) the number of hulls through it. Sum the preceding crossing estimate over the child subtrees of \(b\). Each crossing hull contains \(b\) and is counted in at most \(d\) child directions. Thus \(Q_b\ge hs_b/d^2\). The root-fibre vertices contribute at least \((h/d^2)\sum_b\deg_B(b)s_b\) to the product charge. A root-to-leaf path through nodes with \(k_b\) children has code length \(\sum_b\log_2 k_b\) under uniform successive branching. These lengths have mean at least \(\log_2 m\) over the leaves, and \(\deg_B(b)\ge\log_2 k_b\). Summing gives the stated estimate for this choice of vertex charts.

## The central link when both factors are stars

Take \(B\) to be the star on \(L\), and use the centre and all spokes to \(N(y)\) in each \(H_y\). The collapsible carrier has \(O(|L|+|R|+|E(G)|)\) flags. At the pair of star centres its link is exactly \(G\). Every other link is a star or a single corner. Its large foot can inherit the corresponding central foot chart and strand order, with one collar of that size. Thus a supplied spatial chart for \(G\) costing \(J\), including its foot meshes, transfers to a sphere at total cost \(O(J+|L|+|R|+|E(G)|)\). For \(K_{p,q}\) a join of circles gives \(J=O(pq+p+q)\) and retains both cyclic orders. Achieving a smaller cost for a sparse input requires a chart for its actual incidence graph.
