# Two edge-registered trees in the commutator mother

The [many-generator factorization](splitting-a-commutator-return-in-the-five-generator-mother.md#a-factorial-fibre-when-the-mother-rank-can-grow) has a factorial substock with a *fixed* first transposition tree of maximum degree two. Take the edges of one path on \(m\) vertices. List its odd-position edges in any order, then its even-position edges in a fixed order. The odd-position transpositions commute. The complete product is always the same full cycle, since each new edge joins distinct components of the previously used forest. Conjugate once to the required full cycle. Coupling this first list to the star on the other orbit retains at least \(\lfloor m/2\rfloor! /2\) records after the path symmetry. The second-bank star leaf at a given position recovers which odd edge it was paired with.

Here is an exact test when each pair of transpositions is instead registered by **one four-cycle of a fixed-rank mother**. It identifies the extra conditions on the two trees which this encoding requires.

## Four classes of return words

Give two trees \(T,U\) with \(r\ge1\) edges apiece a bijection of their edge sets, now \(E\). Each tree has a vertex bipartition with signs \(+,-\). At every tree vertex choose a cyclic order on incident edges. Let \(q_0,q_2\) be the permutations of \(E\) given by rotations at \(T_+,T_-\), and let \(q_1,q_3\) likewise come from \(U_+,U_-\). All four permutations include the leaf singletons. On \(E\times\mathbb Z/4\) take
\[
 P(i,a)=(i,a+1),\qquad Q(i,a)=(q_a i,a).
\]
Each \(P\)-orbit is the connected four-slot event whose square swaps the two endpoints of the corresponding edge on each tree. The group acts transitively because each tree is connected. Test the first returns of \(P,Q,[P,Q]\) in the free two-generator mother, with commutator \(PQP^{-1}Q^{-1}\).

Contract the \(P\)- and \(Q\)-cycles after filling their first returns. More explicitly split each sheet into a \(P\)- and a \(Q\)-copy joined by one edge, then contract each of the two types of filled cycles. The result has one event vertex per registered edge and one vertex for every vertex of either tree. It is the two subdivided trees meeting at their \(r\) edge midpoints. Splitting each such shared midpoint into two copies joined by an edge and contracting each subdivided tree gives the graph \(\Theta_r\) of two vertices joined by \(r\) named edges. Its free rank is \(r-1\).

For consecutive types \(a-1,a\) modulo four, form the bipartite multigraph \(K\) on their vertex sets with each edge \(i\) joining its two corresponding endpoints. There are four such graphs \(K_{ab}\), one for every choice of one sign from each tree. Give \(K\) the rotations \(q_{a-1},q_a^{-1}\) at its two sets of vertices. Its facial two-step successor is \(q_{a-1}q_a^{-1}\) up to choosing the initial dart. This is the actual \([P,Q]\) permutation on type \(a\). Indeed the first \(Q^{-1}\) chooses edge \(j=q_a^{-1}i\), the subsequent \(P^{-1}\) crosses between trees at \(j\), the next \(Q\) chooses \(q_{a-1}j\), and the final \(P\) crosses back there. Thus its *edge word* in \(\Theta_r\) is the corresponding facial word of \(K\), with each shore mapped to its vertex of \(\Theta_r\). Merely equating the numbers of cycles would lose this identification.

The fixed mother passes exactly when the following two conditions hold.

1. The four component counts sum to \(r+3\).
2. Every component of every \(K_{ab}\) has genus zero in the **specified** cyclic orders.

In the binary cycle space of \(\Theta_r\), the four cycle spaces of the \(K_{ab}\) are independent. Indeed each is the intersection of the respective two endpoint-parity kernels. The two kernels in either tree have zero intersection and complementary dimensions, since its edges are a tree. The sum of the four cycle ranks is \(\sum_{ab}c(K_{ab})-4\). In each connected rotation map the facial cycle span has codimension twice its genus inside its graph cycle space. Thus trivial abelianization implies both conditions. Conversely under condition 2 the facial words normally generate the whole fundamental group of each component of \(K_{ab}\). Under condition 1, quotienting \(\pi_1(\Theta_r)\) by all those groups gives the trivial group by the [registered cycle-quotient theorem](paired-sphere-trees-and-independent-chamber-fillings.md#what-can-fill-each-chamber-independently). This supplies sufficiency for the nonabelian first-return test.

## Two paths allow only exponential inventory

If both trees are paths, the second condition is automatic. Nevertheless the passing registered pairs in this case number only \(\exp(O(r))\), even with the two paths oriented and their signs named.

On the \(r\) common event labels form the multigraph \(G\) which joins consecutive labels of either path, using two edge colours. The two edge sets separately form spanning paths. An edge in either path carries the sign of the tree vertex at which the corresponding consecutive events meet. Thus each event has one possible direction for each of \(T_+,U_+,T_-,U_-\). Add a dangling half-edge with a terminal leaf for every missing direction. Take the cyclic order of the four directions just displayed at each event. Along an edge of type \(T_a\), choose the band attachment that keeps the side incident to \(U_+\) matched to the side incident to \(U_+\); use the corresponding rule on \(U_b\)-edges. This gives a ribbon thickening, allowing twists. In a fixed pair of signs, the closed alternating circuits are exactly the cycles of \(K_{ab}\) (its maximum degree is two). Each such circuit traces a distinct boundary component of the thickening: on both sides of every turn its two incident direction labels are prescribed. There is at least one additional boundary component at a dangling end.

Cap only those alternating cyclic components. The resulting connected compact surface has nonempty boundary and Euler characteristic
\[
                 r-(2r-2)+\sum_{ab}\beta_1(K_{ab}).
\]
Adding a dangling edge and its leaf did not alter this number. At a passing pair the sum is \(r-1\), hence the Euler characteristic is one. The surface is a disk, even though the preliminary construction allowed twists. In particular the union of the two spanning paths is planar. Its coloured unlabelled plane map determines the unordered event labels and both path orders, up to reversing either order. Bounded edge marks and a root have exponential inventory in \(r\), proving the bound. In particular replacing the star by a second path cannot give a growing rate in the connected-four-cycle construction.
