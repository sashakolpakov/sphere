# Guarding simultaneous three-site gluings in the two-block table

Disjoint ternary identifications of a plane tree supply the genus data in the one-face map construction. The [Chapuy–Féray–Fusy correspondence](https://arxiv.org/abs/1202.3252) preserves the graph obtained by identifying vertices around cycles of an odd-cycle permutation. The [face-prism construction](batched-leaf-trisections-in-a-face-prism.md) realizes simultaneous noncrossing identifications on a Heegaard surface in a sphere. Here we record the actual permutation obstructions to direct identification and a different realization in the native two-block action.

## Direct red-star identifications

Choose at most one incident site in each red star of a plane tree \(R,V\). Partition the participating stars into disjoint groups and cycle the chosen sites of each group by a permutation \(A\); either orientation is allowed. On the old layer the permutation \(U=R^{-1}A\) merges each group of \(R^{-1}\)-cycles into a single cycle. Its cyclic order is the concatenation of the original red rotations cut at their chosen sites. Thus the bipartite graph of \(U,V\) is the original black tree with exactly those selected vertices identified.

Every spherical two-block completion, for any new permutation \(B\), forces the map \((U,V)\) planar. This is the old side of the [013 link decomposition](old-surviving-rank-and-simultaneous-two-block-transports.md#the-two-component-counts). The number of possible old triples \(R,V,A\) satisfying that necessary condition, up to simultaneous renumbering, is exponential in the number of old sites. Encode the rooted planar map \((U,V)\) and mark the cut sites on its red cycles. Each interval between cuts is an old \(R^{-1}\)-cycle with its specified site, and the consecutive intervals recover the connecting permutation \(A\). A one-piece cycle can be read as an untouched rotation since cycling a single site induces the identity. Rooting and the cut bits cost exponentially in the number of sites. This is a constraint on the proposed simultaneous **old** gluings; it does not count \(B\).

## Opposite trips through private guard sites

Let \(n=3g\) with \(g\ge1\). The path contains \(2n+1\) red vertices. They alternate guard and active, with a guard at each end. Each red vertex has a left and a right site. Thus there are \(p=4n+2\) sites. The red permutation \(R\) exchanges the two sites at each vertex. The blue permutation \(V\) pairs right to left across each gap and fixes the first left site and last right site. Its incidence with \(R\) is a black tree.

Choose a triple partition of the \(n\) active red vertices and orient it as a permutation \(\sigma\) of those positions. On active right sites \(A\) acts by \(\sigma\); on active left sites it acts by \(\sigma^{-1}\). It fixes all physical guard sites. On one triple, \(R,A\) generate a dihedral orbit of size six, with \(R^{-1}A=RA\) an involution. Its old 023 link is a sphere, and the old letters reduce to one generator \(x_i\) per active right site subject to the triple words \(\mathcal W(\sigma)\). The letter on left site \(i\) is \(x_{\sigma i}^{-1}\) from the \(AR^{-1}\)-transpositions. Thus exactly two free generators survive per triple. Both necessary old marginals in the preceding link theorem are planar. The \(RA,V\) marginal is built from two involutions, and the \(A,V\) incidence graph consists of stars because each moved dart has a private fixed dart as its \(V\)-mate.

Write \(\gamma=(0\,1\,\ldots\,n-1)\). The white incidence graph for \(A\) is a tree exactly when \(\gamma\sigma^{-2}\) is full. Indeed a blue-white edge from one active red position goes from \(\sigma i\) to the intervening guard, and then through that guard to \(\sigma^{-1}(i+1)\). The two end guards close up to one artificial edge when testing connectivity. Removing that edge gives the open white path, and the closed successor on active positions is conjugate to \(\gamma\sigma^{-2}\). Since \(\sigma^3=1\) this is \(\gamma\sigma\). For every partition choose orientations that preserve one cycle by inserting disjoint triples successively in the current face order. Thus the full \((3g)!/(6^g g!)\) supply passes these necessary tests at \(4p\) tetrahedra.

With \(B=1\) the original one-layer table is recovered by removing [proper dipoles](two-return-stars-in-one-imprimitive-parent-suffice.md). Its truncated group is free of rank
\[
                 n+1-c(\sigma)-c(\sigma\gamma^{-1}).
\]
To see this, the \(AV\) words reduce to the existing \(A\) words, since the other darts are private fixed \(V\)-mates. Erasing the guards in \(AVR\) gives \(A K\) where \(K\) visits the right sites in decreasing order and then the left sites in increasing order. Before joining these two paths cyclically, their two rotations are \(\sigma\gamma^{-1}\) on the right and \(\sigma^{-1}\gamma\) on the left. Under the substitution on left letters, the second order is the inverse of the first and its letters are inverse. Every cycle is duplicated with opposite orientation except the cycle through right slot zero. Its two copies are spliced: the switch after right zero enters left \(\sigma^{-1}0\), so the two face words cancel in opposite order. Hence one retains \(\mathcal W(\sigma)\) and every face word of \(\sigma\gamma^{-1}\) except the one through zero. These are the polygons of the usual connected one-vertex orientable surface with one face removed, giving the stated free group. In particular the only successful orientations at \(B=1\) are the positive noncrossing ones.

## A correction with one signed family

Choose any submatching \(J\) of \(R\) and set
\[
               B=V^{-1}A^{-1}J .
\]
The old alternating return \(AVB\) is now \(J\). At an old position \(i\) the two cross-family words in the full table read a round \(X_iY_{Bi}\) or \(X_iY_{BRi}\), with returns \(J\) or \(JR\) on old positions. Here \(X\) and \(Y\) denote old and new letters. At each red edge one of the two returns fixes both sites, giving \(Y_{Bi}=X_{Ji}^{-1}\). The other return imposes no more relations: its transposition word inserts two adjacent inverse pairs. The remaining new-letter words come from \(B\). Inverting them and relabelling by \(J\) gives precisely the \(AVJ\) cycle words in the \(X\)'s, since \(JB^{-1}J=AVJ\).

Erase the guard letters. On the active left and right darts let \(a\) denote \(A\) restricted there, let \(L\) exchange the two darts at each active red position selected by \(J\), and let \(S\) swap right site \(i\) and left site \(i+1\) when the guard between them is selected. The two outer guards have no effect on these returns. The first return of \(VJ\) on active darts is \(SL\): exiting to a guard returns along the entry unless the guard connects the two neighbouring active positions. Thus there is an exact signed presentation
\[
 \left\langle x_0,\ldots,x_{n-1}\ \middle|\
        \mathcal W(\sigma),\
        \mathcal W\bigl(aSL;\
           r_i\mapsto x_i,\ \ell_i\mapsto x_{\sigma i}^{-1}\bigr)\right\rangle .
\]
In particular this can give actual crossing sphere completions. For two triples the six of the ten unordered partitions of the ordered active sites admitting this correction are all three noncrossing partitions and the three crossing partitions
\[
  013|245,\qquad 024|135,\qquad 034|125 .
\]
For the fully alternating example \(024|135\) use \(\sigma=(0\,4\,2)(1\,5\,3)\), all five internal \(S\)-gaps and \(L\) on active positions 0 and 3. This bypasses the genus-positive \(B=1\) failure. The [checker](verify_guarded_chapuy_triples.py) verifies the actual example independently in Regina and checks the reduced presentation. Independent six-site intervals can be concatenated with the \(S\)-gap at the join omitted. Their signed presentations form a free product, so the simultaneous construction preserves spheres when each interval succeeds. Joining their numerical face cycles gives the full white cycle.

## One remaining generator per freely placed third partner

Put the active positions in order
\[
 u_1,v_1,\ldots,u_g,v_g,w_1,\ldots,w_g.
\]
Take the triples \((u_i\,v_i\,w_{\pi i})\) for any \(\pi\in S_g\). These orientations keep \(\gamma\sigma\) full: a traversal visits all the \(u_i\) in order (by gaps between \(u_i,v_i\)), and then visits every \(w_j\) and its corresponding \(v_{\pi^{-1}j}\) before returning. Select exactly the sibling gaps \(u_i,v_i\) in \(S\) and just the \(u_i\) in \(L\). The signed presentation splits over the triples. Writing \(u,v,w\) for the three old generators at one triple, the other two face words are
\[
                      v^{-1},\qquad u u^{-1} w^{-1} v w .
\]
Together with \(uvw\) they leave \(w\) free, with \(u=w^{-1}\). Thus all \(g!\) tables retain the remote partners while paying one of the two free generators of every trisection, simultaneously. The residual group is \(F_g\). Each named permutation is read directly from \(A\) on the right darts. The old red-blue path has at most two automorphisms, and the old layer is characterized by the moved sites of the doubled red row.

The source has exactly one nonspherical vertex link, of genus \(g\), in colour 2. For 023 the old dihedral orbits are planar and the new duplicated rows are planar. For 012 its rotation pair after deleting leaves is \(R,J\), planar on each red edge. For 123 the Euler sum is \(c(A)+c(B)+c(V)+c(J)-2p=2g+4\). Its components are joint orbits of \(A,V,J\). There is one orbit per triple, since the flip at \(u_i\) joins the two oriented \(A\)-cycles, and its guard mates are attached by \(V\). There are two additional fixed endpoint sites. Hence these links are all planar. For 013 the old orbit generators are \(RA,V,B\), equivalently \(RA,V,A^{-1}J\). On each active triple \(A^{-1}J\) has one six-cycle, and \(RA\) joins both darts of every guard. The entire path is therefore connected. The Euler sum is
\[
 c(RA)+c(B)+c(V)+c(BR^{-1}AV)-2p
 =(6g+1)+(2g+2)+(6g+2)+(8g+1)-2(12g+2)=2-2g .
\]
Here \(BR^{-1}AV\) is conjugate to \(JR\), and \(B\) has two returning cycles per triple and the two fixed endpoints, by the same guard deletion used for the signed words.

After keeping the spherical vertices and truncating the one positive-genus link this is a genus-\(g\) handlebody. For completeness, the orientable compact manifold has free group \(F_g\) and connected boundary of genus \(g\). Its prime decomposition has no nontrivial closed summand: such a summand has free fundamental group as a free factor, and if nontrivial contributes at least one to \(b_1\), whereas the boundary summand already needs \(b_1\ge g\) by duality. A simply connected closed summand is a sphere. A nonseparating sphere would give a forbidden \(S^2\times S^1\) summand. Thus the manifold is irreducible. Repeatedly compress its positive-genus boundary by disks, which exist by the loop theorem since a closed surface group of positive genus cannot inject into a free group. Cutting along a properly embedded disk of an irreducible manifold preserves irreducibility and splits off free factors by van Kampen. When only spheres remain on the boundary the components are balls. Restoring the disks gives the claimed handlebody.

## Which boundary curves could fill it?

There is a graph \(H_\pi\) receiving the dual spine with each dual edge travelling at most one graph edge. Start with the path of all red positions. Identify the three active positions in each selected triple, and collapse every entire sibling gap, including its intervening guard. Suppressing remaining degree-two guards and trimming end leaves yields the two paths in the orders \(1,\ldots,g\) and \(\pi^{-1}(1),\ldots,\pi^{-1}(g)\), joined by one edge. The graph has rank \(g\).

Assign each chamber at site \(s\) to the image of its red position in \(H_\pi\), in both layers and on both shores. The permutations \(A,J,R\) preserve this assignment, and \(V\) travels along an oriented edge \(e_s\) with \(e_{Vs}=e_s^{-1}\) (or along a constant path). Colour 0, colour 2 and old colour 3 map constantly. A new colour-3 or old colour-1 face from \(s\) to \(Bs\) travels along \(e_{A^{-1}Js}\), and a new colour-1 face from \(s\) to \(AVs\) travels along \(e_s\).

Each \(B\)-cycle maps to a null loop: crossing any uncollapsed gap lands at a guard dart fixed by \(A,J\), requiring an immediate reverse step, or is itself this return step. Transitions at the sibling guard selected by \(J\) are constant after collapse. The old and new 023 disks therefore extend. The 13 words cancel the common old-1 and new-3 steps and then trace a \(V\)-orbit. On 01 and 12 a round from old to new and back travels along \(e_{A^{-1}Ji}\) and its inverse, since \(Bi=VA^{-1}Ji\). Thus the map extends over every dual disk. It surjects on fundamental groups: old triangles in each triple communicate using the old 023 edges, the two darts of a guard communicate by \(R\), and every path edge \(e_s\) lifts after a constant backtrack. For the last claim go from old black \(s\) along colour 1 and back by colour 3 to new black \(s\), then along colour 1 and back by colour 3 to old black \(Vs\). Constant sibling gaps are themselves connected by such lifts. This proves surjectivity including at the contracted vertices. Both groups are free of rank \(g\).

Consequently any collection of curves read in the native 013 link dual graph whose normal closure kills this handlebody group has total length at least the minimum total length of a binary cycle-space basis of \(H_\pi\). Their projected walks span the graph's first homology, and decomposing each into simple cycles can only save length.

For a uniform permutation \(\pi\) this lower bound is \(\Omega(g\log g)\) with probability tending to one. Here is a counting proof. Complete the two paths to Hamiltonian cycles on the \(g\) triple labels: one fixed cycle and one independent uniform cyclic order. The expected number of mixed simple cycles of length \(l\le c\log g\) in their union is \(O(4^l)\). Fix a red/blue pattern with \(k\) runs of each colour and \(l_B\) blue edges. The fixed red runs have at most \((2g)^k\) choices of starting sites and orientations, and their intervening blue runs have at most \(g^{l_B-k}\) choices of internal vertices. The probability that a uniform Hamiltonian cycle contains all the specified disjoint blue paths is at most \(2^k(g-l_B-1)!/(g-1)!\), by contracting each path. The factorial ratio is \(O(g^{-l_B})\) uniformly at these lengths. Sum over the at most \(2^l\) patterns, using \(2k\le l\). The estimate includes mixed parallel-edge cycles of length two. The two pure cycles have length \(g\).

For \(L=\lfloor c\log g\rfloor\) with sufficiently small positive \(c\), the number of cycles of length at most \(2L\) is \(o(g)\) with probability tending to one, by Markov's inequality. Adding the one joining edge can increase the span of cycles of length at most \(L\) to dimension at most one plus the number of cycles of length at most \(2L\) in the old graph. Indeed subtracting any fixed short cycle through that edge from another leaves a union of old cycles of total length at most \(2L\). Removing the two optional Hamiltonian closing edges can only shrink the short span. Thus \(g-o(g)\) elements of a minimum-weight basis have length greater than \(L\). This prices meridian systems drawn explicitly in this boundary metric. A triangulated complementary handlebody may describe long curves without drawing them as short edge paths on the shared surface.
