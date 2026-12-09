# Permutation graphs of linking parities capture sphere triangulation growth

Let \(S(N)\) count unlabelled generalized triangulations of \(S^3\) with at most \(N\) tetrahedra. For any link made of edges in such a sphere, join two component vertices exactly when their linking number is odd. Let \(P(N)\) count the distinct **permutation graphs** arising this way. Forget orientations, component names, knot types, involutions and permutation representations. For absolute constants \(C,c\),
\[
 S(N)\le \exp(cN)P(CN),\qquad P(N)\le 2^{6N}S(N).
\]

In a \(t\)-tetrahedron sphere, an Euler circuit of the quartic dual pairs its two visits to each tetrahedron. Identifying the matched sites recovers the dual, loops and multiple edges included. At most \(24^t6^{2t}\) face tables give one numbered involution. Omitting a gap from the circuit and drilling its interval neighbourhood gives a tangle ball with the matching in circuit order. Doubling each private chord and separating its directed ends gives this involution on two ordered banks of \(2t\) sites each in a ball of size \(O(t)\). The construction of the two-bank port, and opening it along its product strand, include the ambient mesh. No expansion hypothesis on the input dual is needed. [Euler construction](../edge-partition-forest-routing.md#chord-diagrams-already-capture-all-sphere-tables) · [Two-bank port](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port) · [Ball comparison](expanding-single-cycle-permutation-ports-for-sphere-counts.md#consequence-for-the-sphere-count)

For a two-bank permutation of length \(n\), insert \(n-1\) anchors and one selector. In the two linearly read orders place
\[
 s,d_1,a_1,d_2,a_2,\ldots,d_{n-1},a_{n-1},d_n,\qquad
 a_1,\ldots,a_{n-1},s,d_{\pi(1)},\ldots,d_{\pi(n)} .
\]
Read the two banks in opposite boundary directions. All anchors fit on one disk page in the complementary ball. The selector fits on another. Triangulate their polygons separately and cone between pages. Together with the rim collar the total cost is \(O(t+n)\). Take the double cover branched over their common boundary circle, an unknot. Each arc lifts to one knot. Odd linking of two lifts detects alternation of endpoints, so the resulting parity graph is the permutation graph of the two extended orders. A candidate selector determines its anchors as its neighbours. Datum \(d_i\) has exactly \(n-i\) anchor neighbours, recovering the first order. Edges on data recover the second. There are at most \(2n\) candidate selectors per unlabelled graph. The data lifts can be knotted. [Guard mesh and parity proof](selector-guards-for-unlabelled-permutation-parity-links.md)

Consequently an output of size \(O(t)\) accounts for at most \(4t\,24^t6^{2t}\) input tables of size \(t\). Summing proves the first inequality. For the second, a sphere of size at most \(N\) has at most \(6N\) edges. Each edge subset that is a link gives one graph.

Every permutation has a two-bank tangle with \(O(n\log(n+1))\) tetrahedra by recursive stable partition. Hence \(n!/(2n)\) graph types on \(2n\) components are attainable within that budget. A sufficiently numerous family of cheaper links with those graphs would settle the lower bound, even if their entire link types differ from the branched-cover models.
