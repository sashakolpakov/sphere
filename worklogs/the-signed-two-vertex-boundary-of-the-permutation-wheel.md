# The signed two-vertex surface of every block permutation

Let the wheel have block permutation \(\tau\in S_g\), block width \(h\), and \(k=gh\ge3\). Its positive-genus vertex link admits a two-vertex cell structure with \(3g\) edges and \(g\) hexagons. The complete map of its based loops to the native group \(F(L_0,\ldots,L_{g-1})\) is explicit. The longest cell edge follows \(2h-1\) sides of actual link triangles. Indices below are cyclic. [Construction of the native group and the link](the-free-group-and-the-one-boundary-link-of-a-pooled-square-wheel.md)

Write \(s_b=hb\), \(e_b=h(b+1)-1\) and \(p=\tau^{-1}\). All the following paths go from the same vertex \(G\) to the same vertex \(H\). A slot denotes the side of colour \(C\) of its positive link triangle, with direction chosen along the walk.
\[
\begin{aligned}
 X_b&=P_{s_b}^3,Q_{s_b}^0,P_{s_b+1}^3,Q_{s_b+1}^0,\ldots,P_{e_b}^3,\\
 Y_b&=Q_{e_b}^0,\qquad Z_b=Q_{s_b}^3 .
\end{aligned}
\]
At width one \(X_b=P_b^3\). The rotations in the induced ribbon graph are
\[
 H:\ (X_b,Y_b,Z_{p(b+1)})_{b\ \mathrm{increasing}},\qquad
 G:\ (Y_b,Z_b,X_b)_{b\ \mathrm{decreasing}} .
\]
Each label is a groupoid transport, with \(X_b=Y_b=1\) and \(Z_b=L_b\).

## Reading the physical link

The sides \(A,B,C\) opposite corners \(0,1,2\) are directed \(1\to2,2\to0,0\to1\). At a \(P,R\) square with repeated label \(V_j=L_d\), slots 1 and 2 have side labels \((1,L_d^{-1},L_d)\). At a \(Q_i\) square whose pool is \(L_b\), slots 2 and 3 have side labels \((L_b^{-1},1,L_b)\). Every remaining side has weight one. Each row weight is constant across the matching of that row. Each triangle reads one, on either shore. These weights give the stated inclusion of the boundary in the native group. Indeed the projection of a boundary triangle to its corresponding spine triangle takes each oriented side to the same side of the spine. The \(C\)-side weights are exactly the label edges in its tree gauge. Inside each square the remaining sides extend these weights across the four fan triangles, with a radial edge of weight one as a gauge choice. Thus they induce the same group identification used for the wheel.

The rotations of the \(C\)-sides at colours 0 and 1 are the cycles of \(C^{-1}B\) and \(AC\) on their site names, respectively. At \(G\) the former cycle has the successive four-slot blocks
\[
 Q_{e_b}^0,\ Q_{s_b}^3,\ P_{s_b}^3,\ R_{s_b-1}^0
\]
in decreasing \(b\). At \(H\) the latter has six-slot blocks
\[
 P_{e_b}^3,Q_{e_b}^1,Q_{e_b}^0,R_{e_b}^2,
 Q_{s_{p(b+1)}}^3,Q_{e_{p(b+1)}}^2
\]
in increasing \(b\). For \(i\) within a block and \(i<e_b\), the two inner vertices on the walk between \(P_i^3\) and \(P_{i+1}^3\) have cycles
\[
 (P_i^3,Q_i^1,Q_i^0,R_i^2,Q_{\pi^{-1}(i+1)}^3,Q_{\pi^{-1}i}^2),
 \qquad (R_i^0,Q_i^0,Q_{i+1}^3,P_{i+1}^3)
\]
of \(AC\) and \(C^{-1}B\), where \(\pi(s_b+r)=s_{\tau b}+r\). These formulas follow by applying the two permutations to the displayed slots. Their distinct cycles verify that the specified paths are simple and internally disjoint. The direction of each \(Z_b\) is \(0\to1\), giving the positive sign.

## Hexagons and dual words

The two rotations after deleting the \(Z\)'s are opposite. The resulting planar dipole has bigons \((X_b,Y_b)\) and \((Y_{b-1},X_b)\). Each band \(Z_b\) attaches between the first bigon at \(b\) and the second at \(\tau b\). These are disjoint pairs. Adding the \(g\) bands gives a connected neighbourhood of genus \(g\) with \(g\) boundary circles. Since the ambient link is connected of genus \(g\), each complementary component is a disk. Following the two rotations gives its positive word
\[
 X_iY_i^{-1}Z_iX_{\tau i}^{-1}Y_{\tau i-1}Z_i^{-1}.
\]

There is a dual description on the hexagon indices. Put a basepoint on the first bigon side of each hexagon. Across \(X_j\), direct the dual from the face using its first bigon to the face using its second. Do the same for \(Y_j\). The tables are \(x(j)=p j\) and \(y(j)=p(j+1)\). Across \(Z_j\) the dual edge is a loop at \(j\). The two first-bigon sides have all prefix transports equal to one, while the two second-bigon sides have all prefix transports equal to \(L_i\) in hexagon \(i\). Crossing from the first bigon to the second in face \(t\), then returning to its basepoint, therefore has weight \(L_t^{-1}\). The \(Z_j\)-dual has weight one: the two occurrences of \(Z_j\) on its hexagon go between the same two transports, in opposite directions. These rules read any closed dual walk, including lifts of curves on the twice-punctured torus with one model hexagon.

The walks \(Z_bY_b^{-1}\) individually have length two and read \(L_b\) at *every* width. Whether a simultaneous set of curves with sufficiently short total length normally generates depends on their orders at both hubs. For example, a second filling marked on exactly this two-vertex graph cannot give complementary kernels by just declaring a new subset of edges to be the new individual basis and making all the other edges planar. To see this, glue two such readings. There is a common unit edge because each selects only \(g\) of the \(3g\) edges. Use it to fix the relative vertex gauges. A common selected edge gives a surviving free generator, and every singly selected edge kills its own generator. Consequently a trivial double in this model requires disjoint selections. The second planar dipole must then contain every \(Z_i\), which requires the cyclic \(Z\)-orders at the two hubs to be opposite. The displayed rotations force \(\tau\) to be a rotation. This calculation pertains to the specified shared graph.

The checker constructs the cyclic link of every actual vertex using the permutations and checks the signed triangles, edge paths, and hub orders for all 2,615 admissible block tables through six blocks and width three. [Boundary checker](verify_pooled_wheel_boundary_words.py)
