# Switches and cyclic fibres over a fixed barbell action

Fix a numerical full cycle \(X\) and a reverse noncrossing permutation \(Z\). In the [six-edge barbell](catalan-imprimitive-sphere-lifts-of-the-proper-six-edge-barbell.md), an extension has \(T=X^{-1}Y\) and \(Z=T^{-1}XT^2\), with ordinary function products applied rightmost first. Its native group has the exact rows \(h_{Zi}=h_i h_{Ti}\).

## The difference between two extensions

Put \(T'=sT\), giving \(Y'=(XsX^{-1})Y\). Equality of the two restricted permutations is equivalent to
\[
                    X^{-1}sX=s(TsT^{-1}),\qquad
                    s=(XsX^{-1})(YsY^{-1}).
\]
Indeed \(T'^{-1}XT'^2=T^{-1}XT^2\) gives \(s^{-1}XsTs=XT\) after multiplication on the left by \(T\) and on the right by \(T^{-1}\). Conjugating the first displayed equality by \(X\) gives the second. In particular \(s\) is even. Successful filling of the new rows still uses \(sT\). The [nine-site pair](exponentially-many-sphere-extensions-of-one-barbell-action.md) gives a concrete order-three switch.

Suppose one tries an involution \(s\) with every moved arrow going between two disjoint cells. First use a numerical cycle on each cell separately, denoting their disjoint union by \(X_0\), and let the old \(Y\) preserve both cells. Assume each of the two old tables separately has zero binary first Betti number. A cross-cell involution obeying the difference equation for \(X_0,Y\) must then be the identity. The two conjugates on the right are involutions. Since their product is also an involution they commute. On the intersection of their supports both moves cross between the cells, so their product stays in the original cell. The assumption on \(s\) forces it to fix that point. On the symmetric difference their product moves the point. Consequently the support indicator \(e\) of \(s\) satisfies
\[
                     e_j=e_{X_0^{-1}j}+e_{Y^{-1}j}\pmod 2.
\]
On either cell write \(T_0=X_0^{-1}Y\) and \(Z_0=T_0^{-1}YT_0\). The assignment \(v_i=e_{T_0 i}\) obeys \(v_{Z_0 i}=v_i+v_{T_0 i}\) because \(T_0Z_0=YT_0\). Zero binary first homology forces \(v=0\) on either cell, hence \(e=0\).

When the actual full \(X\) joins those separate numerical cycles at their seams, this argument applies whenever \(XsX^{-1}=X_0sX_0^{-1}\). It suffices that \(s\) fixes every position where the successor functions differ. A switch acting at the cuts must use the true conjugate by \(X\). Within-cell moves or a switch of order greater than two also require a separate support calculation.

## Intervals whose end sites stay fixed

Partition the numerical circle into intervals, with \(Z\) preserving each interval. Suppose \(Y\) fixes both endpoints of every edge of \(X\) joining two intervals. Write \(c(i)\) for the interval of a site and give the intervals independent free letters \(p_C\). The native rows accept
\[
                           h_i=p_{c(i)}^{-1}p_{c(Yi)} .
\]
Indeed \(Ti=X^{-1}Yi\) and \(YZi=XYTi\). Unless these numerical steps cross an interval boundary, their interval names agree at both ends and the row telescopes. If \(Yi\) is a first guard, fixedness forces \(i=Yi\). The predecessor \(Ti\) is the preceding fixed last guard, giving \(Zi=i\) and height one at both sites. Conversely if \(YTi\) is a last guard then \(Ti\) is that same site and \(Yi\) is the next first guard. This covers the possible exceptions. A sphere therefore has \(c(Yi)=c(i)\) for every \(i\). In particular the two fixed end positions in each interval of the repeated nine-site construction exclude arbitrary remote transfers, including changes of site roles, while both ends of every cut stay fixed.

## A cyclic restricted action forces a normal step

Suppose \(d=bm\) and \(Y\) preserves the congruence blocks modulo \(b\). Fix its induced permutation \(Y_0\) on the \(b\) roles. If \(Z\) commutes with the shift \(U=X^b\), at most one successful extension over these roles has the specified numerical \(X,Z\). This includes a periodic restricted permutation with offsets between its material copies.

Write \(K\) for the sheet stabilizer, \(B\) for the stabilizer of its block, and \(J=B\cap L\) for \(L=\langle x,z\rangle\). In a successful extension, \(K\cap L\) normally generates \(K\), and by block descent \(J\) normally generates \(B\). [Exact stabilizer test](pulling-a-normally-generating-plane-edge-map-back-to-schreier-actions.md) · [Block descent and the count over all restricted lifts in a normal step](sharp-growth-of-the-subnormal-full-cycle-barbell-towers.md#descent-along-every-block-system)

On the base block the restricted image of \(J\) contains the \(m\)-cycle \(U\). Since \(X,Z\) commute with \(U\), it lies in the centralizer of this cycle on the block and is exactly \(\langle U\rangle\). Every element of \(K\cap L\) therefore fixes the whole block. By normal generation the same holds for \(K\). It follows that \(K\) is the kernel of the action of \(B\) on the block: this step is normal, and its image equals \(\langle U\rangle\). More generally the same argument holds whenever the restricted image of \(J\) is cyclic on this fibre.

Two successful extensions over the specified \(Y_0\) have the same subgroup \(B\) and the same \(J\). Their homomorphisms to \(\langle U\rangle\) agree on \(J\) because the restricted action is prescribed. Their pointwise difference is a homomorphism into this abelian group and vanishes on its domain's normal generators, so they agree on \(B\). In the numerical gauges along \(x^i\), the element \(x^i y x^{-Y_0(i)}\) of \(B\) recovers the lifted \(Y\)-arrow above each role \(i\), using representatives \(0,\ldots,b-1\). This proves literal uniqueness of \(Y\). The known independent binary choices at the nine-site gate allow the target role of an arrow to depend on its packet, so they can break the congruence blocks of a single packet.
