# A surface encoding from opposite pairs of tetrahedral edges

Let \(R\) be a set of \(r\) primal edges of a connected generalized triangulation of a closed 3-manifold with \(N\) tetrahedra and \(V\) vertices. Suppose that in every tetrahedron some pair of opposite local edges represents classes in \(R\). For fixed \(N,V\), the number of triangulations that admit such a set of size at most \(r\) satisfies

\[
U_{N,V}^{\mathrm{opp}}(\le r)\le e^{O(N)}N^{r-V+2}.
\]

The proof uses a quadrangulation on a surface whose genus can be read from its Euler characteristic. It applies to both orientabilities, including repeated edge occurrences.

## Construction

In each tetrahedron choose an opposite pair from \(R\) and the quadrilateral disc separating these two edges. Its four corners belong to the four other local edges. Each triangular face occurrence contains one side of a quadrilateral. Across a gluing of triangular face occurrences, compare the two sets of endpoint edge occurrences under the original gluing. Both are two-element subsets of a three-element set. Match their common member to itself; when both members are common, match both to themselves. Pair the other endpoints as required. This gives a side pairing of the \(N\) quadrilateral discs. The pairing yields a connected closed surface map: at each equivalence class of corners, the side gluings link its corner sectors in a cycle, and the graph of adjacent quadrilaterals is the original connected dual graph.

Every primal edge \(e\notin R\) has a quadrilateral corner at every one of its tetrahedral occurrences. On each crossed face the occurrence of \(e\) appears on both sides and is matched to itself. Thus the complete original edge circuit becomes one surface-map vertex. Distinct such edges give distinct surface vertices. This argument matches occurrences individually even if several sides of one triangle represent the same primal edge. The surface has \(N\) quadrilaterals, \(2N\) sides after gluing, and at least \((N+V)-r\) vertices. Its Euler genus \(\gamma=2-\chi\) therefore satisfies

\[
\gamma\le r-V+2.
\]

The quadrilateral side gluings need not match actual arcs in a triangular face; the surface map is constructed abstractly. If the selected opposite pair at every tetrahedron agrees across all faces, the quadrilateral discs also form a normal surface. For the enumeration only the abstract side pairings and their dual graph are needed.

## Counting maps of bounded Euler genus

A connected surface map with \(m\) edges and Euler genus \(\gamma\) admits a primal spanning tree and a disjoint dual spanning tree. After deleting the sides corresponding to the dual tree, the complement is one disc. Contracting the primal tree now yields a one-vertex, one-face map with \(\gamma\) edges, by Euler characteristic. This tree–cotree decomposition works on orientable and nonorientable surfaces. [Erickson, *Surface Classification*, tree–cotree decomposition](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/20-surface-classification.pdf#page=6)

For completeness, rooted maps with \(m\) edges and Euler genus \(\gamma\) can be counted above by \(e^{O(m)}m^\gamma\), uniformly in the genus. Encode the one-vertex map by the cyclic order of \(2\gamma\) positions and a matching of the positions, together with a twist bit for each loop in a chosen local orientation. This costs at most \(2^\gamma(2\gamma-1)!!\le(4m)^\gamma\), with one empty bouquet when \(\gamma=0\). To expand its vertex, supply a rooted plane tree for the primal spanning tree; its regular neighbourhood is a disc on either kind of surface. Distribute the \(2\gamma\) loop ends in their prescribed cyclic order among its contour positions. Plane tree shapes are counted by a Catalan number, and the distributions by a binomial coefficient with top \(O(m)\). Finally, the deleted sides lie in the unique disc face as disjoint arcs. Supply the positions of their ends in the cyclic boundary walk and a noncrossing matching of those ends. Multiple ends at the same corner are given their contour order. These choices again cost a binomial coefficient times a Catalan number with indices \(O(m)\). Choices of distinguished positions and recovery of a root cost only \(e^{O(m)}\). The encoding includes the cases of a trivial primal or dual tree by taking one available position on an empty contour. Summing over genera at most \(h\) gives \(e^{O(m)}m^h\).

An unrooted quadrangulation determines its dual graph, including the four individual halfedges at each dual vertex. For one graph on \(N\) tetrahedra the choices of local face charts and of their face maps contribute at most \(24^N6^{2N}\). A rooted map count bounds the unrooted count. Taking \(m=2N\) and \(h=r-V+2\) proves the estimate.

## Consequences

* If a candidate set \(R\) of size \(r\) misses \(t\) tetrahedra, adding at most \(2t\) edge classes makes an opposite pair available in every tetrahedron. The same count holds with exponent \(r+2t-V+2\).
* Suppose each triangular face has exactly one side occurrence of odd primal edge degree. Each tetrahedron has exactly two odd local edge occurrences: summing over its four faces counts every local edge twice. They are opposite, since two adjacent ones would belong to a common triangular face. The odd-degree classes form \(R\) and have total degree \(2N\). If every odd edge has degree at least \(k\), then \(r\le2N/k\). For \(k=5\) this gives coefficient \(2/5\), and for \(k=7\) it gives \(2/7\). The criterion concerns the given triangulation and needs no global four-colouring.
* A subset \(R\) contains an opposite pair in each tetrahedron exactly when its complement misses at least one member of each three-edge local triangle and each three-edge local vertex star. Indeed, choosing one occurrence from each of the three opposite pairs gives exactly those eight triples. This provides a Boolean formulation for finding a set \(R\) of minimum size.
