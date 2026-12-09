# Suspension profiles determine the global triangulation

Let \(L\) be a finite simplicial triangulation of \(S^2\) with no vertex of degree four. Write \(B_d=S^0*C_d\) for the simplicial bipyramid over a \(d\)-cycle. The complete vertex-link multiset of \(T=S^0*L\) is
\[
 \mathcal L(L)=\{L,L\}\ \sqcup\ \{B_{\deg_L v}:v\in V(L)\}.
\]
Here realizations are connected valid generalized closed three-manifold triangulations: faces are paired, no edge is identified to itself in reverse, and the prescribed links are realized as triangulated surfaces. No orientation hypothesis is needed.

**Theorem.** For every positive integer \(d\), the multiset \(d\mathcal L(L)\) has a connected realization if and only if \(d=1\). Its realization is then uniquely \(S^0*L\), up to simplicial isomorphism. In particular this profile determines the three-sphere and its exact triangulation, even among generalized realizations.

The number of tetrahedra of \(T\) is \(N=2f_2(L)\). There is one oriented isomorphism class as well, since exchanging the suspension vertices reverses orientation. In the original mother group \(\Gamma=A_4*_{C_3}S_3\), the number of actual index-\(12N\) subgroups realizing this unoriented link profile is
\[
 \frac{12N}{|\operatorname{Aut}(L)|},
\]
and the number of conjugacy classes is one. For positive repetitions \(d>1\) both counts are zero. This imposes no normality restriction.

## The local degree argument

Call a vertex of a realization an apex if its link is \(L\), and call it equatorial otherwise. The two types are intrinsic. A link \(L\) contains no degree-four vertices. In a link \(B_j\), where \(j\ne4\), exactly two vertices have degree different from four; all other vertices have degree four. The degree of a vertex in a vertex link is the degree of the corresponding incident edge of the three-dimensional triangulation, with edge-end occurrences retained separately.

Mark every edge whose degree is not four. In one abstract tetrahedron an apex corner is incident to three marked edges and an equatorial corner to one. The possible numbers of apex corners are zero, one and four. Indeed two apex corners would force each of the other corners to have at least two marked incident edges; three apex corners would force the fourth corner to be an apex too.

An edge with two apex endpoints therefore lies in an all-apex tetrahedron. Each neighbouring tetrahedron across a face of an all-apex tetrahedron again has at least three apex corners, and hence four. Face adjacency is connected, so such a tetrahedron would force the entire realization to have only apex vertices. The profile contains equatorial vertices, excluding this possibility. Thus no marked edge has two apex ends.

There are \(2d f_0(L)\) marked edge ends at apex vertices. Every equatorial vertex has exactly two marked edge ends, and their total is also \(2d f_0(L)\). All marked edges from apex vertices end at equatorial vertices. Equality leaves no marked edge with two equatorial ends. The zero-apex tetrahedron is therefore impossible. Every tetrahedron has exactly one apex corner and three equatorial corners.

## The equatorial surface and the double cover

Cut every face with three equatorial corners. All other face gluings preserve the apex corner. Around each apex they assemble its abstract closed star as the cone on its link \(L\). These are honest abstract three-balls before the cut faces are reglued, even when some of their boundary vertices or edges coincide in the original generalized triangulation. Thus the cut complex consists of \(2d\) cones on \(L\).

Let \(S\) be the quotient of their boundary triangulations under the remaining face pairings. Each boundary triangle has two preimages. An equatorial edge has degree four in the original triangulation. One edge occurrence in a cone boundary accounts for two of its tetrahedral sectors, so it has exactly two boundary-edge preimages. At an equatorial vertex, its bipyramid link has precisely two apex-edge germs; each gives one boundary-vertex preimage and its link is the cycle equator of the bipyramid. The face pairings match these cycles locally bijectively.

Consequently \(S\) is a closed surface, and the boundary quotient is an ordinary two-sheeted simplicial covering
\[
 \coprod_{i=1}^{2d}L\longrightarrow S.
\]
This argument keeps all occurrences before identifying them and allows the two apex-edge germs at a vertex to have the same global apex. Connectedness of the three-dimensional realization implies connectedness of \(S\): each cone has connected boundary, and two cones are joined exactly when their boundaries meet in this quotient.

A connected closed surface admitting a covering by \(S^2\) is either \(S^2\) or \(\mathbb{RP}^2\). In the first case each connected covering component has degree one, so a two-sheeted cover has precisely two components. In the second case each component has degree two, so it has precisely one. Since the covering here has \(2d\) components, only the first case occurs and \(d=1\). The two boundary maps are simplicial isomorphisms to \(S\). Gluing their cones therefore gives exactly the suspension of \(L\).

For the rooted count, every automorphism preserves the two apex vertices as a set. Hence \(\operatorname{Aut}(T)=C_2\times\operatorname{Aut}(L)\). The orientation sign is the product of the sign of the apex permutation and the surface-orientation sign on \(L\). Precisely one apex permutation works for each automorphism of \(L\), so \(|\operatorname{Aut}^+(T)|=|\operatorname{Aut}(L)|\). The oriented flag action is free and has \(12N\) flags. [Flag and subgroup normalization](free-subgroups.md)

## A linear construction from an arbitrary triangulated two-sphere

Given any simplicial two-sphere \(Q\), perform a stellar subdivision in every triangular face, introducing one centre and three triangles per face. Let the result be \(L\). Every old vertex has degree twice its original degree, at least six; every new face centre has degree three. Thus no vertex has degree four, and the preceding theorem applies to \(S^0*L\), which has exactly \(6f_2(Q)\) tetrahedra.

The new degree-three vertices are intrinsic and their stars recover the old faces of \(Q\). Hence \(Q\) is recovered uniquely from \(L\), and \(\operatorname{Aut}(L)\cong\operatorname{Aut}(Q)\). The suspension profile itself identifies \(L\) as its links without degree-four vertices. This gives a linear-size uniquely realizable profile for every input two-sphere, with its full combinatorics retained. If \(Q\) has trivial automorphism group, the resulting oriented triangulation has no automorphisms and the unique oriented realization has a unique covering map to the specified base. Higher positive repetitions have no connected realizations. The construction uses no distinct labels on all tetrahedra.

This is a linear construction for this explicit suspension family. It does not subdivide arbitrary three-sphere inputs and does not settle the universal linear-size sphere construction left open in [logarithmic-cover-forcing.md](logarithmic-cover-forcing.md).

## A broader exact classification from the same argument

Consider a finite link list made of apex links \(L_1,\ldots,L_k\), each a simplicial two-sphere with no degree-four vertices, and \(e\) equatorial links \(B_{d_1},\ldots,B_{d_e}\), with every \(d_i\ne4\). Suppose \(k,e>0\) and
\[
 \sum_{i=1}^k f_0(L_i)=2e.
\]
The same marked-edge count makes every tetrahedron contain exactly one apex. Its boundary quotient is again a connected surface with a two-sheeted cover \(\coprod_iL_i\).

If \(k=2\), a realization exists exactly when \(L_1\cong L_2=L\) and the multiset \(\{d_1,\ldots,d_e\}\) is the vertex-degree multiset of \(L\). The realization is uniquely \(S^0*L\), with underlying space \(S^3\).

If \(k=1\), realizations correspond to conjugacy classes in \(\operatorname{Aut}(L_1)\) of simplicial involutions acting freely on the entire sphere, whose vertex orbits have degree multiset \(\{d_1,\ldots,d_e\}\). A free involution gives the boundary covering \(L_1\to\mathbb{RP}^2\); taking its cone and identifying boundary points in the involution pairs gives a generalized triangulation of \(\mathbb{RP}^3\). Conversely the equatorial covering recovers that involution, and an isomorphism of the triangulations conjugates the link action. Freeness means no fixed simplex as a set, not merely no fixed vertex. Checking simplex orbits detects fixed points because a setwise invariant simplex has a fixed barycentre. Any free involution of \(S^2\) is topologically conjugate to the antipodal map, by the classification of surface coverings.

For \(k>2\) no connected realization exists. Thus a global manifold type and its exact realization count are determined in this balanced class by two-dimensional isomorphism and automorphism data. One can enumerate all automorphisms of a triangulated sphere by choosing the image of one triangular flag and propagating across adjacent triangles; straightforward implementation is polynomial in the size of the supplied links. No claim of a new general sphere-recognition algorithm is made.

There is at most **one** realization even when \(k=1\). Mani's symmetric realization theorem gives a single convex polyhedron on whose boundary the entire automorphism group of the 3-connected planar triangulation \(L=L_1\) acts by Euclidean isometries. Place its vertex barycentre at the origin. An orthogonal involution with a positive unit eigenvector fixes the intersection of its positive eigenray with the boundary. Consequently a free involution must act as \(-I\) and is unique and central. Whenever it exists, every automorphism of \(L\) therefore extends to the one-apex triangulation, uniquely since all its tetrahedra meet the apex. Its local orientation at the apex is its orientation on \(L\). Central inversion reverses this orientation, so there is one oriented class with orientation-preserving automorphism group of order \(|\operatorname{Aut}(L)|/2\). [Mani, *Automorphismen von polyedrischen Graphen*](https://doi.org/10.1007/BF02075357) · [Bender–Wormald, §2, explicit formulation of Mani's theorem](https://doi.org/10.4153/CJM-1985-046-0)

Take the full link profile of such a one-apex realization and write \(F=f_2(L)\). Its first repetition is this \(F\)-tetrahedron triangulation of \(\mathbb{RP}^3\), and its second repetition is the \(2F\)-tetrahedron suspension. Indeed the involution pairs vertices of equal degree, so doubling the equatorial degree list gives exactly the vertex-degree list of \(L\). Higher repetitions have more than two apex vertices and admit no connected realization. The second realization is the ordinary sphere double cover obtained by gluing two copies of the cone ball and using the free involution on the equator when interchanging the two balls. At each of the indices \(12F\) and \(24F\) there are exactly \(24F/|\operatorname{Aut}(L)|\) actual mother-group subgroups and one conjugacy class. These counts range over all connected realizations of the respective profiles.

Gaifullin proves a general realization theorem for balanced lists of oriented vertex links after multiplying the list and allowing extra pairs of oppositely oriented spheres. The local degree argument here addresses exact multiplicities and uniqueness of connected realizations for the specified lists of triangulated two-spheres. [Gaifullin, *The construction of combinatorial manifolds with prescribed sets of links of vertices*](https://arxiv.org/abs/0801.4741)

**Two explicit profiles.** Starting from the boundary of a tetrahedron, the full face subdivision gives \(L\) with twelve faces, four vertices of degree six and four of degree three. Its automorphism group is \(S_4\). Every involution either fixes an old vertex or swaps the endpoints of an old edge, fixing its midpoint. Therefore \(\{L,2B_6,2B_3\}\) has no realization, despite balancing and having total link area corresponding to twelve tetrahedra. Its double is uniquely the 24-tetrahedron suspension, with twelve actual mother-group subgroups.

Starting instead from the octahedron boundary gives \(L\) with 24 faces, six vertices of degree eight and eight of degree three. Its automorphism group has order 48 and central inversion is free, including on the newly inserted face centres. Thus \(\{L,3B_8,4B_3\}\) has exactly one realization, a 24-tetrahedron \(\mathbb{RP}^3\); its double profile uniquely gives a 48-tetrahedron \(S^3\). In each case there are twelve actual mother-group subgroups.
