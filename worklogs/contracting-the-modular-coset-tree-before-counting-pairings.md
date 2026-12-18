# Contracting a spanning tree of the modular coset components

Use the pure \(C_\infty*S_3\) action on \(6t\) sheets. Put \(K=CB\) and \(P=A^{-1}C\). Each \(S_3\)-block consists of two \(K\)-triangles interchanged by \(C\) with reversed rotations. Form the multigraph \(J\) on the \(\langle P,K\rangle\)-orbits, with one edge per block joining its two triangle orbits' containing vertices. Write \(v=|V(J)|\) and \(r=t-v+1\). Full transitivity is equivalent to connectedness of \(J\).

Assume the \((P,K)\) permutation map is planar on each orbit, a necessary condition for a sphere since the three cycle counts are those of the \(A,B,C\) subsystem. Fix any spanning tree \(T\). Let \(D\) be the \(6r\) sheets in blocks outside \(T\), let \(C_T\) equal \(C\) on tree sheets and the identity elsewhere, and use \(K_D,C_D\) for the restrictions to \(D\). For \(r>0\) take the first-return permutation
\[
                        X=(P^{-1}C_T)|^{\rm ret}_D .
\]
The reduced record is \(X,K_D,C_D\), up to simultaneous renaming. In a successful action each connected reduced component with \(P'=X^{-1},\ C'=C_D,\ B'=C_DK_D,\ A'=C_DX\) succeeds, and \(\langle P',K_D\rangle\) alone is transitive on that component. All compact components together have \(12r\) tetrahedra. If \(M_r\) counts the different reduced records of successful inputs of arbitrary sizes, then
\[
                        M_r\le48\,2^{6r}S_{12r}.
\]
Thus unbounded \(\log M_r/r\) suffices however many six-sheet blocks were spent on the tree. Choices recorded solely on tree sheets do not enter \(M_r\). For \(r=0\) the group under the planar hypothesis is trivial and the record is empty. [Pure mother and native criterion](discarding-idle-sheets-in-the-two-word-coset-test.md)

## The last word

Write the mother as \((\langle p\rangle*C_3)*_{C_3}S_3\) with \(p=a^{-1}c,\ k=cb\). Its edge factor and the \(S_3\) factor act freely. In each \(\langle p,k\rangle\)-orbit the returns of \(p,pk\) leave the group of the oriented permutation map: \(p,k\)-cycles specify rotation vertices and \(pk\)-cycles faces, with the \(k\)-returns already trivial. Planarity kills the vertex group. Suppressing the bivalent \(S_3\)-vertices in the subgroup graph leaves \(J\); the group before the individual \(a\)-returns is \(\pi_1(J)\).

Use \(P^{-1}C\), conjugate to \(A\), to read the final words. At \(i\) one crosses its block edge, then the \(P^{-1}\)-move stays at the new vertex. Collapse the tree. Each cotree edge gives a generator read positively on its three darts at one end and negatively at the other end. Since \(P^{-1}C=(P^{-1}C_T)C_D\), extending \(C_D\) by the identity outside \(D\), one now reads precisely the cycles of \(XC_D\). The total length in the free generators is \(6r\) before reduction. Any return missing \(D\) contributes the identity.

## Why the first return still gives planar components

Use the inverse rotations \(P^{-1},K^{-1}\) for the planar bipartite maps, with a white vertex for each \(P\)-cycle and a trivalent black vertex for each \(K\)-cycle. Simultaneously inverting the rotations reverses the orientation. For every tree edge delete both black vertices that it pairs and connect their three halfedges using \(C\). This is planar on the joined pages: the pairing reverses the cyclic order of the two triples, and the pages joined at each step are in different components of the gluing tree. It can also be seen by removing the two black vertex disks and sewing their boundary circles with opposite orientations. The remaining black vertices have the original cyclic rotations \(K_D^{-1}\). The resulting plane graph has \(3|T|\) white-to-white edges; their two halfedges are paired by \(C_T\).

Take regular neighbourhoods of all white vertices and the white-to-white edges. On their boundary a dart advances by \(P^{-1}C_T\), with \(C_T\) fixing each external dart. On deleting the internal darts, the cyclic orders of the boundaries bearing external darts are exactly \(X\). Separate these boundaries into new white vertices. Each resulting component is planar: retain the complementary regions containing the black stars and arcs and cap their boundary circles individually. They are subsurfaces of the sphere before capping. This gives the desired bipartite maps with rotations \(X,K_D^{-1}\). Reversing both rotations yields planar components for \(P'=X^{-1},K_D\).

Suppose the reduced map has \(v'\) components before adding the block pairings and \(w\) components afterwards. In the contracted old graph every cotree edge is a loop at one vertex. Split that vertex according to the reduced map. The word of each \(XC_D\) orbit still closes in the split graph, as its \(X\)-steps stay in a single reduced vertex. Its \(w\) connected components carry the reduced filled groups \(G_1,\ldots,G_w\) by the last-word calculation. Identifying their \(v'\) vertices to one gives the exact original quotient
\[
                        G_1*\cdots*G_w*F_{v'-w}.
\]
For example, adjoin a new vertex and one interval per split vertex, and contract this star. The incidence graph of spaces has \(w+1\) vertices and \(v'\) edges, giving the indicated free factor. Thus a success forces \(v'=w\) and every compact component to succeed.

For a single connected sphere carrying the whole record, concatenate one \(P'\)-cycle from each of the \(w\) different successful components. Keep the \(B',C'\) matchings. At each binary concatenation the identical last-word surgery as in the [zero-extra-sheet join](discarding-idle-sheets-in-the-two-word-coset-test.md#a-single-successful-pure-action-on-exactly-6t-sheets) preserves success: one face row in each of two disjoint planar marginals is redundant, and the other rows already kill the free product. Each join also joins the two \((P',K_D)\)-components by a planar vertex sum, hence the final modular map is connected. Mark the first dart of each old segment in the concatenated cycle. This recovers the arbitrary disconnected reduced record at a cost of at most \(2^{6r}\) readings, in addition to the 48 colour and shore choices. This proves the bound on \(M_r\).

## Cubic planar graphs and the exact three-occurrence test

If \(P\) is a fixed-point-free involution, suppressing its degree-two white vertices gives an oriented cubic plane graph with rotation \(K\) and dart reversal \(P\). The reduced \(X\) is itself a fixed-point-free involution: the cotree darts are the degree-one ends in the union of \(P\) and the partial matching of tree \(C\)-pairs. The first return pairs the two distinct ends of each alternating path. Closed components disappear.

A successful connected reduced component therefore has **one cubic plane map and a pairing of its vertices**, with one of three reverse-cyclic registrations per pair. On a rooted map with \(2s\) vertices there are \(3^s(2s-1)!!\) candidates. Read each alternating \(X,C_D\) polygon in one orientation only: the two product orbits give inverse words up to cyclic permutation. The presentation on one generator per paired vertex now has total unreduced length \(3s\), each generator occurring precisely three times counting both signs. Its triviality is the exact sphere test.

For a universal input take rank 3 as reference on the \(12N\) positive flags and ranks 2,1,0 as \(A,B,C\) respectively. Then \(P=f_2^{-1}f_0\) pairs darts and \(K=f_0^{-1}f_1\) has only triples. In each tetrahedron the four \(K\)-triangles correspond to its facets and \(P\) pairs their incidences around its six edges. Its modular graph is the tetrahedral graph. There are \(N\) components, \(t=2N\), and \(r=N+1\). Sewing a tree removes trivalent vertices from different graphs and joins their neighbours in reverse cyclic order. The result is the connected dual of the boundary of a stacked ball on \(N\) tetrahedra. Its \(2N+2\) vertices are the unglued triangles and their registration is exactly the retained gluing.

The oriented boundary determines the ball before the facet gluing. At each stacking step a fresh vertex is joined to the three vertices of the gluing triangle. All edges remain boundary edges and the four-cliques of the final boundary graph are precisely the tetrahedra, by induction using the last added vertex. Thus the cubic boundary map and the registered pairing recover the original unmarked triangulation. For general modular inputs the reduced graph can split; the free factor above specifies exactly which splits are allowed.

## Finite residual groups at the smaller cost

If the original filled group \(Q\) is finite, its free-product decomposition again forces \(v'=w\); at most one compact component has a nontrivial group, then isomorphic to \(Q\). This is the normal form theorem for free products. The compact tables have finite filled groups, so their three-colour marginals are planar. One direct justification is to lift the table to the kernel of its filled stabilizer at index \(|Q|\): the same first-return exponents close upstairs, the filled group upstairs is trivial and its links are spheres. The maps on the three-colour marginals are unbranched coverings (all two-colour cycle lengths stay fixed), and orientability then gives spherical marginals downstairs. [Kernel lifting argument](finite-stabilizer-quotients-as-deck-groups-of-passing-cubic-actions.md)

The same concatenation of \(P'\)-cycles between distinct components gives a single table with filled group the free product of the input groups: the two omitted rows are consequences of the retained rows by marginal planarity and the joined row is their product up to conjugacy. Thus the joined record on \(6r\) sheets still has group \(Q\). Its kernel lift is successful on \(6r|Q|\) sheets.

If \(M_{r,\le d}\) counts the nonisomorphic reduced records with \(|Q|\le d\), then
\[
 M_{r,\le d}\le 48\,2^{6r}\exp\!\big(O(\log^2(2rd))\big)
                  \sum_{q=1}^d S_{12rq}.
\]
An unmarked output on \(12rq\) tetrahedra has at most \(24(12rq)\) automorphisms by flag propagation. A deck subgroup of order \(q\) needs at most \(\lfloor\log_2 q\rfloor\) generators, since each new generator at least doubles the generated subgroup. The automorphism choices give the displayed subexponential factor; the colour, shore and segment marks are read after taking the quotient. In particular \(\log M_{r,\le d}/(rd)\) unbounded suffices, even with arbitrarily many regular blocks away from the cotree.

[Checks on native flag actions, two tree choices, the reduced words and a nonzero free defect](verify_modular_tree_contraction.py)
