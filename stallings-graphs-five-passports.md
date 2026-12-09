# A three-letter Stallings graph test at the original tetrahedron count

Let \(F=F(x_1,x_2,x_3)\), put \(x_0=1\), and use right actions. A connected \(d\)-vertex cover of the three-loop rose is a transitive triple of permutations, up to simultaneous conjugacy. With a distinguished vertex it is the complete folded graph of an actual index-\(d\) subgroup of \(F\). Set \(w_{ij}=x_i x_j^{-1}\) and let \(c(X)\) be the number of cycles of \(w_{23}\) in a graph \(X\). Restrict to graphs on which every cycle of each of the following five words has the indicated length.

| \(ij\) | 01 | 02 | 03 | 12 | 13 |
|---|---:|---:|---:|---:|---:|
| exact cycle length | 3 | 2 | 2 | 3 | 2 |

For a connected degree-\(k\) graph cover \(Y\to X\) within this class one always has \(c(Y)\le k c(X)\). Call \(X\) successful if the inequality is strict for every such finite cover of degree \(k>1\).

**Exact count.** At \(d=12N\), the number of unbased successful graphs equals the number of isomorphism classes of oriented generalized \(N\)-tetrahedron triangulations of \(S^3\), with arbitrary vertex count. Write \(S_N\) for the unoriented count and \(A_d\) for the rooted successful graph count. Then
\[
 S_N\le A_{12N}\le 24N S_N.
\]
Equivalently \(A_d\) is the number of labelled successful transitive permutation triples on \([d]\) divided by \((d-1)!\). A connected labelled cover has no automorphism fixing a chosen sheet. The test and its input use three directed edge labels, five fixed local cycle-length conditions and the single statistic \(c\). The original primal edge degrees may be arbitrary. [Stallings, *Topology of finite graphs*](https://doi.org/10.1007/BF02095993)

## From the five words to the native flag action

Let \(s_i\) be the four simple reflections of \([3,3,\infty]\). The orientation subgroup \(\Gamma\) has generators \(x_i=s_i s_0\) and relations \(w_{ij}^{m_{ij}}=1\) for the five entries in the table. Indeed the even words in the free product of four involutions form a free group on those three generators, by the index-two Schreier presentation with transversal \(1,s_0\). Each Coxeter relator is a power of \(s_i s_j=w_{ij}\). Conjugating it by \(s_0\) gives an even conjugate of its inverse, since \(s_i\) inverts \(s_is_j\). Thus its even normal closure imposes the entire relation.

The table gives an action of \(\Gamma=A_4*_{C_3}S_3\) free on both finite factors. In the \(012\) factor \(A_4\), every element of order three is conjugate to a power of \(s_0s_1\), and every involution is conjugate to \(s_0s_2\). In the \(013\) factor \(S_3\) the two required order types are represented by \(s_0s_1\) and \(s_0s_3\). Conversely, freeness on the factors gives the entire table. Every \(A_4\) orbit contributes exactly twelve sheets and is one oriented tetrahedron. The flag correspondence recovers the complete face table. The \(C_3\) orbits in an \(A_4\) orbit are its four faces, and the \(S_3\) orbits pair them with their triangle identifications. This construction applies before any vertex-link genus test. Unbased graphs retain precisely the oriented isomorphism class, and a choice of sheet gives an actual subgroup. [Native flag and edge-return correspondence](sphere-coxeter-quotient.md)

Equivalently, restore the colour-zero matching between two copies of the sheets, joining black \(p\) to white \(p\) in colour zero and to white \(p x_i\) in colour \(i\). A two-edge walk in colours \(i,j\) acts on the black vertices by \(w_{ij}\). This is the dual of the coloured barycentric subdivision of the recovered table. The six-word model for arbitrary four-coloured tables already appears in the one-trivial-square calculation. The five uniform cycle lengths select the original uncoloured size exactly. [Four-coloured six-word model](even-cubic-sphere-subgroups.md) · [Six colour returns and their proper subsets](proper-colour-return-quotients.md)

## The cover test

Let \(H\) be the stabilizer in \(\Gamma\). The native dual graph has fundamental group \(H\). For a \(w_{23}\)-cycle of length \(l\) with base coset \(Hu\), its primitive return is \(u w_{23}^l u^{-1}\in H\). The two ends of a primal edge supply conjugate or inverse edge-relator classes. Attaching the edge disks gives the vertex-truncated compact orientable manifold \(M\) up to homotopy. Its fundamental group is \(H\) modulo the normal closure of these returns.

Over one \(l\)-cycle the sheets of a \(k\)-fold cover are permuted by its primitive return. The number of cycles above it equals the number of cycles of that permutation of the \(k\) sheets. This equals \(k\) precisely when the return fixes every lifted sheet. Summing over the old cycles proves the inequality and characterizes equality. Covers within the five-word class correspond to finite-index subgroups \(H'\le H\). Their rose actions factor through the same \(\Gamma\), and conversely a lift of its action remains free on the two finite factors. Therefore equality holds exactly for the finite connected covers coming from subgroups of \(\pi_1 M\). With a base sheet over the base sheet of \(X\), the number of equality covers of degree \(k\) is exactly the actual index-\(k\) subgroup count of \(\pi_1 M\).

Compact 3-manifold groups are residually finite. Success is consequently equivalent to \(\pi_1 M=1\). Duality then makes every boundary link a sphere. Capping gives \(S^3\) by Poincaré. Conversely removing vertex balls from \(S^3\) leaves trivial fundamental group. This proves the count. An ordinary fold of the subgroup generated by arbitrarily based representatives checks membership in that subgroup. The cycle-count test imposes every return above every sheet, exactly the normal-closure condition. [Aschenbrenner–Friedl–Wilton, *3-Manifold Groups*, residual finiteness](https://arxiv.org/abs/1205.0202)

The planar link filter is also readable from the graph. In the restored four-coloured graph, each connected three-colour component \(B\) carries a closed orientable surface obtained by attaching disks to its alternating two-colour circles. Its Euler characteristic is the sum of its three two-colour cycle counts minus \(|V(B)|/2\). Requiring this to be two for every such component is equivalent to all the vertex links of the coloured triangulation being spherical. It is automatic on successful graphs and can be imposed in advance.

## A bounded-length version for graph enumeration

For \(A^{\le24}_d\) additionally require each \(w_{23}\)-cycle in the base graph to have length at most 24. The lengths give exactly the native primal edge degrees, counted once at each end. In the equality test it suffices to inspect covers with the same upper bound, since every equality cover preserves the lengths individually. After the vertex-preserving degree reduction, the graph has \(12m\le84N\) vertices. The primitive sixth returns have raw cyclic length at most 48 before transport to a common basepoint. The existing marked inverse gives
\[
 S_N\le\sum_{m=N}^{7N}109^m A^{\le24}_{12m},
 \qquad A^{\le24}_{12m}\le24m S_m .
\]
Thus a uniform exponential estimate for these bounded-return folded graphs is equivalent to one for all sphere triangulations. The criterion describes the graphs to count. Their exponential enumeration remains open. [Bounded edge degrees and marked inverse](bounded-degree-one-vertex-recoding.md)
