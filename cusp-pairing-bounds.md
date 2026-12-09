# Cusp pairing bounds for a prescribed planar vertex link

Let \(L\) be the compactified, oriented link of the proposed single vertex in a generalized triangulation with \(N\ge1\) tetrahedra. Its \(4N\) triangle occurrences give a connected cubic map on the oriented sphere with \(6N\) edges and \(12N\) darts. The map has \(2N+2\) faces by Euler's formula. Each face corresponds to one cusp before compactification, and its width is the length of the corresponding cyclic list of darts. A primal edge contributes two distinct cusp occurrences of the same width, including when the edge is a loop at the unique vertex. [Correspondence and extension criterion](bipyramid.md)

Fix a representative \(L\) with its dart set. A preliminary pairing partitions the cusps into pairs of equal width and chooses a cyclic-order-reversing bijection of the darts at each pair. This defines an involution \(k\) of the fixed dart set. A realization is a preliminary pairing satisfying the tetrahedral relation \((kb^{-1})^3=1\), where \(b\) rotates each oriented corner triangle. Two realizations of an unrooted oriented link are equivalent when conjugate by an orientation-preserving automorphism of \(L\). A dart-rooted link has trivial automorphism group because the dart permutations of a connected map act transitively. Thus counting on fixed darts gives the fibre over one rooted representative without an extra labelling factorial. [Sebbar and Besrour, §§3–4](https://arxiv.org/html/1910.03050)

## Every admissible width profile gives factorially many preliminary pairings

Suppose every width has even multiplicity, and write \(2a_w\) for the number of cusps of width \(w\). Then

\[
\sum_w a_w=N+1,\qquad \sum_w w a_w=6N.
\]

On fixed darts the exact number of preliminary pairings is

\[
P(L)=\prod_{w:a_w>0}(2a_w-1)!!\,w^{a_w}.
\]

Indeed there are \((2a_w-1)!!\) matchings of the \(2a_w\) distinct cusp cycles. After fixing one dart on the first cycle in a pair, its image determines the reversing bijection and has \(w\) choices. These choices are independent across pairs.

**Uniform lower bound.** For every such \(L\),

\[
P(L)\ \ge\ \prod_w a_w!\ \ge\
\frac{(N+1)!}{\binom{6N-1}{N}}.
\]

The first inequality uses \(2j-1\ge j\). For the second, the multinomial coefficient \((N+1)!/\prod_w a_w!\) counts the distinct orderings of the multiset with \(a_w\) copies of \(w\). Each ordering is a composition of \(6N\) into \(N+1\) positive parts. There are \(\binom{6N-1}{N}\) such compositions.

An automorphism is determined by the image of one dart, so the unrooted number of preliminary pairing orbits is at least \(P(L)/(12N)\). Conversely \(P(L)\le(2N+1)!!\,6^{N+1}\) by the offset bound below. Hence on every even-multiplicity link, both raw counts have logarithm \(N\log N+O(N)\), uniformly. Any procedure that visits every preliminary pairing orbit before testing the tetrahedral relation must visit at least \(P(L)/(12N)\) orbits. The number of genuine realizations can be much smaller. The [bipyramid family](bipyramid.md) gives explicit examples.

## A sparse graph of compatible cusp partners gives an exponential bound

Let \(C_L\) be any simple graph on the \(2N+2\) cusps containing every cusp pair occurring in a realization, with edges only between cusps of equal width. One polynomial-time choice is to keep an edge if some cyclic offset embeds the resulting partial dart pairing componentwise in oriented tetrahedra. One can also delete an offset whenever some other cusp has no compatible, disjoint partner-and-offset assignment covering it. Repeat until no deletion is possible. All assignments of a genuine realization witness one another's survival. There are polynomially many offsets and pairs of offsets to compare, and at each stage with deletions the number of remaining offsets decreases. [Compatibility tests](link_obstructions.py)

**Sparse case.** Put \(m=|E(C_L)|\). When \(m\ge N+1\), the number of realizations on fixed darts is at most

\[
\binom{m}{N+1}
\left(\frac{6N}{N+1}\right)^{N+1}.
\]

When \(m<N+1\), the link has zero realizations. Every realization uses a perfect matching of \(C_L\), and every such matching is uniquely specified by its subset of \(N+1\) edges. For a matching whose edge widths are \(w_1,\ldots,w_{N+1}\), their sum is \(6N\). Arithmetic–geometric mean bounds the product of its offset counts by \((6N/(N+1))^{N+1}\). Testing the final cubic relation on any resulting involution takes linear time.

If \(m\le K N\) for fixed \(K\), one can enumerate all realizations on the given link in \(2^{KN}6^{N+1}\operatorname{poly}(N)\) time by scanning subsets, testing for perfect matchings and then enumerating offsets. One may quotient the surviving realizations by link automorphisms in polynomial time per realization. The count bounds also apply to realizations with underlying space \(S^3\).

The exact number of rooted oriented cubic planar maps with \(6N\) edges is

\[
R_N=\frac{64^N(3N)!}{(2N+1)!(N+1)!}\le432^N.
\]

This is Mullin's formula with even parameter \(p=2N\). The inequality uses \(\binom{3N}{N}\le(27/4)^N\), obtained by taking the term of degree \(N\) in \((1+x)^{3N}\) at \(x=1/2\). Consequently the total number of oriented one-vertex realizations whose links pass the sparsity test is at most \(432^N2^{KN}6^{N+1}\), across all manifold types. Summing over rooted links suffices for the upper bound on unrooted gluings. The argument leaves the dense graphs \(C_L\) unrestricted. [Mullin's formula in Sebbar and Besrour, §3](https://arxiv.org/html/1910.03050#S3)

## A limitation of a dual spanning-tree approach

An alternative exponential subcase consists of face-pairing graphs \(D\) having a spanning tree \(T\) with \(\sum_{uv\in E(D)}d_T(u,v)\le K N\). Encode a rooted plane tree, assign its edges to the numbered half-edges at the four-valent vertices, and mark each remaining half-edge as the beginning or end of a non-tree edge. Process the beginning half-edges in preorder, using their local numbering to break ties. For each, record the tree path to its other endpoint using one of four half-edges per step, a terminator, and the destination half-edge. A loop has an empty path. The string length is \(O_K(N)\) over a fixed alphabet. Choosing the vertex bijections for the face pairs adds at most \(6^{2N}\) possibilities.

There are one-vertex \(S^3\) examples for which every dual spanning tree has total stretch \(\Omega(N\log N)\). Start with the simplicial spheres with expanding dual graphs from Adiprasito, Lackenby, Souto and Yashfe. Root any spanning tree at a centroid and let \(S_e\) be the child-side component of tree edge \(e\). Each \(|S_e|\le N/2\). For the edge-expansion constant \(h>0\),

\[
\sum_{uv\in E(D)}d_T(u,v)=\sum_{e\in T}|\partial_D S_e|
\ge h\sum_{e\in T}|S_e|=h\sum_{v\in D}d_T(\mathrm{root},v).
\]

The last sum is \(\Omega(N\log N)\) because the ball of radius \(r\) in a degree-four tree contains at most \(1+2(3^r-1)\) vertices. The tree of arches of Durhuus and Pavelka converts each sphere to a one-vertex triangulation with at most \(2N-1\) tetrahedra. Each arch subdivides a distinct original dual edge once and adds a loop at the subdivider. From a spanning tree in the enlarged graph, prune leaf subdividers and suppress the others to obtain an original spanning tree. Distances between original vertices can only decrease. Summing the triangle inequality along each subdivided dual edge proves that total stretch in the enlarged graph is at least that of the induced original tree. [Adiprasito et al., Theorem 6](https://arxiv.org/html/2509.06275v1#S1) · [Durhuus and Pavelka, Lemma 6, Figure 5 and Theorem 7](https://arxiv.org/html/2611.16518v1#S3)
