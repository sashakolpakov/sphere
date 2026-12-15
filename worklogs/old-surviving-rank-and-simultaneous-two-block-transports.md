# How many old generators must survive a simultaneous two-block construction?

Use the [two-block permutation table](two-return-stars-in-one-imprimitive-parent-suffice.md) on \(2p\) sites. The black rotations arise from a tree \(R,V\) on \(p\) edges. The layer-preserving transport is \((A,B)\), and the output has \(4p\) tetrahedra. Write \(c(P)\) for the number of cycles, \(|P|=p-c(P)\), and \(o(P,Q)\) for the number of joint orbits. Define
\[
                     t=c(R)-o(R,A).
\]

**The number of spherical tables with \(t\le u\), up to simultaneous relabelling, is at most \(\exp(O(p))(p+1)^{O(u)}\), uniformly even when \(R,V,A,B\) all vary.** The same bound holds for the number of successful labelled pairs \(A,B\) over one fixed labelled black tree. In particular \(\exp(p f(p))\) successful registrations with \(f(p)\to\infty\) require a subfamily whose \(t\) reaches \(\Omega(p f(p)/\log p)\). The statistic is the rank of the old-letter group before the two cross-layer families attach. It vanishes exactly when a spherical table's first transport \(A\) is a noncrossing refinement of \(R\) within every red star. This allows unbounded red degrees and \(A\) that does not commute with \(R\).

## The two component counts

The 023 vertex links on the old layer are the closed orientable surfaces with the two cycle-word families \(\mathcal W(A),\mathcal W(AR^{-1})\). Before identifying their vertices, they have \(c(R)\) vertices in \(o(R,A)\) connected components. On a sphere each is planar. Identifying their vertices to the one presentation vertex leaves a free group of rank \(t\), and Euler's formula gives
\[
                 |A|+|R^{-1}A|=|R|+2t.
\]
At \(t=0\) equality means that \(A\) lies on a minimal transposition path from the identity to \(R\). The cycles of \(A\) then partition each cycle of \(R\) noncrossingly in its induced rotation.

Put \(U_1=A,\ U_2=R^{-1}A,\ D_i=U_i V\), and \(n=c(V)=|R|+1\). Set \(k_i=o(U_i,V)\). Each \(U_i\) can be expressed minimally in transpositions, and the graph of these transpositions joins the \(n\) initial \(V\)-cycles into \(k_i\) components. Thus
\[
             s_i=|U_i|-(n-k_i)\ge0,\qquad
             g=n+1-k_1-k_2\ge0,\qquad s_1+s_2+g=2t.
\]
For \(g\), use the graph with vertices the two kinds of joint orbits and one edge for each \(V\)-cycle incident to its containing orbits. This graph is connected since \(R=U_1 U_2^{-1}\) and the original tree pair \(R,V\) acts transitively.

Both bipartite ribbon maps with rotations \(B,D_i\) must be planar in each component. Here and below the orientation convention makes the face count of the pair \(P,Q\) equal to \(c(PQ)\). To derive planarity, the normalized 123 and 013 link triples on two layers have rows \((U_i^{-1},B^{-1}),V',1\), where \(V'\) exchanges layers with two-step return \(V\). The Euler sum of the corresponding link equals
\[
                  c(U_i)+c(V)+c(B)+c(BD_i)-2p .
\]
It has \(k'_i=o(U_i,V,B)\) components (here \(o\) on three permutations means their joint orbit count). This Euler sum is the sum of the Euler characteristics of the two ordinary orientable maps \((U_i,V)\) and \((B,D_i)\), less \(2c(D_i)\). Form a graph between their component sets with one edge for every shared \(D_i\)-cycle. It has \(k'_i\) components. The total genus of the actual link equals the sum of the genera of those two maps and the cycle rank of this graph, by Euler's formula. All three terms vanish in a sphere.

## Correcting the rotations

In a shortest transposition word for \(U_i\), retain an edge when it connects two as yet different components of the \(V\)-cycles and the previously retained edges. Omit the \(s_i\) other factors. Take the retained product in its original order, and multiply \(V\) by it on the left to get \(E_i\). Then \(E_i\) has one cycle per joint orbit of \(U_i,V\), its distance from \(D_i\) is at most \(s_i\), and \(V\) is a geodesic refinement of \(E_i\). Indeed each retained factor, taken in its order of application, merges two current cycles, whose underlying sets are exactly the components already built. Within each \(E_i\)-cycle the cycles of \(V\) are a noncrossing partition with inherited orientations. The comparison with \(D_i\) follows by deleting the omitted letters from the transposition word, using conjugation invariance of the metric.

Changing one factor by a transposition changes the total genus of a bipartite ribbon map by at most one. For example one vertex splits or two vertices join, the number of faces changes by one and the component count changes only when two components merge or one separates. In the latter case the face and vertex counts both change in the direction of the component change and the genus stays fixed. Consequently the maps \((B,E_i)\) have total genera at most \(s_i\).

Killing all old letters in the [four-family presentation](positive-cycle-presentations-on-tree-shore-maps.md) gives the trivial group when the input is a sphere. Its presentation on the new letters is \(\mathcal W(B),\mathcal W(BD_1),\mathcal W(BD_2)\). In fact starting on a new sheet, the two cross-level families have respective first returns \(BAV\) and \(BR^{-1}AV\). Let \(b\) be the mod-two first Betti number for the corrected presentation obtained by replacing the two \(D_i\)'s by the \(E_i\)'s. Each transposition splits a cycle-indicator row into two rows summing to it, or merges two rows in the reverse fashion. Therefore \(b\le s_1+s_2\).

## The cycles needed to glue the two maps

Form a graph \(H\) with one vertex for each \(E_i\)-cycle on its respective side and one edge for each \(V\)-cycle, incident at its containing cycles. Its cycle rank is \(g\) since the \(E_i\)-cycles are the original joint orbits. Construct a connected quotient graph \(Z\) with one vertex for each component of \((B,E_i)\) on its respective side and one edge for each component of \((B,V)\), incident at its containing components. Write \(\phi:H\to Z\) for this quotient.

We claim \(b_1(Z)\le g+b\). Take a mod-two edge labelling \(\ell\) of \(Z\) whose pullback to \(H\) is a coboundary. For each sheet \(x\) let \(u(x),v(x)\) be its two \(E_i\)-cycles, and \(\kappa(x)\) its \((B,V)\)-component. There are potentials \(P,Q\) on the two vertex sets of \(H\) such that
\[
              \ell_{\kappa(x)}=P_{u(x)}+Q_{v(x)} .
\]
Since \(\kappa(Bx)=\kappa(x)\), define a value \(w_{Bx}\) on the letter \(Bx\) by
\[
           w_{Bx}=P_{u(x)}+P_{u(Bx)}
                 =Q_{v(x)}+Q_{v(Bx)} .
\]
It sums to zero on cycles of \(B\). On a \(BE_1\)-cycle, consecutive letters \(j,BE_1 j\) give successive potential differences since \(u(E_1 j)=u(j)\). Thus it sums to zero there too, and similarly on \(BE_2\)-cycles using \(Q\). The values depend only on the cohomology class of \(\ell\): changing the representing cocycle by a coboundary adds potentials constant on the corresponding components of \((B,E_i)\), and two lifts of the same edge coboundary on connected \(H\) differ only by one overall constant. If \(w=0\), each potential is constant across its respective \((B,E_i)\)-component, and \(\ell\) was a coboundary already on \(Z\). This injects \(\ker \phi^*\) into the dimension-\(b\) space of solutions of the corrected relators. Hence
\[
                    b_1(Z)\le g+s_1+s_2=2t .
\]

## Counting

Record the rooted connected components of the two ribbon maps \((B,E_i)\). Their total number of edges counted with multiplicity is \(2p\), and their total genus is at most \(s_1+s_2\). A connected orientable map with \(m\) edges and genus \(h\), rooted at a dart, has at most \(C^m(m+1)^{O(h)}\) possible types. For a direct count, first remove the primal edges of a spanning tree of the dual disjoint from a chosen primal spanning tree. The remaining one-face map is a plane tree plus \(2h\) edges. Store their ends at tree corners and the pairing of these ends. Restore the removed edges by a noncrossing chord diagram in the unique face with marked corners. Corner multiplicities and plane trees cost exponentially in \(m\), and pairing the \(4h\) extra ends costs at most \((4h)!\). Root choices cost at most exponentially in \(m\) as well. Summing over component sizes, genera and rooted types thus costs \(\exp(O(p))(p+1)^{O(s_1+s_2)}\).

In each component mark which of its two vertex types carries the \(E_i\) rotation and specify the refinement into its \(V\)-cycles at every such vertex. The possible refinements are bounded by the product of the Catalan numbers of these vertex degrees, hence exponentially in the total size. This recovers the shared submaps \((B,V)\) on either side. A given connected shared component with \(m\) sites has at most \(m\) possible colour-preserving isomorphisms to a prescribed copy: the image of one site determines the isomorphism by transitivity. Across all shared components this costs at most exponentially in \(p\).

To count assignments of components to one another, root a spanning tree of \(Z\). Mark the at most \(2b_1(Z)\) attachment slots outside this tree and pair them explicitly at cost \((2p+1)^{O(b_1(Z))}\). Store the maps at the remaining tree vertices in traversal order. A rooted map orders its shared components by any deterministic traversal. Mark the parent slot of each nonroot map, and descend to child maps in slot order. All slots occur once at each end, so size lists, parent slots and choices of a spanning tree marked in this way cost at most exponentially in \(p\) apart from the explicit off-tree pairings. This data reconstructs \(V,B,E_1,E_2\) on a common site set up to simultaneous renaming.

Finally store at most \(s_i\) transpositions per bank to recover \(D_i\) from \(E_i\) on those reconstructed sites. Then \(A=D_1 V^{-1}\) and \(R=D_1D_2^{-1}\). The transposition lists cost \((p+1)^{O(s_1+s_2)}\). The stated bound follows by adding the exponents. A simultaneous conjugacy class has at most \(p\) readings over one fixed labelled black tree because a permutation centralizing the transitive pair \(R,V\) is determined by the image of one site.

The [verifier](verify_two_block_surviving_rank.py) constructs the corrected rotations from explicit shortest words. It checks planarity of both original marginals, the three rank estimates and the Euler identities on actual spherical triangulations.

The two fixed templates in the verifier have four and five sites per block. It checked all spherical doubled registrations after the necessary old-link test. Their respective sphere counts are 155 and 800. At five sites, 16 examples attain corrected graph rank two with old rank two.
