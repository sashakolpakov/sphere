# Exact group and distance for rewiring a forest of cycle incidences

Fix a connected planar anchor \(I,A,B\) of degree \(d\), let \(C=A^{-1}B\), and write \(c\) for cycle count and \(o(C,Y)\) for the number of joint orbits. A geodesic seed \(G=A\ell\) has \(\ell\le C\) in transposition order. On a cycle of \(C\), this means that \(\ell\) is a noncrossing partition, oriented in the cycle's order. Consider all \(X=G\tau\) for which the bipartite multigraph joining the \(C\)-cycles to the \(\tau\)-cycles, with one edge per sheet, is a forest. Equivalently
\[
                c(C)-o(C,\tau)=|\tau|,\qquad |\tau|=d-c(\tau).
\]
Several nonsingleton \(\tau\)-cycles can meet the same \(C\)-cycle at different sheets. The construction includes [rewiring at most one mark per cycle](transversal-neighbourhoods-in-the-symmetric-conjugate-sum.md).

For every such rewiring the **entire** native group, with its sheet letters \(u_s\) preserved, has presentation
\[
                      \langle u_s\mid W(\tau),\, W(G\tau)\rangle ,
\]
where \(W(P)\) is the list of positive words read along the cycles of \(P\). In particular the output is a sphere exactly when \(c(G\tau)=c(G)+|\tau|\). Every passing rewiring is reachable from the seed by the [one-colour reverse-switch criterion](alternating-proper-folds-in-the-reverse-sphere-switches.md). The number of sphere partners within distance \(r\) of the entire family, including its failing members, is at most \(K^d r!(3r)!\) for a universal constant \(K\).

## The two fixed rows with their letters preserved

Use \(Y=A^{-1}X=\ell\tau\). Every minimal transposition factorization of \(\tau\) joins distinct \(C\)-components at every step of building the joint orbits. Thus \(c(Y)=c(\ell)-|\tau|\) and \(c(C^{-1}Y)=c(C^{-1}\ell)-|\tau|\). Since \(c(\ell)+c(C^{-1}\ell)=d+c(C)\), the marginal \((C,Y)\) is planar on each of its \(o(C,Y)=o(C,\tau)\) components.

For any such planar marginal, not necessarily from a forest, the positive words \(W(Y),W(C^{-1}Y)\) alone have a free vertex-potential presentation. Use one generator \(v_F\) per \(C\)-cycle, setting \(v_F=1\) at one root in each component. The marked sheet letters have the exact values \(u_s=v_{[s]}^{-1}v_{[Ys]}\), with brackets denoting \(C\)-cycles. To see this, retain the vertices of the orientable surface formed by gluing the two polygon families on their equally named sides, orienting the polygon families oppositely. The initial vertices of sides at \(s\) and \(Cs\) are identified because the two successor names at the end of their common preceding side are \(Ys'\) and \(C^{-1}Ys'\). Thus its vertices are precisely the \(C\)-cycles and the directed side \(s\) has the asserted ends. Every component is a sphere, so the groupoid of paths on its vertices has just one arrow for each ordered pair. Collapsing all vertices to the presentation point freely retains independent paths from each component root to its other vertices. This proves the stated presentation on the original letters.

In the forest case \([Ys]=[\tau s]\). The incidences form a tree in each component. Assign any group elements \(u_s\) whose product is one around each \(\tau\)-cycle. Root one \(C\)-vertex per tree. Starting there, the words around each adjacent \(\tau\)-cycle determine, in order, the vertex potentials at all its other incident \(C\)-vertices. The product-one relation ensures consistency on returning to the starting vertex. The tree condition makes this recursive assignment unique; a singleton row gives \(u_s=1\). Conversely all such potentials telescope around each \(\tau\)-cycle. This proves equivalence of the marked relations by their universal property.

For the remaining two rows the sheet-letter exponent matrix is a signed vertex-edge incidence matrix, after negating all rows on one shore. Its free cokernel has rank \(b=d-c(\tau)-c(G\tau)+o(G,\tau)\). Zero rank means each component is a tree, in which case the leaf relators kill the full group. The orientable ribbon embedding of this incidence graph has \(c(G)\) faces. Consequently \(b=2g+c(G)-o(G,\tau)\), where \(g\) is the sum of genera. Both terms are nonnegative. At \(b=0\), \(o(G,\tau)=c(G)\), giving \(c(G\tau)=c(G)+|\tau|\). Conversely the latter equality means all steps of a minimal factorization of \(\tau\) split \(G\)-cycles, hence \(o(G,\tau)=c(G)\) and \(b=0\).

For each \(G\) the number of \(\tau\)'s at rank \(b\) is at most \(K_0^d b!\) by the [fixed-face permutation map count](transversal-neighbourhoods-in-the-symmetric-conjugate-sum.md#a-uniform-bound-at-positive-distance), even before the forest test. A transposition changes the mod-two native rank by at most three. There are at most \(4^d\) seeds and at most \(K_1^d r!\) partners within distance \(r\le d\) of a given permutation. These bounds prove the neighbourhood estimate, also for zero mod-two first homology.

## An exact distance without a search over planar orders

For fixed \(\ell\), the distance of \(X\) to the forest rewiring set over \(G=A\ell\) is the cycle rank
\[
 e=d-c(C)-c(\tau)+o(C,\tau),\qquad \tau=G^{-1}X .
\]
A transposition changes this rank by at most one. If it is positive, pick an incidence edge outside a spanning forest and cut its sheet off its \(\tau\)-cycle as a singleton by one transposition. The old \(\tau\)-vertex still has an edge; the joint components persist since the removed incidence was not a bridge. This decreases the rank by one and proves the distance formula.

For a planar opposing marginal \((C,Y)\) with \(Y=A^{-1}X\), minimize over all seeds as follows. Let \(\mathcal V\) be the set of \(Y\)-cycles, \(\mathcal F\) the set of \(C\)-cycles, \(o=o(C,Y)\). For \(T\subseteq\mathcal V\), write \(t(T)\) for the number of \(\mathcal F\)-vertices incident to at least one member of \(T\). The exact distance to the union over every seed is
\[
        |\mathcal V|-|\mathcal F|+o
               +\min_{\mathcal Q\ {\rm partition\ of}\ \mathcal V}
                             \ \sum_{T\in\mathcal Q}\bigl(t(T)-2\bigr).
\]
Only the underlying simple bipartite graph enters the formula.

For a particular \(\ell\le C\), split each \(\mathcal F\)-disk into its noncrossing \(\ell\)-parts. The marginal \((\ell,Y)\) is planar on every component by this splitting inside the disks. Write \(\mathcal Q\) for its component partition on \(\mathcal V\). The Euler formula gives \(c(\ell^{-1}Y)=d-c(Y)-c(\ell)+2|\mathcal Q|\). Also \(o(C,\ell^{-1}Y)=o(C,Y)\) since \(\ell\) preserves every \(C\)-cycle. Each \(\ell\)-cycle lies at one \(\mathcal F\)-vertex and meets only one \(\mathcal Q\)-part. Therefore \(c(\ell)\ge\sum_Tt(T)\), yielding the lower estimate.

Choose a minimizing \(\mathcal Q\) with as few parts as possible. Two different parts meet at most one common \(\mathcal F\)-vertex: merging them changes the objective by two minus the number of shared vertices. Every part is connected by incidence paths, and its \(\mathcal V\)-vertices remain connected after removing any one \(\mathcal F\)-vertex. In fact, if removal leaves \(a\ge2\) pieces containing its \(\mathcal V\)-vertices, splitting that part increases the total incidence cost by at most \(a-1\) and subtracts \(2(a-1)\). The claim for an initially disconnected part follows by the same split with no vertex removed.

At any \(\mathcal F\)-disk, the sets of sheets assigned to different parts are consequently noncrossing. If they interlaced, join their alternating contacts outside that disk using connectedness after deletion. Those paths belong to disjoint subgraphs, since that disk was the sole common \(\mathcal F\)-vertex of the two parts. This contradicts planarity. Make one \(\ell\)-cycle, following the given cyclic order, for each incident part at each disk. This is a valid geodesic seed; its joint \(\ell,Y\) components are exactly the prescribed connected parts and \(c(\ell)=\sum_T t(T)\). It attains the lower estimate.

Distance zero is equivalent to the simple incidence graph itself being a forest. In one direction a zero-distance factorization gives both \(c(Y)=c(\ell)-|\tau|\) and \(c(C^{-1}Y)=c(C^{-1}\ell)-|\tau|\), so \(\ell\) lies on all three transposition intervals between \(I,C,Y\). In the other direction their common median has distance \(c(C)-o(C,Y)\) to \(Y\) by planar Euler and gives zero. The [parallel-bundle criterion](face-tree-packets-for-every-natural-symmetric-pair.md#exact-overlap-before-the-switches) identifies the existence of this median with an acyclic simple incidence graph, component by component.

If every \(C\)-cycle has two sites, regard it as an edge on the \(Y\)-vertices, allowing loops and parallel edges. For a subset \(S\) of these edges let \(\ell\) use exactly its transpositions. If \(V=|\mathcal V|\) and \(r(S)\) is its graphic rank, the split map has \(V-r(S)\) components and its face count is \(V+|S|-2r(S)\). Hence the minimum distance is
\[
        \min_S\bigl(|E\setminus S|+2r(S)\bigr)-r(E).
\]
The first term is the graphic matroid union rank for two forests. Thus the distance is the maximum size of a second forest edge-disjoint from a spanning forest: enlarge either of two disjoint forests to span by adding unused edges or moving edges from the other, without decreasing their total size.

The [permutation verifier](verify_incidence_forest_rewiring.py) compares the incidence optimization and the nearest-seed distance by exhaustive search and checks the two-row rank against native recognition.
