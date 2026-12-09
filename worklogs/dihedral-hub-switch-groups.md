# The full group after independent switches at the two hubs

Use the regular six-point family in [the three fixed links](fixed-link-dihedral-alignments.md). There are \(m=3l\) sites, each with two slots \(j^+,j^-\), exchanged by \(g\). Choose a permutation \(t\) of the sites consisting of \(l\) disjoint 3-cycles. Take \(\tau(j^+)=(tj)^+\) and \(\tau(j^-)=(t^{-1}j)^-\). Keep the material \(A\)-triples, the \(B\)-pairs \((U_i,W_i)\), and the \(D\)-pairs \((V_i,W_{\tau^{-1}i})\). Change the large \(B,D\) cycles independently by exchanging successors at boundaries between whole sites. Equivalently, in the \(B\) hub use any permutation \(p\) on sites with each site expanded to \(V_{j^+},V_{j^-}\). In the \(D\) hub use any permutation \(s\), with the same site expanded to \(U_{\tau^{-1}j^+},U_{\tau^{-1}j^-}\). Include the marked slot \(0\), expanded to the single row \(z\) in both banks. This even-slot calculation applies whether or not a path of legal switches to the endpoint is specified.

## A path removing every handle

Start with \(p=s=C=(0,1,\ldots,m)\). Write \(o_j=j^+,e_j=j^-\), and \(T=t^{-1}\), so \(\tau e_j=e_{Tj},\ \tau o_j=o_{T^{-1}j}\). On the real indices let \(n(i)\) denote the successor in \(o_1,e_1,\ldots,o_m,e_m\) for \(i\ne e_m\). Put \(\beta=A^{-1}B,\ \gamma=A^{-1}D,\ \delta=B^{-1}D\). The first returns of \(B,\beta\) on \(z,V_{e_1},\ldots,V_{e_m}\) both give \(C\); those of \(D,\gamma\) on \(z,U_{\tau^{-1}e_1},\ldots,U_{\tau^{-1}e_m}\) also give \(C\). Indeed \(\beta\) carries \(V_{e_j}\) through \(U_{o_{j+1}}\) to \(V_{e_{j+1}}\), and \(\gamma\) carries \(U_{\tau^{-1}e_j}\) through \(W_{g\tau^{-1}o_{j+1}}\) to \(U_{\tau^{-1}e_{j+1}}\), wrapping through \(z\). The cycles of \(\delta\) are
\[
 (z,W_{\tau^{-1}o_1}),\quad
 (U_{\tau^{-1}i},W_{\tau^{-1}n(i)},V_i)\ (i\ne e_m),\quad
 (U_{\tau^{-1}e_m},V_{e_m}).
\]
The initial fourth residue is a sphere. Its components are the orbits of \(\langle\beta,\gamma\rangle\). The large \(\beta\)-cycle contains \(z\) and all \(V_{e_j}\); \(\gamma V_{o_j}=V_{e_{Tj}}\) brings in the other \(V\)'s. Now \(\beta U_i=V_{gi}\) and \(\gamma W_i=U_{\tau i}\) reach all remaining rows. Each of \(\beta,\gamma,\delta\) has \(2m+1\) cycles. For \(\beta\) these are the \(m\) pairs of \(W\)'s, \(m\) pairs \((U_{e_j},V_{o_j})\), and the large cycle. For \(\gamma\) they are \(m\) pairs of \(V\)'s, \(m\) pairs on odd \(U,W\), and the large cycle. The connected orientable residue has Euler characteristic \(3(2m+1)-(6m+1)=2\). The other three sphere residues are the original plane dessins.

For two real sites in the same cycle of \(p=s\), switch \(B\) at their two \(V_e\) slots, then \(D\) at their two \(U_{\tau^{-1}e}\) slots. The first switch splits both \(B,\beta\) first returns and joins two \(\delta\)-cycles, so it is a manifold-preserving \(\rho_2\). The second splits both \(D,\gamma\) first returns and splits the joined cycle, so it is a \(\rho_3\). Indeed for accumulated orders \(p=C\sigma_B,\ s=C\sigma_D\), with the multipliers fixing \(0\), in \(\delta'=\sigma_{B,V}^{-1}\delta\sigma_{D,U}\) the first return on the \(U_{\tau^{-1}e_j}\) is \(\sigma_B^{-1}\sigma_D\). Between these letters follow the \(W,V\) entries in the displayed original cycles. Every time the two multipliers agree the selected sites again start in distinct cycles. [Switching theorem and connectivity alternatives](one-colour-sphere-switch-action.md#returning-through-manifolds-with-handles)

Mark one site of each \(t\)-triple, including site \(1\). Isolate each unmarked site from the surviving long cycle by switching it with its current predecessor in both hub orders. The predecessor is real because site \(1\) stays immediately after \(0\). The graph \(L\) below stays connected: each triple has a marked site on the long cycle and any separated singleton is attached to its own triple. Thus each \(\rho_3\) actually removes a handle. There are \(2l\) such steps. The final \(L\) is a tree with one centre, one branch per triple, and two singleton leaves on each branch. Its group is trivial. The connected final manifold is \(S^3\), and reversing the path identifies the initial manifold as \(\#^{2l}(S^2\times S^1)\).

More generally, independently split \(C\) at two real sites in one cycle in either hub. Each physical step is a \(\rho_2\) or \(\rho_3\). There are \(c(p)+c(s)-2\) steps and the net decrease of the \(\delta\)-cycle count is \(|\sigma_B^{-1}\sigma_D|=m+1-c(p^{-1}s)\). The number of \(\rho_3\) steps is half their difference. Draw the two noncrossing refinements of \(C\) in opposite disks. The resulting bipartite map has Euler characteristic \(c(p)+c(s)+c(p^{-1}s)-(m+1)=2c(p,s)\), where \(c(p,s)\) counts joint orbits. There are therefore exactly \(c(p,s)-1\) steps of type \(\rho_3\). If the terminal table is connected, all intermediate tables are connected since these switches cannot join distinct components. The endpoint theorem also covers hub orders for which no splitting path is given.

## Group of the endpoint

Let \(H\) run over the orbits of \(\langle p,s\rangle\) on sites including \(0\). Form the bipartite graph \(L\) with one vertex for each \(H\), one vertex for each \(t\)-triple, and one edge for each real site joining its two vertices. In the actual four-colour table with matchings \(1,A,B,D\), each connected component of the complex of triangles opposite colour zero has fundamental group isomorphic to that of the corresponding component of \(L\). If the table is a connected sphere, \(L\) is a tree.

To see this, keep the true vertices of the triangle complex. Its \(AB\) vertices are the \(p\)-cycles. Each is reached by the spokes at its own \(B\)-hub and the \(g\)-pairs connect only the two slots of a single site. Its \(AD\) vertices are the \(s\)-cycles by the same argument in transported slot names, where \(\tau^2g\tau^{-1}=g\). Its \(BD\) vertices are exactly the \(H\)'s. Indeed the two paths for each site run from its \(p\)-cycle to its \(s\)-cycle. The marked row is a single edge in that dessin. Each hub edge of the triangle complex runs from its \(AB\) or \(AD\) vertex to its own \(H\); the union of these edges is a disjoint union of stars. Contract this forest, retaining each distinct centre.

Orient all triangle boundaries with row words \(abd\). After the contraction, \(z\) eliminates its private \(a_0\). The \(U_i,V_i\) triangles eliminate \(b_i,d_i\) as inverses of \(a_i\), exactly as in the one-hub presentation. Each surviving arrow \(a_i\) has endpoints at the centres of the sites of \(\tau i\) and \(i\), directed from the former to the latter. The remaining \(W_i\) triangles give the groupoid relations \(a_{gi}=a_{\tau i}a_i\), with path products in traversal order. For the plus and minus slots of a triple write \(x_j=a_{j^+},y_j=a_{j^-}\). Eliminate the minus arrows by \(y_j=x_{tj}x_j\). The other three rows reduce to the same cyclic triangle boundary on the three plus arrows, up to basepoint. This calculation holds when some of the three endpoint centres coincide. Keeping one copy of the relator per triple suffices for the fundamental group.

The resulting complex is one triangle disk per triple with its three corners attached at their specified centres. Different disks meet only at these named points. Each parameter triangle retracts onto its three radii relative to its corners, including when two or three corners are later identified. This gives \(L\). The same reductions preserve components. Removing open vertex neighbourhoods of colour zero retracts the four-colour table onto its opposite triangles. In a closed three-manifold capping the resulting boundary spheres preserves the group.

## Reconstruction on a tree

In a manifold endpoint each true \(BD\) link is spherical. Suppress the degree-two internal vertices of its paths, then keep one of the two consecutive parallel edges of each real site. At \(H\) this leaves a connected plane bipartite map with permutations \(p,s\) and its site edges, with the slot \(0\) marked where present. If \(L\) is a tree, root it at the marked component. Each non-root map is entered at one site edge and each triple has an incoming site. A rooted plane map orders all its edges by a fixed traversal. Read its child triples in that order, and order the two children of each triple by its cyclic permutation. The cost of the tree shapes, the rooted plane maps on a total of \(m+1\) edges, orientation and slot flags, and the marked slot is \(C^m\). This determines the terminal triple up to simultaneous renaming. A bank history can still have factorially many choices of the initial order of the separated bins. The calculation concerns the specified two hub banks with all low incidences and the interiors of each site held fixed.

## What survives when one bank can cut inside a site

Allow the hub lists \(\alpha,\delta\) of \(B,D\) to permute the individual \(j^+,j^-\) slots and the marked slot \(0\), transporting \(D\) as before. Extend \(g,\tau\) to fix \(0\). With the low material pairs and triples fixed, the true vertex partitions of the opposite triangles are
\[
       AB=\operatorname{orb}\langle g,\alpha\rangle,\quad
       AD=\operatorname{orb}\langle g,\delta\rangle,\quad
       BD=\operatorname{orb}\langle\alpha,\delta\rangle.
\]
The first two claims follow by walking round a hub and through the spoke circuit, which exchanges the two slots at a site. In \(BD\) suppress the internal vertices on each path between hubs. In particular the three first returns at the \(B\)-slots \(z,V_i\) for \(B,A^{-1}B,D^{-1}B\) are \(\alpha,g\alpha,\delta^{-1}\alpha\). For the last return, \(V_i\) runs to \(W_{\tau^{-1}\alpha i}\), then \(U_{\tau^{-1}\delta^{-1}\alpha i}\), then \(V_{\delta^{-1}\alpha i}\), shortening at \(z\) when appropriate.

Collapse all \(b_{\rm hub},d_{\rm hub}\) edges. Their components become the joint orbits \(J=\operatorname{orb}\langle g,\alpha,\delta\rangle\). Collapsing a connected graph to a point takes a quotient of the fundamental group. The earlier \(U,V,W\) eliminations now produce one triangle per \(t\)-triple whose corners are these \(J\)'s. In particular the fundamental group surjects onto the fundamental group of the site-incidence graph of \(J\) and the triples. With arbitrary cuts, hub edges can contain circuits and this is only a quotient.

Fix \(\delta\) at a connected coherent sphere endpoint from the preceding construction. Each \(\delta\)-cycle consists of whole \(g\)-pairs and its original incidence graph with the triples is a tree. Changing only \(\alpha\) can coarsen the orbit partition \(J\) by merging distinct \(\delta\)-cycles. Each such merger adds to the cycle rank of that connected incidence graph. A spherical endpoint therefore preserves every \(\delta\)-bin setwise. Inside each bin, the \(BD\) map has one \(D\)-vertex with the given long cyclic order. Its planar ribbon condition is precisely that the \(\alpha\)-cycles form a noncrossing partition with their induced orders. Thus from this coherent sphere the one-bank variations, including exchanges between odd and even slots, give only \(C^m\) sphere endpoints. The statement applies to endpoints regardless of the intermediate switch types.


## The hub circuits in the full groupoid

Keep the entire true subgraph \(R\) of hub edges. For a real slot \(i\), let \(C_i=b_{\rm hub(i)}d_{\rm hub(i)}\) be the two-edge path from its \(AB\) vertex to its \(AD\) vertex through its \(BD\) vertex. The paths \(C_i,C_{gi}\) have the same endpoints. Put \(L_i=C_{gi}C_i^{-1}\), so \(L_{gi}=L_i^{-1}\). All words below are paths in traversal order. The marked row eliminates \(a_0\) even if its two hub edges survive. The \(U_i,V_i\) rows eliminate the small edges \(b_i,d_i\). Substitution in \(W_i\) gives
\[
                a_{gi}=a_{\tau i}\,C_{\tau i}\,a_i .
\]
Set \(x_i=C_{\tau i}a_i\). Since \(\tau gi=g\tau^2i\), the new relations are
\[
                x_{gi}=L_{\tau^2 i}\,x_{\tau i}x_i.
\]
On a triple abbreviate \(x_j=x_{j^+}, y_j=x_{j^-}, L_j=L_{j^+}\). The plus equations eliminate \(y_j=L_{t^2j}x_{tj}x_j\). The minus equations give \(x_j=L_{tj}^{-1}y_{t^2j}y_j\), leaving exactly
\[
                  x_{t^2j}\,L_{t^2j}\,x_{tj}\,x_j=1
\]
at its three sites. These relators retain the circuit loops inside \(R\).

In the connected case when the incidence graph of its components \(J\) and the triples is a tree, pick two of the three \(x\)-edges at each triple. Together with trees in the components of \(R\), these form a spanning tree: on the incidence tree this just replaces every three-legged star by a path through its three distinct neighbours. After contracting it, one of the three relations solves the last \(x\)-edge. The other two identify the three transported site loops \(L_j\) with each other. Thus the full group is the free product of the fundamental groups \(\pi_1(R_J)\) of the hub components, modulo exactly those identifications, including any site loops already trivial before transport. There is no assumption that a surviving site loop embeds as an infinite cyclic subgroup of the quotient.

There is also a geometric interpretation of killing the site loops. On the individual slots take the smaller four-colour table with matchings \(1,g,\alpha,\delta\), using \(g(0)=0\). Its true opposite triangles have the same \(AB,AD,BD\) vertex orbits as above. The two triangles of a real \(g\)-pair impose \(e_j C_{j^+}=e_j C_{j^-}=1\) on its small edge \(e_j\), equivalent to \(L_j=1\). The single marked triangle eliminates its private edge. Thus on any connected basin \(J\), the quotient of \(\pi_1(R_J)\) by all its site loops is the full opposite-triangle group of this smaller component. In particular the original sphere with arbitrary changes in both hub banks has trivial smaller groups, because their free product is a quotient of its true group.

## A sphere switch between arbitrary low slots at different triples

Begin at the coherent terminal sphere above. Write \(I\) for its one representative per triple, in the order of the surviving hub. The component label \(H(j)\) is the root for \(j\in I\) and a private label for each other site. Before the switches the material fourth residue, whose orbits are generated by \(\beta=A^{-1}B,\gamma=A^{-1}D\), has the following labels at all slots:

| Slots | Fourth component |
|---|---|
| \(W_{j^+},W_{j^-}\) | \(H(tj)\) |
| \(U_{j^-},V_{j^+}\) | \(H(t^{-1}j)\) |
| \(U_{j^+},V_{j^-}\) | \(H(j)\) |

Indeed \(\beta\) pairs the two \(W\)'s at a site, pairs \(U_{j^-},V_{j^+}\), and alternates \(U_{j^+},V_{j^-}\) in the hub cycles with the marked exception \(z\). Applying \(\gamma W_i=U_{\tau i}\) and \(\gamma V_{j^+}=V_{(t^{-1}j)^-}\) joins precisely the slots in the displayed classes. The marked exception lies at the root. The true \(BD\) vertex at either \(U_{j^+}\) or \(W_{j^+}\) is \(H(tj)\), by tracing the degree-two \(BD\) path to its hubs.

For each \(i\in I\) split the low \(B\)-digon on \(U_{i^+},W_{i^+}\) by its right transposition. The two positions share their \(B\)-cycle, lie on different \(\beta\)-cycles, and lie on distinct \(B^{-1}D\)-cycles. The latter two cycles are the different sides of the parallel \(BD\) paths of the singleton site \(ti\). Their fourth components are the root and the private component \(H(ti)\). Thus this is a sphere-preserving inverse \(\rho_1\) switch. The preparation can be performed for every representative. Each step joins a fresh private fourth component to the root, and joins its private \(W\)-pair in \(\beta\) to the long cycle. The \(BD\)-vertex itself stays connected because the second parallel path survives the cut.

After preparation the long material \(\beta\)-cycle consists of \(z\) and the blocks
\[
  U_{i^+},\ W_{i^-},\ W_{i^+},\ V_{i^-}\qquad (i\in I)
\]
in the original representative order. For any distinct \(i,j\in I\) the two new \(B\)-singletons \(U_{i^+},W_{j^+}\) share this \(\beta\)-cycle alone. Their \(BD\)-vertices are the different private vertices \(H(ti),H(tj)\). Hence their right transposition is another sphere-preserving inverse \(\rho_1\) switch. Its terminal table contains the literal new low digon \((U_{i^+},W_{j^+})\) joining different triples. Both large hub permutations are unchanged. This proves the arbitrary-partner move from the prepared state. Its update splits the long \(\beta\)-cycle, which matters for any attempt to repeat the construction. [Inverse switch criterion](one-colour-sphere-switch-action.md)


## Four sphere switches preserving two long material circuits

Start at the coherent sphere before the low-digon preparation. Write \(C\) for the long cycle on its root representatives and marked slot, and use \(T=t^{-1}\) as in the handle-removal calculation. At a real representative \(i\) put
\[
 X_i=U_{i^+},\quad L_i=V_{i^-},\quad Y_i=W_{(Ti)^-},\quad K_i=U_{(T^{-1}i)^-}.
\]
The material long circuits of \(\beta=A^{-1}B,\gamma=A^{-1}D\) read \(X_i,L_i,X_{Ci}\) and \(Y_i,K_i,Y_{Ci}\), with their respective visits to \(z\). In the bipartite dessin of the fourth residue the long vertices are joined by a path from \(X_i\) to \(Y_i\) via the two bivalent vertices incident to \(W_{(Ti)^+}\), and by a path from \(L_i\) to \(K_i\) via those incident to \(V_{(T^{-1}i)^+}\). The marked slot gives the additional direct edge. Indeed \(\gamma\) pairs \(X_i,W_{(Ti)^+}\) and \(\beta\) pairs the latter with \(Y_i\). Similarly \(\gamma\) pairs \(L_i,V_{(T^{-1}i)^+}\) and \(\beta\) pairs the latter with \(K_i\). Changes confined to the successors of \(X,L\) in \(\beta\) and of \(Y,K\) in \(\gamma\) leave these paths intact.

Take two fresh representatives \(i,j\). Right-switch \(B\) at \(X_i,X_j\). Only \(\beta\) was shared, and the two positions have distinct private true \(BD\) vertices, so the inverse switch test applies. The joined \(B^{-1}D\)-circuits contained \(Y_i,Y_j\), respectively: originally \(X_i,Y_i,V_{(T^{-1}i)^+}\) form one such circuit around the private site. Right-switch \(D\) at \(Y_i,Y_j\). The two positions now share \(\gamma\) and \(B^{-1}D\), and lie on distinct low \(D\)-cycles. This is a \(\rho_2\) switch. These two low changes cut both long circuits at the same two positions in their respective material orders. The fixed connecting paths in the fourth dessin put corresponding daughters in the same component, and the two daughters in different components.

Choose two high indices \(h,k\) in a common high hub with \(L_h,L_k\) in opposite daughters, hence also \(K_h,K_k\) in opposite daughters. Right-switch \(B\) at \(L_h,L_k\). The high \(B\)-hub alone is shared, and the two fourth components differ. This inverse switch rejoins \(\beta\). Each \(L_a\) belongs to the same \(B^{-1}D\)-circuit as \(K_a\), with different high indices in distinct circuits. The initial circuit formula gives this property, and synchronous switches at high slots preserve it by cutting a different side of each selected circuit and switching its exit back. Equivalently its first return on the \(K\)-slots is the identity when the two high multipliers agree. The low changes act in the separate private \(BD\)-components. Thus the high \(B\) switch has joined the circuits of \(K_h,K_k\). The high \(D\) switch at \(K_h,K_k\) shares that circuit and the high \(D\)-hub, while \(\gamma\) is split. It is a \(\rho_2\) switch. Both long circuits are now joined and neither low permutation has been reversed.

This can be iterated for any injective assignment of disjoint source sites to target sites. Give each source \(i\) a fresh private predecessor \(h_i\) in the original cyclic order, used in no other pair. In its upper switches take \(h=h_i,k=i\). On the two high hubs this isolates just \(i\), with all other representatives retaining their original order. Write \(p\) for the updated high permutation and \(\mu\) for the accumulated disjoint low transpositions on representatives. On the long vertices the actual transitions, apart from the marked position, are
\[
 X_a\longmapsto L_{\mu a}\longmapsto X_{p\mu a},\qquad
 Y_a\longmapsto K_{\mu a}\longmapsto Y_{p\mu a}.
\]
In the cycle of \(p\mu\) the new isolated source is inserted immediately after its assigned target. In particular the fresh predecessor and its unused source still appear consecutively; neither was a previous target. Their high darts therefore straddle the cut at that source. Fresh private bins retain their original low circles until used, while all fresh high darts lie in the remaining large hub. This proves the four switch tests inductively without charging a tetrahedron per move.

There is a terminal relabelling in this protocol. The final high order \(p\) fixes every consumed source, and \(\mu\) joins each to its own target. A renaming of the isolated source triples, including their two private satellites, carries one assigned bijection to any other with the same retained sets. No old incidence joins the isolated source back to its former predecessor. More generally the synchronized upper and lower permutations on representatives can both be read from the typed plane \(AB\) dessin: follow each fixed \(A\)-spoke from its representative to its high and low \(B\)-cycle. This recovers their joint action, up to renaming its connected components and their stations. The identical two permutations in the transported \(D\) slots add no independent station order. In particular the protocol supplies arbitrary genuine first deposits and regenerates its working circuits, but the histories on this stock do not furnish factorially many terminal spheres.

## The one-dipole which retains the chronological \(D\) hub

For a private predecessor \(h\) of a source \(i\), the \(B\)-colour one-dipole on the other three-colour cut at \(0(K_h),A(K_h),D(K_i)\) has the normalized permutation update
\[
            A'=sAs,\qquad B'=sB,\qquad D'=sDr,\qquad
            s=(n_i\,K_h),\quad r=(K_i\,n_i).
\]
Here \(n_i\) is a new slot initially fixed by all old permutations. In the old \(0AD\)-residue the cut isolates the original \(i\) spoke region and the black \(K_h\) vertex across those three edges. The normalized formulas follow by exchanging the new white slot and \(K_h\) to restore the identity matching.

On one virgin pair the low \(B\)-switch at \(X_i,X_j\), low \(D\)-switch at \(Y_i,Y_j\), high \(D\)-switch at \(n_i,K_i\), and high \(B\)-switch at \(L_h,L_i\) preserve the sphere. The first two share respectively only \(\beta\) and only \(\delta\); their distinct complementary true vertices are respectively the private \(0BD\) bins and the two \(0AD\) pieces of the dipole cut. The third shares \(\gamma,\delta\), and the fourth shares only the large \(B\)-cycle with its two positions then in different fourth components. The high \(D\) switch cancels the right factor \(r\). Its large hub consequently retains the original order, with \(n_i\) inserted before \(K_h\).

There is an endpoint obstruction to crossing assignments in this protocol. For \(s_0\) disjoint source–target transpositions let \(\mu\) denote their matching, \(M_X,M_Y\) its copies on the low slots, \(P_L\) the high switches isolating the sources, and \(S=\prod_i(n_i\,K_{h_i})\) on disjoint fresh predecessors. Whether or not all prescribed intermediate switches are legal, the endpoint has
\[
 A^{\rm end}=SAS,\qquad B^{\rm end}=SB M_XP_L,\qquad
 D^{\rm end}=SD M_Y,\qquad
 \gamma^{\rm end}=S\gamma M_Y .
\]
The large \(\gamma\)-circle has the same ordered \(Y\)-positions as the original reference circle \(C\). Multiplication by \(S\) inserts the fresh slots in its pieces without changing their number. Relative to the old table the changes in the three cycle counts of \(0AD\) are \(+s_0,-s_0,c(C\mu)-1\), respectively. The size increases by \(s_0\). The genus \(g\) of the oriented disk with the matching bands and all boundary circles capped satisfies \(c(C\mu)=1+s_0-2g\). Hence the \(0AD\) Euler characteristic drops by \(2g\). Its old root component stays connected: the entire chronological \(D\)-hub survives, and each of the two original paths through a switched pair of low \(D\)-edges still reaches that hub at both ends. The private components are unchanged. Thus a positive-genus matching on this reference circle gives a positive-genus \(0AD\)-residue. Restoring both long material faces by the extra aligned \(D\)-switches at \(K_h,K_i\) instead leaves, after conjugation by \(S\), the earlier aligned endpoint with private dipoles inserted only at the predecessors. Those private slots do not register their former isolated sources.

## A change of the third bank exposing a private low port

On the original coherent sphere, before either low-write protocol, put \(P_i=W_{(Ti)^+}\). For any chosen anchor \(i\), right-switch \(A\) at \(Y_i,P_i\). These slots form their own two-cycle in \(\beta\); the two \(A\)-triples and the two \(\gamma\)-circuits are distinct. Their \(0AD\) components differ: \(Y_i\) lies with the \(A\)-triple through \(U_{(Ti)^+}\), whose transported hub site is \(i\). The triple through \(P_i\) contains \(U_{(Ti)^-}\), whose transported site is \(T^2i=T^{-1}i\), a private bin. The sole-shared-\(\beta\) inverse switch therefore preserves the sphere and joins this private \(0AD\) component to the root. For a set of anchors, each operation uses a new private bin and disjoint \(A\)-triples, so the entire set can be installed.

Indeed the two returns after changing \(A\) are obtained by left multiplication by \((Y_i\ P_i)\). The old \(\beta\)-pair splits into the two singleton circuits \(Y_i,P_i\), leaving the long \(X,L\) cycle intact. The short \(\gamma\)-pair \((P_i,X_i)\) joins its long circle. In the site order, the new \(\gamma\) segment reads \(P_i,X_i,Y_i,K_i\). The \(B,D\) circuits, including both chronological hub orders, are unchanged. Combined with the four-switch formula this identifies a second candidate \(\gamma\)-port on the high \(\delta\)-circuit, namely \(P_i\) on the circuit of the previous high site. After this preparation \(P_i\) and the original high ports lie in the same \(0AD\) component. A later sole-shared-\(\delta\) inverse switch still has to satisfy its private-component test. The preparation alone supplies no assignment count.

The four-switch induction and its terminal relabelling were independently checked in the project review.
