# Moving the third site in the doubled barbell packets

On the full numerical circle put the sites \(B_i,D_i,C_i\) in that order in packet \(i\), with the next packet indexed by \(Si\). Write \(X\) for the full successor. Choose permutations \(\pi,\eta\) of the packet indices. Let \(Y\) exchange \(B_i\) and \(D_{\pi i}\), and send \(C_i\) to \(C_{\eta i}\).

Set
\[
 R=\eta^{-1}\pi^2,\qquad \Theta=(\pi S)\eta(\pi S)^{-1}.
\]
The [single-barbell comparison](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md#exact-test-when-the-first-permutation-is-a-full-cycle) \(Q=Y^{-1}XYX^{-1}Y\) exchanges \(B_i\) and \(C_{Ri}\), and acts by \(\Theta\) at the \(D\)-sites. Indeed \(Q\) is the conjugate of \(Y\) by \(Y^{-1}X\). For example the two sites of a moved \(B_j,D_{\pi j}\) pair are carried to \(B_{\pi^{-1}j},C_{\eta^{-1}\pi j}\).

For this prescribed page to be planar it is necessary and sufficient that \(R\) be reverse noncrossing in numerical order and that the cycles of \(\Theta\) be reverse noncrossing inside each separate \(R\)-block. To see the first test, chord \(B_i\) to \(C_{Ri}\) in the numerical disk. Contracting the short \(B_i\)-through-\(D_i\)-to-\(C_i\) boundary intervals identifies the oriented noncrossing cycles of \(R\), and splitting those intervals recovers the matching. The complement sectors that see the \(D\)-sites have these sites in numerical order separately on each \(R\)-block. One may also trace the first return on the lower sectors: after splitting by the \(B,C\) transpositions, \(D_i\) maps to \(C_{Ri}\) and \(C_i\) to \(D_i\) under the split inverse numerical successor. With the inverse numerical successor the remaining factor is \(\Theta^{-1}\). It must split these cycles by its full transposition defect, giving the stated order convention for \(\Theta\).

Write \(b_i,d_i,c_i\) for the three native heights. With \(T=X^{-1}Y\), the native equations \(h_{Qi}=h_i h_{Ti}\) read
\[
 c_{Ri}=b_i b_{\pi i},\qquad b_{R^{-1}i}=c_i d_{\eta i},\qquad
 d_{\Theta i}=d_i c_{S^{-1}\pi^{-1}i}.
\]
The first two give \(d_i=b_{\pi^{-1}i}^{-1}\). In the third put \(j=R^{-1}S^{-1}\pi^{-1}i\) and substitute both eliminated families. The exact presentation therefore has one \(b_j\) per packet and one row
\[
            b_{S Rj}=b_j b_{\pi j} b_{S\pi^2j}.
\]
No commutation of heights and no choice of square root of a height enters this calculation.

For a family with two genuinely moving parts, divide the numerical packet set into consecutive triples \((t,0),(t,1),(t,2)\). Let \(\sigma\) be any involution on the triples. Put \(\pi(t,v)=(\sigma t,2-v)\) and let \(\eta\) exchange phases zero and one in each triple. Then \(R=\Theta=\eta\), since \(S\eta S^{-1}\) exchanges phases one and two. The page is planar for all \(\sigma\). With \(a_t,b_t,d_t\) denoting the three remaining packet variables at phases zero, one and two, its rows become
\[
  a_t d_{\sigma t}=d_t b_t^{-1},\qquad
  b_t b_{\sigma t}=b_t d_t^{-1},\qquad d_t a_{\sigma t}=1.
\]
Thus \(a_t=b_t=d_t\), with the single comparison \(d_{\sigma t}=d_t^{-1}\). The group has one infinite cyclic free factor for each two-cycle of \(\sigma\) and one factor of order two for each fixed point. When \(\sigma\) ranges over perfect matchings of \(k\) triples, this retains all \((k-1)!!\) marked registrations on the same indexed page. Since \(X\) is full, simultaneous conjugacy loses at most its \(9k\) rotations.

At the other extreme take \(R=S^{-1}\). Then the rows are precisely \(b_i=b_{S\pi i}^{-1}\), while \(\Theta=\pi S\pi\) gives \(\Theta S=(\pi S)^2\) on the visible page. Thus in this specialization the inverse comparisons run around the cycles of a square root of an explicitly registered permutation. The coupled row with general \(R\) is the point at which independent cycles can acquire further comparisons.
