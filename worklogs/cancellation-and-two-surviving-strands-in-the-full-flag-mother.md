# Two surviving occurrences in the full flag mother

Cut an \(N\)-tetrahedron sphere along every face pairing outside a chosen dual spanning tree. The stacked ball has \(2r\) boundary triangles with \(r=N+1\). Their pairing supplies \(r\) signed letters, each occurring exactly three times across the edge meridians, once per side of its paired triangles. These are the edge returns of the [flag mother](deleting-face-hitting-meridians-in-the-flag-mother.md) after setting tree crossings to one.

Choose a subset of these words and make cyclic free cancellations in each. Require each letter to have at most two remaining occurrences in total. Let \(k\) be the codimension of their binary parity rows in \(\mathbb F_2^r\). Among all \(N\)-tetrahedron sphere triangulations, the number admitting such a choice with codimension at most \(k\) is bounded by \(C^N(N+1)^{O(k)}\). The tree and the selection may depend on the input. Yet there are spheres on which every such choice has \(k=\Omega(N)\).

## Counting

Record the rooted stacked ball by its tetrahedron tree and the constant-sized gluings along the tree edges. The numerical boundary triangles (ports) and their three side germs are now known. Use a bouquet with \(r\) loop edges for the free letters. Each port is a particular bouquet halfedge. Each meridian corner traverses an edge of the known cubic boundary map between particular port germs. Mark the selected corners. For each cancelled pair of opposite traversals of a bouquet edge mark the pairing of the two involved germs at each of its ports. These records take a bounded number of bits per port.

As in the [local bypass proof](cancelling-facial-words-in-the-paired-edge-quotient.md), corner edges and the marked bypasses give paths between surviving germs. Their ends give the turns of the freely shortened words on the individual known ports. Closed paths may be discarded. Attach polygons for the nonempty shortened words. The complex has binary first Betti number \(k\). Its vertex link is the known turn graph on the ports, of maximum degree two. Split the bouquet vertex according to its link components, including isolated ports. Each normalized piece is a surface with possible boundary or a bare interval. Its split vertices are identified back to the bouquet vertex. The sum of the binary Betti numbers of the pieces and the cycle rank of the graph of these point identifications is exactly \(k\).

A piece with \(a\) split vertices contributes \(a-1\) to this cycle rank. Thus at most \(k\) joins of known link components specify which split vertices belong to the same piece. The normalized maps have linear total size and total capped Euler genus at most \(k\). Root them in the order of their first known component. The tree and cotree encoding costs \(O(N+k\log(N+1))\) bits. Within each piece register its split vertices with the specified components in at most \(a!\le (2r)^{a-1}\) ways. At a split vertex match the known path or cycle to its rotation with at most twice its degree many alignments. Each known port now has its actual partner. At most six choices per paired triangle give its side bijection. This proves the count.

## A linear obstruction for every tree

Suppose all three sides of each triangle are distinct global edges, the maximum edge degree is \(\Delta\), and the triangulation has \(v\) vertices. For every dual spanning tree the three occurrences of a nontree letter belong to three different edge meridians. Free cancellation cannot erase any of them within its meridian. An omitted meridian must therefore meet each of the \(r\) nontree faces. Each omitted meridian covers at most \(\Delta\) faces. There are \(N+v\) meridians by Euler's formula, so
\[
                          k\ge \lceil (N+1)/\Delta\rceil-v+1 .
\]

Start with the polygon join \(C_p*C_q\), \(p,q\ge4\), a simplicial sphere with \(pq\) tetrahedra. Each edge on one polygon has the other polygon as its link. Split it once for every diagonal in a zigzag triangulation of this link by the [two-tetrahedron lune move](../bounded-degree-one-vertex-recoding.md). A diagonal \(jk\) cuts the current link cycle into two cycles by adjoining a copy of \(jk\) to each interval. Implement this by cutting the two faces at those link vertices and inserting the pillow. Applying the noncrossing diagonals recursively gives one descendant per link triangle, each of degree three. Each new opposite pillow edge has degree two. Do this for all \(p+q\) polygon edges. Operations on one bank leave the original polygon edges of the other bank untouched because the diagonal ends are nonadjacent in that polygon.

Each new tetrahedron has four distinct global vertices, the two endpoints of the split edge and the two diagonal ends from the opposite bank. Thus every triangle keeps three distinct sides. Each original cross edge begins with degree four and gains two per incident diagonal at its endpoint in any of four polygon links. The zigzag uses at most two diagonals per polygon vertex, by clipping alternately the first and last ear. The maximum degree is therefore at most \(4+2\cdot4\cdot2=20\). The moves preserve the sphere, add no vertices, and add two tetrahedra per diagonal. Hence
\[
                  v=p+q,\qquad N=5pq-6(p+q).
\]
Taking \(p=q\to\infty\) gives \(k\ge N/20-O(\sqrt N)\) for every spanning tree. This obstruction applies to shortening words individually. Combining different meridians or changing the action goes beyond this test.

The [checker](verify_join_meridian_obstruction.py) builds the actual face gluings from polygon incidences. At \(p=q=32\) it finds 4,736 tetrahedra, 64 vertices and maximum degree 20, forcing a loss of at least 174 ranks. It also checks the smallest example by sphere recognition.
