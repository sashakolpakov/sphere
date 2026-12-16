# A positive forest criterion for paired port generators

Fix \(s=2e\) darts, a perfect matching \(J\), and permutations \(P,\rho\) with \(\sigma=P^{-1}\rho\). The red and blue triples of the table \((1,\sigma^{-1},\rho^{-1},\rho^{-1}J)\) are connected and satisfy
\[
 c(\sigma)+c(P)+c(\rho)=s+2,\qquad
 c(\sigma)+c(PJ)+c(\rho J)=s+2 .
\]
Products are composed right to left. For each matched pair choose a formal generator on one dart and its inverse on the partner. Impose the cycle words of \(P\) and \(\rho\). Assume each component of both polygon gluings is planar, as is necessary for a sphere input.

For a polygon permutation \(K=P,\rho\), the paired sides give a graph \(L_K\). Its vertices are cycles of \(KJ\); an oriented side \(i\) runs from the vertex containing \(i\) to the vertex containing \(Ji\). Indeed the corner at the start of \(i\) is identified with the corner just past \(Ji\), namely the start of \(KJi\). The graph has \(k_K=\#\mathrm{orbits}\langle K,J\rangle\) connected components. Root each component. The group given by the \(K\)-cycle words alone has a free group presentation on one vertex potential for each nonroot, and the edge generator is the difference of its endpoint potentials. To see this choose a spanning tree in each component. Every loop in the polygon graph is null modulo its face words, because its polygons form a sphere. Tree paths consequently give all the potentials, and independent arbitrary potential values conversely satisfy every face word. This proves the group statement integrally and nonabelianly.

Write \(r_K=c(KJ)-k_K\). Euler's formula on each bank gives \(c(K)-e+c(KJ)=2k_K\). The red and blue equations imply \(c(P)+c(\rho)=c(PJ)+c(\rho J)\), whence
\[
                         r_P+r_\rho=e .
\]
Thus the full presentation can equally be given on \(e\) independent potentials with one equation per pair, equating its two edge differences, one in each bank. The component excess satisfies \(\sum_{C}(|V(C)|-2)=c(\sigma)-2\), with \(C\) ranging over components of both banks. In particular many independent red vertices require banks with components having more than two vertices.

**If the common edge set has a unique partition \(T\sqcup S\) in which \(T\) spans a forest basis of \(L_P\) and \(S\) spans a forest basis of \(L_\rho\), the paired words normally generate.** Use the edge differences on \(T\) as free generators on the first bank and those on \(S\) on the second. The equation on a tree edge now expresses its generator as the signed product along the opposite bank's spanning-forest path. Draw an arrow from each tree edge to each edge on its opposite path. If there is a directed cycle, take one of minimum length. It alternates between \(T\) and \(S\), and contains no chord from a vertex of the cycle to any vertex except its successor, since such a chord would create a shorter directed cycle. Exchange all its red and blue tree edges. On each bank the fundamental-path matrix of the entering edges, restricted to the exiting edges, is a signed permutation matrix: the sole path edge in this restricted set is the next edge along the cycle. Hence the exchanged edge set remains a spanning forest, as seen by expressing its columns in the old forest basis. This gives a different complementary pair, contradicting uniqueness. The dependency graph is therefore acyclic. The terminal generators have empty opposite paths and are trivial, and then the equations successively kill every generator.

Equivalently, for this certificate, repeatedly delete an edge that is a loop in one bank, contracting its opposite-bank edge. The dependency argument guarantees such a step after contracting the already killed tree edges. A loop is forbidden in a spanning forest, so the other bank must receive that edge. If the deletion process contracts a nonloop at each step and consumes every edge, its forced choices reconstruct the unique pair of bases. With no complementary forest pair, the stacked reduced incidence matrix has zero determinant and the abelianization has positive rank: expand by the first bank's rows, so nonzero terms can only come from complementary forest minors. Multiple complementary pairs can contribute with signs.

All four planar marginals allow nontrivial groups. Take \(J=(01)(23)\), \(P=(0)(123)\), \(\rho=(032)(1)\), so \(\sigma=(02)(13)\). All four marginal triples are connected and planar, and \(c(PJ)=c(\rho J)=2\). Assign letters \(x,x^{-1},y,y^{-1}\) on the four darts. The two word families set \(x=1\) and leave \(y\) free. The exact group is infinite cyclic.

The positive criterion also has a genuine complement. On six darts take the standard consecutive matching, \(P=(02)(14)(35)\), \(\rho=(025)(143)\). This table has three complementary pairs. With letters \(x,x^{-1},y,y^{-1},z,z^{-1}\), the first two \(P\)-words give \(y=x^{-1}\), \(z=x\). The first \(\rho\)-word gives \(xy z^{-1}=1\), killing \(z\) and hence all three generators. More generally, when \(P\) is a perfect matching, each alternating \((P,J)\)-circuit carries just one generator \(t\). Its consecutive darts read alternately \(t,t^{-1}\), and the \(\rho\)-cycles impose the only remaining words. Any circuit met by a singleton \(\rho\)-cycle is pinned. The residual group can be cyclic even when the alternating circuit is arbitrarily long; in the one-circuit case success is exactly that the signed exponents of the \(\rho\)-cycles have gcd one.

At a fixed standard matching on two, four and six named darts, exhaustive enumeration of \(P,\rho\) gives the following counts under the four marginal tests (the polygon marginals may have separate planar components).

| Darts | No forest partition | Unique | Multiple |
| ---: | ---: | ---: | ---: |
| 2 | 0 | 2 | 0 |
| 4 | 8 | 136 | 2 |
| 6 | 6,048 | 39,248 | 1,568 |

The [checker](verify_complementary_matching_forests.py) compares enumerated forest partitions with the independent loop-contraction algorithm. These counts concern labelled permutation-pair inputs summed over red data. A lower bound for one fixed red table requires counting its successful partner matchings.
