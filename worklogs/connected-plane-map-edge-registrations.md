# Sphere triangulations as edge identifications of two connected plane maps

Let \(S_n\) count uncoloured, unoriented isomorphism types of generalized tetrahedral triangulations of \(S^3\) with exactly \(n\) tetrahedra. A size-preserving move on the 24 flags of each tetrahedron gives two connected plane maps with \(m=6n\) edges each. The first is built by identifying vertices of tetrahedral graphs \(K_4\), the second by identifying vertices of polygons, including monogons and digons. A bijection of their edges with a choice of end at each edge specifies the whole coloured triangulation. **The maps together with this bijection recover the original uncoloured input.** The reader needs no history of the moves.

## Quantitative statement

For two oriented connected plane maps \(M,L\) with \(m\) edges let \(X(M,L)\) count dart bijections respecting the edge pairing for which the four-colour table defined below is a sphere. There are \(2^m m!\) candidate bijections. Let \(X_6(M,L)\) count successful bijections for which the two vertex rotations together have every orbit of size at most six. Let \(\mathcal A_m\) and \(\mathcal B_m\) be the oriented shapes built by vertex sums of copies of \(K_4\) and of polygons respectively, both with maximum degree six. For \(m=6n\),
\[
 S_n\ \le\ \sum_{M\in\mathcal A_m,\ L\in\mathcal B_m}X_6(M,L)
 \ \le\ 12^{2m}\max_{M\in\mathcal A_m,\ L\in\mathcal B_m}X_6(M,L).
\]
The first inequality holds even if each term counts registrations modulo both oriented map automorphism groups. In the other direction, for **any** two connected plane maps with \(m\) edges,
\[
 S_{4m}\ \ge\frac{X(M,L)}{48(2m)^2}.
\]
Thus unbounded logarithmic sphere count per tetrahedron is equivalent to unbounded \(m^{-1}\log\max X_6(M,L)\) along the two restricted classes at multiples of six. In the lower-bound direction any connected maps suffice. A lower estimate \(X(M,L)\ge\exp(m u(m))\) with arbitrarily slowly diverging \(u\) suffices. Tutte's count of rooted maps is \(2\,3^m(2m)!/[m!(m+2)!]\le12^m\), bounding the number of choices of either shape. [Enumeration of rooted plane maps](https://algo.inria.fr/seminars/sem98-99/schaeffer.html)

## Two rotations on a common set of darts

Use crossing colours in the order of flag ranks \(0,2,1,3\). Orientability gives a bipartition of the flags. Identify the white shore with the black one by the rank-zero crossing. This gives rows \(1,J,a,d\) from black to white on \(2m=12n\) darts. The rank-zero and rank-two swaps commute and have four-flag circuits internal to each abstract tetrahedron. Thus \(J\) is a fixed-point-free involution. Write \(e(p)=\{p,Jp\}\). Any vertex rotation \(s\) with this edge pairing specifies an oriented map. Its components are the orbits of \(\langle J,s\rangle\). Its Euler characteristic is \(c(s)-m+c(s^{-1}J)\), with \(c\) counting all cycles. The corresponding surface is that of the three-coloured graph with rows \(1,J,s\), by its bicolour polygons.

The initial \(a\)-map has one component per old tetrahedron. Its vertices are the four local faces, with three darts each. Each of the six dart pairs joins the two local faces at one old edge, giving the plane tetrahedral graph. The initial \(d\)-map has one component per old geometric edge. Its edges are tetrahedron-edge occurrences and its vertices are the intervening facet-edge occurrences in order around the geometric edge. It has valence two because the rank-zero and rank-three crossings commute in four-circuits. Each such component is a polygon. This argument uses local incidences even when several edges of one tetrahedron represent the same geometric edge.

Each dart remembers its original geometric triangle, independent of rank-zero normalization. There are six darts per triangle, three from either abstract facet. Both original rotations \(a,d\) preserve each six-element set. The involution \(J\) pairs local faces across a tetrahedral edge.

## Joining two components at the same size

Choose a dart \(u\) with \(v=d(u)\) in a different component of \((J,a)\). Set \(j=a^{-1}(v)\) and change only \(a\), by \(a'=a(u\ j)\). The new arcs are \(u\mapsto v\) and \(j\mapsto a(u)\). This identifies two vertices in distinct components, concatenating their rotations at the selected corners. It gives their plane vertex sum. The original six-dart sets persist because \(u,v,j,a(u)\) belong to the same old triangle.

Consider black chamber \(u\) and white chamber \(v\). Before the switch they form a colour-\(d\) 1-dipole with distinct spherical complementary three-colour residues. After the switch they form an \((a,d)\) 2-dipole, since their complementary \((1,J)\) squares are distinct. Cancelling the two chambers on either side gives **identical labelled tables on the remaining shores**. In both cases colours \(1,J\) splice the same loose ends, the remaining \(a\)-edge goes from \(j\) to the old \(a(u)\), and the surviving \(d\)-entries agree. Both cancellations preserve the represented PL manifold. [Cristofori and Mulazzani, Proposition 3](https://arxiv.org/pdf/1304.5070#page=7)

When the full table is connected and the first map has multiple components, some \(d\)-edge crosses between them. Repeat until \((J,a)\) is connected. Keep the resulting \(a\) fixed and join distinct components of \((J,d)\) using crossings of \(a\) by the symmetric rule. Both maps are then connected and plane. All orbits of the final \(\langle a,d\rangle\) lie within original six-dart face sets. In particular both vertex valences and every cycle length of \(a^{-1}d\) are bounded by six.

## Recovering each sphere and its subgroup class

Recover the original components separately in each final map. Take the equivalence relation on edges generated by belonging to a common simple cycle, counting loops and digons with the multigraph convention. A simple cycle crossing between two summands of a vertex sum would pass twice through their sole shared vertex. All edges of a tetrahedral summand are equivalent within it and all edges of a polygonal summand are equivalent within it. The classes are exactly the initial edge sets, including one-edge loops. This argument applies at every vertex sum regardless of its position in the sequence.

At each vertex restrict the final rotation to the darts of each class by erasing darts outside it. A splice preserves the induced order on each summand. These restrictions recover both original permutations on the common dart set. Their four rows recover the barycentric flag graph with specified crossing ranks. Its rank-preserving inverse recovers every old tetrahedron and affine facet pairing, including loops and parallel adjacencies. Choose one forward construction per input. The registered isomorphism class of its output has a unique input under this inverse. [Flag inverse for generalized face pairings](../dual-hamiltonian-subdivision.md)

For the count, number the darts of both shapes so their edge pairings are the same involution \(J\). A registration \(\gamma\) commutes with \(J\) and gives the row \(d=\gamma^{-1}b\gamma\), where \(b\) is the chosen rotation of the second shape. Colour- and shore-preserving isomorphisms correspond exactly to the double cosets of the two oriented map automorphism groups on registrations. Each automorphism group has order at most \(2m\), since an automorphism fixing one dart fixes its whole orbit under the rotation and \(J\). A connected uncoloured table has at most 24 vertex colourings, determined on one tetrahedron, and two choices of shore. These observations give the displayed bound on \(S_{4m}\).

With the four generator names and both shores allowed, each connected table is the Schreier graph of a transitive action of \(W=C_2*C_2*C_2*C_2\). Choosing a chamber gives its stabilizer. Changing the root conjugates it. An unbased generator-preserving isomorphism is exactly conjugacy in \(W\). The common expanding construction also applies to the fixed three-colour first map at linear cost. Every distinct successful fourth row on the numbered anchor gives a distinct expanding uncoloured sphere at one size. At most \(2m\) registrations give the same row. [Expansion and uncoloured recovery](simultaneous-expanding-schreier-completions.md#removing-both-isomorphism-factors)

## An involution on each face

Write \(\tau=a^{-1}d\). Initially it exchanges disjoint pairs of darts, because the rank-one and rank-three crossings commute in four-circuits. At an \(a\)-join the chosen pair is \(u,j=\tau(u)\). It consists of different sites, so multiplying \(\tau\) on the left by \((u,j)\) erases exactly that transposition. At a \(d\)-join, \(j=d^{-1}a(u)=\tau^{-1}(u)\), and right multiplication erases precisely that transposition. The final relative permutation is still an involution.

Each join merges two cycles of the modified rotation. Its new cycle contains both old cycles, so the joint orbits of the two rotations can only coarsen. Both rows preserve each original triangle. Initially these orbits are its six darts, since the first rotation cycles through each triple and the second interchanges the two sides. Thus each final joint orbit has exactly six darts. On it the first rotation has cycle type \((3,3)\) or \((6)\). The second has type \((2,2,2),(4,2)\) or \((6)\). The count \(X_6\) in the forward inequality can be further restricted to these types, exact orbit sizes, and the involution condition.

## Full group test on a registered pair

For any two connected plane maps, put one generator \(y_e\) at each edge pair, with one reference generator set to one. At dart \(p\) put
\[
 w_p=y_{e(a p)}y_{e(p)}^{-1}.
\]
There is one relation \(\prod_{p\in C}w_p=1\) for each cycle \(C\) of \(\tau=a^{-1}d\), multiplied in cyclic permutation order. The registered table gives \(S^3\) exactly when this group is trivial. In the flag image every relation is \(w_p=1\) or \(w_pw_q=1\). Each edge name occurs twice positively and twice negatively before erasing the reference generator and freely reducing. A spanning tree of equalities from fixed points of \(\tau\), on the edge pairs with links \(e(p)e(ap)\), is one sufficient certificate.

First collapse the spherical three-colour subcomplex \((1,J,a)\) in the dual edge-and-disk presentation. With one oriented remaining edge generator \(x_p\) per dart, the relators are the positive words on cycles of \(d,Jd,a^{-1}d\). Glue the polygons of the first two families along their identically named edges with opposite boundary orientations. The initial endpoint of \(p\) has class \(e(p)\), since at the terminal endpoint of the preceding edge the lists have respective successors \(p,Jp\). The endpoint of \(p\) is therefore \(e(dp)\). The polygons give a closed connected surface. Their corner wedges form one circle at each paired vertex, its edges are connected because \(J,d\) are transitive together, and its Euler characteristic is \(m-2m+c(d)+c(Jd)=2\) by planarity of the second map. The first two sets of word relations therefore say precisely that \(x_p=y_{e(p)}^{-1}y_{e(dp)}\) with one normalized potential. Face relations allow path-independent integration from the reference vertex, expressing the potentials in the edge labels and giving the inverse substitution. In a third-family word each positive end \(y_{e(dp)}\) is followed by \(y_{e(\tau p)}^{-1}\), and \(d(p)=a(\tau p)\). Cyclically shifting the word gives the asserted weights.

The dual presentation computes the fundamental group of the compact orientable three-manifold obtained by truncating the vertices. If it is trivial, the long exact sequence of the pair and Poincaré–Lefschetz duality force all boundary surfaces to have vanishing first homology. Each is a sphere. Capping them gives a closed simply connected three-manifold, hence \(S^3\). Conversely removing open vertex balls from \(S^3\) preserves simple connectivity. [Dual presentation and vertex links](universal-periodic-sphere-anchor.md#a-sphere-test-inside-the-chamber-stabilizer)

## Multiplying the number of successful registrations on fixed shapes

Let \(B_m\) maximize the successful registrations taking one specified source dart to one specified target dart, over pairs of rooted connected plane maps on \(m\) edges. Because the pointed second map has trivial automorphism group, all these registrations give distinct fourth rows. For source and target shapes chosen independently in sizes \(m,n\), form a vertex sum on each side, splicing immediately after the root dart \(u\) in the first block and immediately before the root dart \(v\) in the second. The input registrations match these marks. Their disjoint union is a registration of the two fixed spliced maps, rooted at \(u\), and distinct input pairs give distinct bijections by restriction to the named blocks.

On the full tables this simultaneously replaces both rotations \(s=a,d\) by \(s(u\ s^{-1}v)\) on the disjoint union. Cancel the resulting \((a,d)\) 2-dipole at the black \(u\) and white \(v\), whose complementary squares come from the different initial components. The result is the coloured connected sum of the original two spheres at those chambers: each of the four colours connects the old external neighbours. The two removed tetrahedra are embedded balls, because their four vertices have distinct colours. Thus the spliced table gives a sphere. In particular \(B_{m+n}\ge B_mB_n\), and \(B_m\ge\max X(M,L)/(2m)\) by pigeonholing the image of a single dart. Fekete's lemma gives
\[
 \lim_{m\to\infty}\frac{\log B_m}{m}
   =\sup_{m\ge1}\frac{\log B_m}{m}
\]
as an extended real number. A successful registration at every size exists by taking identical rotations on any connected plane map. Thus arbitrarily large rates on individual rooted pairs propagate to all sufficiently large sizes in this model.

The [local move verifier](verify_zero_cost_page_joins.py) compares both sides of a switch with their common dipole reduction. The [flag and block decoder](verify_page_block_decoder.py) reconstructs original facet maps and compares their Regina isomorphism signatures on one-vertex and simplicial inputs, including nonspheres. These checks exercise the proof in the presence of loop and parallel-edge blocks.

## An independent choice at every joining face

There is an enrichment at precisely the same \(24n\) tetrahedra. The \(6n\) original transpositions of \(a^{-1}d\) are the three corners of each of the \(2n\) paired old faces. Use these as common edge names in two multigraphs. In the first, a corner joins the incident tetrahedra across its face. In the second, it joins the two geometric edges meeting at that corner of the triangle. Loops are allowed in either graph.

All possible outcomes of the two joining phases on a named input are in bijection with **pairs of edge-disjoint spanning trees**, one in each graph. Indeed each join uses an untouched transposition. In either map the components now containing its two darts are determined by the previous merges of that map, exactly as in graph contraction. Its endpoints for the first map are the original tetrahedra, and for the other they are the original geometric edges. The join is legal exactly when these endpoints still lie in different components. Conversely the transpositions of any two disjoint spanning trees can be used, in any order within either phase. The two final rotations are the original rotations multiplied on the right by their respective products of disjoint transpositions. Those products also decode the selected trees once the block inverse restores the old rotations.

Fix any spanning tree of the original dual multigraph \(D_T\) and choose any of three corners independently at each of its \(n-1\) faces. These give a first tree. Removing those chosen IDs still leaves the second graph connected. At every triangle its three geometric edge names were cyclically connected by its three corners. After at most one deletion the remaining corners still connect all three names, including repeated names. Before deletion this graph was connected, since the tetrahedra form a connected complex and the six edges of each tetrahedron are connected through its triangular faces. A second spanning tree therefore exists. There are at least \(3^{n-1}\,t(D_T)\) distinct named outputs over each sphere \(T\), where \(t\) counts ordinary spanning trees with edge multiplicity.

The exact flag inverse is equivariant under dart renaming. Isomorphic registered outputs from the same input can differ in these tree choices only by an automorphism of that input's flag table. A colour-preserving automorphism of a connected flag table is determined by the image of one chamber, so there are at most \(24n\) choices. Different input sphere types have disjoint images. Consequently the sum of the counts of isomorphism classes of successful registrations of the restricted shapes is at least
\[
              \frac{3^{n-1}}{24n}\sum_{[T]}t(D_T),
\]
where the sum is over all uncoloured sphere types with exactly n tetrahedra. This multiplies the existing sphere count at fixed flag size. The factor alone has bounded logarithm per tetrahedron.

## A single free product for the sphere count

Set \(V=C_2\times C_2\) and
\[
 G=\langle s_0,s_1,s_2,s_3\mid s_i^2=(s_0s_1)^2=(s_2s_3)^2=1\rangle=V*V.
\]
Here the rows of the named crossings in order are \(1,J,a,d\). The first commuting relation follows from the dart pairing and the second from the final involution \(a^{-1}d\). Both relations hold on both shores. Thus **every sphere produced by the universal encoding gives an index-\(24n\) subgroup class in this one virtually free group**. The passage from the four involutions to this quotient identifies exactly the same based actions and unbased conjugacy classes for actions satisfying its relations. The first factor acts freely. The second has orbits of size two or four, and a two-site orbit has stabilizer generated by \(s_2s_3\). The subgroup \(\langle s_0,s_2,s_3\rangle\) has orbits of size exactly twelve, the flags over one original triangle after the joins. The original oriented uncoloured tetrahedron also has its separate dictionary in \(A_4*_{C_3}S_3\). [Original flag action and mirrors](mother-group-permutation-coordinates.md)

There is a direct normal-generation test in \(G\). If \(f\) darts are fixed by \(a^{-1}d\), the quotient of the Bass–Serre tree by the point stabilizer \(H\) has \(4m\) edges, \(m\) vertices for the first factor, and \(m+f/2\) for the second. Its edge groups are trivial. Exactly \(f\) vertex groups are copies of \(C_2\). The remaining vertex groups are trivial. Consequently
\[
 H\cong F_{2m+1-f/2} * \mathop{*}_{i=1}^{f} C_2.
\]
Kill these \(C_2\) factors and impose in \(H\) one conjugated return around every alternating circuit between a generator from the first factor and one from the second. This yields the full truncated manifold group. Indeed contracting each of the two families of filled commuting-colour polygons to its centre gives the incidence graph above, with one edge per meeting chamber, up to homotopy. Equivalently, attach the polygons to the chamber graph first. Their union consists of disks meeting at individual chambers and retracts up to homotopy to this incidence graph. Their boundaries impose exactly the torsion returns on the two-site orbits and the already imposed commuting relations on four-site orbits. The remaining four families of dual disks are precisely the cross-factor circuits. Thus a sphere is equivalently detected by normal generation in the actual chamber stabilizer. The corner-word presentation above gives this same quotient with \(m-1\) generators and words of length at most four on the universal image.

Even the twelve-site restriction can be incorporated in a fixed amalgam of finite groups. Number the six darts above a triangle so the initial rotations are \(a_0=(0\ 1\ 2)(3\ 5\ 4)\) and \(d_0=(0\ 3)(1\ 4)(2\ 5)\). Such numbering exists because \(d_0\) exchanges the two triples and conjugates \(a_0\) to its inverse. Give each of the three transpositions of \(a_0^{-1}d_0\) one of three statuses, unused, assigned to the first tree, or assigned to the second. Multiply the two original rows on the right by their respective assigned transpositions. On the twelve local chambers take the crossing permutations for the three rows \(1,a,d\) on the two shores. Form the diagonal group \(D\) generated by these three permutations across the resulting 27 representations. Every local triangle of every normalized input is one of these representations up to renaming. The action therefore factors through the *fixed* virtually free amalgam
\[
                      D*_{\langle s_0\rangle}\langle s_0,s_1\rangle
                        =D*_{C_2}V .
\]
This version absorbs local face constraints into finite actions and leaves the opposite dart pairing to sew those actions together. The sphere predicate and the inverse from the registered maps are still required. The relative identifications of the two maps, unlike simultaneous renumberings of the whole action, genuinely change its subgroup class when they survive the map automorphism quotient.

The [corner-word and product verifier](verify_edge_registration_words.py) agreed with independent Regina recognition on 2,328 registered map pairs, including all pairs through two edges. It also checked 150 products. For explicit pairs with many successful registrations the path and its planar dual admit at least \(3.37^m\) rooted registrations at every sufficiently large \(m\), and at most \(96m\) can give the same uncoloured triangulation. [Tree pairs and the meander injection](fixed-tree-dual-tree-square-spheres.md)

For a fixed further quotient the sphere condition becomes torsion generation of the stabilizer alone. [Four-generator Coxeter group and both counting inequalities](torsion-generated-four-generator-coxeter.md)
