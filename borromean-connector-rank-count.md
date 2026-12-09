# The rank lost by folding the two ends of a port

Fix the four-point sphere in the order-four Borromean orbifold, or in a fixed \(B_{r,s,4}\). Count degree-\(n\) connected covers with a distinguished sheet, equivalently actual index-\(n\) subgroups. Let \(Y\) denote the underlying manifold. The following estimate allows arbitrary splitting genus and arbitrary numbers of essential ports at a page. It uses the cut, ribbon surfaces and port graphs from the [genus-two proof](borromean-genus-two-cut-count.md).

In each connected half \(Z\) an attaching annulus is double if both of its boundary ends are essential in the splitting surfaces and mixed if exactly one is essential. A large page has at least three double ports. Cut every annulus except the double ports of nonlarge pages. For every boundary surface with essential cut circles, form its dual graph \(B_\Sigma\) on the core horizontal patches, with an edge for every essential cut circle. Put \(e_\Sigma=|E(B_\Sigma)|\) and \(q_\Sigma=\beta_1(B_\Sigma)\). Count the two sides of a splitting surface separately.

The vertices of a graph \(P\) are these nonempty boundary graphs. Each large page contributes an edge joining the boundary graphs containing its two horizontal ends. All end occurrences are retained, allowing loops and parallel edges. On the solid-torus side form the connector graph \(K\): its vertices are the core patches at ends of cut double ports and its edges join the two ends of each such port there. Send a patch to its boundary surface and an edge to the edge of \(P\) for the large page on the other side of that annulus. Choose orientations consistently by the interval coordinate of that large page. For each component \(P_i\), put
\[
 a_i=|E(P_i)|,\qquad
 r_i=\operatorname{rank}_{\mathbb Q}\operatorname{im}
 \big(H_1(K|_{P_i})\longrightarrow H_1(P_i)\big).
\]
Write \(l_F\) for the degree of an individual product page and define
\[
 E=\sum_F 2g(F)\log(l_F+1)
   +\sum_\Sigma q_\Sigma\log(e_\Sigma+1)
   +\sum_i r_i\log(a_i+1).
\]
For every field \(k\) the number with \(E\le E_0\) and \(b_1(Y;k)\le b\) is at most \(e^{Cn+E_0}(n+1)^b\). More generally
\[
 \sum_{[U:H]=n} e^{-E(H)} Q^{-b_1(Y_H;k)}\le e^{C'n},
 \qquad Q\ge n .
\]
In particular, if individual page genera and boundary-graph ranks are bounded and the connector images have bounded rank per component, sphere and rational-homology-sphere covers have exponential counts. Forest connector graphs have zero image regardless of the complexity of the large-page pairing graph. The theorem also recovers the earlier componentwise genus-two bound: then every \(P_i\) has maximum degree two, hence \(r_i\le1\).

## An exact comparison on first homology

Start from the disjoint union of the \(B_\Sigma\) in one component \(P_i\). Add an edge between the two horizontal vertices of every large page. For each cut double port, with its two ends at the corresponding horizontal vertices, add an edge between the two far-side patches and a square. The four sides of that square are the added large-page edge, the two boundary-graph edges of the port, and its added far-side connector edge. Use the attaching word of the square even when its far vertices coincide. Call the resulting CW complex \(X_i\). Each connector edge occurs in exactly its own square once, so deleting this edge and square preserves homotopy type, or equivalently eliminates that generator from the cellular groupoid presentation. Deleting all such pairs leaves the disjoint boundary graphs joined by the large-page edges. Contracting each boundary graph to a point gives \(P_i\). Consequently
\[
 H_1(X_i;\mathbb Q)\, /\, \sum_\Sigma\operatorname{im}H_1(B_\Sigma;\mathbb Q)
 \simeq H_1(P_i;\mathbb Q).
\]
The comparison sends the far-side connectors to the corresponding oriented edges of \(P_i\), as follows by traversing their squares.

Alternatively collapse each connected component of the far-side connector graph and each separate large-page edge to a point. The former components are mutually disjoint, and disjoint from the large-page edges. Each large edge joins two distinct horizontal occurrences. Collapsing a connected subcomplex preserves surjectivity on first homology and kills exactly the image of its first homology, by the long exact sequence of the pair. After these collapses each square becomes a bigon between the two boundary-graph edges of its double port. Each of these edges belongs only to this bigon, so eliminating one side and the bigon gives the connected graph \(J_i\) of the genus-two proof. It has one edge per relevant mixed or cut double annulus. Let \(j_i=\beta_1(J_i)\), \(p_i=\beta_1(P_i)\), and let \(w_i\) be the dimension of the span of the images of the original boundary graphs in \(H_1(J_i;\mathbb Q)\). Taking the quotient by both subspaces in \(H_1(X_i;\mathbb Q)\) gives the exact identity
\[
                      j_i-w_i=p_i-r_i .
\]
The image of the connector cycles measures the rank loss exactly.

## Joint boundary restrictions

Write \(D_Z\) for the graph of cut components, \(d_Z=\beta_1(D_Z)\), and \(u_C\) for the rational first Betti number of each capped ribbon surface. The selected character space in \(H^1(Z;\mathbb Q)\) has dimension \(d_Z+\sum_Cu_C\). Each of its characters vanishes on the vertex spaces of the auxiliary graph of spaces over \(\bigsqcup_i J_i\). On a large product its restriction is zero by choice. At a solid-side vertex, the complete connected union of the horizontal patches and the intervening cut-double port annuli maps into a single boundary component of the ribbon surface, hence its capped characters vanish there. Mixed edges use the collar of their essential cuff and double edges use the collar of their whole annulus. These statements, proved in the [joint restriction argument](borromean-genus-two-cut-count.md#joint-restriction-to-the-splitting-surfaces), use only the definitions of the cut and of the ribbon projection.

For a boundary component, its core patches with the essential cut collars carry its entire first homology. Composing their maps into this auxiliary space with the projection to \(\bigsqcup_i J_i\) gives exactly the collapse of the boundary patches to the vertices of \(B_\Sigma\), followed by the edge map \(B_\Sigma\to J_i\). On a double port this sends either copy to the single double edge. Thus the joint restriction of the selected characters has rank at most \(\sum_i w_i\). A boundary with no essential cut circles has zero restriction. For the cycle rank \(\beta\) of the global graph of halves, Mayer–Vietoris and the identity above now give
\[
 A:=\beta+\sum_Z\left[d_Z-\sum_{i\subset Z}j_i+
                \sum_{i\subset Z}(p_i-r_i)+\sum_{C\subset Z}u_C\right]
 \le b_1(Y;\mathbb Q)\le b_1(Y;k).
\]
Every displayed graph-rank contribution is nonnegative when the local assembly term is grouped as \(d_Z-\sum_i j_i\). This follows by replacing all \(J_i\)'s by incidence stars, which gives a connected graph of this rank.

## Recording the boundary and page pairings

Encode the ordered-port graph \(B_\Sigma\) at cost \(e^{O(e_\Sigma)}(e_\Sigma+1)^{q_\Sigma}\) by a rooted plane spanning tree and the remaining pairings. Mark the large horizontal patches and the essential cuffs of each type. Give each connected page cover one fixed representative with one order of its boundary circles, shared by its two horizontal copies. At a large horizontal vertex use the induced order of its essential cuffs in the boundary graph record. The set of double positions at each end is marked. The order on the double cuffs is the same on both ends, so matching the two marked sublists in order gives their duplicated edges. The page model has the full list on both ends; selecting the subset essential at each end costs at most four choices per port. When the model is attached to a recorded large-page pair, its chosen two ordered sublists determine the correspondence on essential cuffs. The unrecorded inessential ends already belong to the corresponding labelled port of that same model. An exchange of the two ends costs a single bit if needed. This works for unbounded page degree.

At a vertex of \(P_i\), the recorded representative of \(B_\Sigma\) supplies a definite ordered list of large horizontal patches. Encode the pairing graph on those ports by a rooted plane spanning tree, specifying the parent port and a subset of child ports at each vertex. Each child list is read in induced order. Only the \(p_i\) residual pairings cost a power. The total cost here is \(e^{O(a_i+|V(P_i)|)}(a_i+1)^{p_i}\), *in addition* to the boundary-graph records at the vertices. In particular the large-page pairing graph may contain arbitrary cycles. The folded diagram then determines the \(J_i\)'s. The matching of each connected solid-side patch-and-port record at a new node to a component record costs at most one starting patch choice, since fixed local cuff orders propagate along the connectors. Across all matches the number of choices is exponential in the total size.

The remaining decoder is the connected assembly by incidence stars and then the original splitting surfaces. The local assembly costs the power \(d_Z-\sum_i j_i\), and global assembly costs \(\beta\); each annular and each surface-cover isomorphism costs at most the degree of that port. Page maps themselves cost \(e^{O(l_F)}(l_F+1)^{2g(F)}\). Ribbon components contribute the remaining powers \(u_C\). These statements follow from the [genus-two decoder](borromean-genus-two-cut-count.md#counting-the-covers); its only uses of individual genus were the three kinds of local records now charged explicitly. All degree and occurrence totals are linear in \(n\). Pointing a sheet, choosing orientations and recording all size and rank strata therefore cost \(e^{O(n)}\).

Since \(0\le r_i\le p_i\) and \(a_i=O(n)\), each pairing factor is bounded by \(e^{O(p_i)}(n+1)^{p_i-r_i}(a_i+1)^{r_i}\). For each stratum the full code count is at most \(e^{Cn+E}(n+1)^A\). The inequality for \(A\) proves the cutoff. For the reciprocal sum, use the same bound with \(Q^{-A}\) on each stratum and \(((n+1)/Q)^A\le (1+1/n)^{O(n)}\).

For a rational homology sphere the inequality forces \(p_i=r_i\) for every component. Thus its connector maps span the entire rational cycle space of every large-page pairing graph. In the connector-forest sector this forces the pairing graphs themselves to be forests. The general equality gives no upper bound on their common rank.
