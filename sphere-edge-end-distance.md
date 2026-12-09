# How far apart can the ends of an edge lie in a one-vertex sphere?

There are one-vertex triangulations of \(S^3\) with \(N\) tetrahedra for which joining the two ends of each primal edge in the vertex link takes \(\Omega(N^2)\) crossings of link sides in total. The bound holds even when the joining arcs may cross one another. It concerns their total length with repetitions. A shared description of paths through the same part of the link can have a shorter encoding.

## Measuring and counting the paths

Let \(L\) be a fixed oriented triangulated vertex link. Its \(4N\) corner triangles form the vertices of a connected cubic dual graph \(D_L\). Each link vertex \(c\) is an edge end, also called a cusp. Let \(A(c)\) be its set of incident triangle occurrences. For two cusps define

$$
d(c,c')=\min\{d_{D_L}(u,v):u\in A(c),\ v\in A(c')\}.
$$

This counts the fewest side crossings of an arc starting and ending at the two cusps, avoiding link vertices in its interior and crossing sides transversely. For an actual realization \(T\), let \(W(T)\) be the sum of these distances over its \(N+1\) pairs of edge ends. Each individual distance is at most \(4N-1\), so the total is \(O(N^2)\).

For each fixed \(K\), the realizations with \(W(T)\le KN\) number at most \(C_K^N\), even when all closed orientable manifold types are allowed. To see this, work on a fixed dart-labelled representative of \(L\), put \(g=N+1\), and choose a source end for every pair. There are at most \(2^{2g}\) source subsets. Give the sources a fixed order. For each source, record its starting triangle occurrence, a shortest dual path, and one of the three corners at the destination. This specifies the matching. Its length vector has at most \(\binom{\lfloor KN\rfloor+g}{g}\) possibilities and its steps at most \(3^{\lfloor KN\rfloor}\). The numbers of choices of starting occurrences are the cusp widths. Matched widths agree and the sum of widths over the sources is \(6N\), so their product is at most \(6^g\). Each matched pair also needs a cyclic offset. The product of offset counts has the same bound. The resulting upper bound on fixed-link realizations is

$$
2^{2g}6^{2g}3^{g+\lfloor KN\rfloor}
\binom{\lfloor KN\rfloor+g}{g}.
$$

An offset at each pair determines the full gluing whenever the tetrahedral compatibility test passes. Forgetting the dart labelling can only decrease the count. There are exponentially many oriented planar link types at each size, so this gives an exponential bound on the whole subclass. [Offset reconstruction and the planar-link count](cusp-pairing-bounds.md)

## A quadratic lower bound in the three-sphere

For \(k\ge4\), let \(A=C_k\) and \(B=C_3\) be disjoint simplicial circles, with vertices \(a_0,\ldots,a_{k-1}\) and \(b_0,b_1,b_2\). Their join is a simplicial \(S^3\). Each tetrahedron is the join of one edge of \(A\) and one edge of \(B\). The join has \(3k\) tetrahedra and \(k+3\) vertices.

In its 1-skeleton choose the spanning path

$$
a_0,a_1,\ldots,a_{k-1},b_0,b_1,b_2.
$$

Use the arch move on each path edge to merge its endpoints. For \(a_i a_{i+1}\), \(0\le i\le k-2\), use the supporting triangle \(\{a_i,a_{i+1},b_0\}\). For the last three edges, in path order, use \(\{a_{k-1},b_0,b_1\}\), \(\{a_{k-2},b_0,b_1\}\), and \(\{a_{k-1},b_1,b_2\}\). These are distinct triangles. The construction produces a one-vertex triangulation \(T_k\) of the same sphere with \(N=4k+2\) tetrahedra. [Durhuus–Pavelka, Lemma 6 and Theorem 7](https://arxiv.org/html/2611.16518v1#S3.SS1)

Map the corner triangles of the new link to the vertices of the original path. An old tetrahedron corner maps to its old vertex. For an arch inserted along a face \(xyz\) to merge \(x,y\), the new corners on opposite sides of that face both map to \(z\). The other two map to \(x,y\). On an exterior face of the arch the labels agree with the adjacent original tetrahedron. Across its folded face the corner label is either preserved or passes between \(x\) and \(y\). All other face gluings preserve labels. Consequently every edge of the new link dual graph maps to a point or to one path edge.

For \(0\le i\le k-3\) and \(j=1,2\), the edge \(a_i b_j\) belongs to none of the supporting triangles. Its full cyclic neighbourhood of tetrahedral edge occurrences is therefore unchanged. The triangles incident to its two cusps have labels \(a_i\) and \(b_j\), respectively. Their dual distance is at least the corresponding path distance \(k+j-i\). These \(2(k-2)\) edges alone yield

$$
W(T_k)\ \ge\ \sum_{i=0}^{k-3}\big[(k+1-i)+(k+2-i)\big]
\ =\ (k-2)(k+6).
$$

Thus \(W(T_k)=\Theta(N^2)\). The [finite verifier](verify_sphere_edge_end_distance.py) constructs the face pairings and computes actual shortest paths. For \(k=8,16,32\), the contributions of just the indicated edges are \(322,\ 1{,}258,\ 4{,}858\), respectively.

## A condition that permits long nested pairs

Choose a spanning tree in the primal graph of \(L\) and traverse the boundary of a small regular neighbourhood of the tree. Each cusp \(c\) occurs \(\deg_{\rm tree}(c)\) times along this contour. Choose one occurrence per cusp. This gives a circular order of the \(2g\) cusps. Suppose that in some such order the edge-end matching of a realization is the union of at most \(p\) noncrossing matchings. Here two pairs can belong to the same matching precisely when their ends do not alternate, with this requirement imposed on every pair of chords in that matching.

For fixed \(p\), the number of these realizations on \(L\) is at most

$$
2^{6N}\,6^{2g}\,p^{2g}\,4^g\,6^g.
$$

The first factor chooses a subset of the \(6N\) link edges as the spanning tree. The product of the numbers of contour occurrences is bounded by the product of the cusp widths, at most \(6^{2g}\). Give each cusp one of \(p\) colours. For a colour with \(2h\) endpoints, the number of noncrossing matchings is the Catalan number \(\mathrm{Cat}_h\le4^h\). Multiplying over colours gives \(4^g\), and the cyclic offsets again contribute at most \(6^g\). Long nested pairs use the same code length as short pairs. Some one-vertex sphere triangulations with \(N=14m+24\) tetrahedra require at least \(m\) pages for every choice of tree and marked corners. [Explicit sphere construction](sphere-contour-pages.md)

## Relation to Heegaard diagrams

The canonical Heegaard diagram of a closed orientable triangulation has exactly \(6N\) crossings. Its attaching curves come from primal edges and triangular faces and lie on the Heegaard surface. The walks counted by \(W(T)\) live on the punctured vertex-link sphere, before its matched ends have been joined. The quadratic examples rule out individually traced walks of linear total length as a universal encoding of those matches. A proof based on the canonical Heegaard diagram would still need to recover those matches efficiently. [Huszár–Maria, Theorem 1 and §3](https://doi.org/10.4230/LIPIcs.SoCG.2026.58)
