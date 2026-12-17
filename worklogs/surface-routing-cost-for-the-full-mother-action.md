# Surfaces carrying the full mother action

Let an oriented triangulation of a closed connected three-manifold have \(N\) tetrahedra and \(v\) vertices. In the [native flag action](../stallings-graphs-five-passports.md) the four-coloured graph has \(24N\) flags, \(48N\) edges, and the counts of two-colour circuits in order \(01,02,03,12,13,23\) are
\[
                4N,\ 6N,\ 6N,\ 4N,\ 6N,\ 2N+2v .
\]
The first five follow from the passports on \(12N\) positive flags. A \(23\)-circuit fixes an edge and one of its two endpoint occurrences. The number of edges is \(N+v\) by Euler characteristic.

A *jacket* is the orientable map on the entire four-coloured graph obtained by choosing a cyclic order of the four colours at positive flags and the reverse order at negative flags. Its faces are the circuits of the four adjacent colour pairs. There are three orders modulo reversal. Euler characteristic gives their genera as
\[
                  4N+1-v,\qquad 3N+1-v,\qquad N+1 .
\]
The third value is independent of the manifold and of its vertex count. In particular a genus bound in terms of the ambient first Betti number cannot hold for this jacket.

### An upper code allowing arbitrary local rotations

Choose two complementary colour pairs. Form a bipartite multigraph \(I\) whose vertices are their respective circuits and whose edges are the flags. An edge joins the two circuits containing its flag. The natural circular order of incidences at each vertex recovers the underlying two-colour circuit; specify its initial colour and alternate the two colours around it. Both circuit families together recover the four involutions. If every circuit has length at most \(L\), arbitrary orders and starts on this graph cost at most \(C_L^N\), including parallel edges with incidence slots distinguished.

Consequently for any one of these projections the number of triangulations for which the **minimum** orientable genus of \(I\) is at most \(h\), with circuit lengths at most \(L\), is bounded by
\[
                           C_L^N (N+1)^{O(h)} .
\]
Indeed count rooted cellular embeddings of a connected graph with \(O(N)\) edges. A primal and a disjoint dual spanning tree leave \(2h\) additional edges. Delete the dual-tree edges to obtain a one-face diagram, encode the primal plane tree and the attachment slots and matching on the \(4h\) extra ends, then restore the deleted edges as noncrossing chords of that face with recorded endpoint slots. The ordered tree, all slot occupancies, and the noncrossing chord matching have exponential inventory. The paired exceptional ends cost \((N+1)^{O(h)}\). Forgetting the root and embedding cannot increase the graph count. This gives an exponential code up to \(h=O(N/\log(N+1))\). The length requirement is automatic with \(L=4\) for \(02\mid13\) and \(L=6\) for \(03\mid12\).

### Required congestion in a surface representation

Suppose a connected degree-at-most-\(D\) graph \(G\) on \(n\) vertices has edge expansion at least \(\epsilon>0\). Assign its vertices to vertices of an orientable genus-\(h\) host graph with \(m\) vertices and route each original edge along a host path between its assigned endpoints. Suppose at any host vertex the number of assigned vertices plus the number of routes visiting it is at most \(C\). Then
\[
                     C\sqrt{(h+1)m}\ \ge\ c(D,\epsilon)n .
\]
In fact weight the host vertices by the numbers of assigned vertices. A weighted two-thirds separator has \(O(\sqrt{(h+1)m})\) vertices. Delete in \(G\) the preimages of the separator and both endpoints of every route that visits it. This deletes at most \(2C\) original vertices per separator vertex. Every remaining component lies over a single component of the cut host and therefore contains at most \(2n/3\) vertices. Such a separator of a bounded-degree expander has linear size: unless it already contains at least \(n/3\) vertices, take a union of remaining components between \(n/3\) and \(2n/3\) (a single component suffices if it is that large). At least \(\epsilon n/3\) incident edges must terminate in the removed set. The weighted separator bound used here is the bounded-genus separator theorem. [Gilbert, Hutchinson and Tarjan](https://doi.org/10.1016/0196-6774(84)90019-1)

This inequality applies to infinitely many actual sphere triangulations with uniformly expanding duals and a uniform bound on the number of simplices incident to each vertex. The latter bounds primal edge degrees as well. The flag subdivision also has uniform expansion: it replaces each tetrahedron by a connected bounded flag gadget, joining adjacent gadgets along faces. Equivalently transfer balanced cuts through the gadgets, paying a bounded factor. [Adiprasito, Lackenby, Souto and Yashfe, Corollary 44](https://arxiv.org/pdf/2509.06275#page=30)

For the circuit graph \(I\), assign each flag to the midpoint of its own edge in a subdivision of \(I\). A native flag edge goes between the two midpoints through their common circuit vertex. There are at most \(L\) such routes through a circuit vertex and four through a midpoint. The host has linear size. Thus the minimum genus of **all three** circuit graphs is \(\Omega(N)\) on these sphere triangulations, even with no rotations prescribed. More generally a linear-size host with \(h=O(N/\log N)\) must pay congestion \(\Omega(\sqrt{\log N})\) on this family; a bounded-genus host must pay \(\Omega(\sqrt N)\). A full-mother extension of the [paired-contour method](paired-contours-in-the-three-layer-braid.md) using a low-genus auxiliary map would therefore need to recover transitions that traverse heavily shared sites or recover them from data outside that map.
