# Compressing all opposite branches to one Schreier hub

Consider the [four positive return systems](free-words-on-a-folded-mother-group-comparison-tree.md) for the three-involution mother, with physical tree rotations \(S,U\) and arbitrary registration \(C\). Suppose \(S\) is a cycle \(s\) on \(I\) and fixes every other site. A single marked site can serve as \(I\) when \(S=1\). The opposite shore \(U\) can have any number of nontrivial cycles. In a physical tree each of those cycles (including the singletons) meets \(I\) exactly once: two incidences with the black hub give a cycle and zero would isolate a separate component.

For a permutation restricted to \(I\), take its first return. Put
\[
    R=C|_I,\qquad \alpha=(CU^{-1})|_I,\qquad
    k=o(R,\alpha),\qquad w=o(C,U),
\]
where \(o\) counts joint orbits. Passing the original planar marginal gate \(r=g\) is necessary. At that gate **the full filled stabilizer is trivial exactly when \(k=w\) and \(\alpha\) is an oriented noncrossing partition of the hub circle \(s\)**. In particular the number of successful degree-\(n\) charts up to simultaneous relabelling, even with the physical tree chosen adaptively, is \(\exp(O(n))\). This includes the [two adjacent hubs](multiple-ports-on-a-folded-double-star.md) and allows opposite branches to be paired or interleaved by arbitrary cycles of \(C\).

## First returns on the hub

In the folded graph one black vertex contains every block (cycle of \(C\)) meeting \(I\). Every other black vertex is a leaf, since \(S\) fixes its entire block. Every white component contains a hub slot. Gauge all leaf edges to 1, and gauge one block incident to the hub in each white component to 1. These edges form a spanning tree. Thus the remaining generators are exactly names \(z_a\) for blocks \(a\) of \(R\) except for one name set to 1 per white component.

Write \(A=CU^{-1}\). The mixed successor is \(S^{-1}A\), and its step at \(x\) reads \(z_{[x]}z_{[Ax]}^{-1}\) in block names, since \([Ax]=[U^{-1}x]\). Until the next \(A\)-landing in \(I\), adjacent terms cancel. A mixed orbit confined outside \(I\) therefore contributes nothing. The exact compressed rows are
\[
       W(s^{-1}\alpha;g),\qquad g_i=z_{[i]}z_{[\alpha i]}^{-1}.
\]
Within each joint orbit of \(R,\alpha\) choose a reference block. Write every block name as its relative name times the reference name on the right. These reference factors cancel in every \(g_i\). There are \(k-w\) unfixed references, all free.

The white marginal is the planar bipartite rotation map with rotations \(C^{-1},A\). Indeed its quotient face count is \(c(U)\), and Euler's equality is exactly the white marginal gate. Here the product of the two vertex rotations traces faces, with \(AC^{-1}=CU^{-1}C^{-1}\). Keep just its edges in \(I\), dropping isolated vertices. The inherited rotations are \(R^{-1},\alpha\), so each of their \(k\) components is a planar map. Replace each \(\alpha\)-vertex by its cyclic polygon, with directed edge \(i\) going from the adjacent block \([i]\) to \([\alpha i]\). This gives a planar cellular graph on block vertices. Its polygon faces follow \(\alpha\); the complementary faces follow \(R^{-1}\alpha\), traversed with the opposite orientation if the polygon boundaries are oriented positively. One can also trace this directly: follow the \(\alpha\)-edge out of \(i\), then rotate to \(R^{-1}\alpha i\) at its terminal block. Filling these faces yields a sphere in each component. Therefore the edge differences \(g_i\) have exactly the integrating relations \(W(\alpha;g),W(R^{-1}\alpha;g)\). Explicitly, fix one reference per component, integrate along a spanning tree of this planar graph, and use the facial relations to prove independence of the chosen path. This recovers all relative block names. The result is the exact decomposition
\[
  G\cong F_{k-w} *
   \langle g_i\mid W(\alpha;g), W(R^{-1}\alpha;g),W(s^{-1}\alpha;g)\rangle. \tag{1}
\]

## The planarity test and decoding

Black marginal planarity gives \(c(R)+c(s^{-1}R)=|I|+1\). To see this, remove the components avoiding \(I\) and the singleton \(S\)-leaves off \(I\) from the hub component. The remaining map has one \(s\)-vertex. Thus \(R\) is noncrossing in the \(s\)-order. In the second factor of (1), apply the first-three-systems theorem with full clock \(T'=s^{-1}\), comparison \(S'=R^{-1}\), and registration permutation \(P'=\alpha\). The required comparison-tree equality follows from the displayed black marginal equality (\(sR^{-1}\) and \(s^{-1}R\) have identical cycle counts). Its genus parameter is \(2g'=|I|+1-c(\alpha)-c(s^{-1}\alpha)\). Its binary abelian rank is \(2g'-r'\) with \(0\le r'\le g'\). Hence triviality forces \(g'=0\); conversely at \(g'=0\) the theorem identifies the first-three group with \(F_{r'}=1\). Geodesic equality \(g'=0\) is exactly that \(\alpha\) is noncrossing with its cycles oriented by \(s\): reverse a minimal transposition word for \(s\) to split its cycles into cyclic intervals. This proves the test. A nonzero binary abelianization already detects every failure in this family.

For the inventory, root and write the \(s\)-order, then specify \(R,\alpha\) on it by their two noncrossing partitions in at most \(4^{2|I|}\) ways. The restricted white maps, their component sets, and their marked edge names are now known. In each such component the smallest numbered hub slot is a common root. As \(k=w\), restore exactly one connected rooted white map per component with a bit on every edge recording whether it belongs to \(I\). Reading the retained rooted connected map identifies all marked slots uniquely: the rotations generate a transitive action, so a rooted isomorphism is unique. Full rooted planar maps with \(m\) edges have \(\exp(O(m))\) possible codes. For example cut along a spanning tree, encode its rooted plane shape and the positions of the other half-edges in its corners, then encode their noncrossing matching. The single-vertex case needs only the last two entries. The sum of component sizes is \(n\); their ordered compositions and bit strings cost \(\exp(O(n))\). The restored rotations recover \(C\) and \(A\), hence \(U=A^{-1}C\). The rooted hub recovers \(S\); choosing a starting point of the full numerical tree contour costs at most \(n\). This proves the claimed bound.

[Direct mod-two comparisons with the four-system presentation](verify_one_sided_schreier_hub_compression.py)

## A bound in the number of moving black cycles

Let \(a\ge1\) count the nonsingleton cycles of \(S\), set \(I=\operatorname{supp}(S)\), and write \(s=S|_I\), \(d=|I|\). Keep \(R,\alpha,k,w\) as above. The number of successful registrations on all rooted physical trees with \(n\) sites and this cycle count is at most
\[
                          \exp(O(n))\,n^{O(a)}. \tag{2}
\]
In particular \(a=O(n/\log n)\) still gives an exponential inventory. The case \(S=1\) is included in the one-hub theorem.

Every physical white vertex meets \(I\), since a vertex incident only to singleton black vertices would constitute a separate component. After deleting the black leaves from \(C\)-cycles avoiding \(I\), the connected folded graph has \(b=o(R,s)\le a\) black vertices and \(w\) white vertices. The only black transitions outside \(I\) are steps around a \(C\)-cycle. The telescoping and planar integration on \(I\) still apply. If \(Q\) is the three-positive-system factor in (1) and \(d_2\) denotes binary abelian rank, then
\[
                         d_2(G)+b+w-1=d_2(Q)+k. \tag{3}
\]
Indeed start with every surviving block label independent. Gauge a spanning tree of the folded graph: the ungauged presentation is \(G*F_{b+w-1}\), since its rows are closed walks. Explicitly write an oriented edge label as its black vertex path value times the gauged edge times the inverse white vertex path value. These values along the tree give an invertible generator change with one fixed vertex value; on every closed walk they cancel up to conjugacy. Alternatively, choose one block reference in each \(\langle R,\alpha\rangle\)-orbit as in (1), obtaining \(Q*F_k\). This proves (3) and \(0\le k-w\le b-1\) at success.

The black planar maps restricted to \(I\) have rotations \(R^{-1},H\) with \(H=Rs^{-1}\). They are obtained by removing isolated components from blocks off \(I\) and deleting the other off-\(I\) sites, which have singleton \(S\)-cycles. Equivalently they are the hub-containing marginal maps with the fixed \(S\) leaves contracted away before passing to the block/face incidence. Their total number of faces is \(a\). Retain a spanning tree in each component. For each complementary edge, split it off as a singleton at its \(H\)-vertex by one transposition. The chosen tree keeps its component connected. There are \(a-b\) such edges by Euler's equality. Merge \(H\)-vertices of successive components using another \(b-1\) transpositions. This gives one tree with rotations \(R^{-1},H'\), so \(s'=H'^{-1}R\) is full, differs from \(s\) by at most \(a-1\) transpositions, and \(R\) is noncrossing on \(s'\).

Each transposition from \(s\) to \(s'\) splits or merges two cycles in the third positive system. Its binary row rank changes by at most one since the merged row is the sum of the two split rows. At success (3) bounds the binary rank of the modified quotient by \(a+b-2\). The complementary first-three-systems theorem, with \(s'\) replacing \(s\) in the one-hub calculation, gives
\[
                 (d+1-c(\alpha)-c(s'^{-1}\alpha))/2\le a+b-2.
\]
On the rooted \(s'\)-circle record \(R\) as a noncrossing partition, and \(s\) by at most \(a-1\) swaps. To specify \(\alpha\), its bipartite map with rotations \((\alpha^{-1},s'^{-1}\alpha)\) has one face and at most \(2(a+b-2)\) edges outside a spanning tree. Encode a rooted spanning tree, the ordered positions of the extra half-edges in its corners, and their pairing. This costs \(\exp(O(d))d^{O(a)}\). Its contour determines the physical edge names up to one origin.

Finally the \(k\) known components of the restricted white map lie in \(w\) full maps. Specify their partition using \(k-w\) merges, costing at most \(d^{2(k-w)}\). Root each full map at its least marked slot and record its rooted plane map with the retained edge subset. To identify the other restricted components, choose one dart in that full map for the least label of each such component, at cost \(n^{k-w}\) in total. The connected restricted rotations then determine all other names. This proves (2).

One may take the smaller active-cycle count of the two shores in (2). Write the four native permutations as \(AP\) for \(A\in\{1,T,S,TS^{-1}\}\). Invert each relator and invert all generator names, thereby reversing its cycle permutation, then relabel sites by \(P\). This produces \(A^{-1}P^{-1}\). The transformed input has \(T'=T^{-1}, S'=ST^{-1}, P'=P^{-1}\) and fourth factor \(T'S'^{-1}=S^{-1}\). Its black rotation \(S'\) is conjugate to \(U=T^{-1}S\); its white rotation \(T'^{-1}S'\) is conjugate to \(S\). This is an involutive bijection and preserves the quotient group. [Checks of the compressed ranks and the limiting contour genus](verify_active_hub_rank.py)
