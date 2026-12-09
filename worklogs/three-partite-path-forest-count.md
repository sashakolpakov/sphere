# Tripartite hypergraphs with three path-forest projections

Fix \(3/2<c<2\). For all sufficiently large \(k\), at \(m=\lfloor ck\rfloor\) there are at least
\[
             \exp\big((2c-3)k\log k-O_c(k)\big)
\]
unlabelled three-partite three-uniform hypergraphs with \(k\) vertices per part and \(m\) hyperedges whose three pair projections are simple path forests. A projection uses one edge per hyperedge, before suppressing any multiplicities. Isolated vertices are allowed. Keeping or forgetting the three part names costs a factor at most six.

For a preliminary number \(M=ck+O_c(1)\) of named edges, give exactly \(b=M-k\) named vertices in each part two occurrences and the other \(k-b\) vertices one occurrence. Independently in each part shuffle its \(M\) occurrences onto the \(M\) edge positions. After forgetting the internal order at each degree-two vertex there are \((M!/2^b)^3\) equally likely triples of maps. In each individual projection this is the bipartite configuration model on two sets with \(b\) vertices of degree two on either side.

The expected number of cycles of length \(2h\), including double edges for \(h=1\), in one projection is
\[
      \frac{(b)_h^2\,4^h}{2h(M)_{2h}}\qquad (1\le h\le b),
\]
where \((s)_h\) is the falling factorial. Choose the ordered distinct degree-two vertices on each side, choose the two incident slots in order at every visited vertex, and prescribe the \(2h\) stub pairings. The \(2h\) choices of starting left vertex and traversal direction give the divisor, also for a double edge. For each \(0\le j<h\),
\[
       \frac{4(b-j)^2}{(M-2j)(M-2j-1)}
       \le \left(\frac{2b}{M-1}\right)^2.
\]
Indeed \(2b\le M-1\) for large \(k\), and \((b-j)/(M-2j-1)\le b/(M-1)\). Fix \(\rho\) strictly between \(2(c-1)/c\) and one. For any fixed additive change to \(M=\lfloor ck\rfloor\), this bounds the expected total number of cycles over all three projections by \(L=3\sum_{h\ge1}\rho^{2h}/(2h)\) for sufficiently large \(k\). This expectation uses only the individual projection distributions.

Take \(d=\lceil 2L\rceil+1\) and start at \(M=m+d\). At least half the named inputs have at most \(d\) cycles altogether. Delete a hyperedge from each surviving bad cycle and, if necessary, arbitrary further hyperedges to make exactly \(d\) deletions. Forests stay forests under deletion, and all surviving projections have degree at most two. A repeated triple would give a double edge in a projection, so the resulting hypergraph is simple. Retain the \(k\) original vertices in each part.

For a given unlabelled output, choosing the three vertex namings costs at most \((k!)^3\). There are at most \(M!\) assignments of the surviving edge positions together with ordered deletion slots, and at most \(k^{3d}\) ways to restore their triples. It follows that the output count is at least
\[
       \frac{(M!/2^b)^3}{2 (k!)^3 M!\, k^{3d}}.
\]
Stirling's estimate gives the stated exponent. The result counts abstract hypergraphs; applying it to pole rings requires a common cyclic order at each vertex giving all three plane embeddings and the specified full group. [Pole-ring conditions](pole-ring-permutation-actions.md)

## Rotation constraints of the axial completion

Take the three distinguished blocks \(a_0,b_0,d_0\). Include the three sets of axial rows \((a_i,b_0,d_0),(a_0,b_j,d_0),(a_0,b_0,d_h)\), abbreviated \(A_i,B_j,D_h\). With the central row \(O=(a_0,b_0,d_0)\) present, even one positive triple \((a_i,b_j,d_h)\) obstructs simultaneous plane rotations. Read cyclically after \(O\) and put \(x=[A_i<B_j]\) at \(d_0\), \(y=[B_j<D_h]\) at \(a_0\), \(z=[D_h<A_i]\) at \(b_0\). In the \(AB\) map the two parallel edges \(O,D_h\) form a Jordan curve. The \(A_i,B_j\) spokes lie on the same side because their positive endpoints are adjacent. The geometric rotations at the two hubs use opposite conventions, so the order bits satisfy \(y=1-z\). The \(AD\) and \(BD\) maps similarly give \(x=1-y\) and \(z=1-x\), which are inconsistent.

Without \(O\), contracting the central \(a_0,b_0\) edges in the polygon presentation leaves one generator \(t=d_0\). The axial rows give \(a_i=b_j=t^{-1}\), \(d_h=1\), and each positive triple gives \(t^2=1\). The abstract quotient is therefore cyclic of order two when at least one positive triple is present. For this axial completion only exponentially many of the degree-at-most-two hypergraphs above admit the three plane rotations. In the \(BD\) map the \(k\) parallel \(A_i\)-edges agree in cyclic order at both hubs, accounting for the opposite geometric rotation convention. The \(B_j\) and \(D_h\) orders agree in the other two maps in the same way. After naming each part by that shared circular order, the two lists at each hub can be interleaved in at most \(k^{O(1)}2^{2k}\) ways, including choices of starts and directions. In each projection the fixed axial edges form a connected plane graph reaching every named positive vertex. Record the at most two new edge ends at each such vertex in its old spoke corner. The remaining positive edges pair ends without crossings in the disk faces of the fixed graph. The product of the Catalan bounds over those faces is exponential in \(k\). Finally, given the \(AB\) and \(AD\) projections with names fixed, matching their incident edges at each \(a_i\) to recover the triples costs at most \(2^k\). This argument uses the specified axial rows.

