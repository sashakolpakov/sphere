# Multiple writing ports at one material vertex

For any \(g,d\ge1\), a triangulation of \(S^3\) with \((8d-4)g+2\) tetrahedra has distinguished vertices \(q,X,S,Z_1,\ldots,Z_g\) with the following properties.

- There is one true edge from \(q\) to \(S\) and one from \(X\) to \(S\).
- For each \(i\) there are \(d\) distinct edges from \(q\) to \(X\) whose link reads \(S,Z_i,S\) in cyclic order. Their \(qXZ_i\) triangles provide \(d\) writing ports with the same material endpoint.
- These triangles use different true \(qZ_i\) edges and different true \(XZ_i\) edges. At either pole the \(d\) occurrences of \(Z_i\) give \(d\) distinct directions in its vertex link.

## Construction

Start with the isolated pages of the [cyclic book](a-two-ball-substitution-for-disjoint-page-matchings.md), using \(g+1\) pages and reserving its last page. This gives \(4g+2\) tetrahedra. At each of the other pages keep its original \(qX\) port. The following construction uses only \(0\to2\) moves.

Choose an edge \(SZ_i\) with both a \(qSZ_i\) and an \(XSZ_i\) sector. Insert a two-tetrahedron pillow between these sectors. Its interior edge is a new true \(qX\) with link \(S,Z_i\). The two cut faces are duplicated, so either daughter of \(SZ_i\) still has both types of sector. On the new \(qX\) use its sole \(S\) sector twice in a second \(0\to2\) move. The daughter containing \(Z_i\) has link \(S,Z_i,S\). The other daughter has link \(S\). Repeat \(d-1\) times. These moves change neither the number of \(qS\) edges nor the number of \(XS\) edges.

At this stage the sectors around \(XZ_i\) alternate between \(q\) and \(S\). The first pillow for each new port inserts an additional occurrence of each in that link. The second pillow contains no \(Z_i\). On \(XZ_i\) cut at the two \(S\) sectors flanking one occurrence of \(q\) whenever the edge still has two or more \(q\) occurrences. The two daughters partition those occurrences, isolating the chosen one. Each remaining \(q\) still has an \(S\) on either side. No new tetrahedron of this move contains \(q\). Consequently it preserves the \(qX\) writing ports and the entire link of \(qZ_i\). Repeat with \(q\) and \(X\) exchanged. Exactly \(d-1\) cuts at each pole suffice. The total per group is \(4(d-1)\) pillows of two tetrahedra each. All moves preserve the sphere. The [native verifier](verify_multiple_writing_ports_at_one_vertex.py) checks the actual edge rotations and distinct pole directions.

## Counting with anonymous groups

The construction changes the amount of registration needed to obtain a counting bound. For example, take \(d=3\) and \(r\) groups on each side. Assign three colours to the ports on each side. If all triples of bijections between the two sides can be written in \(O(r)\) tetrahedra as actual edges at the designated group vertices, at least \(r!\exp(-O(r))\) unmarked sphere triangulations result in that size range. Indeed the three labelled bijections give \((r!)^3\) choices. A coloured bipartite multigraph on unnamed groups has at most \((r!)^2\) labellings. Distinguishing the two sides and the three sets of written edges in a triangulation of size \(N\) costs at most \(C^N\) choices even for parallel edges, since the triangulation has at most \(6N\) edges and \(4N\) vertices. Restricting to one exact size costs at most a further linear factor.

The multiple-port theorem supplies the initial geometry for this count. The disjoint two-ball substitution on ordinary pages moves the donor contents into the recipient ball. Applying it on overlapping groups requires a new argument for closing cycles while retaining all incidences at the same group vertices. Separated directions in the initial pole links alone do not supply that argument.

## A sparse third set of edges suffices

The same construction accepts different multiplicities \(d_i\ge1\) at the groups. Its exact size is \(4g+2+8\sum_i(d_i-1)\). With \(r\) groups on either side, give two ports to every group and a third port to \(j\) prescribed groups on each side. This takes \(24r+16j+2\) tetrahedra.

Consider the additional geometric hypothesis that two of the port colours can realize a specified alternating Hamiltonian cycle in total size \(O(r)\) while leaving the third ports accessible. Suppose a family of bijections of the third ports, of cardinality at least \(j^{\alpha j}\) for a fixed \(\alpha>0\), can then be written with all cycle and matching incidences preserved. Allow \(O(\log r/H)\) additional tetrahedra **on average over the \(j\) edges of each such output**, where
\[
   H=\max(1,\log^* r),\qquad j=\left\lceil\frac{rH}{\log r}\right\rceil .
\]
This budget still gives \(N=O(r)\). To read one output, mark the cycle and the third edges with a fixed palette, then choose a start and a direction on the cycle. There are at most \(4r\) such choices on a specified cycle. This recovers the two banks in their prescribed order and the bijection between their selected positions. Accounting for the palette and the possible sizes gives, for some constant \(K\),
\[
   \max_{N\le Kr}\log S_N \;\ge\; \alpha j\log j -O(r)
      = (\alpha-o(1))rH-O(r).
\]
The [existence of the extended growth constant](../sphere-growth-alternatives.md) would then imply \(S_N^{1/N}\to\infty\). Thus a proof can spend a growing number of tetrahedra on each exceptional edge and use a vanishing fraction of groups for those edges. A cycle printed in the initial triangulation also suffices if it has these same accessible sites. The geometric cost and multiplicity for the third edges remain hypotheses.
