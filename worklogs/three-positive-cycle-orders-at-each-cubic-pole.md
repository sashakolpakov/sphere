# Four independent disk factorizations and two positive presentations in the cubic parent

Let \(L=(0,1,\ldots,e-1)\). At each of two poles choose two ordered triples of permutations, independently, satisfying
\[
       u_2u_1u_0=v_2v_1v_0=L,\qquad
       \sum_i |u_i|=\sum_i|v_i|=e-1,
       \qquad |p|=e-c(p).
\]
Products apply the rightmost factor first. Define
\[
  f_0=1,\qquad f_1=v_0u_0^{-1},\qquad
  f_2=v_1v_0(u_1u_0)^{-1}.
\]
Choose a registration \(s\in S_e\), separately at each pole, and set \(P_j=s^{-1} f_j\). The pole test is the triviality of the **positive** presentation
\[
 \mathcal P(s;u,v)=
 \left\langle z_0,\dots,z_{e-1}\ \middle|\
      z_{i_0}z_{i_1}\cdots z_{i_{l-1}}=1
      \quad\text{for each directed cycle }(i_0,\dots,i_{l-1})
      \text{ of each }P_j
 \right\rangle .
\]
Every generator occurs exactly once in each of the three relation families. These data give transitive actions on the fixed [24-sheet cubic parent](every-four-colour-sphere-action-inside-one-cubic-fibre.md). The normal quotient is the **free product** of the two positive presentations. Rooting one fibre sheet recovers all six independent choices (the four triples and two registrations) over the named parent.

In particular, if for some pair of minimal factorizations the number of passing registrations has logarithm \(\omega(e)\), the resulting unmarked spheres have superexponential growth. This condition is also necessary for this particular sector, since the initial four triples have merely exponential inventory. There are \(576e\) tetrahedra, and the forgetting cost is polynomial in \(e\).

## The contracted graph and its relators

Use the eight-vertex graph obtained by filling the \(x^3\)-returns in the cubic parent. Each directed parent \(y\)-edge gives one graph edge and each of its 24 cyclic \(w\)-words is one triangle. Its antipodal nonedges are
\[
                       (0,3),\quad(1,5),\quad(2,4),\quad(9,21).
\]
Every other unordered pair is an edge. The 16 four-cliques omit exactly one triangle each, so the full list of triangles can be read by deleting eight paired facets between adjacent tetrahedra of the four-dimensional cross-polytope boundary. Here is the shorter incidence description needed for the construction. Keep 0 and 3 as opposite poles and label the other vertices
\[
                 (A_0,A_1,A_2)=(1,4,9),\qquad (B_0,B_1,B_2)=(21,5,2).
\]
On those six vertices the two triangles on the \(A\)'s and on the \(B\)'s are missing. The six remaining triangles triangulate a cylinder: the two boundary triangles have their three boundary edges, with cross edges \(A_i B_i,A_i B_{i-1}\), indices modulo three. At either pole cone the two boundary triangles' *edge cycles*. The remaining three pole triangles use the cross edges \(A_iB_i\) for pole 0 and \(A_iB_{i-1}\) for pole 3. These lists follow directly from the parent permutations, also checked below.

Assign fibre bijections to the edges, using the inverse when traversing backwards. Put \(h_0=h_1=1,h_2=L\). On both boundary triangles let the transport along the increasing edge \(i\to i+1\) be \(h_i\). On the cross edges use respectively \(1,h_{i-1}^{-1}\) from \(A_i\). This gives an unramified connected cylindrical cover: the transport around every triangular face is the identity and the boundary holonomy is full.

At a pole put \(a_0=b_0=1\) and recursively
\[
        a_{i+1}=h_i a_i u_i^{-1},\qquad b_{i+1}=h_i b_i v_i^{-1}.
\]
The product conditions give back the initial values at step three. Assign the three outward transports to the \(A_i\) as \(a_i\), and, at pole 0, to \(B_i\) as \(b_i s\). At pole 3 use \(h_{i-1}^{-1} b_i s\) outward to \(B_{i-1}\). This shifted bank has the same boundary factorization in its corresponding local coordinates, since \(h_i h_{i-1} h_{i-1}^{-1}=h_i\). These assignments completely specify the cubic lift: lift \(x\) fibrewise by the identity and use the directed graph edge transports for \(y\).

On the \(A\)-side temporarily detach the pole from its other side. The lifted three triangular faces of the cone disk have return permutations \(u_i\). Filling each cycle produces a connected orientable surface with one boundary circle, since the boundary holonomy is \(L\). To check the surface statement, remove the three face centres first: one has an ordinary disk cover with three punctures, using the specified edge transport on its retracted graph. Filling each lifted puncture gives exactly one polygon per return. The cell counts of the resulting surface are \(4e,6e,\sum c(u_i)\). Its Euler characteristic is one by the length assumption, hence it is a disk. The same holds for the \(B\)-side. Thus the lifted annulus capped by these two disks, with the two sets of lifted poles still distinct, is simply connected.

Identifying the \(e\) pairs of pole points introduces exactly \(e\) free generators. Equivalently, adjoin an edge from the \(B\)-copy of each pole point to its \(A\)-copy and then contract these edges. Orient the generators in this direction. Traversing a cross triangle from the pole along the \(A\)-edge, then the cross edge, then the reversed \(B\)-edge takes the pole label \(i\) to \(P_j i\), where \(P_j=s^{-1} b_j^{-1}a_j=s^{-1}f_j\). To repeat that step one crosses the newly added edge at \(P_j i\) in its positive direction. The old simply connected complex contributes no further letters, so the full return words are precisely the displayed positive cycles. Both polar halves include the same connected cylindrical cover, whose generator dies on each side by the disk cap. Joining them gives the asserted free product.

Equivalence over the fixed parent first preserves the cylindrical transports, so the fibre gauge there is determined by a single permutation centralizing \(L\), of order at most \(e\) in total group size. The fixed outward identity at \(A_0\) determines the gauge at both poles. In these coordinates the transports read all the input data, including \(s\) at the first cross edge. There are at most 24 parent projections after forgetting the parent by transitivity. The fixed two-word transfer to unmarked spheres adds only the polynomial loss proved in the cubic construction.

## Which three fixed shifts occur?

Every orbit of the joint action of \(f_1,f_2\) is invariant under a passing registration. Indeed choose any integer function \(h\) constant on their orbits. The assignment \(z_i\mapsto h(i)-h(si)\) annihilates all three cycle families by telescoping, since \(sP_j=f_j\). Triviality forces all differences to vanish for every such \(h\). Once \(s\) preserves those orbits, the presentation splits as a free product over the orbits and its valid choices of \(s\) can be made independently.

The normalized three-colour table \((1,f_1,f_2)\) is always planar on each orbit. In the two separate disks of one pole draw rays from each lifted centre to its three boundary points, then connect corresponding boundary points across the annulus by that pole's three disjoint cross-edge lifts. These are precisely the three matchings between the two copies of the lifted centres. The orientation at all centres of the first kind gives the cyclic order of the three colours, and the opposite orientation at the centres of the other disk gives the reverse order. Thus the oriented three-colour chart, including its rotations, embeds on the sphere obtained by capping the annulus.

Conversely **every** such componentwise planar three-colour table is attained, after simultaneous conjugation to the prescribed boundary cycle. Here is a direct construction of both ordered triples. Take \(f_0=f_3=1\), put \(D_i=f_{i+1}^{-1}f_i\), and let \(o\) be the number of joint orbits. The plane Euler equations give \(\sum_i|D_i|=2(e-o)\). Choose a minimal transposition expression for each \(D_i\); on each of its cycles these transpositions connect precisely its support. Across the three expressions take a spanning forest on the \(o\) joint orbits. Let \(u_i\) be the selected subword of the expression for \(D_i\), preserving its order. Every subset of a forest joins different current cycles when its transpositions are multiplied in any order. Consequently \(U=u_2u_1u_0\) has one cycle per orbit. Define \(v_i=f_{i+1}u_i f_i^{-1}\). Then \(v_2v_1v_0=U\) and \(|v_i|=|u_iD_i^{-1}|=|D_i|-|u_i|\): deleting each omitted transposition changes transposition distance by at most one, and the triangle inequality gives the reverse bound. The two length sums are each \(e-o\). Finally left multiply both \(u_2,v_2\) successively by \(o-1\) transpositions joining different old joint components in a tree. This increases each of the two lengths by one at every step, preserves \(v_2=u_2 f_2^{-1}\), and turns \(U\) into a full cycle. Conjugate it to the desired \(L\). The first two polar comparisons are exactly the original \(f_1,f_2\) in this gauge.

On a **connected** three-colour base the positive presentation for \((1,f_1,f_2,s)\) agrees with its native six-return group: attaching the comparison disks for the first three colours gives a simply connected sphere, on which the \(e\) added fourth-colour edges become free loops. A fourth-colour return traverses these edges in one common direction, giving the positive word for each cycle of \(s^{-1}f_j\), up to inverse and cyclic shift. Thus **two arbitrary sphere tables with connected three-colour bases of size \(e\) fit independently** at opposite poles, with the same \(24e\) cubic sheets used for one source in the single-port embedding. The projections and named coordinate losses above are polynomial in \(e\).

This includes unrestricted sphere triangulations at linear cost and exponential ambiguity per source. Open a sphere of \(n\) tetrahedra along a dual spanning tree, as in the [connected boundary triangle encoding](one-moving-involution-over-free-hexagons.md). This produces a stacked ball with \(2n+2\) boundary triangles. Barycentrically subdivide its boundary sphere, then cone from one interior vertex; keep the original boundary triangle identifications acting on flags. The resulting native graph has a connected three-colour base formed by the flags of the boundary sphere and \(e=6(n+1)\) flags per shore. Its fourth-colour partners give the old boundary identifications. The sphere follows by replacing the original ball relative to its boundary. From the named result one recovers the original boundary triangles and their maps by grouping the rank flags. To recover the opened filling, specify its rooted tetrahedron tree (rooted ordered tree plus bounded local face data), and one boundary flag to identify the two copies of its boundary sphere. These records have at most \(\exp(O(n))\) possibilities. Applying the two-pole construction to two such inputs gives
\[
                      S_n^2\ \le\ \exp(O(n))\, B_{6(n+1)}
\]
for the successful cubic conjugacy classes \(B_e\) of the fixed parent. This saves a factor two in the common-sheet cost of pairing two inputs. Iterating this inequality directly still pays the linear conversion back to a new connected base at the next stage.

## A counted family of passing registrations

It suffices for the first two sets of positive cycles to kill all \(z_i\). Write \(P=s^{-1},D=f_1\), so these rotations are \(P,PD\). If \(P\) preserves each cycle of \(D\) and \(P^{-1}\) is noncrossing in the forward order there, the bipartite graph of cycles of \(P,PD\), joined by their common site labels, is a tree on each such cycle. Indeed the permutations generate a transitive group there, and \(c(P)+c(PD)=l+1\) on a cycle of size \(l\). At a leaf, the corresponding positive relation has a single unknown letter and eliminates it. Repeated leaf elimination kills every generator. This supplies \(\prod_{C\in\mathrm{Cyc}(D)}\operatorname{Cat}_{|C|}\) different passing registrations at the pole.

The number \(F_e\) of ordered minimal triples with product the specified \(L\) is \(\binom{3e}{e}/(2e+1)\). For completeness use a vertex for each sheet and each cycle of each of three colours, with incidences given by membership. This connected graph has \(3e\) edges and \(3e+1\) vertices, hence is a tree. Give colour vertices their permutation orders, sheet vertices the fixed cyclic colour order \(0,1,2\). Conversely traversing the contour of such a plane tree applies the three rotations successively, so their product is full. Root the sheet at zero and read successive applications of the product to recover the other named sites. In decomposing the tree from its root sheet, a colour vertex with its parent sheet marked supports a list of new sheets, each bearing two colour subtrees in the prescribed order. Its series \(C\) satisfies \(C=1/(1-zC^2)=1+zC^3\); the root-sheet trees have series \(zC^3=C-1\), giving the coefficient by inversion.

For a uniformly chosen triple let \(a_e\) be the probability that \(u_0\) moves a fixed site. This probability is the same on every site by simultaneous conjugation with \(L\). Each factor has mean length \((e-1)/3\): cyclic shift of the tuple with the shifted factor conjugated by \(L\) is a bijection preserving its length. The number of moved sites of a permutation lies between its length and twice its length. Thus \((e-1)/(3e)\le a_e\le 2(e-1)/(3e)\). At a site where exactly one of the independent \(u_0,v_0\) fixes the site, their images differ. It follows that the mean number of moved sites of \(D=v_0u_0^{-1}\) is at least \(2ea_e(1-a_e)\ge (4/9-o(1))e\). Since \(\operatorname{Cat}_l\ge2^{l-1}\), Jensen's inequality bounds the mean registration count below by \(2^{(2/9-o(1))e}\) at each pole. Consequently the number of successful inequivalent cubic actions has the lower bound
\[
                   \big((27/4)^4\,2^{4/9}\big)^{e-o(e)}.
\]
It is an exponential estimate on this fixed parent. Registrations using all three families may give more than the two-family leaf argument.

The first-two-family criterion becomes necessary if the third permutation has just one cycle. More generally glue a polygon for each directed cycle of the first permutation to polygons for the second, reversing the second polygons' boundary words, along each common letter. The gluing produces closed orientable surfaces: the corner equivalence classes on the initial ends of labelled edges are the cycles of \(P_1^{-1}P_0\) (renumber the two chosen permutations as 0 and 1). Indeed the positive edge end at \(P_0i\) is identified with that at \(P_1i\), and each such equivalence circle is the link of one vertex. Components are the joint orbits of the two rotations. Put \(f=c(P_1^{-1}P_0)\), let \(o\) count their orbits and let \(g\) sum the orientable genera. Identifying all vertices gives the two-family presentation. Its abelianization has rank \(2g+f-o\), the last summand coming from the free vertex-identification factor. If the third law has \(t\) cycles, their exponent rows sum to the sum of all generators, already zero by the first laws. Consequently a necessary condition for a passing registration is \(2g+f-o\le t-1\). When \(t=1\) this forces all those surfaces to be spheres and the vertex-identification factor trivial. The first two families already suffice in this case.

The [verifier](verify_cubic_opposite_poles.py) reads the literal 24 triangular words, reconstructs the six boundary permutations and compares the two positive presentations with the original first-return quotient on generated inputs.
