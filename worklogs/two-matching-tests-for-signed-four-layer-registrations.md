# Two matching tests for signed four-layer registrations

Use the [native four-layer construction](two-independent-pinned-layers-in-the-three-leaf-clock.md#four-numerical-layers). In the [normalized indices](edge-masks-on-one-face-trivalent-registrations.md) set \(S(i)=i+1,\ J_s(i)=s-i,\ \eta=J_2,\ G=J_3,\ H=J_h\). Take the first mask full. Let \(p\) be any involution commuting with \(\eta\), and let \(m\) be any submatching of \(H\). The registers cost \(320n\) tetrahedra. The phase \(h\) is any unit modulo the odd number \(n\) of sites.

Write \(U=Sp,\ b=p\eta\). The first two systems leave signed letters satisfying \(z_{pi}=z_i^{-1},\ z_{\eta i}=z_i\), pinned at the fixed points of \(p\) and \(b\). The other two systems are exactly the following alternating matching tests.

* In the union of \(p\) and \(\zeta=S^{-1}m S\), take one ordered word per alternating polygon, reading \(z_i\) in \(p\zeta\)-order along one parity of its sites.
* Put \(d=m J_{h+1}m,\ B=GU^4\). In the union of the involutions \(d,B\), take one ordered word per alternating polygon, reading the letters
  \[
                v_t=z_t^{-1}z_{Ut}^{-1}z_{U^2t}^{-1}z_{U^3t}^{-1}
  \]
  in \(dB\)-order along one parity of its sites.

A polygon may consist of two parallel matching edges. In that case its word is one letter. A path contributes the identity in either test, including the path consisting of an isolated site. The first test keeps precisely the polygons of \(p,J_{h-2}\) whose selected matching edges all survive.

To see the second test, use \(bUb=U^{-1}\) and \(Ub=S\eta=G\). For \(A=S^{-1}p\) these give \(A\eta=\eta U\), so the first two partial maps in the four-layer mixed block are \(\eta U,\eta U^2\). The third is \(C=m S m H b U^2=d b U^2\). The full return is \(F=UC=U(dB)U^{-1}\), where \(B=bU^3=GU^4\) is an involution. In a cycle of \(F\) the last letter of the block at \(i\) is \(z_{U^{-1}Fi}^{-1}\). Moving this letter to the beginning of the next block, then writing \(i=Ut\), gives exactly \(v_t\). Since \(B=bU^3\) and \(z_{bt}=z_t^{-1}\), we have \(v_{Bt}=v_t^{-1}\). When \(Bt=t\), its four letters cancel in opposite pairs.

For either test, for a pair of matchings with letters inverse across the designated signed matching, the two parity classes of an alternating polygon give inverse cyclic words. Along an alternating path, the permutation first goes along one parity of sites and returns along the other. The two lists cancel in reverse order, using the pinned letters at fixed sites of the signed matching.

## Quartic roots with prescribed comparisons

All mixed words are singletons precisely when \(U^4=W\) for \(W=Gd\). Here a singleton imposes \(v_t=1\), a word of four original letters. Comparing consecutive words gives \(z_{U^4t}=z_t\) without commuting any original generators. Thus there is a single letter on each orbit of \(E=\langle W,\eta\rangle\), with inversion across \(p\).

The root permutes these orbits through its edge involution \(p\). Indeed \(S=G\eta\), \(GWG=W^{-1}\), and \(U\) commutes with \(W\). Therefore
\[
               pWp=S^{-1}WS=\eta W^{-1}\eta,\qquad p\eta p=\eta .
\]
If every \(\langle E,p\rangle\)-orbit meets a fixed site of \(p\) or \(p\eta\), all generators vanish. For fixed masks and phase this particular sufficient condition admits at most \(\prod_O |O|\leq 2^n\) choices, with the product over the \(E\)-orbits. In fact a pair of distinct orbits exchanged by \(p\) has no such fixed site. When all orbits are preserved, the two conjugacy formulas determine \(p\) throughout each orbit from one image in it. Subfamilies of roots pairing distinct orbits can still use the original quartic words and the other matching test on their remaining generators.

The [verifier](verify_two_matching_four_layer_tests.py) compares both signed word inventories with the material four-layer formulas.
