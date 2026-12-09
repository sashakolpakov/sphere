# The complete red-blue crossing family

Use the [native realization from arbitrary crossing partners](native-two-polygon-sphere-actions.md#choosing-the-crossing-partners-directly). On the first disk put \(r\ge1\) red chords and \(r\) blue chords, with the ends in order
\[
 a_1,\dots,a_r,\ b_1,\dots,b_r,\ \bar a_r,\dots,\bar a_1,\
 \bar b_r,\dots,\bar b_1 .
\]
Like indices of each colour are joined. Every red chord crosses every blue chord once. In the second chart match red \(i\) to blue \(\pi(i)\), for any permutation \(\pi\). At each matched star there are two allowed alternating rotations. The construction costs \(8r\) tetrahedra. We compute its full return quotient from a ribbon graph with two vertices; in particular at most \(C^r\) of the permutation and sign choices produce spheres.

## A surface with two distinguished vertices

In the capped surface \(S\) of the matching construction, take the subsurface \(W_R\) consisting of the small first disk and just the \(r\) red bands through their outside stars. The red attachment pairs are nested, so this is a sphere with \(r+1\) holes. Its boundary circles \(v_0,\ldots,v_r\) are the regions in order from outside to inside the nested red chords. The two sides of red band \(i\) belong to \(v_{i-1}\) and \(v_i\). All \(b_j\) sites lie on \(v_r\), and all \(\bar b_j\) sites on \(v_0\). The red curves freely generate the group of \(W_R\) after basing inside its first disk. This statement concerns \(W_R\) and makes no completeness assumption about the red curves on \(S\).

Let \(F\) be obtained by capping the boundaries of \(\overline{S\setminus W_R}\), using the same names \(v_0,\ldots,v_r\) for the cap centres. There is a cellular graph on \(F\) with these vertices and two edges per star. In fact \(W\) is obtained from \(W_R\) by attaching the two blue half-bands of each star, one from hub \(v_r\) and one from hub \(v_0\), to opposite sides of its red band. The boundary components of this new ribbon are precisely those capped to construct \(S\). After capping the \(W_R\) cuffs on the exterior side, the same boundary components are the faces of the asserted graph. Orient each blue half-band from its hub to the appropriate side of the red band. Let \(L_i,U_i\) be the hubs of the half-bands incident to \(v_{i-1},v_i\), respectively. Define the sign \(s_i=+1\) for \((L_i,U_i)=(v_0,v_r)\) and \(s_i=-1\) for the reverse.

All intermediate \(v_k\), \(1\le k<r\), have degree two. Suppress them to get a cellular map with the two distinct vertices \(v_0,v_r\) and \(r+1\) edges. Direct these as follows:
\[
 e_0:v_0\longrightarrow L_1,\qquad
 e_k:U_k\longrightarrow L_{k+1}\quad(1\le k<r),\qquad
 e_r:U_r\longrightarrow v_r .
\]
Loops and repeated edges are retained. The rotations at the two hubs have their blue incidence darts in opposite linear orders, from the first disk lists \(b_1,\dots,b_r\) and \(\bar b_r,\dots,\bar b_1\). There is also one distinguished extra dart at each hub, the beginning of \(e_0\) at \(v_0\) and the end of \(e_r\) at \(v_r\). These darts determine where to cut each circular order to read the blue list. The map and its faces can be constructed in linear time from \(\pi\) and the rotations.

## The full group and the sphere condition

First collapse \(W_R\) in \(S\), imposing exactly the red relations. This gives the fundamental group of \(F\) with its \(r+1\) cap centres identified. Equivalently take all the blue half-band edges as based letters and attach the face words of \(F\). The blue curve paired at \(i\) follows one oriented half-band and returns along the other after its part in \(W_R\) is collapsed. Its relation identifies the two letters, denoted thereafter by \(x_i\). Consequently, around each face of the two-hub map, its effective edges have words
\[
 e_0=x_1^{-1},\qquad e_k=x_kx_{k+1}^{-1}\ (1\le k<r),\qquad e_r=x_r .
\]
The substitutions have exactly one relation, \(e_0e_1\cdots e_r=1\), since solving successively recovers all the \(x_i\). Substituting on each individual oriented face boundary is valid even for a loop edge. The resulting presentation of the native group is therefore
\[
 H/R_H\cong
 \pi_1\big(F/(v_0=v_r)\big)\big/
             \langle\!\langle e_0e_1\cdots e_r\rangle\!\rangle .
\]
Here the edges in this last word are loops based at the identified hubs.

If \(F\) is connected, the group before the last relation is \(\pi_1(F)*\mathbb Z\). Its projection onto the new \(\mathbb Z\) counts net oriented travel from \(v_0\) to \(v_r\) before their identification. In the last word the net is \(1-\sum_i s_i\): the endpoint edges contribute the direct change from \(v_0\) to \(v_r\), and the missing jumps from \(L_i\) to \(U_i\) have total \(\sum_i s_i\). If \(F\) has positive genus \(q\), one relator leaves rational first Betti number at least \(2q\). If \(|1-\sum_i s_i|=1\), eliminating the new free coordinate in abelianization gives \(H_1(H/R_H;\mathbb Z)\cong\mathbb Z^{2q}\). If \(F\) is a sphere, the full return quotient is cyclic of order \(|1-\sum_i s_i|\), with order zero denoting \(\mathbb Z\).

If \(F\) is disconnected, all the displayed directed edges must be loops. This holds exactly when the signs alternate with \(s_1=s_r=+1\), which requires odd \(r\). The two components then each contain one hub. Their capped surface groups combine by free product before the last relator. If either has positive genus, one relation leaves positive rational first Betti number. If both are spheres, the full group is trivial.

It follows that the sphere assignments are exactly the connected planar maps with \(|1-\sum_i s_i|=1\), together with the disconnected maps whose two components are planar. For even \(r\) and \(\sum_i s_i\in\{0,2\}\), the map is connected and planarity is both necessary and sufficient. The residual surface accounts for every handle that would be missed by treating the red bands as a complete cut system.

## Recovering the permutation

A planar map with \(r+1\) edges has at most \(C_0^r\) rooted types. For two components the same estimate follows by choosing two rooted maps and their size split. Mark the ordered hubs, their two extra darts, and the global surface orientation on each component. The cost is at most polynomial in \(r\). Identify the other darts of \(v_0\) with those of \(v_r\) in reverse linear order, starting from the cuts at the two extra darts. This pairs the two blue occurrences at each star. In the suppressed graph its incident edges in the resulting pairing are exactly \(e_{i-1},e_i\). Alternating the edge passages with these paired darts therefore gives a single path through all \(r+1\) edges, beginning and ending at the extra darts. This recovers their indices, then the \(L_i,U_i\), and the sequence of matched blue positions \(\pi(i)\). The labels of a planar map need no factorial charge. This proves the stated exponential upper bound on the raw complete-crossing family. A further construction that kills the surface contribution must supply the actual additional meridians, their native realization and the inverse cost.

The same decoder applies in every genus. For any fixed even-\(r\) sign pattern with \(\sum_i s_i\in\{0,2\}\), at most \(C_1^r(r+1)^{2q}\) permutations give \(F\) of genus at most \(q\). For a rooted map of genus \(j\), select a primal spanning tree and a disjoint dual spanning tree. After deleting the dual tree the primal tree has \(2j\) additional edges in one face. A plane tree and the placement of their \(4j\) ends cost exponentially in \(r\), and pairing these ends costs at most \((4j-1)!!\le(4r+4)^{2j}\). The deleted edges are restored by noncrossing arcs in the face with exponentially many records. Sum over \(j\le q\) and mark the two hub darts as above. [Uniform tree–cotree map count](reciprocal-torus-knot-count.md#all-graph-links)

In particular, for a uniformly chosen permutation and any fixed \(0<\delta<1/2\),
\[
 \Pr\!\big[g(F)\le(1/2-\delta)r\big]\le
             \exp\big[-2\delta\, r\log r+O(r)\big]
\]
by dividing by \(r!\). A connected map with two vertices and \(r+1\) edges has genus at most \(r/2\). The first Betti number of the full quotient is consequently \((1-o(1))r\) in probability. A modification acting by additional group relations must supply at least this first Betti number of independent abelian relations to reach a sphere. This lower bound concerns the number of relations; a simultaneous linear-size geometric attachment realizing them remains open.
