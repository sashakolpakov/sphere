# Odd comparisons and a retained cyclic order on three slots

Let a connected planar Whitehead graph have two cyclic rails on the sites \(L_i,U_i\), with common cyclic order \(S=(0,\ldots,n-1)\). Its remaining edges are \(L_iX_i,Y_iU_i,X_iY_i,X_iY_{Si}\). Draw the middle \(2n\)-cycle between the rails, in the order \(Y_i,X_i,Y_{Si},X_{Si},\ldots\). In the annular regions the stems give disjoint spokes. Pair the two outside disks \(L_i,U_i\) at each site, preserving the three slot names (stem, forward, backward). Pair the two inside disks \(X_i,Y_{\sigma i}\) for an arbitrary permutation \(\sigma\). At \(X,Y\) name their slots 0 for the stem, 1 for the edge of equal indices and 2 for the shifted edge. In these coordinates the three reversing identifications are \(k\mapsto q_i-k\pmod3\) at \(X_i\). The cyclic orders of the outside disks are opposite in their coordinates, while those of the inside disks agree. The [native signed-return formula](reversing-cycle-registrations-and-the-remaining-signed-words.md) applies to the four permutations \((1,K,E,P)\) of the \(12n\) flags, where \(K\) rotates each disk, \(E\) interchanges the ends of each chart edge, and \(P\) is the indicated pairing. The map is planar and connected, and \(PKP=K^{-1}\). Thus its signed circuit presentation and linear conversion to a native table apply directly.

The two pure outside rails identify all \(n\) outside generators with a common letter \(a\): their circuits between \(i\) and \(Si\) have words \(a_i a_{Si}^{-1}\). The stems form one path \(Y_i\) to \(X_i\) of word \(a^{-1}\) at every site. The positive crossing at \(X_i\) reads \(x_i\). A state \((i,k)\) moves to
\[
  (S^{-[t=2]}\sigma i,t),\qquad t=q_i-k\pmod3,
\]
with word \(x_i a^{-[t=0]}\). The words around its cycles are all remaining relators of the native group \(Q\). Reversing a whole circuit gives the inverse word. This formula keeps the sign of the visible control.

## A long odd comparison with its closing relation

For odd \(n\ge3\), take \(\sigma=S^{(n+1)/2}\) and \(q_i=2\) for every \(i\). Thus \(\sigma^2=S\). Slot 1 traces one \(\sigma\)-orbit word \(\prod_{i\text{ in }\sigma\text{-order}} x_i\). Slots 0 and 2 give the two-step equations \(x_i x_{\sigma^{-1}i}=a\) for every \(i\). If the \(x\)'s in forward \(\sigma\)-order are \(u_0,\ldots,u_{n-1}\), the closing word reads \(u_0u_1\cdots u_{n-1}\), while the comparison is \(u_j u_{j-1}=a\). Conjugation by \(a\) gives \(u_{j+2}=a u_j a^{-1}\). For odd \(n=2k+1\), closing the recursion yields \((u_0 a^k)^2=a^n\). To evaluate the **forward** closing word, write \(y=u_0a^k\). It follows that \(u_j=a^{-kj}y a^{k(j-1)}\) for every \(j\), since \(-2k\equiv1\pmod n\) and \(y\) commutes with \(a^n=y^2\). Multiplication in forward order gives
\[
 \prod_{j=0}^{n-1}u_j=(y a^{-2k})^n a^{kn}=(ya)^n(a^n)^{-(k+1)}.
\]
Indeed \(a^n=y^2\) is central. The exact group is therefore
\[
   Q_n=\langle a,y\mid y^2=a^n,\ (ya)^n=(a^n)^{k+1}\rangle .
\]
Its central quotient by \(a^n\) is the triangle group of orders \((2,n,n)\). Its abelianization is cyclic of order \(n\), so in all odd sizes it passes the binary full-rank test, although for \(n\ge5\) the group surjects onto an infinite triangle group. At \(n=3\) setting \(c=(ya)^{-1}a^3\) gives the binary triangle presentation \(y^2=a^3=c^3=yac\). A different choice on three sites gives the cyclic group \(C_3\) directly: for \(\sigma=(012)\), \((q_0,q_1,q_2)=(0,1,1)\), the circuit rows are \(x_0a^{-1}x_1x_2a^{-1},\ x_0^2x_1a^{-1}x_2,\ x_1,\ x_2\). They give \(x_0=a^2,\ x_0^2=a\), hence \(C_3\).

## The quotient for all phases

Temporarily kill \(a\) and also the single \(x\)-product on each \(\sigma\)-cycle. Call the resulting quotient \(Q'\). Let \(B(i,k)=(\sigma i,q_i-k)\) before shifting rail 2, and let \(\pi\) be its first return on the marked flags \((i,2)\), identified with their sites. Each \(\pi\)-cycle is contained in a \(\sigma\)-cycle. Then
\[
 Q'\cong\pi_1(\Sigma_g)*F_{c(\pi)-c(\sigma)},\qquad
 2g=n+1-c(\pi)-c(\pi S^{-1}).
\]
Here \(c\) counts cycles including singleton cycles. This identity also works with any number of lanes, arbitrary fibre bijections, and exactly one shifted lane. It uses that \(S\) is a full cycle.

Make a central vertex and one outer vertex for each \(\sigma\)-cycle. Give site \(j\) an edge \(h_j\) from its outer vertex to the centre. Then \(x_j=h_j^{-1}h_{\sigma j}\) gives exactly the imposed orbit-product relations, as can be seen by setting one edge per outer vertex to 1. On a segment of \(B\) between marked flags \(i,\pi i\) the word telescopes to \(h_i^{-1}h_{\pi i}\). An unmarked entire cycle telescopes to 1. Between consecutive segments one sees \(z_j=h_jh_{S^{-1}j}^{-1}\) in the order \(j\mapsto\pi S^{-1}j\). Introduce the \(z_j\) as edges with these triangular relations. The triangles form a fan from the centre over the single \(S^{-1}\)-ordered polygon with boundary edges \(z_j\). Replace the fan by that polygon, keeping all identifications of its boundary unchanged. The other polygons are the cycles of \(\pi S^{-1}\), read with opposite orientation for edge gluing. Their ordinary closed orientable surface has one vertex per \(\pi\)-cycle and the indicated genus by Euler characteristic. Each \(\sigma\)-cycle identifies its vertices to a single point. The surface is connected because the first polygon uses every edge. Identifying the indicated vertices adds precisely the stated free factors.

Thus finite \(Q\) requires \(\pi\) to be a geodesic permutation for the fixed cyclic order and \(c(\pi)=c(\sigma)\). There are at most \(\mathrm{Cat}(n)\) choices of \(\pi\). On each \(\pi\)-orbit of length \(d\), the underlying cycle of \(B\) runs around the corresponding \(\sigma\)-orbit at most three times. Start the orbit at the least named site. Its \(\pi\)-ordered sites split into at most three consecutive runs, one for each passage around \(\sigma\). Each run lists sites in their order within this rooted \(\sigma\)-cycle. Recording cuts and a three-colour shuffle recovers it. At most \((d+1)^2 3^d\) choices suffice per orbit. Multiplying, and specifying \(q\) in \(3^n\) ways, gives an exponential bound for all finite charts with this fixed exterior. This explains why the mixed phases can give finite examples even when both \(\sigma\) and \(\sigma^2\) have positive genus relative to \(S\).

The [verifier](verify_shifted_three_slot_clock.py) independently traced all physical face words through four sites and checked the binary rank of the displayed quotient on 31,266 phase-labelled permutations through five sites.
