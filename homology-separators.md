# Counting with separators among the dual homology relations

For a connected generalized closed 3-manifold triangulation \(T\), let \(Q(T)\) be the graph whose vertices are the primal edge classes. Two different classes are adjacent if their dual two-cell boundary vectors over \(\mathbb F_2\) have a nonzero coordinate in common. The coordinates are the paired triangular faces. Thus a face on which an edge occurs twice has zero coefficient in that edge's vector. This definition includes nonorientable manifolds.

Let \(N\) count tetrahedra. Let \(s\ge1\), \(b,r\ge0\) be integers. The number of unlabelled connected triangulations with \(\dim H_1(|T|;\mathbb F_2)\le b\) for which deleting at most \(r\) vertices of \(Q(T)\) leaves components of size at most \(s\) is

\[
             \exp(O(sN))\,N^{\,b+r}.
\]

The implied constant is absolute. In particular \(s=O(1)\) and \(b+r=O(N/\log N)\) give an exponential bound. For homology spheres and fixed \(s\), any deletion bound \(r\le(0.49-\epsilon)N\) improves the [unrestricted manifold bound](block-upper-bound.md) on the subclass satisfying it.

## Proof of the count

The dual graph has \(N\) vertices and \(2N\) edges, hence its cycle space has dimension \(N+1\). Its cycles modulo the span of the dual two-cell boundaries compute the manifold's first homology. Consequently the full list of boundary vectors has rank at least \(N+1-b\). Deleting \(r\) vectors costs at most \(r\) in rank.

For each remaining component \(i\) of \(Q(T)\) let \(G_i\) be the union of the parity supports of its vectors, regarded as a subgraph of the dual graph. Write \(k_i\) for their rank and \(d_i\) for the sum of their original boundary walk lengths, counting all occurrences. Distinct \(G_i\) have disjoint edge sets. Each retained vector is a cycle vector in its \(G_i\). Therefore the cycle rank of \(G_i\) is at least \(k_i\), and

\[
 \sum_i k_i\ge N+1-b-r,\qquad k_i\le s,\qquad \sum_i d_i\le 6N .
\]

In any order of the paired faces, at least \(k_i\) edges of \(G_i\) close a cycle consisting of that edge and earlier edges in \(G_i\). This follows by accepting precisely those edges that connect separate components of the current forest. Mark \(k_i\) closing edges and choose a simple earlier path between the two ends of each. A loop uses the empty path. Each path has length at most \(d_i\). The blocks mark different edges, and their chosen paths have total length at most \(\sum_i k_i d_i\le6sN\).

Fix any order of the \(4N\) labelled face occurrences. Repeatedly expose the partner of the next free occurrence in that order. A marked step is encoded by the successive local exit-face numbers of its earlier path, its terminator, and the target face number. These recover the partner tetrahedron. The marks, paths and local face permutations cost at most \(\exp(O(sN))\). Every other step has at most \(4N\) possible partners. Dividing by at least \(24^N N!/(24N)\) labellings per connected class gives the result. The argument also covers \(b+r\ge N+1\) by the elementary bound with no marked steps. [Detailed path encoding](fragment-upper-bound.md)

The same bound applies if deletion is tested on the graph joining all distinct primal edge classes lying on a common triangular face, since it contains \(Q(T)\). In a one-vertex example this larger graph can be read from the link 1-skeleton by identifying the paired ends of each primal edge and simplifying. Every pair of side occurrences on a triangular face meets at one of its corners and gives the corresponding link edge. Determining the matching still requires the full face-pairing table.

## A linear obstruction inside one-vertex spheres

There are an absolute \(c>0\) and arbitrarily large one-vertex triangulations of \(S^3\) on \(N\) tetrahedra such that at least \(cN\) vertices of \(Q(T)\) must be deleted to leave components of size at most \(N/60\). The obstruction occurs already in the subgraph on a set of primal edge classes of degree four or six.

Take the family of simplicial 3-spheres whose four-regular dual graphs have a uniform edge expansion constant \(h>0\). Write \(n\) for the number of tetrahedra of one sphere and \(D\) for its dual graph. Any vertex set \(A\) with \(|A|\le n/2\) has at least \(h|A|\) boundary edges. Subdivide the sphere barycentrically. A vertex of the subdivision is a nonempty original simplex, and \([a,b]\) denotes the edge between two of them when \(a\subset b\). [Adiprasito–Lackenby–Souto–Yashfe, Theorem 6](https://arxiv.org/html/2509.06275v1#S1)

For each original tetrahedron \(t\), protect its four edges \([f,t]\) for the faces \(f\subset t\). Choose one such face \(f_0\). For each of the other three faces \(g\), also protect \([e,t]\) for the original edge \(e=f_0\cap g\). The triangles \([e,f_0,t]\) and \([e,g,t]\) connect \([f_0,t]\) to \([g,t]\) in the cofacial graph via \([e,t]\). This gives a connected set of seven protected classes for each \(t\).

To connect across each original face \(f\), we will select an original edge \(e(f)\subset f\) and protect \([e(f),f]\). Its two incident tetrahedra \(t,u\) supply the triangles \([e(f),f,t]\) and \([e(f),f,u]\), giving a path between \([f,t]\) and \([f,u]\). Include this new protected class in the connected set for just one of \(t,u\). The resulting sets are disjoint connected branch sets for a minor isomorphic to \(D\). All the specified triangle adjacencies hold in \(Q(T)\) at this stage because the subdivision is simplicial.

We choose the \(e(f)\) so that every vertex can now be arch-merged without touching a protected class. Assign every original edge \(e\) a different incident original face \(f_e\). Hall's condition holds because each edge lies in at least three faces and every face has precisely three edges. For each \(f\), choose \(e(f)\) different from the edge assigned to \(f\) whenever such an edge exists. The following barycentric edges then form a connected spanning graph with a different safe supporting triangle for each edge. Here safe means that its boundary contains no protected class.

* For each original edge \(e\) and each endpoint \(v\), include \([v,e]\), supported on \([v,e,f_e]\). These edges connect all original vertices and all edge barycentres.
* For every face \(f\), choose \(e\subset f\) different from \(e(f)\) and from the possible edge assigned to \(f\). Choose \(v\in e\) and include \([v,f]\) supported on \([v,e,f]\).
* For every tetrahedron \(t\), choose an original edge \(e\subset t\) outside the three chosen to connect its four faces. Choose \(v\in e\) and include \([v,t]\) supported on \([v,e,t]\).

The second choice is possible since a triangular face has three sides. Its supporting triangle cannot have appeared in the first step, since its \(e\) was not assigned to \(f\). Third-step triangles have different dimension types. All edges containing an original vertex \(v\) are unprotected. In the three respective supporting triangles the remaining edge is unprotected by the choice of \(f_e\), of \(e\subset f\), or of \(e\subset t\).

Take a spanning tree of this graph and insert the vertex-merging arch at the prescribed supporting triangle for each tree edge. Its endpoints are still distinct at the time of that move, since the previously merged tree edges do not connect them. Each insertion modifies edge identifications only at side classes of its supporting face and in the newly inserted tetrahedron. Thus inductively all protected edge classes persist as distinct classes, and none of their occurrences is changed. The triangles displaying the branch-set adjacencies, all of type \([e,f,t]\), are never cut. In particular the two protected edges at each such adjacency still occur once each on its face, so their adjacencies persist in the smaller parity-support graph \(Q(T)\). Each protected edge \([f,t]\) has degree six, and each \([e,t]\) or \([e,f]\) has degree four, as seen by counting maximal barycentric flags. [Arch move and its local gluing](sphere-reduction.md)

The arch construction gives a one-vertex sphere. Before the arches there were \(24n\) tetrahedra and \(2v+4n\le6n\) vertices, where \(v\le n\) is the old vertex count. Indeed the old edge count was \(v+n\), the face count \(2n\), and each old vertex link had at least four triangles. Hence the final size satisfies \(24n\le N<30n\).

Suppose \(r\) deleted classes leave components of \(Q(T)\) of size at most \(N/60\). At most \(k\le r\) branch sets meet these deletions. Every component of \(D\) after removing these \(k\) vertices has at most \(N/60<n/2\) vertices, since its intact disjoint branch sets are connected together in the surviving graph. Its boundary edges in \(D\) run to deleted branch-set vertices. Summing expansion over the surviving components gives \(h(n-k)\le4k\). Consequently \(r\ge hn/(4+h)>hN/[30(4+h)]\). This also works when testing only the subgraph induced on the protected classes. In particular the construction rules out using vanishing deletion density to prove a uniform bound by this separator criterion. It gives no count of spheres requiring such separators.
