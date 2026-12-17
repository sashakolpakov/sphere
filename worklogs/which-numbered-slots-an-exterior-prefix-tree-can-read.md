# Which numbered slots an exterior prefix tree can read

Consider the [two-tree private chart](two-prefix-trees-in-the-lift-of-one-odd-state-cycle.md). The physical cyclic order \(S\) is numerical, \(I\) pairs \(A_i,Q_i\), \(J\) pairs \(Q_i,R_i\), \(M=SI=XJ\), and both sets of edges are spanning trees on the cycles of \(M\). Write \(p=IJ\) for the role three-cycle, \(d=D\) for the exterior square root, and \(b=3k\) for the length of \(X=Sp=d^2\). The two copies of the exterior prefix tree lie at sheets \(T=\{P(v)\}\) and \(tT=\{tP(v)\}\), with \(v\) an \(M\)-cycle. Assume the native free product of the free heights, the private involutions and the exterior involution, as supplied by the private cap construction.

Even if the abstract \(J\)-tree, all its shifted rungs and the permitted numerical names of *all* their endpoints at \(h\) specified full pole charts are retained, this record has only \(\exp(O(k+h\log(2k)))\) possibilities. This estimate applies to the complete register. For a fixed number of charts, marking optional old slots or a subset of its edges costs another \(O(k)\) bits. The same conclusion holds if the observer reads every old ordinary arm between these two trees at the specified charts. Arbitrary paths and charts at other translates are a different register.

## Rotation at a prefix vertex

An exterior visit to site \(j\) traverses its \(J\)-edge when it has nontrivial height and otherwise stays put. The prefix **after** reading \(j\) lies at the vertex containing \(Xj\). The positive \(x_i\)-edge of the tree goes from the vertex containing \(Q_i\) to the one containing \(R_i\). Write \(c(w)\) for the \(M\)-cycle of a physical dart \(w\).

For each \(M\)-vertex the induced orders of its visits in \(S\) and in \(X\) are both its given cyclic \(M\)-order. Indeed these are the contour walks of the two ribbon trees. Traversing a nontrivial edge at a vertex makes an excursion through the other component of the tree cut at that edge. The excursion returns at the same incidence before the next incidence of the vertex is visited. Fixed-point darts contribute a visit with no excursion. This proves the order assertion including all \(A,Q,R\) darts.

Store the noncrossing \(I\) matching on the numerical \(S\)-circle. This costs \(O(k)\) bits and determines the entire numerical permutation \(M=SI\). Store the unnumbered \(X\)-contour with its \(J\) matching, signs, zero steps and role types, also in \(O(k)\) bits. Its two trees, all their prefix vertices and all rung endpoints are determined because \(D\) shifts this circle by \((b+1)/2\). At a specified chart choose the prefix vertex, its numerical \(M\)-cycle and an origin on that cycle. The rotation assertion then identifies every visit to that vertex in the numerical order for \(O(\log(2k))\) bits, independently of its degree.

## Old edge names at a marked vertex

Use the native ordinary orientation on the xor-3 pole and the inverse orientation on the xor-1 pole. For bare height \(h_j\) the two numerical names are \(j\) and \(pj\), up to a known reference transformation. At its positive source \(j\) is the current visit. At its target \(pj=S^{-1}Xj\) is the numerical predecessor of a visit there. For bare \(z_j\) from \(P(c(Xj))\) to \(tP(c(dj))\), the corresponding names are \(pj=S^{-1}Xj\) and \(dj\). Hence both ends can be named at a chart from its local visits. The second copy has the same names.

For completeness the [formal sector calculation](verify_exterior_prefix_tree_slot_names.py) gives the following tested-index transformations for every ordinary edge at exterior site \(j\). A word is applied to \(j\) from left to right in this display. The symbol \(P\) in the table denotes \(p^{-1}\). The transform accounts for the based walk from the reference port to the ordinary generator. Applying the known reference walk in the reference chart completes its slot name. That last operation requires only its fixed numerical reference data, including the role marks.

| Pole / raw type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xor-1 | p | d | dd | d | d | d | d | dP | d | p | d | dP | d | p |
| xor-3 | 1 | p | dP | d | dP | p | 1 | dP | dd | d | dP | d | p | 1 |

The [native row substitutions](a-hidden-full-root-with-one-height-per-clock-cycle.md) reduce types 0, 4, 10, 11 and 13 to a height or its inverse. At its actual height site \(\ell\) the positive name is \(\ell\) and the inverse name is \(p\ell=S^{-1}X\ell\). This also holds for heights on the private phases by the same calculation. At a zero \(A_i\) its names \(A_i,Q_i\) determine one another by \(I\), known on the numerical circle. Types 3 and 7 are zero and have identical names at the two poles. These loops are aligned at any chart pair on the same sheet. At a fixed number of such charts, choosing among their \(O(k)\) loops per pair has exponential inventory.

Types 1, 5, 8, 9 and 12 are \(z_j\) or its inverse and type 6 is \(z_{d^{-1}j}^{-1}\). The table gives the visit, its numerical predecessor, or \(dj\) at the indicated end, exactly as for the bare state. Every state on a private phase contains an independent private involution in its normal form. It cannot connect two points of \(T\cup tT\).

For exterior type 2 put \(s=dj\). Its word is \(h_{p^{-1}s}z_j^{-1}\) and its numerical names at the positive and inverse ends are \(p^{-1}s\) and \(Xj\). If \(s=Q_i\), the first factor is 1. The positive name is \(A_i=I s\) at the vertex \(c(s)\). If \(s=R_i\), the first factor is \(h_s^{-1}\), so the row \(z_j^{-1}=h_s z_s\) reduces the word to \(z_s\). Its positive name is \(Q_i=Js\), a known incidence at the vertex containing the visit \(Xs=MJs\). In either case \(Xj\) is a visit at the inverse end.

If \(s=A_i\), the first factor is \(x_i^{-1}\). For a positive path starting on the first tree to end on the other tree, its starting sheet would have to be \(b_i=P(c(A_i))x_i\). This follows by the unique occurrence of \(t\) in the free-product normal form. The only positive \(x_i\)-edge inside the first tree starts at \(c(Q_i)\). Since \(c(A_i)\ne c(Q_i)\) by the absence of loops in the \(I\)-tree, \(b_i\) is outside \(T\). The reversed situation on the other copy is identical. This concludes the classification of edges between the two trees. Each of the nonzero possibilities per site has at most a constant number of edges in these two trees. Marks selecting some of them have \(O(k)\)-bit inventory. Their incidences and local based names at selected charts are recoverable from the two stored contours and chart origins. The full planar link maps and the adaptive completion advice themselves have exponential inventory at linear size for each fixed chart. [Adaptive completion coding](the-exact-two-return-count-for-a-variable-port-order.md)

## The exceptional exterior edges and the private phases

The exceptional type-2 edge above leads from \(b_i\) to \(tP(c(Xj))\). The height edge from \(P(c(A_i))\) to \(b_i\) and the old reversed rung from \(P(c(A_i))\) to \(tP(c(Xj))\) complete its triangle. Outside neighbours of a connected subtree in a free Cayley graph have a unique attachment. Hence all such \(b_i\) are distinct. A chart at the attachment reads \(Q_i=I A_i\) on the height and a chart at the opposite rung end reads \(Xj\). Charting \(b_i\) itself can give the further numerical name \(R_i=p^{-1}A_i\) on the type-2 edge. This uses a different satellite for each \(i\).

On a private phase let \(y_i\) be its private involution. On both poles together the exact lists of numerical names for signed values at a common sheet are as follows, with the fixed reference transforms suppressed as in the table.

| Nontrivial group value | Available bank names |
|---|---|
| \(x_i,\ y_i,\ y_ix_i\) | \(A_i,Q_i\) |
| \(x_i^{-1},\ x_i^{-1}y_i,\ x_i^{-1}y_i x_i\) | \(R_i\) |

The verifier substitutes \(h_A=1,h_Q=x_i,h_R=x_i^{-1}\), \(z_A=y_i x_i,z_Q=x_i^{-1}y_i,z_R=y_i\), reverses the xor-1 orientation, and checks every raw type on both private phases. The pair \(A_i,Q_i\) in the first row is already registered by \(I\).

Within one private free factor \(H_i*\langle x_i\rangle\), where \(H_i\) is generated by its two independent phase involutions, the private arms lie in pieces \(gH_i\cup gH_i x_i\). Each translates all the private edges based at its first coset or their inverses from its second part. Two distinct pieces intersect in at most one group vertex. Their incidence graph, subdividing each incidence by its shared group vertex, is the Bass–Serre tree of the free HNN extension of \(H_i\) by \(x_i\) with trivial edge group. Equivalently a reduced cycle of pieces gives a reduced word containing a stable letter unless it immediately returns over the same intersection. Thus the two rows of the private table at the same root enter different branches, which can be joined using other native states or further relations.
