# Short edge meridians in the original tetrahedra

**Later low-rank improvement.** Combining the visit bound proved here with the [thirteen-twenty-fifths matrix theorem](three-entry-tree-pivots.md) improves the zero-Betti bound to $C^N N^{6N/19}$. The proof below records the preceding $19/60$ crossover.

For \(0\le\theta<1/3\) and \(s=1/3-\theta\), the number of connected closed generalized three-manifold triangulations with \(N\) tetrahedra and \(b_1(M;\mathbb Q)\le\theta N\) is at most
\[
 C_\theta^N N^{(1/3-3s^2/20)N}.
\]
At zero rational Betti number the exponent is \(19N/60\). The bound includes all sphere triangulations and allows either orientability. It uses the original \(N\) tetrahedra. The gain comes from distinguishing edge meridians of length two in the existing count of visits after erasing dual self-loops.

Use the notation and both encoders from [joint four-slot and meridian packing](joint-four-slot-meridian-packing.md). The link clusters have size at most a fixed \(D\), and \(b\le C_0N/\sqrt D\) face pairs are exceptional. At a tetrahedron its four slot labels consist of its cluster names with numbered multiplicities. A good face gluing preserves the multiset of the three corner cluster names, including the correspondence of each actual corner. Let \(B\) be the number of good nonloop face pairs with the same full four-slot set in their two tetrahedra. A maximal matching of these pairs has \(z\) edges, with \(B\le7z\). Write \(V\) for the number of vertices, \(E=N+V\) for the number of primal edges, and \(J\) for the number of dual self-loops. Assume \(N>2\). The connected dual graph has at most one self-loop at any tetrahedron.

## Length two after erasing the self-loops

Erase all original dual self-loops from every primal edge's cyclic meridian walk, before contracting the matching. The total remaining raw length is \(6N-3J\). Let \(j_0\le J\) count meridians that become empty. At a tetrahedron with a self-loop between two faces, the only local edge incident with both faces is their intersection. Consequently an empty meridian uses this local edge once and the fold maps it to itself. The endpoints of that edge are fixed individually since a valid three-manifold triangulation has no edge reversal. Conversely such a fold has exactly one empty meridian. Call these \(j_0\) loops folds for the following argument. Every nonempty residual walk has length at least two, since every edge in its graph now joins distinct tetrahedra. [Face-pair and edge-germ conventions](sphere-reduction.md)

Let \(k\) count any subcollection of residual meridians of length two. Then
\[
                   k\ \le\ \tfrac32B+3b+3(J-j_0)+V.                 \tag{1}
\]
The four contributions follow by partitioning the walks as follows.

* If the original meridian crosses an exceptional face pair, charge it to one of the three strands of that pair. This accounts for at most \(3b\).
* If it crosses a removed loop other than one of the \(j_0\) folds, charge it to one of the three strands of that loop. This accounts for at most \(3(J-j_0)\).
* Suppose it crosses no removed loop. It then makes two original visits along two distinct good dual edges between the same two tetrahedra. They are distinct since an original tetrahedron turn uses two distinct local faces. At each tetrahedron those faces meet in the very local primal edge being followed. The two face multisets agree across their gluings and the multiset of the two endpoints of this common edge also agrees, by its actual identification across either face. Adding the two face multisets and subtracting the common edge multiset gives equal four-corner multisets at the two tetrahedra, hence equal four-slot sets. Both faces are counted in \(B\). Each walk uses two distinct strand occurrences there, and there are only \(3B\) such occurrences. This accounts for at most \(3B/2\), including when several corners have the same cluster name.
* In the remaining case the walk crosses a fold. Number its paired faces \(0,1\). Their common local edge is \(23\), and the gluing sends \(1\) to \(0\) while fixing \(2,3\). On the external face opposite \(3\) the two local edges \(12,02\) are joined by a traversal of the removed loop, so after erasure the walk turns back across the same external face. Its two strands on that face meet at corner \(2\). On the other external face the pair of returning strands meets at corner \(3\). The remaining local transition goes directly between the two external faces along local edge \(01\), using no loop. Thus the residual walk backtracks on one nonloop dual edge. To close in exactly two steps it must also backtrack at the other tetrahedron. This requires a removed loop there, since the original turns use distinct local faces, and that loop is also a fold by the case assumptions. The returning pair of triangle edges on the common face must agree under its affine gluing at both ends, since these are the two consecutive strands of the same length-two circuit. Their common corner is therefore identified. In the link triangle of that corner at either tetrahedron, two sides are paired by the local fold and the last side joins the two link triangles across the common face. All incident sides are accounted for. These two triangles comprise the entire vertex link. Its two incident corners and the paired strands determine the length-two circuit uniquely. Distinct such circuits consequently charge distinct vertices, proving the \(V\) term.

## The forest count

Choose the \(m\) independent projected simple cycles in the contracted graph as in the joint packing proof, one from each of \(m\) distinct primal meridians. Their edges are taken from occurrences of those meridians, avoiding all original dual self-loops. Write \(Q=\sum_U q_U\) for their total visits to the one- and two-tetrahedron units. Among the omitted \(E-m\) meridians, \(j_0\) are empty after erasure and all others have length at least three except those counted by (1). The empty meridians are omitted since they cannot give a selected cycle. Subtracting the omitted lengths gives
\[
 \begin{split}
 Q &\le 6N-3J-3(E-m-j_0)+k\\
   &\le 3N-2V+3m+\tfrac32 B+3b
    \ \le\ 3N+3m+\tfrac32 B+3b .
 \end{split}                                                     \tag{2}
\]
This inequality permits repeated raw visits, contractions creating new dual loops, and primal meridians meeting the same tetrahedron more than once.

The previous intersection multigraph estimate gives
\(e_{\mathrm{int}}\le \tfrac32 Q+23z+3B\).
Indeed at a singleton unit the local loss-corrected intersection count is at most \(3q_U/2\), and at a matched unit it is at most \(3q_U/2+23\). The separate \(3B\) allows for shared ineligible edges. Substituting (2) and \(B\le7z\) gives
\[
 e_{\mathrm{int}}+m\le\tfrac92 N+\tfrac{11}2m+
                        \tfrac{239}4 z+\tfrac92 b .
\]
The induced-forest estimate retains at least \(p\ge m^2/(e_{\mathrm{int}}+m)\) cycles when \(m>0\), with \(p=0\) allowed at \(m=0\). Let \(h\) denote the original incidence-graph rank and \(t=b_1(M;\mathbb Q)\). For any \(0\le m_0\le\min(3N/4,h-t-3b)\), the previous selection permits \(m=(m_0-3z)_+\). Put \(Y=(9N+11m_0+9b)/2\), \(u=m_0/Y\le 2/23\). If \(3z\ge m_0\), then \(z\ge m_0^2/Y\). Otherwise \(e_{\mathrm{int}}+m\le Y+(173/4)z\). The tangent inequality \(x^2/y\ge2ux-u^2y\) now gives
\[
 z+p\ge m_0^2/Y+(1-6u-173u^2/4)z\ge m_0^2/Y .
\]
The coefficient in parentheses is at least \(80/529\). The quartet-and-forest decoder therefore needs at most \(C_D^N N^{(N-m_0^2/Y)/3+b}\) records. Its plane skeleton, palette, and exponential cost of recording unit programs are exactly those in the [previous proof](joint-four-slot-meridian-packing.md#one-spanning-code-for-both-savings).

## Combining the two encodings

The existing low-rank estimate is at most \(C_D^N N^{t+\kappa(h-t)}\) when \(h>t\), with \(\kappa=511/1024\); if \(h\le t\), the direct code already suffices. Write \(\delta=(3/20)s^2\). If the low-rank branch exceeds factorial exponent \((1/3-\delta)N\), then \(h-t>(s-\delta)N/\kappa\). In the high-rank branch take \(m_0=\lfloor (s-\delta)N/\kappa-3b\rfloor\). As \(b/N\) tends to zero the saving per tetrahedron tends to \(x^2/[3(9/2+11x/2)]\) with \(x=(s-\delta)/\kappa<3/4\). This exceeds \(\delta\) throughout \(0<s\le1/3\). Indeed for \(c=3/20\) it is equivalent to
\[
 (1-cs)^2> 3c\,[\,9\kappa^2/2+(11/2)\kappa(s-cs^2)\,].
\]
The left side decreases and the right side increases on this interval. At \(s=1/3\) their difference is \(1492331/209715200>0\). For each fixed \(\theta\), choose \(D\) sufficiently large to absorb \(b/N\), the floor, and the exceptional-pair cost \(b\) using this strict margin. The rank parameters have only polynomially many possibilities. In particular \(\theta=0\) gives \(C^N N^{19N/60}\); the limiting crossover coefficient with the same estimates is about \(0.31654436\). The bound also holds for mod-\(p\) homology spheres because their rational first Betti number is zero. The ordinary \(12N\) flag factor and the previous exponential determinant weight leave the same factorial coefficient for the corresponding subgroup and positive determinant estimates. [Low-rank bounded-block theorem](bounded-block-three-entry-minors.md) · [Positive determinant normalization](positive-homology-count.md)
