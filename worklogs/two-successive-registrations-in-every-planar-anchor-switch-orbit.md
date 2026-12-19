# Two successive registrations in every planar anchor switch orbit

Fix a connected planar three-colour Schreier anchor on \(n\) sites. Identify its shores by the first matching and write the three fixed matchings as \(1,A,B\), using left function composition. The switch orbit containing the three fixed matchings, used in turn as the fourth matching, has size at least
\[
       2^{c(A)-1}\prod_{C\in\mathrm{cyc}(A)}\mathrm{Cat}_{|C|}.
       \tag{1}
\]
Here \(c\) counts permutation cycles and \(\mathrm{Cat}_j=\binom{2j}{j}/(j+1)\). Any of the three coefficient differences can replace \(A\). In particular the orbit has size at least \(10^{n/3-O(1)}\) on **every** connected planar anchor. The root fixes the site names. Forgetting the anchor root, colours and bipartition costs at most \(O(n)\) in a single fixed anchor. Two independent stages contribute to (1), and both can be decoded from the resulting permutation.

For a permutation \(P\), let \(W(P)\) contain one positive word on the site letters \(x_i\) per cycle, in cyclic order. A fourth matching \(D\) gives the three families \(W(D),W(A^{-1}D),W(B^{-1}D)\). A trivial presented group characterizes a sphere in this anchor. A switch right-multiplies \(D\) by a transposition. Sharing exactly two return cycles permits the forward switch. Sharing exactly one permits the inverse switch if the two sites are in different joint orbits of the two other returns. [Positive presentation and switch criteria](one-colour-sphere-switch-action.md)

## A coefficient interval

Choose any \(D\le A\) in transposition absolute order. Thus \(D\) preserves each \(A\)-cycle and gives an oriented noncrossing permutation there. The joint orbits of \(D,A^{-1}D\) are precisely the \(A\)-cycles: the two permutations preserve these cycles and generate a group containing \(A\). Their bipartite incidence graph has one edge per site between its two return cycles. Its number of vertices is
\[
                      c(D)+c(A^{-1}D)=n+c(A).
\]
It is a forest. Leaf removal in the two positive word families kills each site letter. Thus every \(D\le A\) passes. On any monotone transposition path from \(1\) to \(A\), one return splits and the other merges at each step. Both endpoints pass, so every step is a forward switch or its legal inverse. Relabelling the anchor colours proves that the three coefficient intervals are all in the same switch orbit.

## A second registration with a first-return inverse

Fix such a \(D\) and put \(F=B^{-1}D\). Construct the bipartite multigraph whose two sets of vertices are the \(A\)-cycles and the \(F\)-cycles, with one edge per site. This graph is connected. In fact a union of \(A\)-cycles is preserved by \(D\), so if it is also invariant under \(F\) it is invariant under \(B=DF^{-1}\). The anchor action \(\langle A,B\rangle\) is transitive.

Fix one spanning tree \(T_D\) of this multigraph. At each \(F\)-vertex \(v\), consider the sites on its incident tree edges, in their order around \(F^{-1}\). Choose an arbitrary noncrossing permutation in that order, fixing the other sites. The product over the disjoint \(F\)-cycles gives \(h\le F^{-1}\). The second registration gives the fourth matching \(E=Dh\).

Use a minimum transposition factorization of \(h\). Every prefix is below \(F^{-1}\), so every step splits a cycle of the current third return. At each \(F\)-vertex, the transpositions form a forest on the incident tree sites: the components in a minimum factorization are exactly the cycles of its permutation. Transfer each of these edges to the corresponding incident \(A\)-vertices. The total transferred graph is a forest. One way to see this is to extend each local forest to a tree on the neighbours of its \(F\)-vertex. Replacing each such vertex of \(T_D\) and its incident star by its new tree yields a connected graph on the \(A\)-vertices with exactly \(c(A)-1\) edges.

Initially the joint orbits for the first two returns are exactly the \(A\)-cycles. Each successive switch joins distinct components of the transferred forest, so its sites belong to different joint orbits before the switch. Indeed a switch joining two such orbits coalesces them and preserves all others. This also follows by tracking the two return-cycle partitions: both switched cycles merge, and no old joint connections are lost. The third return splits, so the inverse switch criterion applies at every step.

To invert, take for each original \(A\)-cycle \(C\) the first return of \(E\) on \(C\), skipping all sites outside \(C\). This recovers \(D|_C\), including when it has multiple cycles. Inductively each switch joins two cycles on disjoint current groups of \(A\)-vertices. On either side the joined cycle restricts back to its previous cycle, and other cycles remain unchanged. Restricting again to any one original \(C\) proves the claim. Consequently \(D\), and then \(h=D^{-1}E\), are uniquely recovered even when the chosen spanning tree depends on \(D\).

The resulting inventory is at least
\[
 \sum_{D\le A}\ \prod_{v\in\operatorname{cyc}(B^{-1}D)}
                      \mathrm{Cat}_{\deg_{T_D}v}.
 \tag{2}
\]
The tree has \(c(A)+c(F)-1\) edges. Since \(\mathrm{Cat}_j\ge2^{j-1}\) for \(j\ge1\), each summand is at least \(2^{c(A)-1}\). The size of \([1,A]\) gives (1).

Finally \(c(A)+c(B)+c(A^{-1}B)=n+2\) by planarity. Choose the smallest of the three cycle counts and denote it by \(a\le(n+2)/3\). For every \(\ell\ge1\), log convexity of the Catalan numbers at 2 and 3 gives \(2\mathrm{Cat}_\ell\ge 10(5/2)^{\ell-3}\). Hence (1) is at least \(10^a(5/2)^{n-3a}/2\), which is \(10^{n/3-O(1)}\).

The [permutation check](verify_two_stage_anchor_switches.py) constructs every endpoint of the two registrations on the indicated fixed anchors. It checks the path one transposition at a time using the three actual cycle and orbit tests and checks the first-return inverse.
