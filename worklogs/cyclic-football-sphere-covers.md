# Independent cyclic registrations at one sphere in a graph-orbifold cover

Fix odd \(l\ge3\) and \(d\ge3\). One graph orbifold \(P_l\) with underlying space \(S^3\) has \(l^d\) inequivalent transitive degree-\(dl\) covers with underlying space \(S^3\). Cut the parent along one sphere meeting its branch graph in two points. Upstairs, the entire choice consists of rotating the \(d\) copies of that cut sphere independently through one of \(l\) cyclic registrations before attaching the same terminal balls. All covers have identical restrictions over both sides of the cut. A fixed triangulation of the underlying parent graph pair, with \(b\) tetrahedra independent of both parameters, gives at least \(l^d/(24b)\) uncoloured sphere face tables at exactly \(bdl\) tetrahedra. For sufficiently large even \(d\ge l\), the same inputs also produce at least \(l^d/(dl)\) different uniformly expanding actions on these sheets using four named words common to that size.

## The shared cyclic group and its material joining sphere

Let \(D_{2l}=\langle r,s\mid r^l=s^2=1,\ srs=r^{-1}\rangle\) act on \(S^2\) by the rotation group of a regular \(l\)-gon in the equatorial plane. The quotient by \(\langle r\rangle\) is a sphere with its two axial points of order \(l\). The residual half-turn exchanges these poles and has two fixed equatorial points in this quotient, giving underlying sphere and three cone points of orders \(l,2,2\). Suspending gives an orbifold \(B_l=S^3/D_{2l}\) with underlying sphere and a theta-shaped singular graph whose three edges have these orders. The two suspension vertices have stabilizer \(D_{2l}\). The same suspension description applies to the quotients by a half-turn or the trivial group. [Scott, *The geometries of 3-manifolds*, spherical 2-orbifolds](https://bpb-us-w2.wpmucdn.com/sites.uwm.edu/dist/0/158/files/2017/04/Scott.The-Geometries-of-3-Manifolds.1983-1jyfss5.pdf#page=12)

Take \(k\) such orbifolds in a chain. At each of the \(k-1\) interfaces delete one small ball from each neighboring piece, centred at an ordinary interior point of its order-\(l\) edge. At a middle piece use two disjoint balls on that edge. Each ball is a ball modulo axial rotations, with a straight singular interval and boundary \(S^2(l,l)\), often called a football. Glue the corresponding footballs by orientation-reversing maps. One can use reflection through the equatorial plane of the axial ball, which commutes with its axial rotations, to identify the same abstract generator \(r\) across each cut. Choose access paths along the order-\(l\) edge pushed slightly off its interior. These align the two meridian subgroups in a middle piece with its one subgroup \(\langle r\rangle\).

The football and its axial ball have orbifold fundamental group \(C_l\) and their inclusion is an isomorphism on that group. Restoring these balls therefore leaves the orbifold fundamental group of each punctured piece equal to its original \(D_{2l}\). Van Kampen along the chain gives

\[
  G_l= D_{2l}^{(1)} *_{C_l} \cdots *_{C_l} D_{2l}^{(k)}
     = C_l \rtimes (C_2*\cdots*C_2),
\]

with each free-product generator \(s_i\) inverting \(r\). The underlying space of the parent is a connected sum of spheres. Its embedded graph, its separating footballs and its marked branch arcs admit one fixed triangulation for fixed \(k\), since changing \(l\) changes only a cone-order label.

## Exact topology for a graph of sheet involutions

Let \(X\) have \(d\) elements. Choose involutions \(p_i\) of \(X\). For each \(i\) choose numbers \(c_{i,x}\in\mathbb Z/l\) constant on each \(p_i\)-orbit. The action on \(X\times\mathbb Z/l\) is

\[
 r(x,z)=(x,z+1),\qquad s_i(x,z)=(p_i x,c_{i,x}-z).
\]

The displayed formula satisfies the relations. Suppose the graph on \(X\) containing one undirected edge for each transposition in each \(p_i\) is connected. This makes the action transitive. If its cycle rank is \(h\), the covering orbifold has underlying space \(\#^h(S^2\times S^1)\), with \(h=0\) denoting \(S^3\). In particular all phases are free when the graph is a tree.

Indeed the restriction to block \(i\) has one component per \(p_i\)-orbit. A fixed \(x\) gives an orbit of size \(l\) with half-turn stabilizer. A moving pair gives an orbit of size \(2l\) with trivial stabilizer. Filling their cut balls would give \(S^3/\langle\text{half-turn}\rangle\) and \(S^3\), respectively, both underlying spheres by suspension. Over each cut ball there is one filled axial ball per cyclic orbit \(\{x\}\times\mathbb Z/l\), with underlying boundary sphere. Each component before gluing is therefore a punctured sphere.

Write \(t_i\) for the number of transpositions of \(p_i\). The gluing graph has \(kd-\sum_i t_i\) vertices and \((k-1)d\) edges. For each \(x\), consecutive levels connect the components containing \(x\). A component representing a moving pair joins the two such chains at that level. Thus the gluing graph is connected and has rank \(\sum_i t_i-d+1=h\). Gluing punctured spheres along a spanning tree gives a punctured sphere. Each remaining pair of openings contributes one orientable \(S^2\times S^1\) summand. This last statement also follows by realizing the result as the boundary of an orientable 4-dimensional regular neighborhood of the gluing graph. Boundary rotations yield the same underlying manifolds because a PL sphere homeomorphism extends across a ball.

## Six pieces and a rigid registration on every terminal ball

Use six pieces, with generators \(s_1,s_2,s_3,h_0,u,v\) in that order. Write \(X=\{0,\ldots,d-1\}\). The first two base involutions use alternating edges of the path on \(1,\ldots,d-1\), and the third uses the single transposition \((0\,1)\). Give all three phase zero. Their base action generates \(S_d\). Indeed the product of the first two is a full cycle on the path, because each successive path transposition joins two disjoint cycles in a forest. Conjugating \((0\,1)\) by powers of that cycle supplies every \((0\,j)\).

The last three generators all fix \(X\) pointwise, with phases respectively \(0\), \(q_x=x\bmod l\), and an arbitrary \(a_x\in\mathbb Z/l\). The base graph is the original path with its edge to 0, so every \(a=(a_x)\) gives a sphere. Products \(s_i h_0\), composed right-to-left, generate the pure horizontal \(S_d\) action \((x,z)\mapsto(\sigma x,z)\). Any equivalence of two of the full actions commutes with \(r\) and is of the form

\[
 (x,z)\longmapsto (\psi x,z+b_x).
\]

Commutation with pure \(S_d\) forces \(\psi=1\) (its centralizer in the natural action is trivial for \(d\ge3\)) and all \(b_x=b\). Commutation with \(h_0\) gives \(2b=0\), hence \(b=0\). The last generator then reads every \(a_x\). This distinguishes the \(l^d\) covers even without pointing a sheet.

The terminal \(v\)-block has one closed sphere per \(x\), from which just one axial ball has been removed. Its components are balls. On each, translation \(z\mapsto z+c_x\) commutes with \(r\) and conjugates the standard reflection \(z\mapsto-z\) to \(z\mapsto 2c_x-z\). Therefore attach \(d\) fixed copies of the phase-zero ball with relative cyclic shifts \(c_x=a_x/2\) to the fixed left cover. A lift of the football is the usual sphere with cyclic rotation deck group of order \(l\), as seen directly by restricting to the axial sphere. All these shifts are actual deck maps on the sphere boundary. The source restrictions to the left and right and the restrictions to every individual branch chart have identical isomorphism types throughout the family. Only the joining map records the input.

Triangulate the parent as a PL graph pair with the branch graph in its 1-skeleton and the chosen interface as a subcomplex. Pull this triangulation up facewise. The sphere calculation supplies the local manifold topology at the branch set. Every open tetrahedron and every open face lifts unbranched, giving exactly \(bdl\) tetrahedra. Given an uncoloured source face table and a single chosen tetrahedron in it, the image of that tetrahedron and its corner map determine the entire projection by following adjacent faces. This leaves at most \(24b\) possibilities. The projection determines its covering monodromy on the graph complement and therefore the named \(G_l\)-action up to equivalence. This proves the face-table count. A barycentric subdivision of a simplicial parent can give a four-coloured table with a changed universal constant \(b\).

## Four word generators give uniform expansion on the actual cover sheets

Take sufficiently large even \(d\ge l\). Fix a cycle \(A_d\) and matching involution \(B_d\) on \(X\) whose joint bounded-degree graph has a uniform spectral gap \(\delta>0\), in the convention \(\sum_{T=A_d,B_d}\|F-F\circ T\|_2^2\ge\delta\|F\|_2^2\) for mean-zero functions. The cycle-plus-matching argument gives these pairs for every sufficiently large even \(d\). Use the pure horizontal \(S_d\) above to express both as words in \(s_i h_0\), once for that \(d\). This can be done in length \(O(d^2)\) per permutation by writing it with \(O(d)\) star transpositions and using the path cycle to reach each endpoint. [Cycle plus matching expansion](matching-schreier-sphere-count.md#one-matching-gives-a-cubic-expanding-action)

The other two words are \(U=u h_0\) and \(V=v h_0\), acting on the fibres as translation by \(q_x\) and \(a_x\). The horizontal permutations and \(U\) already give a uniform gap. Use normalized counting norms on the product. For mean-zero \(F(x,z)\), set \(f(z)=d^{-1}\sum_x F(x,z)\) and \(g=F-f\). The horizontal energy \(E_H\) is at least \(\delta\|g\|^2\) by the horizontal gap applied at every \(z\). Each residue \(q\bmod l\) occurs as \(q_x\) at least \(\lfloor d/l\rfloor\ge d/(2l)\) times. Averaging the squared translation differences of the mean-zero \(f\) over all residues gives \(2\|f\|^2\), hence

\[
 \|f\|^2\le \|f-f\circ U\|^2
 \le 2\|F-F\circ U\|^2+8\|g\|^2.
\]

Orthogonality gives \(\|F\|^2\le 2\|F-F\circ U\|^2+9 E_H/\delta\). Adding the named word \(V\) preserves a uniform gap in the bounded-degree symmetric Schreier graph. These four words are independent of the entire vector \(a\). The first three act transitively, since pure horizontal motion reaches every row and some row has shift 1. Their fixed joint action has centralizer of size at most \(dl\), by the image of one point. The named fourth permutation reads all \(a_x\) on the numbered grid. Hence these word actions represent at least \(l^d/(dl)\) conjugacy classes of point stabilizers in a common rank-four free group.

Here a single fixed \(l\) gives a fixed graph orbifold for arbitrarily large degrees. Different values of \(l\) use the same underlying spatial graph and different cyclic cone orders. Uniform expansion is proved for the four common word transports, two of whose lengths may grow with \(d\). The six native meridians on the row quotient have only the moving edges of a path. Each actual covering sheet contributes its own copy of every open base tetrahedron, so the logarithmic multiplicity per tetrahedron supplied by this construction is \((\log l)/(bl)\), up to an additive \(O(1/(dl))\). The independent registrations give a sphere-certified shared cyclic interface and an exponential sphere family at fixed \(l\). The sheet cost is still \(dl\).
