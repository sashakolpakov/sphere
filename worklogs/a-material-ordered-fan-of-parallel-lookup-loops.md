# An ordered family of lookup loops on two fixed edge directions

For each integer \(k\ge1\) there is a triangulation of \(S^3\) with exactly \(4k+5\) tetrahedra, a vertex \(q\), two distinct true edges \(\alpha,\beta\) from \(q\) to a second vertex \(X\), and \(k\) distinct true loop edges \(E_j\) at \(X\). Each \(E_j\) is opposite \(q\) in a triangular face with sides \(\alpha,\beta,E_j\). In the link of \(q\), choosing any one of these \(k\) faces therefore goes between precisely the same two directions. The loops have a linear order up to reversal, recoverable from incidences with \(k-1\) material vertices and two unordered sets of finite-colour marks.

## Construction

Begin with the boundary of a 4-simplex. Choose four different vertices \(q,g,h,X\). Perform a 0-to-2 move about \(qX\) between the faces \(qgX\) and \(qhX\). The two copies of \(qgX\) use the same true \(qg\) and different daughters \(\alpha,\beta\) of \(qX\).

Now perform a 0-to-2 move about \(qg\) between these two faces. Its fresh degree-two edge is a genuine loop at \(X\). Each new tetrahedron has corners \(q,g,X,X\). The face opposite \(g\) uses the new loop and the two rails \(\alpha,\beta\). The face between the two tetrahedra at \(qXX\) gives the required step in the link of \(q\). On either daughter of \(qg\), the two faces \(qgX\) again use \(\alpha\) and \(\beta\). Repeat on a daughter until there are \(k\) loops. The moves preserve the old loop edges and the original two rails.

Make a graph whose vertices are the daughters of the original \(qg\). Each new loop gives an edge between the two daughters opposite it in its two tetrahedra. This graph is a path. Indeed the first operation gives a single edge. An end daughter lies on the outside of one pillow, so splitting it extends the path. An interior daughter has degree two in the triangulation, with one tetrahedron from each neighbouring pillow. The two chosen \(qgX\) faces separate those tetrahedra in its edge link. Splitting it inserts one edge in the path with the two old neighbours on opposite sides. This also proves by induction that every interior daughter has degree two.

Stellarly subdivide the \(k-1\) interior daughters at distinct material vertices \(P_i\). Subdivision adds two tetrahedra per daughter. It preserves each \(E_j\) and its \(qXX\) face. Each ancestral tetrahedron at a subdivided daughter now contributes a triangle \(P_iXX\) with the same true loop opposite \(P_i\). Thus \(P_i\) occurs on the links of the two neighbouring loops. Only their two ancestral tetrahedra contained that daughter, so no other loop has this occurrence. The size is

\[
5+2+2k+2(k-1)=4k+5.
\]

## Decoding the order

Mark the loop edges with one colour and the midpoint vertices with another. Join a marked loop to a marked midpoint whenever the midpoint occurs in its edge link. This bipartite graph is the subdivided path on the \(k\) letters. Either end determines a reading direction. For later operations one can instead mark the original incidences individually, with a local flag for the loop and the opposite midpoint in each intended triangle \(P_iXX\). The same decoder works provided these flags persist, the loop edges remain distinct, and the two occurrences of each \(P_i\) remain the same material vertex, distinct for different \(i\). It does not require the same true \(XP_i\) edge at the two occurrences.

Flags of finitely many fixed types cost at most \(\exp(O(N))\) choices in an \(N\)-tetrahedron output. This is sufficient for a one-use alphabet. For example, if a construction could print a positive fraction \(\delta k\) of an arbitrary permutation in size \(O(k)\), with both the data order and this alphabet order recoverable under such flags, the number of sphere triangulations up to that size would be at least \((k)_{\lfloor\delta k\rfloor}\exp(-O(k))\). Its logarithm would be \(\Omega(k\log k)\). The fan gives the initial simultaneous access. Repeated printing with the required cost and recoverability remains a separate condition.

## When a vertex link already contains the readout

Suppose each numbered data occurrence can be read in the planar link of \(X\), and its assigned letter can be read there after naming the two endpoint directions of each of the \(k\) loops. A sphere with \(N\) tetrahedra contributes at most \(4N\) triangles to this link. There are \(\exp(O(N))\) rooted plane triangulations of that size, also allowing parallel edges and finite colours. For instance, mark a spanning tree of the embedded one-skeleton. Its rooted plane shape has exponentially many possibilities. Cut open along it, distribute the ends of all remaining edges among its corners, and join the ends by noncrossing arcs in a disk. Both the distribution and the noncrossing pairing have exponentially many possibilities. Naming the \(2k\) directions costs at most \((O(N))^{2k}\). Under this hypothesis the number of distinct readings is bounded by

\[
\exp\bigl(O(N)+O(k\log(N+1))\bigr).
\]

In particular, taking arbitrarily long words on each fixed alphabet cannot give unbounded exponential rates through this readout. The two material occurrences of a midpoint in the path decoder may survive even when their angular directions separate. To exploit that distinction for a one-use alphabet, the output must still distinguish the printed letters and data positions after those separations.

The [native verifier](verify_parallel_lookup_fan.py) constructs the fan, checks its sphere type, counts its tetrahedra, verifies every letter uses the same two true rails, and recovers its order after randomly relabelling both tetrahedra and corners.
