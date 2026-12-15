# Four positive cycle families on a tree shore

Fix the black shore of a four-coloured table. Its named matchings from black to white are \(R,TV,1,T\), in colour order. Permutations compose from right to left. Let the bipartite graph of the \(R\)-cycles and \(V\)-cycles have one edge for each black site incident to its two cycles. Suppose it is a tree on \(p\) edges. The group of the vertex-truncated space has the following explicit presentation. For a permutation \(P\) of the sites write \(\mathcal W(P)\) for the set of positive words \(y_i y_{P(i)}\cdots y_{P^{d-1}(i)}\), once per cycle of length \(d\). Then the group is

\[
 \left\langle y_1,\ldots,y_p\mid
 \mathcal W(T),\ \mathcal W(TV),\ \mathcal W(TR^{-1}),\ \mathcal W(TVR^{-1})
 \right\rangle .                                                     \tag{1}
\]

In particular the test applies regardless of the number of white shore components. Triviality of (1) is equivalent to \(S^3\). [Native sphere criterion](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)

To see the word order, first attach all the dual polygons for the 02 and 13 circuits. The filled circuits are disks. Distinct disks of the same type are disjoint, and disks of opposite type meet at individual chamber centres. Their union is homotopy equivalent to the incidence graph with a vertex for every disk and one edge for each common chamber centre. One can obtain this equivalence by replacing each disk relative to its marked boundary vertices by a star joining them to its centre. The edges for the black chamber centres form the given spanning tree. Collapse them and orient each remaining white edge \(y_w\) from its 13 disk to its 02 disk. On a mixed circuit with \(i\in\{0,2\}\) and \(j\in\{1,3\}\), cross the white centre \(w\) in this direction, go back by colour \(i\), then forward by colour \(j\). The intervening black edge has been collapsed. The next white letter is \(y_{f_j f_i^{-1}(w)}\), with the same sign. The four choices produce (1).

## Two closed surfaces in the presentation

Put \(C=VR^{-1}\). Both \(C\) and \(RV\) are full \(p\)-cycles. The face permutation of the bipartite map with rotations \(R,V^{-1}\) has one cycle because the graph is a tree. Inverting a vertex rotation or reversing all the rotations still gives a plane tree with one face. These facts give the two assertions, including when one vertex class contains leaves.

Take just \(\mathcal W(T),\mathcal W(TC)\) in (1). They present the oriented closed surface group of genus

\[
                       g=\frac{p+1-c(T)-c(TC)}{2}.                  \tag{2}
\]

Here \(c\) counts permutation cycles. For two general positive families \(\mathcal W(A),\mathcal W(B)\), make one polygon per cycle and read the second family's relators inversely. Glue the oppositely oriented occurrences of each \(y_i\). At each vertex the corners make a circle. Following the two corners at a time induces \(A^{-1}B\) or its inverse up to conjugacy, so there are \(c(A^{-1}B)\) vertices. If \(A^{-1}B\) is a full cycle there is one vertex and the surface is connected. Its edge generators and face relators then give precisely this presentation. Euler characteristic gives (2). The same argument for the other two families \(TR^{-1}, TV\) works because \((TR^{-1})^{-1}TV=RV\) is a full cycle.

It follows that **every** black tree admits the \(\mathrm{Cat}(p)\) permutations \(T\) with \(c(T)+c(TC)=p+1\) as sphere completions. Their first two selected families already kill the entire group. The count is the noncrossing-partition bijection for a full cycle, equivalently the geodesics from \(1\) to \(C^{-1}\) in transposition length. This gives distinct named completions whenever the pair \(R,V\) has trivial centralizer. [Biane's bijection](https://doi.org/10.1016/S0012-365X(96)00139-2)

There is also a uniform necessary bound for *all* successful \(T\) on this tree:

\[
           g\le k:=\min(p-c(R),p-c(V))
             =\min(c(V)-1,c(R)-1).                                  \tag{3}
\]

Indeed the abelianized relator rows of a positive family are indicator vectors of permutation cycles. Right multiplication by one transposition splits one row into two whose sum is the old row, or merges two rows into their sum. The new row span modulo the old span has dimension at most one. With \(A=T,B=TVR^{-1}\), compare \(TV\) to \(A\) and \(TR^{-1}\) to \(B\). Their respective distances by right transpositions are both \(p-c(V)\), the second by conjugacy invariance. Thus the two additional families can kill at most \(2(p-c(V))\) dimensions in the \(2g\)-dimensional abelianization of the surface group. Comparing \(TV\) to \(B\) and \(TR^{-1}\) to \(A\) gives \(2(p-c(R))\) instead. A tree has \(c(R)+c(V)=p+1\), which proves (3).

For a fixed \(C\), the permutations of genus at most \(k\) in (2) number at most \(\exp(O(p))(4k)!\), taking \(0!=1\). The associated bipartite map with vertex rotations \(T,(TC)^{-1}\) has one face and genus \(g\). In a common labelled-edge convention, its face permutation is conjugate to \(C^{-1}\). More explicitly choose the rotations \(T^{-1},TC\) instead: their product is exactly \(C\). A root edge and choice of its end determine every edge label in the prescribed face order, so the number of labelled \(T\)'s is at most the number of rooted bipartite one-face maps with this genus times a polynomial root factor. Mark any spanning tree. There are exactly \(2g\) remaining edges by Euler's formula. Encode the plane tree by its contour and distribute the \(4g\) remaining half-edges into the tree corners in cyclic order via unary counts. Pair the named half-edges arbitrarily, at cost at most \((4g)!\). Restore the root and its end. The tree and corner data use \(O(p)\) bits. Summing over \(g\le k\) proves the estimate. Consequently a tree with a vertex class of size \(O(p/\log p)\) has only exponentially many sphere completions, even with the entire white shore free.

## A common split factors the sphere condition

Take two tree shores and fix the candidate equal-valence vertex bijections, so that the black and white plane trees have the same named \(R\)- and \(V\)-vertex sets. Suppose a vertex partition \(U,U^c\) meets exactly one black tree edge \(e_B\) and one white tree edge \(e_W\) across the cut. Suppose the \(R\)-endpoint of each crossing edge is in \(U\). Then **every choice of cyclic phases** makes the four-coloured table a chamber connected sum of two smaller tables, allowing a trivial factor if one part is a single vertex.

Give the first part the black chambers for the edges internal to \(U\) together with \(e_B\), and the white chambers for its internal edges alone. The second part takes the rest. The two rows of colours 0 and 2 preserve the named \(R\)-vertex on each matched pair of sites. The only target with \(R\)-vertex in \(U\) and outside the first part is \(e_W\). Each of these rows crosses the cut at its unique preimage of \(e_W\). Rows 1 and 3 preserve the \(V\)-vertex, so each crosses only on its source \(e_B\). In all four rows the crossing goes from black in the first part to white in the second. Cap the first part with a white tetrahedron and the second with a black tetrahedron, joining one edge of each colour to its cut end. Both tables are connected. On either side the internal part of each shore tree is a connected subtree, since only one edge crosses. Its local shore map after capping attaches one pendant in place of this edge, with its former outside endpoint becoming a leaf. Connectivity of this local shore already gives connectivity of the named coloured table.

Its cap chamber is an embedded tetrahedron because its four vertex colours are distinct. Removing the two cap interiors and identifying their boundaries by colours reconstructs the original table. In the presence of singular vertices, this connected sum takes the connected sum of the corresponding oriented vertex links at the chamber corners. A sphere output requires all factor links spherical. For closed manifold factors the fundamental group is their free product, and then Poincaré proves that the sum is a sphere exactly when each factor is. Conversely summing sphere factors always gives a sphere. Phases in \(U\) and \(U^c\) act on disjoint sets of stars. Capping replaces each crossing slot of a star by the corresponding pendant slot with the same cyclic order, and the artificial leaves have no phase. Therefore the number of successful phase choices for these prescribed vertex bijections is precisely the product of the two numbers for the capped instances. This argument can be iterated on common splits.

## A fixed pair with an exact answer for every registration

Take \(p\ge5\), \(H=\{1,\dots,p-1\}\), \(d=p-1\), \(s=p\). Set \(R=(1\,2\,\dots\,p-1)\), \(V=(d\,s)\) on both shores. Their graph is a tree. Conjugating \(V\) by powers of \(R\) gives all transpositions joining \(s\) to \(H\), hence the shore group is \(S_p\). Fix both shore maps. All completions are determined by \(a\in C(R)\), \(b\in C(V)\) with \(T=a^{-1}b\) after normalizing the colour-2 matching to the identity. Write \(a=R^j\), \(b=\tau V^\epsilon\), where \(\tau\) fixes \(d,s\). Thus \(T=\bar P V^\epsilon\) where \(\bar P\) fixes \(s\) and restricts to \(P=R^{-j}\tau\) on \(H\). Conversely each \(P\in S_H\) occurs exactly once for each \(\epsilon\): \(P(d)\) uniquely determines \(j\).

One of \(T, TV\) fixes \(s\), giving \(y_s=1\) in (1). Erasing this letter from any cycle word reads its first return to \(H\). Each of \(T,TV\) now yields \(\mathcal W(P)\), since in one of the permutations the letter \(s\) simply subdivides the arrow out of \(d\). Each of \(TR^{-1}, TVR^{-1}\) yields \(\mathcal W(PR^{-1})\) on \(H\) by the same argument. Therefore **the whole truncated fundamental group**, for every registration, is the surface group of genus

\[
                 \frac{|H|+1-c(P)-c(PR^{-1}|_H)}2 ,
\]

where the cycle counts are on \(H\). Exactly \(2\,\mathrm{Cat}(p-1)\) of the \(2(p-1)!\) inequivalent named completions are spheres. In particular, even with the phase \(j=0,\epsilon=0\) fixed, precisely \(\mathrm{Cat}(p-2)\) of the \((p-2)!\) permutations of the singleton \(V\)-stars give spheres: remove the fixed point \(d\) and apply the same first-return formula. The phases and the point stabilizer are treated explicitly in this calculation. [Extension to two hubs of arbitrary sizes](exact-sphere-transports-between-two-double-stars.md)

One can identify every underlying tetrahedral space as well. The black and white chambers at \(s\) are joined by three colours, namely 0, 2, and the one of 1 and 3 whose matching fixes \(s\). Their remaining matching joins distinct opposite ends, since \(P(d)\in H\). Cancelling this proper three-dipole gives \((R|_H,P,1,P)\) in either case. A connected table with coincident matchings of colours 1 and 3 is the suspension of its common three-colour surface. To see it, subdivide each primal edge from colour 1 to colour 3 once. Every tetrahedron is now two cones on one equatorial triangle. Gluings in colours 0 and 2 agree on the two cones along each common equatorial edge, and the two identical matchings give the same remaining equatorial edge gluings at either pole. Each pole is a single vertex by connectivity of the table after removing either duplicate row. Here the common surface has one rank-edge cycle for \(R|_H\) and Euler characteristic \(1+c(P)+c(PR^{-1}|_H)-|H|\). This gives the suspension of the orientable surface of the displayed genus.

An independent native check built the \(2p\)-tetrahedron tables in Regina 7.4 for all registrations at \(p=5,6,7\). Sphere recognition and the predicted \(2g\) rank of integral homology of the truncated triangulation agreed on all \(1{,}728\) tables. The respective sphere counts were 28, 84 and 264. The check also compares the integral abelianization of (1) with native Regina homology on every completion of two five-edge tree anchors. [Verification script](verify_tree_shore_positive_cycles.py)
