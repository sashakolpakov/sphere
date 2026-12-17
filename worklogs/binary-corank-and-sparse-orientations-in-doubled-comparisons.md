# Small binary defect in doubled comparisons

Let \(h\) count matched pairs of doublets in the [four comparisons](four-positive-comparisons-on-paired-doublets.md). For an absolute \(C\), the number of named stocks, including the noncrossing comparison \(B\), satisfies two bounds.

* With all pairs straight and binary first Betti number at most \(k\), the inventory is at most \(C^h(h+1)^{O(k)}\).
* Among sphere stocks with \(s\) visible pairs and \(d=h-s\) straight pairs, it is at most \(C^h(h+1)^{O(\min(s,d))}\).

Thus a superexponential subfamily in this chart needs \(\min(s,d)\log(h+1)/h\) unbounded on a subsequence.

## Allowing binary defect

Use the [all-straight encoder](an-exponential-bound-for-all-straight-doublet-transports.md). Write \(D=(B,A)\) for its plane cactus on \(2h\) edges, \(M=(B,u)\) for the map on the two tracks of each pair, and \(Q\) for the graph whose vertices are the components of \(M\) and whose edges are the doublet pairs. Let \(b=|V(D)|,\ o=|V(Q)|\), and let \(p,p'\) count the components of \(D,Q\). The quotient \(q:D\to Q\) identifies each pair of edges, so \(p'\le p\).

The doubled chord form is nonsingular on the \(2h\) tracks. Its kernel equations at the two tracks of a pair first force equal entries, then force both zero. Let \(Y\) span the facial parity rows of \(M\) on the tracks, \(E\) sum the two tracks per pair, and \(\alpha=h-\dim Y\). The [crossing-parity proof](visible-chords-in-the-doubled-positive-comparison.md) gives isotropy, so \(0\le\alpha\le k\), using \(\dim EY\ge h-k\). Splitting the numerical vertex disk along \(B\) embeds \(M\) in the closed chord surface. Handle classes of its components retain their symplectic form in \(Y^\perp/Y\), since they miss all the boundary classes. This space has dimension \(2\alpha\), so total genus \(g_M\le\alpha\). The face space has codimension \(2g_M\) in the graph cycle space \(Z(M)\), giving \(b=h+o+\alpha-2g_M\).

Let \(\ell=\dim\ker q_*\) on binary graph homology. A chain in this kernel uses both preimages of each selected quotient edge. Their four ends at \(B\)-vertices equal the four ends of its two tracks, so this kernel identifies with \(\ker(E|Z(M))\). Therefore \(\ell\le k-\alpha+2g_M\). Form \(X\) by attaching to \(Q\) the images of the bounded facial cycles of each cactus component of \(D\), taking its own exterior face. This is a basis of its cycle space. The graph rank formula gives
\[
 \beta_1(X)+(p-p')=\ell+\alpha-2g_M\le k .
\]

Every quotient edge occurs at most twice in the polygon boundaries. Split the vertices of \(X\) at the components of their links. The pieces are compact surfaces or isolated intervals. Their point identifications have a bipartite incidence graph on the pieces and original vertices, with an edge per split vertex. The first Betti number of \(X\) is the sum of the binary Betti numbers of the pieces and the cycle rank of this graph. This follows by implementing each point identification as an interval to its old vertex and using the graph-of-spaces chain sequence with point edge spaces. In particular the total Euler genus of the capped pieces and the number of independent incidence cycles are each at most \(k\).

Use the zero-defect encoder with three additions.

1. Encode the rooted \(M_v\) and normalized surface maps with total Euler genus \(O(k)\). Each original cactus turn is adjacent at its \(M_v\) vertex, so corner flags still encode every turn. A rooted \(n\)-edge map of Euler genus \(g\) costs \(O(n+g\log(n+1))\) bits. A primal tree and dual cotree leave \(g\) further edges. In the one-face submap record those edge ends on the tree contour, their mates and twists, and then restore the dual-tree edges as noncrossing chords of the face. Mark cap faces. Size allocations cost exponentially overall.
2. Cut the at most \(k\) nontree edges of the incidence graph and mark the missing incidences and their mates with \(O(k\log(h+1))\) bits. Use the original traversal on the forest. Aligning the two local readings of each path or cyclic link costs \(O(h)\) bits in total. One alignment bit per \(Q\)-edge recovers the paired endpoints.
3. Record the noncrossing partition of the numerical slots into the \(D\)-components. Merge these blocks into their \(Q\)-groups using \(p-p'\le k\) joins. Order the \(Q\)-components by first appearance. In a group of \(m\) blocks the individual \(D\)-components can be registered in at most \(m!\le(2h)^{m-1}\) ways. The gap-edge encoding of each restricted numerical order still costs \(O(h)\) bits in total.

These records prove the first bound.

## Removing one orientation

For a successful mixed stock its visible chords are noncrossing. After setting those heights to zero, \(Ku\) contributes only zero rows and \(Bu\) has binary rank \(d\). Replace the two track transpositions of each visible pair by the identity. Each transposition joins two cycles or splits one into two. The old parity row of a split is the sum of its successors, so each change loses at most one rank. Erasing the zero slots now gives exactly the all-straight table on the remaining doublets, with \(B\) restricted by first return along its own cycles. This remains noncrossing. Its binary defect is at most \(2s\).

To recover the original stock also record the locations of the removed doublets, their noncrossing matching, and the entire original noncrossing \(B\). These choices have exponential inventory. The first bound with \(k=2s\) applies to the retained data. Alternatively store the straight matching explicitly at \(O(d\log(h+1))\) cost. Taking the smaller estimate proves the second assertion.
