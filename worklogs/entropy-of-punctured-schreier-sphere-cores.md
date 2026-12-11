# Slow sphere growth survives passage to punctured Schreier graphs

Let \(s_m\) count rooted four-coloured sphere tables on \(m\) black/white chamber pairs, with a fixed black root and four named colours. Match black to white sheets by the first colour. The other three matchings are permutations of the same \(m\) sheets, giving a directed Schreier graph \(D\) with loops and repeated arcs allowed. Relabelling means simultaneous conjugation. On a transitive table the centralizer acts freely on the sheets, so rooting an unrooted action creates between one and \(m\) classes.

For \(m\ge3\) let \(p_m\) count those rooted sphere actions for which \(D-v\) is strongly connected for **every** sheet \(v\). At size two use instead the three rooted sphere atoms without a two-edge cut. For \(n\ge2\) put
\[
 P_n=\max_{2\le m\le n}p_m^{1/(m-1)},\qquad
 T_n=\max_{1\le m\le n}s_m^{1/m}.
\]
The envelopes are unbounded together. More precisely, with an absolute implied constant, whenever \(P_n\) tends to infinity,
\[
                     |\log T_n-\log P_n|
                   =O\!\left(\frac{\log P_n}{\sqrt{P_n}}\right).
\]
All degrees counted on the two sides are at most the same \(n\). Even an arbitrarily slowly increasing entropy per sheet survives passing to these subgroup conjugacy classes. For the rooted-to-unrooted conversion the loss at size \(m\) is at most \((\log m)/(m-1)\) per unit of cost, which tends to zero at any unbounded sequence of record degrees. This compares coloured counts at their native size. Conversion between native tables and unrestricted triangulations gives the existing equivalence of unbounded growth, with a fixed size factor in the direction involving flag subdivision. [Transfer to uncoloured spheres and all large sizes](cubic-plane-edge-triples-and-the-sphere-group.md#from-a-subsequence-to-all-sufficiently-large-sizes)

## A directed test and the sphere condition

A nontrivial odd four-edge cut in the four-colour table has one crossing of each colour. This follows by counting black minus white on the heavier shore separately in each matching. That shore must consist of both copies of some \(X\) and just the black copy of one additional sheet \(v\), since the reference matching crosses once. Each of the other permutations has no arc from the outside of \(X\cup\{v\}\) into \(X\). Conversely this condition on the three permutations and the reference identity supplies exactly one outgoing crossing in each colour. Both shores have size at least three precisely when \(X\) is a nonempty proper subset of the vertices of \(D-v\). Such an \(X\) exists precisely when this digraph is not strongly connected, by taking a source component in its condensation.

Every two-edge cut in a connected table has balanced shores and two crossings of the same colour in opposite directions. Their endpoints on either shore are distinct. For \(m\ge3\) the larger shore has at least four chambers. Add one endpoint on that shore to the other shore. This replaces one crossing by three, giving a proper odd four-edge cut. Thus the directed test alone finds precisely the odd-cut-prime atoms at \(m\ge3\). As a set-expansion test it says that for each \(1\le |Y|\le m-2\) the union of the four images of \(Y\) has at least \(|Y|+2\) elements. Indeed a set gaining at most one sheet can be separated after removing its unique extra target, or any sheet outside it if it gains none. Conversely a sink component after deleting a sheet gives such a set.

The index-\(m\) subgroup of \(F_3=\langle a,b,c\rangle\) is the fundamental group of this Schreier graph. To test whether it gives a sphere, attach disks along all cycles of the six bicoloured families. In the directed marking the words are \(a,b,c,ab^{-1},ac^{-1},bc^{-1}\), up to cyclic choice and inversion, with the least positive return power on each orbit and a path to the root. The quotient of the subgroup by the normal closure of those cycles is the fundamental group of the table with the vertex neighbourhoods removed. This is its dual cell spine after collapsing the reference matching. The truncated space is an orientable compact 3-manifold, since all edge links of the bipartite coloured table are circles. If its fundamental group is trivial, Poincaré–Lefschetz duality and the exact sequence of the pair give \(H_1(\partial)=0\). Every boundary component is a sphere, and capping gives a closed simply connected 3-manifold, hence \(S^3\). The converse follows by removing finitely many open balls. This leaves a positive counting problem for normal generation inside the strongly connected actions. [Six return families and the subgroup dictionary](native-nielsen-headless-result.md)

## Splitting into actual spheres at the original size

A proper odd four-cut in a sphere gives an embedded tetrahedral boundary. For each pair of cut colours the alternating circuit containing one crossing must contain the other, since it crosses the shore an even number of times. This identifies the common edge of the two boundary faces with the corresponding pair of ranks. The six edges have distinct rank pairs. The three boundary faces at each prescribed rank have the same vertex by these identifications, and the four ranks are distinct. Consequently no open boundary simplex is folded or identified with another. Each side is connected in a four-edge-connected graph, as every component would require four outgoing edges. Both sides cap to spheres by PL Schoenflies. A two-edge cut in a capped factor would lift to one in the original graph by expanding its cap.

In a rooted atom of at least two pairs choose an inclusion-minimal nontrivial odd four-cut shore away from the root. Its capped factor is odd-cut-prime. Any proper odd cut inside that factor has a shore avoiding its cap which would give a smaller proper odd cut in the original table. Contract the chosen shore to one chamber, repeat, then reverse the contractions. This realizes every rooted atom by successively replacing chambers by punctured prime sphere atoms. The process includes the exceptional two-pair factors with parallel edges. It requires no choice of canonical factorization.

Let \(b_m\) count the rooted atoms. A prime of \(j+1\) pairs gives \(2j+1\) available chambers after removing the cap. A final root factor has the same number available after reserving its root. The order of these positions is fixed by the named colours and the cap, for example by breadth-first search. The positive series
\[
 E=1+\sum_{j=1}^{n-1}p_{j+1}t^j E^{2j+1}
\]
therefore overcounts all the required records, with \(b_m\le[t^{m-1}]E\) for \(1\le m\le n\). Its root node designates the original black root in the top factor. Every other node designates the cap to delete, with its bipartition determined by the recipient slot. The identity of the size costs is \(m-1=\sum_i(s_i-1)\) for prime factors of sizes \(s_i\).

For a uniform finite bound, a record of cost \(m-1\) uses a composition of \(m-1\) into positive node costs, then its prime types in depth-first order. It needs at most \(3(m-1)\) occupancy bits, one for each available slot. Hence \(b_m\le(16P_n)^{m-1}\) for \(2\le m\le n\). The outer decomposition \(W=1+B(zW^4)\) into atoms, with \(B=\sum b_m z^m\) and \([z^m]W=s_m\), then gives a uniform exponential bound at all degrees if the \(P_n\) are bounded. Directly, take a common positive \(t<1/(16\sup P_n)\) and iterate at \(z=t/(1+B(t))^4\) starting from one. [Rooted outer decomposition](four-colour-sphere-atom-series-and-the-radius-gap.md)

## Error in the entropy per sheet

Fix \(n\), write \(P=P_n\) and suppose \(P\) is large. Transitive permutation triples with a specified root have a free simultaneous relabelling action by permutations fixing that root. Thus
\[
       p_{j+1}\le (j+1)((j+1)!)^2
                    \le [8(j+1)^2]^j .
\]
Put \(L=\lfloor\sqrt P/16\rfloor,\ \epsilon=4\log(P)/L,\ t=(1-4\epsilon)/P\), taking \(P\) sufficiently large that \(\epsilon<1/8\). The constant \(1+\epsilon\) bounds the iteration for \(E\) at \(t\). In fact \(tP(1+\epsilon)^2\le1-2\epsilon\). In the sum of \(p_{j+1}[t(1+\epsilon)^2]^j\), the terms for \(j\le L\) are bounded by \([8(j+1)^2/P]^j\). The bracket is at most \(1/4\) there, so their sum is at most \(P^{-1}\sum_{j\ge1}8(j+1)^2(1/4)^{j-1}=O(1/P)\). For the other terms use \(p_{j+1}\le P^j\). The tail is at most \(e^{-2\epsilon L}/(2\epsilon)\). Together these sums are less than \(\epsilon/(1+\epsilon)\). This proves the stated bound on the iteration.

The truncated atom stock through \(n\) now has value at most \(t(1+\epsilon)\) at \(t\). Its outer series agrees with the full one through \(n\) and is bounded by \(1+t(1+\epsilon)\) at \(z=t/(1+t(1+\epsilon))^4\), again by positive iteration. This bounds \(\log T_n\) from above by \(\log P+O(\epsilon)\). For the reverse inequality choose a record degree \(s\) with \(p_s=P^{s-1}\). The permutation bound gives \(s\ge\sqrt{P/8}\). Since \(s_s\ge p_s\), we get \(\log T_n\ge(1-1/s)\log P\). These estimates give the claimed absolute error.

The [native checker](verify_punctured_schreier_sphere_cores.py) compares directed deletion with exhaustive physical cuts through four sheets and counts prime spheres by simultaneous conjugacy through six. It gives \(3,0,62,390,8310\) rooted prime spheres at sizes two through six. These are finite inventories. The argument for slow growth uses the all-size transfer above, and still requires unbounded entropy among sphere-producing triples.
