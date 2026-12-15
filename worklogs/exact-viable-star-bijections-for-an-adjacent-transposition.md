# Exact sphere-producing vertex bijections with all cyclic rotations allowed

Use two identical shore maps on \(p\ge3\) sites with
\[
R=(1\,2\,\ldots\,p),\qquad V=(1\,2).
\]
They are connected and planar. In the map with rotations \(R,V^{-1}\) there is one \(R\)-vertex, one bivalent \(V\)-vertex and \(p-2\) univalent \(V\)-vertices. The relation \(c(R)+c(V)+c(RV^{-1})=p+2\) verifies planarity. Conjugating \(V\) by powers of \(R\) gives adjacent transpositions, so the pair generates \(S_p\). Each map consequently has trivial automorphism group. The result applies to every prime degree in this range and also to composite degrees.

Put \(m=p-2\), write \(\mathrm{Cat}_m=\binom{2m}{m}/(m+1)\), and let \(\mathrm{Mot}_m\) count noncrossing partial matchings on \(m\) cyclically ordered sites. Of the \(m!\) bijections between the sets of univalent vertices, exactly
\[
                        2\mathrm{Cat}_m-\mathrm{Mot}_m
\]
extend to a sphere for some choices of cyclic rotations. Counting all successful transports with rotations gives exactly \(4\mathrm{Cat}_m\). Both counts are for a single prescribed pair of rigid maps at each size. Each completion uses \(2p\) tetrahedra.

## The sphere condition

Every transport of the \(R\)-vertices is \(a=R^j\), and every transport of the \(V\)-vertices is \(b=V^e\sigma\) for \(e=0,1\), where \(\sigma\) permutes \(3,\ldots,p\) and fixes 1 and 2. Thus the entire vertex bijection is \(\sigma\). Normalize the colour-2 matching to the identity. The four rows are \(R,tV,1,t\) with \(t=R^{-j}V^e\sigma\). The sphere criterion with one full-cycle row is that both \(t\) and \(tV\) be oriented noncrossing permutations in the order of \(R\). In fact the two connected residues with rows \(1,R,t\) and \(1,R,tV\) must be spheres. The two corresponding maps are planar exactly when the permutations are noncrossing. Conversely those spherical residues in the contracted dual spine meet in the disk bounded by the unique \(R\)-cycle. Their union is simply connected, and the remaining two-colour disks preserve simple connectivity. The vertex-truncated sphere criterion then identifies the space. [Full-cycle sphere proof](two-planar-permutation-maps-and-the-remaining-sphere-relators.md) · [Noncrossing permutations and transposition distance](https://doi.org/10.1016/S0012-365X(96)00139-2)

Swapping \(e\) exchanges the two tests. Consider the cyclically consecutive target pair \((u,u+1)=(R^{-j}1,R^{-j}2)\), with indices modulo \(p\). If it is disjoint from \(\{1,2\}\), one of the tested permutations contains the two crossing directed chords \(1\to u\) and \(2\to u+1\). If \((u,u+1)=(p,1)\), one tested permutation contains \(2\to1\to p\). Its cycle through these three sites reads them in the reverse of the required circular order. Hence the only shifts that can work are \(j=0,-1\bmod p\).

At \(j=0\), one test fixes 1 and 2, and the other adds their adjacent transposition. Both pass exactly when \(\sigma\) is noncrossing on the \(m\) remaining sites.

At \(j=-1\), one test contains \(1\to2\to3\). The other fixes 2 and contains \(1\to3\). Deleting 1 and 2 from either permutation by bypassing them in their cycles gives the same permutation \(D\sigma\) on the remaining sites, where \(D=(3\,4\,\ldots\,p)\). Indeed \(R\) sends \(p\) to 1 and the bypass sends this step to 3. Conversely the first tested permutation is obtained by inserting \(1,2\) consecutively just before 3 in its cycle, and the second by inserting 1 just before 3 and making 2 fixed. These operations preserve the noncrossing condition in both directions because the inserted sites occupy the adjacent gap before 3. Thus both tests pass exactly when \(D\sigma\) is noncrossing on the remaining sites.

## Removing duplicated vertex bijections

There are \(\mathrm{Cat}_m\) successful leaf permutations at each of the two shifts, and two phases \(e\) in each case. To count the union of leaf permutations one must subtract the overlap. For a permutation \(\pi\) on the remaining sites, noncrossing means \(c(\pi)+c(\pi^{-1}D)=m+1\), where \(c\) counts all cycles. Substituting \(D\sigma\) gives \(c(D\sigma)+c(\sigma)=m+1\). By conjugacy of \(D\sigma\) and \(\sigma D\), this is equivalent to \(\sigma^{-1}\) being noncrossing. Consequently the overlap consists of the oriented noncrossing permutations whose inverses are also oriented noncrossing. A block of length at least three has the opposite order in the inverse, so all blocks must be singletons and transpositions. These are precisely the \(\mathrm{Mot}_m\) noncrossing partial matchings, giving the claimed count.

For instance, retaining just \(j=e=0\) exhibits one distinct successful transport for each noncrossing leaf permutation. The [two-shore transport formula](two-planar-shore-maps-for-the-sphere-count.md#exact-number-of-four-colour-completions) shows that there is no sheet-conjugacy loss in the full transport count. At most 48 named shore-designated completions read the same unmarked sphere. The logarithm of the successful vertex-bijection count is \(m\log 4+O(\log m)\). The exact formula therefore identifies a positive exponential family after all phases are optimized, inside a factorial pool. Superexponential growth would require other pairs of shore maps. [Exhaustive permutation check](verify_adjacent_transposition_star_bijections.py)
