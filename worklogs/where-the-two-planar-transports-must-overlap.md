# Where the two planar transports must overlap

Use the [adaptive signed presentation](the-signed-presentation-for-two-adaptive-block-transports.md) on a fixed black tree \(R,V\). Write \(Q=AVB\), \(U=A^{-1}Q=VB\), and put
\[
 K=o(A,Q,R),\qquad L=o(V,B),\qquad
 j=c(R)-o(A,R)-o(Q,R)+K.
\]
Here \(o\) denotes the number of joint orbits. In a sphere the maps \((A,R)\) and \((Q,R)\) are planar in every component, in the orientation convention of the signed presentation. Build a bipartite graph on these two kinds of components. Give it one edge for every \(R\)-cycle, joining its incident components. This graph has \(K\) components and cycle rank \(j\).

**Every sphere also satisfies**
\[
 \begin{gathered}
     \text{the polygon surface of } W(V^{-1}),W(B)
                      \text{ is planar in every component},\\
     c(U)=K+L-1,\qquad o(R,U)=K,\qquad j\le L-1.                    \tag{1}
 \end{gathered}
\]
In particular the \(K\) components carrying \(A,Q,R\) and the \(L\) components carrying \(V,B\) meet along a **tree** of \(U\)-cycles. If the red overlap is a forest (\(j=0\)), the two initial planarity tests and the first two exterior tests in (1) are also sufficient for spherehood. Joint variation with \(j\le s\) gives at most \(\exp(O(p))(p+1)^{O(s)}\) named actions up to simultaneous relabelling.

## Merging the potentials

Replace the two gradient systems in the signed presentation by differences in one set of generators \(l_r\) on the red cycles. Normalize one \(l_r=1\) in each joint \(A,Q,R\)-orbit. For example send a normalized \(x_r\) to \(l_{r_0}^{-1}l_r\) with \(r_0\) its \(A,R\) reference, and do the analogous substitution for \(t\). The images generate the new free group of rank \(c(R)-K\): follow a path through \(A\)- and \(Q\)-components from each joint-orbit reference. The image of the relator at a \(B\)-cycle is the product of \(l_{r(i)}^{-1}l_{r(Ui)}\) in \(B\)-order.

For the moment normalize just one global \(l_r\). Since \(U=VB\), a cyclic shift gives the equivalent \(B\)-word with letter
\[
                   u_i=l_{r(Vi)} l_{r(i)}^{-1}.
\]
The pure \(u_i\) generate the free group of global red potentials subject only to \(W(V^{-1})\). Indeed within each \(V\)-cycle those gradients telescope in inverse order and determine all red potentials relative to any one of them. The red–blue incidence graph of \(R,V\) is a tree, so propagation from a root gives all red potentials without any further relations. The resulting quotient before the remaining \(K-1\) references are normalized is exactly the two-family polygon group \(W(V^{-1}),W(B)\). Its glued polygons have \(c(U)\) vertices and \(L\) components, as the relative product is \(VB\). With \(g\) the sum of their genera, the group after identifying all vertices has first Betti number \(2g+c(U)-L\).

The joint red components and the exterior components both contain each of their \(U\)-cycles in full. Their bipartite incidence graph, with one edge per \(U\)-cycle, is connected by transitivity of \(R,V\). Therefore \(c(U)-L\ge K-1\). The quotient must become trivial after the remaining \(K-1\) references are normalized if the input was a sphere. Comparing its first Betti number proves \(g=0\) and \(c(U)=K+L-1\). Repeating the connected-graph inequality with the finer \((R,U)\)-orbits gives \(o(R,U)\le K\), hence equality. This proves the tree and planarity assertions.

The signed presentation has \(c(R)-K+j\) generators. Under the exterior planarity just proved, Euler gives \(c(V)+c(B)+c(U)-p=2L\), hence \(c(B)=c(R)+L-K\). The sum of its \(c(B)\) relator rows vanishes in abelianization, since the signed differences telescope separately on all sites. Trivial homology therefore requires \(c(R)-K+j\le c(B)-1\), giving \(j\le L-1\).

If \(j=0\), the two free groups before adding the \(B\)-relations have equal finite rank: the surjection merging the potentials is an isomorphism by Hopficity of finitely generated free groups. Alternatively decode the two original potentials inductively along the red overlap forest. Under the exterior planarity and tree tests the globally normalized polygon group is free of rank \(K-1\). Send every \(l_r\) in the same joint component to one common generator, with the global reference normalized. This surjects onto a free group of rank \(K-1\) because \(U\)-steps stay in the component. It is again an isomorphism. Setting one reference equal to 1 in each component kills this group. This proves sufficiency.

For a sphere the original crossing genus is the genus of another map that can be computed before the exterior is chosen. Namely, let \(C=R^{-1}V\) be the full face cycle. Then
\[
 2 g_C(B)=p+1-c(B)-c(BC)=p+2K-c(R)-c(U)-c(R^{-1}U).
\]
Here \(BC\) is conjugate to \(R^{-1}U\) and the exterior identities give \(c(B)=c(R)+c(U)+1-2K\). The last expression is twice the sum of the genera of the \(K\) connected red maps with rotations \(R^{-1},U\).

## Simultaneous crossings in one connected red component

There is a gluing operation compatible with the exact group. From two sphere constructions choose one \(R\)-cycle in each and concatenate their two cyclic lists, preserving the order of each list. Take disjoint unions of \(A,Q,V\), hence also of \(U,B\). The black shore is the wedge of two trees at the new red vertex. Each of the two planar interior maps is a wedge of planar maps at a vertex with contiguous cyclic lists, so stays planar. Choose the shared red vertex as the reference for both its \(A,R\) and its \(Q,R\) components on both sides. Formula (2) of the [signed presentation](the-signed-presentation-for-two-adaptive-block-transports.md) is then exactly the free product of the two groups: every \(B\)-cycle stays on its original side, and the only common potential is 1. This proves spherehood without any interaction hypotheses on the non-reference interior pieces. It also preserves tree white shores if both original white shores were trees.

The red overlap rank and the genus of the relative red map add, since both constructions wedge at a single red vertex. In particular use pieces from the [three independent site choices](three-independent-site-choices-for-a-crossing-sphere.md) to realize arbitrary many disjoint crossing three-cycles on a single black template, with their locations chosen independently in their own pieces. Wedge at red vertices in the components carrying the crossings to pack those components together. The tetrahedron counts add. A transitive black rotation pair has at most \(2p\) relabellings on the doubled sites, then forgetting the two shores and four colours costs at most 48. Thus even repeated pieces preserve the product of their labelled choices up to this polynomial loss. With a separate supply of sites for each piece this construction gives exponential growth in the total size.

## What the overlap costs in an unmarked encoding

A connected planar piece of \(m\) edges with its edge and vertex types takes \(O(m)\) bits: root a plane spanning tree, record the unused half-edges in its corners and their noncrossing pairing in the complementary disk. First take the bipartite overlap graph of the two kinds of red planar components. Mark a spanning forest and cut the \(j\) nontree identifications. Each cut can be reinserted with a pair of named slots and a cyclic phase, at cost at most \((p+1)^{3j}\) in all. A slot is a marked \(R\)-cycle of a planar piece. On each of the remaining trees root the pieces. Their chosen roots order the slots by a deterministic traversal; recording parent slots, unused slots and the ordered component tree costs \(\exp(O(p))\). Each tree edge identifies the two sides of a cyclic \(R\)-orbit, at most its length many rotations (at most twice that length if orientation conventions are forgotten). The lengths of all matched slots sum to \(p\), giving at most \(\exp(O(p))\) phases. This reconstructs \(R,A,Q\), and therefore \(U\), on each red component. Roots and flags for all pieces cost at most \(\exp(O(p))\) since the piece sizes sum to \(O(p)\).

Next glue the recovered red components to the planar \((V,B)\)-pieces along their \(U\)-cycles. The exterior component graph from (1) is a tree. Each red component already has a labelled description with a deterministic order on its exposed \(U\)-cycles. The same rooted-tree and phase encoding therefore costs \(\exp(O(p))\) across this entire second gluing. This reconstructs all permutations up to simultaneous relabelling. On a specific labelled transitive black tree each output lifts back in at most \(p\) ways through its centralizer. Consequently \(\exp(p f(p))\) successful choices with unbounded \(f\) require examples with \(j=\Omega(p f(p)/\log p)\). There must be at least that many independent cycles where the two kinds of red planar pieces meet, and at least \(j+1\) exterior components.

### Counting only identifications that remain to be specified

There is a sharper bound when two planar layers share some recorded connections. Select any set of pairs of sites \(i,j\) such that in the first map a word in \(A^{\pm1},R^{\pm1}\) sends \(i\) to \(j\), and in the second a word in \(Q^{\pm1},R^{\pm1}\) does the same. Write \(\ell\) for the sum of both word lengths over the chosen pairs, omitting loops from a site to itself. Cluster the sites under the \(R\)-cycles and the undirected selected pairs, and write \(e\) for the number of clusters. Each cluster lies inside one component of each planar map. The incidence graph of these components with one edge per cluster has rank
\[
                     j'=e-o(A,R)-o(Q,R)+K\le j .
\]
The number of sphere actions admitting such a certificate with total word length at most \(\ell\) and \(j'\le s\) is at most \(\exp(O(p+\ell))(p+1)^{O(s)}\).

To encode the certificate, at each site record the words for incident pairs, in both directions, in local lists. Use the same list order at corresponding sites in both copies. Each copy knows its own words and can follow them in its planar map. Unary counts and a four-letter alphabet cost \(O(p+\ell)\) bits. The red rotation and the lists determine each cluster together with its slots. After one site in the cluster has been identified between the two planes, its neighbours are determined by rotating and following corresponding list entries, in both directions. Thus one cluster of \(a\) sites costs at most \(a\) possible relative identifications, and these sizes sum to \(p\). Apply the preceding cut-and-tree encoding to the cluster incidence graph in place of the individual red-slot graph. This gives the stated bound and counts an action as soon as it has one such certificate.

For example, sites where \(Ai=Qi\) give common one-step arrows even when their endpoints are on different red stars. If they span all the redundantly matched red stars, their synchronized paths remove the apparent factorial freedom in \(j\). More specifically in one connected \(A,R\) and one connected \(Q,R\) component (\(K=1\)), suppose sites fixed by both \(V\) and \(B\) have arrows \(i\to Ai=Qi\) whose projections connect all the red stars. The single-site words (2) identify the two systems of potential differences along a spanning tree, so make the merger an isomorphism after those relators. The exterior planarity and tree tests then suffice for spheres. This gives a simultaneous elementary cancellation using \(O(p)\) arrows. Its \(j'\) is zero even when its original \(j=c(R)-1\) is linear. A factorial lower construction requires retaining identifications whose entropy survives this decoding.

## Paired exchanges of red edges

As an application suppose \(R\) is a fixed-point-free matching, and **both** \(A,Q\) commute with \(R\). For a sphere their induced actions on the set of red pairs are partial matchings. In fact let a cycle of the induced action of \(A\) have length \(m\). On its \(2m\) sites the cycle counts for \(A,AR^{-1}\) are both at most two. The first planar link equality requires their sum to be \(m+2\), so \(m\le2\). If \(m=2\), both are products of two transpositions, giving a choice between the two bijections of paired sites. The same holds for \(Q\). Form the alternating graph of these two partial matchings of the red pairs. In a closed even alternating cycle, allowing a doubled edge, the product \(A^{-1}Q\) has two orbits on red pairs in one joint red component. This violates \(o(R,U)=K\). Every surviving component is therefore an alternating path, including isolated vertices.

Such paths, the sites in each red pair, and all choices of local swaps and identifications have only exponentially many types in aggregate length. The red overlap graph in this case is a forest as well: for one path on \(m\) red pairs the two partial matchings have \(m-1\) edges altogether, so the sum of their numbers of orbits is \(2m-(m-1)=m+1\). Hence \(j=0\), and the general count applies. Arbitrarily choosing a first-layer exchange of pairs can still be tested with unrestricted \(Q\).

## Interchanging the two planar maps

The transformation \((R,V,A,Q)\mapsto(R,V^{-1},Q,A)\) gives an involution on the class of spheres when the white tree condition is omitted. The new second-layer transport is \(B'=VU^{-1}=UB^{-1}U^{-1}\). At site \(Ui\) the new segment retraces the old one from \(Ui\) through \(Qi\) to \(i\), with the roles of the two independent potential systems exchanged. The \(B'\)-cycle reads the reversed word. Both initial planarity tests are exchanged and the truncated presentations are isomorphic whenever they pass. In particular bounds that rely only on a small rank \(c(R)-o(A,R)\) transfer to \(c(R)-o(Q,R)\). [Old-rank count and encoding](old-surviving-rank-and-simultaneous-two-block-transports.md)
