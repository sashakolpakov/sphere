# Exact transversal counts and their transposition neighbourhoods

Fix a connected planar anchor with three named matchings \(1,A,B\) on \(d\) sheets. Write \(\delta=A^{-1}B\), compose from right to left, and use transposition distance. Define \(\mathcal T(A,B)\) as follows. Take any \(Z\) on a shortest path from \(A\) to \(B\), select at most one sheet per cycle of \(\delta\), and set \(X=Z\tau\) for an arbitrary permutation of the selected sheets fixing the others. The definition admits both successful and unsuccessful partners.

* For fixed \(Z\) and selected set \(E\), let \(\sigma\) be the first return of \(Z\) to \(E\). Exactly \(\prod_{D\in\operatorname{cyc}(\sigma)}\mathrm{Cat}_{|D|}\) of the \(|E|!\) permutations give spheres.
* The number of sphere partners within transposition distance \(r\) of \(\mathcal T(A,B)\) is at most \(C^d r!(3r)!\), uniformly in the anchor. This gives an exponential bound for \(r=O(d/\log(d+1))\), even when the approximating partner fails the sphere test. The same estimate holds for zero first mod-two Betti number.
* Every input at any connected planar anchor transfers injectively to a planar anchor generating the natural symmetric group where all transferred partners are at distance at least a fixed positive fraction of the new degree from the specified set \(\mathcal T\). The transfer preserves the filled group.

For a pair generating \(S_d\), \(d\ge3\), each successful named partner contributes one distinct simultaneous conjugate in the [exact sum](a-two-colour-return-on-the-blocks-of-the-universal-mother.md).

## Elimination of the three cycle-word families

For a permutation \(P\), write \(W(P)\) for one positive word per cycle in cyclic order, with one generator per sheet. Collapsing the connected planar anchor gives the native group on \(W(X),W(A^{-1}X),W(B^{-1}X)\). Triviality is the sphere test. Simultaneously reversing all cycle orders gives an isomorphic group by inverting all generators. [Native group criterion](one-colour-sphere-switch-action.md) · [Cycle words at a connected anchor](first-return-free-group-and-hamiltonian-anchor-count.md)

Put \(P=A^{-1}Z, T=B^{-1}Z\), so \(PT^{-1}=\delta\). Shortest-path equality means \(P\) refines the individual cycles of \(\delta\) by noncrossing partitions in their own orders. On each such cycle the bipartite graph with vertices the cycles of \(P,T\) and one edge per sheet is a tree. Indeed it is connected there and \(c(P)+c(T)=d+c(\delta)\), where \(c\) counts cycles. This also gives exactly \(\prod_{D\in\operatorname{cyc}(\delta)}\mathrm{Cat}_{|D|}\) geodesic seeds. [Biane's geodesic correspondence](https://www.sciencedirect.com/science/article/pii/S0012365X96001392)

In each of the two rows \(P\tau,T\tau\), only the vertex cycles containing a marked edge can change. Prune from the leaves of each marked tree toward its single marked edge. Each removed leaf's unchanged relation kills that edge generator after the earlier deletions. The same pruning kills all edges of unmarked trees. On the remaining letters both changed rows return in the order \(\tau\), since from the target mark of a jump the original tree permutation next returns to that same mark. The last row \(Z\tau\) returns in order \(\sigma\tau\). The resulting group presentation is exactly
\[
             \langle x_i\ (i\in E)\mid W(\tau), W(\sigma\tau)\rangle .
\]

The bipartite incidence graph of these two rows has \(k=|E|\) edges, \(c(\tau)+c(\sigma\tau)\) vertices and \(s\) components, the orbits of \(\langle\tau,\sigma\rangle\). Its cycle rank
\[
                b=k-c(\tau)-c(\sigma\tau)+s
\]
equals the first mod-two Betti number by the rank of the vertex-edge incidence matrix. At \(b=0\) the graph is a forest and leaf removal kills every generator in the full group. In its orientable rotation system use \(\tau\) on one shore and \((\sigma\tau)^{-1}\) on the other. The face permutation is \(\sigma^{-1}\). Thus \(b=2g+c(\sigma)-s\), with \(g\) total genus. Forests occur precisely when each cycle of \(\sigma\) is its own component and \(\tau\) is noncrossing on that cycle in reverse order. This proves the first count, including the empty set.

## A uniform bound at positive distance

For fixed \(\sigma\) the number of permutations on \(k\) named sheets with incidence cycle rank \(b\) is at most \(C^k b!\). Distinguish one named face in each component, record the subset of face names and list components in name order. Store their rooted bipartite maps. In each component delete edges dual to a dual spanning tree, leaving a connected one-face map. Keep a primal spanning tree and cut the remaining \(2g_i\) edges of that component into stubs. The ordered trees, stub positions, vertex colours and roots cost \(C^k\). The stubs can be paired in at most \((4g-1)!!\) ways in total. Reinsert the deleted dual-tree edges in the resulting disk faces by recording ordered endpoints at corners and noncrossing chords, again at total cost \(C^k\). A single vertex can use a vertex root. The choice of any root or distinguished face slot in each component costs at most the product of a constant times its size, also exponential in \(k\).

Identify the distinguished named face with its recorded face in each component. Assign the other face names bijectively in at most \((c(\sigma)-s)!\) ways. On every face the sheet labels then follow the prescribed cycle of \(\sigma^{-1}\) from a chosen phase. The product of the phase counts is at most \(2^k\). This labels the darts on the chosen shore and recovers \(\tau\). Since \((4g-1)!!\le 2^{2g}(2g)!\) and \(2g+c(\sigma)-s=b\), the combined factorial is at most \(2^{2g}b!\).

A transposition of the partner splits or joins cycles in each of the three positive rows. In one row, splitting replaces one mod-two incidence vector by two summing to it, and joining reverses this. The combined matrix rank changes by at most three. Hence a transversal candidate within \(r\) of a sphere has \(b\le3r\). Seeds and marked subsets cost at most \(4^d 2^d\). A transposition ball of radius \(r\le d\) has size at most \(C^d r!\). At distance \(l\) its size is the coefficient of \(t^l\) in \(\prod_{i=0}^{d-1}(1+it)\), at most \(2^d d^l\le(2e)^d l!\), by inserting the last symbol into a cycle or fixing it. Summing over possible ranks and distances gives the asserted bound.

## Arbitrary seeds and repeated marks

There is a stronger upper estimate with no geodesic or transversality hypothesis. Fix any seed \(Z\) and any subset \(E\) of \(k\) sheets. Take the three first-return permutations on \(E\) of \(Z,A^{-1}Z,B^{-1}Z\), skipping sites outside \(E\). Let \(l\) be the smallest transposition distance between any two of these three permutations. Then
\[
       \#\{\tau\in S_E : Q(Z\tau)=1\}\le C^k l!.
\]
When two returns coincide, call their common value \(P\) and the remaining value \(R\). The candidate list has exactly \(\prod_{D\in\operatorname{cyc}(RP^{-1})}\mathrm{Cat}_{|D|}\) members before checking the relations on the original sheets. For the transversal seeds above every member of that list passes.

Sending all unmarked letters to the identity gives a quotient of the native group. Its three rows are exactly the three first returns multiplied on the right by \(\tau\). Write the closest two as \(P,V\) before this multiplication and the remaining one as \(R\). Start with the two rows for \(U=P\tau\) and \((RP^{-1})U\). To restore the third row start with a duplicate of the first and make \(l\) transpositions. Each can increase matrix rank by at most one. If the full group has zero first mod-two Betti number, its quotient does too, so the incidence cycle rank of the two-row system is at most \(l\). Apply the preceding \(C^k b!\) bound at the fixed face permutation \((RP^{-1})^{-1}\), summing over \(b\le l\). Rank zero gives the stated Catalan list for \(P=V\).

The same argument bounds all sphere partners at distance at most \(r\) from this one rewiring family by \(C^d r!(l+3r)!\). At the approximating partner the native first Betti number is at most \(3r\), and this inequality passes to the quotient. Both estimates permit choosing the seed and subset per successful input when their joint inventory costs at most exponentially in \(d\). In particular one can take \(Z=1\) and \(E\) the actual support of \(X\). Then all three returns can be computed from the support and the fixed anchor alone. A minimum distance of \(O(d/\log(d+1))\) suffices for an exponential contribution. The distant-sector transfer below concerns the geodesic transversal choice specifically.

## An exact distance in terms of cycle intersections

For a fixed seed set \(Y=Z^{-1}X\). Let \(m\) be the minimum number of cycles of \(Y\) whose union meets every cycle of \(\delta\). The distance from \(X\) to the transversal candidates over this seed is exactly
\[
                           d-c(Y)-c(\delta)+m.                 \tag{1}
\]
For a chosen set \(E\), the distance from \(Y\) to permutations supported on \(E\) is \(d-|E|\) minus the number of \(Y\)-cycles missing \(E\). Deleting unselected symbols from cycles attains this distance, leaving the first return extended by fixed points. For the reverse inequality, multiplication by a permutation on \(E\) preserves every missed cycle and the remaining product has at most \(|E|\) cycles, each meeting \(E\). One may enlarge \(E\) to one sheet from every \(\delta\)-cycle. Minimizing the number of \(Y\)-cycles met gives (1). In particular the seedwise distance adds on disjoint unions when both permutations preserve the summands. Geodesic seeds can themselves be chosen independently on the cycles of \(\delta\).

## Transferring every original sphere to the distant sector

Take the four-sheet summand, in cycle notation on \(0,1,2,3\),
\[
             A=(2\,3),\qquad B=(0\,2\,1\,3),\qquad X=(0\,1).
\]
Its \(\delta\)-cycles are \((0\,3),(1\,2)\). For the four seeds the cycles of \(Y\) are \((0\,1)(2\,3)\), \((0\,2\,3\,1)\), \((0\,1\,3\,2)\), and \((0\,2)(1\,3)\). Formula (1) gives minimum distance one. The positive rows apart from \(W(X)\) are the pairs \((0\,1),(2\,3)\) and \((0\,2),(1\,3)\). The singleton relations at 2 and 3 from \(W(X)\) suffice with these to kill all four generators even after omitting the \((0\,1)\) relation.

Adjoin \(t\) such summands to any original connected planar anchor on \(j\) sheets. Form disjoint sums \(A_0,B_0,X_0\). Choose a cycle \(L\) on one site from each summand, using 0 in the padding summands and a fixed site in the input. Use anchor \(LA_0,LB_0\) and partner \(LX_0\). The difference \(A_0^{-1}B_0\) stays fixed. Each of the two new anchor rows joins its designated cycles across the summands. The new pair is transitive since the old cycles remain traversable as sets within the joined cycles and the latter join the summands. Both cycle counts drop by \(t\), giving Euler characteristic two for the joined anchor.

The two nonidentity positive rows stay exactly as before. The remaining row joins one \(X_0\)-word from each summand. All padding letters already vanish by the relations outside the joined word. Removing them restores the original input word in its cyclic order. This preserves the entire group at every partner. Every joined geodesic seed has form \(LZ_0\) for a disjoint sum of old seeds. Consequently its relative permutation is \(Z_0^{-1}X_0\), and (1) gives the old minimum distance plus exactly \(t\).

Finally promote this connected anchor to a [pair generating the full symmetric group](symmetric-generating-retained-pairs-with-sublinear-overhead.md). The promotion inserts \(h=O((n\log(n+1))^{1/3})\) fresh sheets at \(n=j+4t\), fixing them in the partner. Each elementary step subdivides an arrow in one anchor row, fixes the fresh sheet in the other, and inserts the sheet into one existing difference cycle. Given any promoted candidate \(A'P'\tau'\) in the new set, delete the fresh sheets from the cycles of \(P'\) and \(\tau'\). Restriction of a noncrossing partition in an extended cycle is still noncrossing, and the surviving support of the third factor still meets each old difference cycle at most once. Thus \(AP\tau\) is an old candidate. After extending by fixed points the respective factors \(A,P,\tau\) are each within \(h\) transpositions of their promoted versions. Bi-invariance and the triangle inequality give a promoted distance of at least \(t-3h\) for every transferred partner.

Taking \(t=j\) gives degree \(5j+o(j)\) and distance at least \((1/5-o(1))\) times that degree. Taking \(t=\lceil j/\sqrt{\log(j+1)}\rceil\) gives degree \(j+o(j)\) and distance growing faster than \(j/\log j\). Distinct partners still yield distinct successful conjugates whenever they gave spheres. The [contracted-anchor comparison](one-colour-sphere-switch-action.md) therefore makes a uniform exponential bound on the distant successful conjugates, for example at distance at least one sixth of the new degree, equivalent to an exponential sphere bound. Distance here refers to the specified retained difference and reference colour.

[Exhaustive permutation and native triangulation checks](verify_transversal_conjugate_neighbourhoods.py)

The verifier compared the exact rank and sphere test on 20,009 choices of anchor, seed, subset and rewiring through degree four, with repeated choices sharing native recognition calls. It checked (1) against direct minimization for every pair of permutations through degree four and checked the arbitrary-seed rank inequality on 2,336 choices through degree three. For each of the 151 original partners at connected planar anchors through degree three and for the four-sheet summand itself, it compared native recognition before and after joining, and independently checked the increase in minimum distance.
