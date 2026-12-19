# Tree folds for witnessed commutator registrations

Use right-action path products and \(n=2m+1\) sites. Let \(p\) be a full cycle, and let \(w\) have \(m\) transpositions, one fixed dart and a noncrossing diagram in this clock. Put \(s=pw\). For an arbitrary permutation \(r\) put
\[
                             Q=p^{-1}rpr^{-1}.
\]
Suppose \(c(wQ)=m+1\), with \(c\) counting cycles. This holds in particular when \(Q\) is full and \(w\) is noncrossing there, as in the [four-block mother](a-fixed-four-block-quotient-for-the-order-four-mother.md). A **witness** on a cycle of \(s\) is a dart \(v\) of that cycle with \(vr=v\) or \(vr=vw\).

**Theorem.** If every cycle of \(s\) has a witness, there are at most \(C^m\) such registrations \((p,w,r)\) up to simultaneous conjugacy, for an absolute \(C\) and \(m\ge1\). A prescribed numerical full \(p\) costs at most \(n\) further choices. The proof uses neither planarity of \((r,w)\) nor the nonabelian return test. In the binary criterion the witnesses ensure that every vector in \((I+R)\mathrm{Fix}(w)\) vanishes at one site of each \(s\)-cycle, so its intersection with \(\mathrm{Fix}(s)\) is zero.

## A quotient of an oriented tree

The graph with the cycles of \(s\) as vertices and the transpositions of \(w\) as edges is a tree: it is connected by \(p=sw\), and noncrossing gives \(m+1\) vertices. Mark exactly one witness on each vertex. Let \(W\) be these \(m+1\) darts and \(U\) the remaining \(m\). Select a subset \(S\) of the \(w\)-edges such that \(w_S\), the product of those transpositions, agrees with \(r\) on \(W\). When both ends of an edge are witnesses, injectivity of \(r\) forces both to stay or both to exchange. On edges with no marked end either choice is permitted. The fixed dart, when marked, is fixed by \(r\). Thus
\[
                        r=\alpha w_S,\qquad \alpha|_W=1.
\]
Let \(k=c(\alpha|_U)\), including its singleton cycles. Write \(\bar S\) for the complementary edges. The permutation \(wQ=s^{-1}\alpha w_S s w_{\bar S}\alpha^{-1}\) is cyclically conjugate to the product of the four factors
\[
        A=\alpha,\qquad B=w_S,\qquad D=s w_{\bar S}s^{-1},
                     \qquad E=s\alpha^{-1}s^{-1}.                        \tag{1}
\]

On the dart set first put in the transpositions of \(B,D\). These \(m\) edges form a forest. Indeed they project bijectively onto the edges of the original tree of \(s\)-cycles, with the same incident original vertices since \(s^{-1}\) acts within each original vertex. A cycle would project to a nonempty closed trail using distinct tree edges.

Contract this forest. For every \(u\in U\) put a directed edge from the component of \(us^{-1}\) to that of \(u\). The resulting graph \(K\) is again a tree. Before contraction these \(m\) new arcs give a spanning path on the darts of each original vertex: they consist of all its successor arcs except the one ending at its witness. A vertex of one dart has the empty path. Together the paths and the first forest form a connected graph on \(2m+1\) dart sites with \(2m\) edges.

Now identify the heads of edges of \(K\) in the same cycle of \(\alpha|_U\), and separately identify their tails. Replace the edges of each such cycle by a single oriented edge with those ends. The resulting connected graph \(K'\) has \(k\) edges. Its vertices are exactly the joint orbits of the four factors (1): \(B,D\) gave the contracted forest, and \(A,E\) give the head and tail identifications. Write \(o\) for their number. In particular \(o\le k+1\).

## Equality and the decoding

For the four factors and the inverse of their product the transposition lengths add to
\[
                  2|\alpha|+|S|+|\bar S|+|wQ|=2(m-k)+2m .
\]
The usual permutation Euler formula is \(2o-2g=2n-\sum |P|\) for these five factors \(P\), where \(g\) is the sum of the genera of the components. One direct count makes a vertex per dart and a vertex per cycle of each of the five factors. Join each dart to its five cycles in the prescribed factor order, taking their given rotations at the cycle vertices. There are \(5n\) edges and \(n\) face walks since the product is the identity (one may reverse the factor order with the rotation convention). This is the displayed Euler formula. It gives \(o-g=k+1\). Consequently \(K'\) is a tree and each component has a planar rotation.

Record each rooted planar component with its five colours, retaining which \(A\)-cycle vertices represent cycles on \(U\), and which \(E\)-cycle vertices represent their shifted inverse cycles on \(Us^{-1}\). Mark singleton cycles as well. These maps cost at most \(C_1^m\) possibilities in total. For example use a rooted plane spanning tree, the positions of remaining edge ends along its contour, and their noncrossing pairing; component sizes and the colour marks cost at most another exponential factor.

Each edge of \(K'\) matches one marked \(A\)-cycle at its head to one marked \(E\)-cycle at its tail. To assemble the maps, record the rooted ordered tree \(K'\). Mark the incident edge to the parent at each nonroot component and order the child incidences by a fixed traversal of that component's rooted map. This specifies the attachment without any permutation of the children. The total number of parent marks and tree choices is at most \(C_2^m\), since the sum of local sizes is \(O(m)\). A cycle of length \(l\) has at most \(l\) alignments with its shifted inverse: choosing the image of one dart determines the correspondence by the two opposite orders. The product of these costs is at most \(2^m\).

The alignments give the actual map \(u\mapsto us^{-1}\) on every \(u\in U\). Its partial orbits are paths ending at the complementary \(W\)-darts. Since every \(s\)-cycle has exactly one such dart, \(s^{-1}\) must close each path at its own beginning, fixing an isolated \(W\)-dart. This determines \(s\). The recorded factors give
\[
             w=B(s^{-1}Ds),\qquad r=AB,\qquad p=sw.
\]
This reconstruction includes the cases of a doubly marked matching edge, an unmarked matching edge, and a fixed dart outside \(W\). Thus it bounds the unmarked inventory as claimed.

## Missing witnesses

If \(t\) of the \(s\)-cycles lack a witness, the inventory is at most
\[
                          C_3^m(4t-1)!! ,
\]
using one for \(t=0\). In particular it is exponential for \(t=O(m/\log m)\).

Mark one witness on every other cycle. Now \(|U|=m+t\). The arcs from \(us^{-1}\) to \(u\) include the entire cycle at each unmarked original vertex and still connect all its darts. Thus \(K\) is connected with \(m+1\) vertices and \(m+t\) edges. The four-factor Euler calculation now reads
\[
                   o-g=k+1-t,\qquad b_1(K')+g=t .
\]
The cycles of \(s^{-1}\) entirely contained in \(U\) are recorded in full by the partial permutation; the remaining paths each close at their single marked dart as before.

For clarity, a collection of rooted component maps with \(O(m)\) edges and total genus \(g\) costs at most \(C_4^m(4g-1)!!\). In a connected component contract a plane spanning tree, retaining the attachment positions in its contour. Choose a complementary dual spanning tree on the faces using edges outside the first tree: the dual of the non-tree edges is connected since a nonempty cut of faces supported in the tree would give a nonempty cycle there. Deleting the dual-tree edges merges the faces to one. Exactly \(2g_j\) remaining chords record the handles of this component of genus \(g_j\), by Euler's equality. Mark their endpoints by a bitmap and give their pairing. Reattaching the dual-tree edges splits the one face every time, so their pairing in its known contour is noncrossing. This gives the claimed bound upon multiplying over components. Similarly, store a rooted spanning tree of \(K'\), mark its non-tree incidences at the component maps, and pair those \(2(t-g)\) marked ports. The cyclic offsets over all glued edges still cost at most \(2^{m+t}\). The two arbitrary pairings together cost at most \((4t-1)!!\), proving the estimate.

[Four-factor, tree and dart-reconstruction checks](verify_witnessed_commutator_tree_folds.py)
