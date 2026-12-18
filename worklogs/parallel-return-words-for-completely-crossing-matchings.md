# Parallel return words for completely crossing matchings

The simultaneous words in the [free matching table](a-free-matching-and-simultaneous-word-insertions-in-the-flag-mother.md) can generate the free group even when *every pair of the one-letter chords crosses*. For every \(n\), the completely crossing matching on \(2n\) numerical positions has a completion with at most \(2n+2\) inserted sites. More generally there is a cyclic-order rule below for using differences of neighboring generators. It uses two-letter relations to connect all generator values and a one-letter relation to kill their common value.

## Using the equality rows as bidirectional edges

Keep the notation \(T,V,C=T^{-1}VTV^{-1}\) after the private sites have been inserted. Make a vertex for each \(C\)-cycle. For an original letter \(h\), its two-site equality row \((X_h,Z_h)\) supplies an undirected edge. Traversing it in the forward direction means using the \(V\)-gap after \(X_h\). Its two endpoints are the positions immediately after \(VZ_h,VX_h\), and its word is the value of \(h\). Traversing it in the backward direction means using the gap after \(Z_h\): its endpoints are interchanged and its word is the inverse of \(h\). The cyclic order of positions on each \(C\)-cycle is the rotation of this graph.

There is a useful simultaneous rule for a connected planar ribbon subgraph \(H\) of these edges. Use both directions once on each selected edge. At each position there are now two marks: the incoming \(B\) mark followed by the outgoing \(A\) mark. Join each \(B\) to the preceding \(A\) among the selected marks on its vertex circle. All joins are disjoint local turns. The cycles of the associated insertion permutation are the oriented boundary walks of the ribbon subgraph. Omit one boundary walk by removing all its new sites; all remaining joins are still noncrossing. If \(H\) has rank \(n\), exactly \(n\) walks remain. They freely generate the fundamental group of the planar subgraph up to paths from a base vertex, so the normal closure of their evaluations contains the images of all closed walks in the subgraph. In the construction below the actual words are directly a basis, up to inversion and cyclic starting points. The total word length before omitting a walk is \(2|E(H)|\).

## A wheel calculation

Use \(D=B S^{-1}=B L B\). Before the private cuts, denote the two full return cycles by \(O,Q\), respectively containing the \(a_{y_i}\) and \(b_{x_i}\). Let \(J_i\) be the cycle containing \(a_{x_i},b_{y_i}\). The equality edges are as follows, with orientation from the first listed vertex to the second:
\[
\begin{array}{c|c|c}
 h&\text{endpoints}&\text{value}\\ \hline
 u_{x_i} &J_{D i},\,J_i&z_{D i}^{-1}z_i\\
 u_{y_i} &J_{D i},\,O&z_{D i}^{-1}\\
 v_{x_i} &J_i,\,Q&z_i^{-1}\\
 v_{y_i} &O,\,J_i&z_i .
\end{array}
\]
In fact \(VX_{u_j}=a_j,\ VX_{v_j}=b_j,\ VZ_h=g_{\rho^{-1}h}\). Applying the input four-cycles to these ends gives the table. The potentials \(z_i\) on \(J_i\) and \(1\) on the hubs give every value as initial potential inverse times terminal potential.

The \(J_i\) are joined in \(D\)-order around the rim. At \(O\) the two spokes to each \(J_i\) appear consecutively, first the end of \(u_{y_{D^{-1}i}}\), then the end of \(v_{y_i}\), in increasing \(D\)-order of \(i\). At \(Q\) the \(v_{x_i}\) spokes appear in reverse \(D\)-order. These orders follow directly from the block of the first full circuit in the free matching calculation and the second return \(b_{x_j}\mapsto b_{x_{SBj}}\), where \(SB=D^{-1}\). The order at \(J_i\), starting at \(a_{x_i}\), is the incoming rim edge, the two \(O\)-spokes in the opposite order, the outgoing rim edge, and the \(Q\)-spoke. For instance the gap predecessors \(g_{v_{y_{Bi}}},g_{u_{y_{SBi}}},g_{u_{x_{SBi}}}\) supply the last three appropriate ends in that circuit. The pre-cut equality graph is consequently the plane wheel with a hub on each side and a doubled spoke on the \(O\)-side.

A private cut for \(i\in I\) splices the rotation at \(J_{Bi}\) into \(O\) immediately after the two old spokes to \(J_i\). It cuts the \(J_{Bi}\)-rotation between its two \(O\)-spokes. Indeed the old positions used in the cut were \(g_{v_{x_{Bi}}}\) and \(X_{u_{y_i}}\). The former is the end at \(O\) of \(v_{y_i}\) and the latter is in the indicated sector of \(J_{Bi}\). Other rim vertices \(J_i\) for \(i\in I\) remain separate.

## Choosing the words

Choose a transversal \(I\) such that \(i\mapsto Bi\) preserves the circular order from \(I\) to \(B(I)\) in the \(D\)-list. Suppose also that some \(i_0\in I\) is in the circular gap of \(B(I)\) immediately preceding \(Bi_0\), allowing other \(I\)-sites in that gap. For each \(i\in I\) the single edge \(v_{x_{Bi}}\) now gives a path from \(O\) to \(Q\), of value \(z_i\). In addition take the two-edge path \(v_{y_{i_0}},v_{x_{i_0}}\) from \(O\) through \(J_{i_0}\) to \(Q\). Its value is \(z_{i_0}z_{i_0}^{-1}=1\). All \(n+1\) paths are internally disjoint. The \(O\)-order of the direct paths is the \(D\)-order on \(I\); the two-edge path is inserted immediately before the direct path for \(i_0\). At \(Q\) the direct paths have reverse \(D\)-order on \(B(I)\). The gap hypothesis inserts the extra path in the corresponding position in this reversed order. Hence this parallel-path ribbon graph is planar.

Use the boundary rule. The path values in order are \(1,z_{i_0},z_{i_1},\ldots,z_{i_{n-1}}\) after a cyclic shift. Each boundary compares two successive values, with the comparison reversed if the other orientation is taken. Omit either end comparison to \(1\). The \(n\) surviving words impose a path of differences and one root value, so their normal closure is \(F_n\). Before omission there are \(2(n+2)\) inserted sites and the omitted walk uses at least two. The resulting sphere uses at most \(30(39n+2)\) tetrahedra and retains the unmarked matching with the inverse from the original flag table.

For the completely crossing matching take \(B=L^n,\ D=L\), and let \(I\) be the first half of the circular order after any origin. The matched half has the same order, and its preceding gap contains the first site of \(I\). This proves the claim at arbitrary size. The order-preserving criterion by itself has only exponential inventory: once \(I\) and the two circular starts are supplied in the numerical \(L\)-order, the two banks must match in cyclic order. Indeed passing between \(D\)-order and \(L\)-order simply interchanges \(I\) and \(B(I)\) under \(B\).
