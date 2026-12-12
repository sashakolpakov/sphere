# Sphere tables from three set partitions at two tetrahedra per site

Let \(V\) have \(n\ge1\) sites. Give it three ordered set partitions \(A,B,C\), whose blocks may have any positive size. Write \(A(v),B(v),C(v)\) for the blocks containing \(v\). For each pair of partitions form the bipartite incidence multigraph, with its blocks on the two sides and one labelled edge per site. Require all three incidence graphs connected. A certificate for the fundamental group below uses only the sets. The planar embedding question for these sets can be decided before enumerating cyclic orders.

## Which triples produce spheres?

Take the disjoint union of the three incidence graphs. Pair the two copies of each block, matching their incident edges by the identity on sites. Require a spherical rotation system on each graph such that matched copies read opposite cyclic orders. This is exactly Synchronized Planarity with one pipe per block, a matching of all the graph vertices. The existence test takes quadratic time in \(n\) by the theorem of Bläsius, Fink and Rutter. The decision result counts a successful triple once even when it has multiple compatible embeddings. [Problem definition and algorithm](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2021.19)

Given compatible embeddings, let \(S_0,S_1,S_2\) be the permutations cycling the occurrences at the blocks of \(A,B,C\), respectively. At the row with missing index \(i\), and with \((j,k)=(i+1,i+2)\bmod 3\), take rotations \(S_j\) and \(S_k^{-1}\) on its two sides. This uses each block in opposite senses in its two drawings. Equivalently, for the connected pairs the three tests are
\[
 c(S_j)+c(S_k)+c(S_j^{-1}S_k)=n+2,
\]
where \(c\) counts permutation cycles. Construct two tetrahedra \(v^+,v^-\) for each site with vertices coloured \(0,1,2,3\). Across the face opposite \(3\), glue \(v^+\) to \(v^-\). Across the face opposite \(i\in\{0,1,2\}\), glue \(v^+\) to \(S_i(v)^-\). Every gluing preserves the colours. The incidence graphs' connectivity ensures connectivity of this tetrahedral table.

The colour-3 faces form a triangle complex \(P\) with three vertices and one triangle per site. Its physical edges opposite row \(i\) are the \(S_i\)-cycles, exactly the designated blocks. Orient the three edge families cyclically around the colour triangle. Truncating all colour-3 vertices gives an orientable compact manifold \(W\) retracting onto \(P\). Indeed the other three vertex links are the capped ribbon incidence graphs: in the \(3,j,k\) residue their Euler characteristic is the displayed cycle count minus \(n\). The three faces of each truncated tetrahedron match the retraction given by normalizing the three old vertex coordinates. Edge links are circles in this coloured table. Thus simple connectivity of \(P\) implies that all components of \(\partial W\) are spheres by Poincaré–Lefschetz duality and the exact sequence of the pair. Capping recovers a closed simply connected orientable three-manifold, hence \(S^3\). Conversely a sphere table leaves only punctures after truncation and \(P\) has trivial group. When this holds, the number of caps is \(\chi(P)=3+n-|A|-|B|-|C|\), where partition sizes count blocks.

For a chosen site \(v_*\), collapse two sides of its triangle as a spanning tree. Its triangle relation kills the remaining side. The group is
\[
 \left\langle a_x,b_y,c_z \ \middle|
 a_{A(v_*)}=b_{B(v_*)}=c_{C(v_*)}=1,\quad
 a_{A(v)}b_{B(v)}c_{C(v)}=1\ (v\in V)\right\rangle .                \tag{1}
\]
Let \(Q_n\) count ordered partition triples modulo simultaneous renaming of sites with the three connected incidence graphs, a positive Synchronized Planarity decision and trivial group (1). Then
\[
                            S_{2n}\ge Q_n/48.                         \tag{2}
\]
Indeed, start with an uncoloured output. The vertex colouring on one tetrahedron propagates across all faces, giving at most 24 global colourings. The choice of the positive tetrahedron shore gives at most two more readings. Each reading recovers the sites as the colour-3 face pairs and their three physical edge partitions. This also recovers all three permutations up to simultaneous conjugation. In particular, if \(E(A,B,C)\) counts the compatible labelled **rotation systems** (each determined by the cyclic lists, irrespective of how disconnected drawings are positioned), the stronger right hand side of (2) is
\[
 \frac1{48}\sum_{[(A,B,C)]}
       \max\!\left\{1,\frac{E(A,B,C)}{|\operatorname{Aut}(A,B,C)|}\right\},                 \tag{3}
\]
with the sum over the same successful triples. This forgets the full three-dimensional construction at bounded cost. Every dipole-free sphere crystallization occurs among the rotated triples since its three-colour residues are connected. The [linear-forest enrichment](sphere-registrations-from-three-linear-forests.md) converts differing rotations to ordinary tuples of paths at linear size.

## A free group on the overlap components

Let \(H\) be the *simple* bipartite support of the \(A,B\) incidence graph. Its edges are the occupied pair cells \((x,y)\). Form another bipartite multigraph \(D\) whose vertices are those cells and the blocks of \(C\), and whose edge at site \(v\) goes from \((A(v),B(v))\) to \(C(v)\). Name its \(t\) components, and give an edge \(e\) of \(H\) the component label \(\lambda(e)\) of its cell vertex. All these operations precede any choice of rotations.

For each component \(s\) use a letter \(d_s\). Set the letter at the reference edge to one. Orient \(H\) from \(A\) to \(B\). To a walk assign, in order, \(d_{\lambda(e)}^{-1}\) on a forward traversal and \(d_{\lambda(e)}\) on a backward traversal. Choose a spanning tree of \(H\) containing the reference edge, and take based fundamental cycles (tree path from the reference \(A\)-vertex, nontree edge, and tree return). **The group (1) is presented by the remaining \(t-1\) letters and the walk words of those cycles.** In (1) all \(c_z\) at the same occupied pair cell coincide, and hence those on a whole component coincide. After these eliminations there is one equation per edge of \(H\). Put \(X_x=a_x^{-1}\) and \(Y_y=b_y\). This equation becomes \(Y_y=X_x d_{\lambda(x,y)}^{-1}\). Starting at \(X_{A(v_*)}=1\) integrates these potentials along the tree, and the tree's reference edge sets \(Y_{B(v_*)}=1\). The remaining equations are exactly the asserted walk words. This argument holds in arbitrary groups.

It follows that two sizeable classes need no group recognition at all.

* If \(D\) is connected, every synchronized planar triple gives a sphere, regardless of the three lists of block sizes or the cyclic orders.
* If \(D\) has two components, label the nonreference one by 1 and the reference one by 0. Around each fundamental cycle take the signed sum of these labels. With \(h\) the gcd of their absolute values, the group is cyclic of order \(h\), with zero denoting the infinite cyclic group. Every synchronized planar triple with \(h=1\) gives a sphere at the same \(2n\) cost. This uses the integral gcd, including the possibility that no individual basis cycle has sum one.

For higher \(t\), one sufficient certificate is an ordering of the nonreference letters and selected cycle relations such that, after killing earlier letters, each relation is conjugate to the next letter or its inverse. This kills all generators. More generally the exact condition is normal generation in the displayed free group. One can change cyclic orders freely within a certified triple provided the three planar embeddings remain compatible.

[Independent native verifier](verify_triangular_partition_sphere_transfer.py) constructs all labelled permutation triples through four sites and reads back the physical edges and face gluings. Of 14,049 triples, 2,815 satisfy the three connected planar tests. Regina recognizes 2,191 sphere tables and 624 other tables there, agreeing in every case with (1) evaluated independently. The verifier also compares the component presentation with (1) on 1,867 connected-support partition triples through four sites and checks cyclic groups of orders two through twelve at larger sizes. These are labelled regression counts for the transfer, not growth estimates.
