# A partner permutation leaves one fewer handle per cycle

Let \(A\) be any permutation of \(m\) packets. Use the doubled order \(\pi(2i+j)=2A(i)+j\) for \(j=0,1\). There is a single row of three transpositions per packet for which the new boundary is connected, of genus
\[
                         k=m-c(A),
\]
and the compact manifold group is exactly \(F_k\). Here \(c(A)\) counts all cycles, including fixed points. The genus is therefore the minimal number of arbitrary transpositions in a factorization of \(A\). The old finite markings still recover \(A\) from the interior of the linear-size table. At genus zero the completed table is a three-sphere. This extends the [involution construction and its exposed ports](four-exposed-ports-for-an-involutive-partner-order.md).

## The geometric row and the full group

Use the sixteen retained sites and the signed first return \(\delta\) of the [doubled-order presentation](halving-the-genus-of-every-doubled-partner-order.md). Put \(q=A^{-1}\). For each packet \(i\), take the transpositions
\[
 ((i,3),(q(i),8)),\qquad ((i,5),(i,6)),\qquad ((i,13),(i,14)).
\]
The slot 8 in packet \(q(i)\) is in physical position \(i\) in the reverse remote order, so all transpositions of the first kind are nested. The other two join consecutive retained sites on the other two sweeps. Their joint permutation \(s\) is noncrossing on the long face. Use the row \(sK\) relative to the reference row \(K\).

The retained cycles for \(s^{-1}\delta\) in the first three rectangles, written in packet coordinates, are \((0,11,4,15)\), \((1,13,2,9,5,10)\), and \((6,14)\). The first has trivial word. The other two give \(Y_iX_i^{-1}\) and \(Y_i^{-1}X_i\) up to cyclic order. Thus \(a_i=b_i\) in every packet. The two old prefix products become trivial and \(X_i=Y_i=g_i\).

The remaining rectangle decomposes into the routes
\[
 (i,8)\longmapsto(q(i),8),\qquad
 (i,3)\longmapsto(i,12)\longmapsto(i,7)\longmapsto(q^{-1}(i),3).
\]
The first reads \(g_i^{-1}\) per step and the second reads \(g_i\) per three steps. For each cycle of \(q\), the two closed words are inverses up to cyclic permutation. Letters from different cycles never meet in these relations. Eliminating one generator with its product relator on each cycle gives \(F_{m-c(A)}\), with no remaining relators. Fixed packets disappear completely. This proof uses the unreduced fundamental group presentation before taking any abelian quotient.

The number of long-face regions increases by \(3m\). The other affected family had \(4m\) returns on the retained sites and now has \(3m+2c(A)\). Returns off those sites are unchanged. Starting at Euler characteristic \(2-4m\) gives \(2-2(m-c(A))\). The connectivity argument works for arbitrary \(q\): after cutting the nested family, all fourth-sweep slots 15 are in a common region. The material returns \(15\to0\) reach the successive first-sweep regions and \(12\to7\) reaches the second-sweep region. The two local pockets at each packet meet the exterior through \(14\to2\) and \(6\to10\). Thus all transposed sites lie in one orbit of the two new face returns; their joint orbits are preserved by \(s\) and hence by the original returns, which were transitive. All other links are spherical by boundary duality, since this genus already equals the first Betti number. At \(k=0\), filling the spheres gives the simply connected closed orientable three-manifold \(S^3\).

## Exact inventory

The number of rooted partner orders in genus \(k\) is the unsigned Stirling number \(\left[{m\atop m-k}\right]\), with generating polynomial
\[
       \sum_{k=0}^{m-1}\left[{m\atop m-k}\right]x^k
                       =\prod_{j=1}^{m-1}(1+jx).
\]
Indeed a new largest packet can be fixed, or inserted just after any of the previous packets in its cycle. The former operation leaves \(k\) unchanged and the latter increases it by one. The transposition-length statement follows because a transposition changes the number of cycles by one, and a cycle of length \(b\) is a product of \(b-1\) transpositions.

This distribution gives a baseline for any further repair that retains the input. At this stage alone the number of orders at genus \(k\) is at most \(e^{O(m)}(2k-1)!!\), with the factor at zero taken to be one. To see the estimate, bound the coefficient by \(\binom{m-1}{k}m^k\) and use \(k!\ge(k/e)^k\), \(k\log(m/k)=O(m)\) and \(k!\le(2k-1)!!\). A separate [relative filling of the prior halved table](a-sphere-cap-for-the-doubled-orders-from-their-two-hamilton-routes.md) does give genuine spheres retaining all orders. Its universal tetrahedron cost is \(O(m\log(2+m))\).

The [verifier](verify_partner_cycle_surgery.py) builds the physical rows, simplifies the full presentation in Regina, tests transitivity on the new boundary, and compares its Euler characteristic with the predicted genus.
