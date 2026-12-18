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
