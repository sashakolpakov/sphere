# Two spanning trees and the factorial term in the square return group

Work with the [two-grade section of the flag mother](two-planar-schreier-pairs-with-one-square-relation.md). Put $U=XSX^{-1}$ and $V=Y^{-1}XY$. The defining relation gives two cyclic splittings of the same free group of rank three:
$$
 P=XR=UY,\qquad Q=SY=RV.
$$
For $P$, define a bipartite graph $B_P$. Its vertex sets are the orbits of $(X,R)$ and $(U,Y)$. An edge joins the two containing components for each cycle of $P$. Define $B_Q$ using $(S,Y),(R,V)$ and the cycles of $Q$. Both graphs are connected by transitivity. Write $t_P,t_Q$ for their cycle ranks.

**Necessary conditions.** If the filled stabilizer has finite abelianization, all four pairs are planar on each orbit and $t_P=t_Q$. If both original pairs are connected, both complementary pairs are connected and $c(P)=c(Q)$. For any action satisfying the four planar tests and the rank equality, the filled group has a balanced presentation on $t=t_P$ generators and $t$ return words. Any choice of a spanning tree in each graph works. In particular the four planar tests and $t=0$ suffice for triviality.

**Counting bound.** For fixed $d,t$, the number of eligible simultaneous conjugacy classes is at most $C^d t!$ for an absolute $C$, even if only finite abelianization is required. Thus unbounded logarithmic count per sheet needs a sequence with $t\log(1+t)/d$ unbounded in this model.

## Free-group computation

Take the presentation $\langle X,R,U,Y\mid XR=UY\rangle$, recovering $S=X^{-1}UX$. This is the amalgam of the two free pairs over their common infinite cyclic subgroup $\langle P\rangle$. Lifting to a point stabilizer gives vertex groups on the two orbit lists, joined along the individual $P$-cycles. This also follows by using separate copies of each sheet for the two pairs, identifying the circuits of the common word, and choosing an access tree. The analogous presentation for $Q$ uses $S,Y,R,V$, recovering $X=YVY^{-1}$.

First kill the four single-letter return families of $X,R,S,Y$. Switching to $U$ or $V$ in place of its conjugate preserves the full based normal closure. Now kill all $P$-returns. The edge groups disappear. The quotient is the free product of $F_{t_P}$ with one closed rotation-map group for each component of the two $P$-pairs. For a rotation pair $(a,b)$ on an orbit of size $m$, its three filled returns are those of $a,b,ab$. The ribbon permutations give $2g=2+m-c(a)-c(b)-c(ab)$. Tree and dual-tree reduction gives abelianization of rank $2g$ and trivial group if $g=0$. Write $g_P$ for the sum over both lists. Before adding $Q$, the abelianization therefore has rank $t_P+2g_P$.

Already after the four single letters are killed, the homology classes of the based $Q$-returns span rank at most $t_Q$. On each orbit of either $Q$-pair the sum of its incident $Q$-returns is zero in the abelianization. Each step of either rotation occurs once in the sum and the monochromatic circuits vanish. Both readings use $SY=RV$, with the same orientation and starting sheet. With opposite signs on the two shores these dependencies are the vertex rows of the incidence matrix of $B_Q$, of rank $|V(B_Q)|-1$. The inequality survives the additional $P$-relations. Finite final abelianization gives
$$
          t_P+2g_P\le t_Q,\qquad t_Q+2g_Q\le t_P
$$
by interchanging the two splittings. This proves planarity and equality. When the two original pairs are connected, subtract the Euler identities of $(U,Y)$ and $(S,Y)$ to get $c(P)-c(Q)=2(o(U,Y)-1)$. Comparing $(R,V)$ and $(X,R)$ gives $c(Q)-c(P)=2(o(R,V)-1)$. Both are zero.

For the balanced presentation collapse any spanning tree in $B_P$ and integrate each planar vertex chart. What remains before $Q$ is free on the $t_P$ cotree edges. Read one based $Q$-return for each edge outside a spanning tree of $B_Q$. At each planar $Q$-vertex the product of all its $Q$-boundary circuits, with suitable access paths and a common orientation, is one modulo the four single-letter returns. This identity follows by cutting its planar rotation diagram along a tree joining its boundary circuits; internal edge readings cancel in inverse pairs. At a leaf of the remaining tree this product kills the sole remaining incident return up to conjugacy. Pruning to the root kills every omitted return. This uses normal generation and applies even when the remaining group is nonabelian.

## Counting the identifications

Specify the two lists of connected planar $P$-pairs and attach their $P$-cycles in pairs of like length, with a cyclic phase for each attachment. These data determine $X,R,U,Y$ on a common set and hence $S$. To avoid a spurious ordering cost, first specify an ordered rooted spanning tree of $B_P$. List the corresponding rooted planar maps in preorder, giving their shores and positive sizes, with total size $2d$. The tree, sizes and rooted maps together have at most $C_1^d$ encodings. For the planar-map estimate one can cut at a spanning tree, encode its contour, mark the intervening half-edges and record their noncrossing pairing. Within each component mark its parent cycle and its set of child cycles. Rooted rotations order their cycles canonically; use that order for the tree children. This takes at most exponentially many marks in the total size. It records every tree attachment without labelling the components in advance.

Only $t$ cycles on each shore are still unmatched. Their assignments take at most $t!$ possibilities, or the product of the factorials of their multiplicities at each cycle length. All phases cost at most $\prod_{C\text{ cycle of }P}|C|\le 2^d$. This proves the bound, independently of the choice of the two trees.

The [verifier](verify_two_cyclic_return_splittings.py) computes the two presentations with independent spanning trees and compares them with the square presentation.
