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

## Mixed ends and low-rank repairs

One can reverse the four-cycle separately at every event. For a **passing** action that freedom disappears for any pair of connected bank graphs. Map \(F(P,Q)\to\mathbb Z/4\) by the exponent of \(P\). Every lifted \(P\)-return has exponent four, and the \(Q,[P,Q]\) classes have exponent zero. Thus the entire filled normal subgroup lies in the kernel. A passing point stabilizer must lie in that kernel; the transitive coset action has a canonical quotient onto four cyclic classes, up to shifting the base class. The two existing banks are its reductions modulo two: since \(P\) switches banks and \(Q\) preserves them, their map uses the same exponent character. On each bank the four-class labelling induces a bipartition of its endpoint graph, since \(P^2\) changes the class by two at every matched event. On connected banks the bipartition is unique up to exchange. In particular every passing quartet uses the cyclically oriented four-slot scheme for some single choice of signs on each bank.

There is a stronger integer obstruction when just the first bank \(T\) is connected and bipartite. Use its directed ends \(D\) with mate \(J\), and let \(\delta:D\to\{0,1\}\) give the vertex sign. Name the second-bank ends by the image of the first-bank ends under \(P\). Then
\[
 P(T,d)=(U,d),\qquad P(U,d)=(T,Jd).
\]
Let \(p,q\) be the two vertex rotations on \(D\) acting by \(Q\) on \(T,U\) respectively. Thus \(\delta(pd)=\delta(d)\) and \(\delta(Jd)=1-\delta(d)\). In the graph of the subdivided banks, give every first-bank spoke weight zero and the oriented spoke from a second-bank vertex to the event of its dart \(d\) weight \(\delta(d)\). Use event vertices as the starting and ending points of steps, so \(P\)-steps at one event have zero length in this graph. On a second-bank step of the commutator the weight is \(\delta(q^{-1}d)-\delta(d)\) and the successor is \(p q^{-1}d\), of sign \(\delta(q^{-1}d)\). On the first bank the weight is \(\delta(qJp^{-1}d)-\delta(Jp^{-1}d)\) and the successor is \(JqJp^{-1}d\). In either case the weights telescope on every return. If one \(q\)-orbit has both signs, pass between two opposite-sign spokes along this vertex and return between the two event vertices inside \(T\). This loop has weight one up to sign. Thus the quotient maps onto \(\mathbb Z\).

Suppose now \(T\) is a tree of size \(r\). The second bank may be arbitrary. Among all such actions whose remaining first Betti number is at most \(b\), the inventory up to simultaneous relabelling is
\[
                        \exp(O(r))\,(r+1)^{O(b)}.
\]
The constants are absolute. In particular an added family of only \(o(r/\log r)\) independent relators can retain at most exponential inventory.

To prove this, fix a rooted plane first tree and name its darts. Put
\[
 \alpha=q^{-1}p,\qquad \beta=q^{-1}JpJ,\qquad
 \alpha^{-1}\beta=p^{-1}JpJ.
\]
The two displayed commutator successors give \(c([P,Q])=c(\alpha)+c(\beta)\). The last permutation has precisely two cycles, one full cycle on each sign: identifying the two sign sets by \(J\), it restricts to the products of the inverse rotation at one sign and the rotation at the other. Each is a single contour because the incidence graph of those rotations is \(T\), which is a tree.

In the mixed case \(q\) fails to preserve the two sign sets, so \(\langle\alpha,\beta\rangle\) is transitive. The bipartite rotation map of \(\alpha^{-1},\beta\) has two faces with the prescribed permutation \(\alpha^{-1}\beta\). If its genus is \(g\), then \(c(\alpha)+c(\beta)=2r-2g\). The native square surface of \(P,Q\) has genus \(G=1+(4r-c([P,Q]))/2=r+g+1\). On this surface the \(P\)-return classes span at most \(r\) dimensions. The \(Q\)-returns form a disjoint curve system and span an isotropic subspace of dimension at most \(G\). The filled first homology thus has rank at least \(G-r=g+1\). [Commutator square presentation and intersection pairing](recovering-heegaard-diagrams-from-two-vertex-spheres.md#a-permutation-test-for-the-complete-positive-diagrams)

For completeness, a connected rooted two-face map with \(2r\) edges and genus \(g\) can be recorded by a plane spanning tree, the positions of all remaining darts in its corners, and the pairing of those darts. There are exactly \(2g+1\) remaining edges by Euler characteristic. The tree, root and positions cost \(\exp(O(r))\); the pairing costs \((4g+1)!!\). Restoring a prescribed two-cycle face permutation of equal lengths costs at most \(2r^2\) choices, by its centralizer. The resulting \(\alpha\) specifies \(q\). Summing over \(g\le b-1\) and the rooted plane trees proves the mixed estimate.

In the aligned case write \(s,t\) for the two rotations of \(T\) on the edge labels and \(u,v\) for the restrictions of \(q\), identifying each sign with those same labels. The Cayley distance of \(s,t\) for all transpositions is \(r-1\). For \(z=u,v\) put
\[
  D_z=d(s,z)+d(z,t)-(r-1).
\]
Then the four commutator cycle counts give \(G=r+(D_u+D_v)/2\). The same isotropic bound gives \(D_u+D_v\le 2b\). For each \(z\), the permutations \((z^{-1}s)^{-1},z^{-1}t\) form a connected one-face rotation map of genus \(D_z/2\), with prescribed full face permutation \(s^{-1}t\). Its spanning-tree code has \(D_z\) remaining edges and at most \(r\) choices to name the face. This proves the stated estimate after summing over the two defects. At rank zero both intermediate permutations lie on the transposition geodesic from \(s\) to \(t\).
