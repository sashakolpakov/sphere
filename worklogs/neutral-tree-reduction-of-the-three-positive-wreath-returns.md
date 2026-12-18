# A neutral incidence tree reduces the three positive wreath returns to a free group

In a four-matching mother action \((I,A,B,C)\) on \(h\) sites, call \(X\) the bipartite graph of \(B\)-cycles and \(C\)-cycles, with one edge per site. Put \(o_{UV}=o(U,V)\), \(\kappa=o_{BC}\), and \(\beta=h+\kappa-c(B)-c(C)\). Counts below are up to simultaneous renaming; a specified full numerical clock leaves at most \(h\) choices of origin. Assume the full action is transitive.

In particular this applies to the [exact wreath clock](one-parity-constrained-wreath-group-for-the-full-sphere-count.md) \(t=C^{-1}A^{-1}BA\). When \(X\) is a tree, \(A\) can be arbitrary. Under the two necessary planar marginal checks \((I,A,B)\) and \((I,A,C)\), the filled group is free of rank
\[
                        r=1+c(A)-o_{AB}-o_{AC}.
\]
The exact sphere criterion is \(r=0\). All these tree-neutral successful actions together have exponential inventory, even as the neutral pair varies. More generally every successful action satisfies \(r\le\beta\) and the inventory with \(\beta\le d\) is at most \(\exp(O(h))d!\).

### Neutral components and white potentials

Each neutral three-matching component \((I,B,C)\), with its three families of peripheral cycles filled, is precisely the closed surface of its permutation map. Planarity of all relevant three-colour residues is necessary for a successful native action. Collapse each of the \(\kappa\) simply connected neutral components. The remaining arrows are \(x_i\) from the component of \(i\) to that of \(Ai\); their three peripheral families are the positive words \(W(A;x),W(B^{-1}A;x),W(C^{-1}A;x)\). The cyclic source convention follows an \(A\)-arrow by the reversed neutral edge. If all \(\kappa\) objects are identified, these three families give a group \(J\) isomorphic to \(G*F_{\kappa-1}\), where \(G\) is the original loop group. Indeed identifying the vertices of a connected presentation complex adds one free loop per nonroot vertex.

Write \([i]\) for the \(C\)-cycle containing \(i\). Planarity of \((I,A,C)\) means the rows \(W(A),W(C^{-1}A)\) admit the exact parametrization
\[
                             x_i=g_{[i]}^{-1}g_{[Ai]}
\]
after adding \(o_{AC}\) arbitrary root letters. The two-row surface presentation is free of rank \(c(C)-o_{AC}\). The displayed differences satisfy both rows and generate the root-relative \(g\) differences in each marginal component, giving an isomorphism by equal finite free rank. [Detailed potential construction](the-white-vertex-square-presentation-for-the-universal-involutive-comparison.md#integration-along-the-two-marginal-maps-and-the-old-tree)

Put \(E=B^{-1}A,\ D_j=g_{[Bj]}g_{[j]}^{-1}\). On an \(E\)-cycle the consecutive \(x_i=g_{[i]}^{-1}g_{[BEi]}\) regroup, up to cyclic conjugation, into exactly the row \(W(E;D)\).

On each \(B\)-star the \(D\)'s obey \(W(B^{-1};D)\) by telescoping. To eliminate the \(g\)'s, on each \(B\)-cycle omit one step; the remaining steps join its neighboring \(C\)-vertices in a path. The union of these paths has \(c(C)\) vertices, \(h-c(B)\) edges, \(\kappa\) components and cycle rank \(\beta\). This also works for repeated neighboring \(C\)-vertices, loops and parallel edges. Along a spanning forest recover every \(g\) by left multiplication from one free root per component. The remaining \(\beta\) edges impose \(\beta\) further word relations on the \(D\)'s, asserting the appropriate products around fundamental circuits. Thus
\[
 G*F_{\kappa-1+o_{AC}}\ \cong\
 F_\kappa *\left(\langle D_i\mid W(B^{-1};D),W(E;D)\rangle
                     /\langle\!\langle \beta\text{ additional words}\rangle\!\rangle\right).
\]
The two-row presentation on the right is free of rank \(c(A)-o_{AB}\) by the other planar marginal. Its row polygons have \(c(A)\) vertices since \(EB=A\) up to cyclic conjugation. For \(\beta=0\) the stable formula makes \(G\) free and gives the rank above. For general \(\beta\), abelianization gives \(\dim H_1(G)\ge r-\beta\) over any field. If the neutral marginal is planar, its Euler equality also gives \(\beta=c(B^{-1}C)-\kappa\).

### Registering the two marginal actions

Make one vertex for each \((A,B)\) component, one for each \((A,C)\) component, and one edge for each shared \(A\)-cycle. Their incidence graph is connected by transitivity and has cycle rank \(r\). Store both sets of rooted planar maps in the order of a rooted spanning tree across their shared cycles. Flag tree ports, mark the parent port at each component, and order its children by the corresponding ports. The ordered list of maps, the flags and the tree have exponential inventory in total size. This determines the registrations on all tree edges up to phases. Match the remaining \(r\) ports in at most \(r!\) ways, respecting lengths. All choices of origins around matched cycles cost at most \(\prod_{\mathcal O}|\mathcal O|\le2^h\). The identified tables recover \(A,B,C\). This proves the inventory bound and the tree case without any centralizer restriction.

### Edge pairs in the commuting slice

If \(C^{-1}B=t\) in the wreath clock, then \(AB=BA\). On an orbit in which \(A\) permutes \(L\) cycles of \(B\) of length \(d\), each of \(A,B^{-1}A\) has at most \(d\) cycles. The marginal Euler equality requires their sum to be \(Ld-L+2\). For \(d\ge2\) this implies \(L\le2\). If \(L=2\), both \(A\) and \(B^{-1}A\) square to the identity there, which forces \(d=2\) by commutation. For \(L=1\), write \(A=B^s\) on the cycle: \(\gcd(d,s)+\gcd(d,s-1)=d+1\) forces \(A=1\) or \(A=B\). Degree-one \(B\)-vertices allow arbitrary permutations among their sites.

For an active pair of degree-two \(B\)-vertices, let their old edges have endpoints \(v,w\) and \(v',w'\) aligned by the exchange \(A\). With the preceding white potentials the extra pair rows become \(g_v^{-1}g_{v'}=g_w^{-1}g_{w'}\), or \(g_wg_v^{-1}=g_{w'}g_{v'}^{-1}\). Thus each pair leaves exactly one free old-tree increment. A fixed \(B\)-star with \(A=B\) kills all its increments. One with \(A=1\) and degree \(d\ge2\) leaves \(d-1\) free increments. The filled group has rank \(1+j+\sum(d-1)-o_{AC}\), where \(j\) counts exchanged pairs and the sum is over the latter fixed stars. Port phases only decide which of the two aligned increments to read in reverse. This gives the same free rank without making any assumption about adjacency of exchanged edges in the old tree.

The [three-row check](verify_three_neutral_row_registration.py) uses direct binary row elimination. The [separate edge-pair check](verify_commuting_tree_edge_pair_slice.py) also substitutes noncommuting potentials in the commuting slice.

The checks verify 56,761 tree ranks and 1,926 connected positive-cycle-rank inequalities. The separate commuting calculation verifies 10,518 ranks, including 1,009 direct cyclic free-word substitutions.
