# The group when both translated matchings occur on two tracks

Let \(s(x)=x+1\) on \(k\) sites, take a perfect matching \(p\), and set \(q(x)=p(x+1)-1\). Here \(\circ\) applies its rightmost function first. Choose the second registration \(\sigma=p\circ q\). The two-track action of the three-involution mother has degree \(210k\). Its tracks implement both desired permutations. They give \(W(p;U_i)\) and \(W(q;V_i)\), where \(W\) takes one ordered product per orbit. The two tracks carry different words in the actual point stabilizer. Its quotient by the first returns of \(r,er,te\) has the presentation
\[
 \left\langle U_i,V_i,R_i\ (0\le i<k)\ \middle|\
 W(p;U_i),\ W(q;V_i),\ W(\sigma;\,U_iR_i^{-3}V_i^{-1})\right\rangle .
\]
When the two matchings form one alternating circuit, the rational first Betti number is \(2k-2\). Killing the \(R_i\) gives exactly \(F_{k-1}\). The translated permutation is realized on the recoverable factorial stock, and these calculations measure what still separates its two sets of labels. [Expanded action and native port words](verify_independent_six_port_registration.py)

For the inverse, mark the two generations of inserted darts and skip them in the rotations. The surviving negative six-port darts have the original reverse cyclic order. Undoing the two marked detaches restores the connected cubic chart. The unchanged colour-0 transition at the exterior pivot \(D_i\) lands at the middle site of physical address \(6\pi(i)+3\). Thus the decoder reads \(\pi\) before recovering the modified six-port pairing.

## Eliminating the native rows

Use the letters \(A_i,B_i,C_i\) and the one exceptional letter \(Z\) after eliminating the rows that avoid the six ports. The paired six-cycles go from port \((i,h,+)\) to \((\sigma i,h+1,-)\), indices modulo six. Each step uses this pairing and then the return arc to a port. Starting at \((i,4,+)\) one reaches \((\sigma i,4,+)\) with word \(C_i A_{\sigma i}\). Around a cycle this is a cyclic shift of the product of \(A_i C_i\).

The other forward family visits the following ports before the next positive 0:
\[
 (i,0,+),\ (\sigma i,0,-),\ (h,2,-),\
 (\sigma^{-1}h,3,+),\ (h,2,+),\ (\sigma h,0,+),
 \qquad h=i-1.
\]
The reverse families exhaust the other ports. The permutation between positive 0 visits is \(\sigma\circ s^{-1}=p\circ s^{-1}\circ p\), a full cycle. Here the exceptional dart contributes \(Z^{\pm1}\) exactly once, on the transition across the numerical origin. Eliminating \(Z\) deletes this row and its inverse. This leaves exactly \(W(\sigma;A_i C_i)\) from the native rows.

The installed tracks have words \(U_i=B_i A_i^{-1}B_i\) and \(V_i=C_i^{-1}B_i^{-1}A_i\). Put \(R_i=A_i^{-1}B_i\). The reversible substitutions are
\[
 A_i=U_iR_i^{-2},\qquad B_i=U_iR_i^{-1},\qquad C_i=R_i^{-1}V_i^{-1}.
\]
They give the asserted presentation. Over the rationals the two matching families have rank \(k\) on the separate \(U,V\) alphabets. The \(\sigma\)-rows are independent modulo them, since each has coefficient \(-3\) on its own disjoint set of \(R\)-letters. The rational rank is therefore \(2k-c(\sigma)\).

## After identifying the two old letters at each owner

Set every \(R_i=1\). On one alternating circuit of the matchings write \(x_l\) for one cycle of \(\sigma\), in forward order, and \(y_l=q(x_l)\). Then \(p(y_l)=x_{l+1}\) and \(\sigma(y_l)=y_{l-1}\). Write \(u_l=U_{x_l},v_l=V_{x_l}\). The matching rows set \(U_{y_l}=u_{l+1}^{-1}\) and \(V_{y_l}=v_l^{-1}\). The first native row is the forward product of \(u_l v_l^{-1}\). The other reads \(u_{l+1}^{-1}v_l\) in reverse order, giving the inverse of the same cyclic word. Each remaining letter occurs once in the first row, so eliminating any one leaves a free group. If there are \(a\) alternating circuits, the factors use disjoint alphabets and their free product has rank \(k-a\).

For the [imprimitive matching family](two-permutation-cycle-families-in-one-mother-action.md#one-shifted-matching-suffices-on-a-factorial-family) there is one alternating circuit and \(c(\sigma)=2\). This gives the two ranks in the statement. A further identification \(U_i=V_i\) would put the actual matching rows on one alphabet, leaving a cyclic group which one singleton would kill. The two-track construction supplies the three displayed orbit families.

## Free product normal form before imposing any further word

On an alternating circuit of length \(2h\), keep the \(R\)-letters. Put \(r_l=R_{x_l}\), \(d_l=R_{y_l}\). After using the matching rows, the two cyclic rows become
\[
 \prod_{l=0}^{h-1} u_l r_l^{-3} v_l^{-1},\qquad
 \prod_{l=0}^{h-1} u_l v_l^{-1} d_l^3 .
\]
For the second row take the inverse reading and change its cyclic starting point. Change basis to \(w_l=u_l v_l^{-1}\) and \(a_l=v_l r_l v_l^{-1}\), keeping \(v_l,d_l\). The two rows now have factors \(w_l a_l^{-3}\) and \(w_l d_l^3\). Let \(P_l=w_0\cdots w_l\). The identity
\[
     \prod_l w_l h_l = \left(\prod_l P_l h_l P_l^{-1}\right) P_{h-1}
\]
allows a simultaneous change of basis conjugating each \(a_l,d_l\) by \(P_l\). Replace \(w_{h-1}\) by \(P_{h-1}\). It occurs once in each row and can be eliminated using the first. The resulting single word is a product of cubes, one per new \(a_l,d_l\), with inversions and a reordering absorbed in their choice of names. The \(h\) letters \(v_l\) and the first \(h-1\) letters \(w_l\) are free factors.

In particular the entire filled stabilizer on the one-circuit factorial family is
\[
        F_{k-1} * \langle z_1,\ldots,z_k\mid z_1^3\cdots z_k^3=1\rangle .
\]
Its integral abelianization is \(\mathbb Z^{2k-2}\oplus C_3\). This separates the free factor from the cube relation without imposing any prospective return. [Check on the full coset permutations](verify_translated_matching_stabilizer.py)

## A finite target with the minimum possible number of added rows

In one alternating circuit take the \(u_l,v_l\) above, one representative per matching pair. Choose a distinguished owner and write \(z=R_j\). The following abstract rows give order at most nine and meet the rational rank lower bound of \(2k-2\) additional rows.

* For each \(i\ne j\) set \(R_i=z^{a_i}\), putting \(a_j=1\). Change \(\lfloor(k-1)/3\rfloor\) of the other entries from 1 to −2, so that \(1\le\sum_i a_i\le3\).
* Set every \(v_l\) and all but one \(u_l\) to prescribed powers of \(z\), using \(k-1\) rows. The exponents may be chosen in \(\{-1,0,1\}\).

The remaining \(u_l\) occurs once in each native row. Eliminate it using one row. The other row now reads \(z^{3\sum_i a_i}=1\), since the exponent sums of the \(u,v\) terms of the two forward rows agree and their cube terms have opposite signs. This is the sole remaining relation, so the order is exact. The prescribed words have bounded length in \(U,V,R\), and hence in \(A,B,C\). Realizing their normal closure as first returns within \(o(k\log k)\) extra cosets, with exponential reading cost, on the factorial family would suffice. [Finite-group transfer](small-finite-groups-sphere-transfer.md)
