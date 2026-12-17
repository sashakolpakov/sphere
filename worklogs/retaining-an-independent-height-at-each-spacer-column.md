# Retaining an independent height at each spacer column

In the [two-bank private chart](a-local-state-comparison-for-permuted-three-column-modules.md), give each spacer its own fixed \(K\)-site. A change to its companion permutation preserves every exterior return while retaining one independent free height in each spacer column. This changes the actual group and can enlarge the image of the boundary group.

Use chronological products in this note. For \(m\) columns, write \(G_0,\ldots,G_{2m-1}\) for successive numerical spacers, before their corresponding gaps. The first \(m\) gaps contain the consecutive three-site blocks \(A_i,Q_i\); gap \(m+j\) contains \(R_{\pi^{-1}j}\). On the blocks use \(K\) as phase successor and \(M\) as the role cycle \(A_i,Q_i,R_i\) preserving phase. Set \(K(G_\ell)=G_\ell\) and \(M(G_\ell)=G_{\ell+m-1}\), reducing modulo \(2m\). If the old \(K\) advanced the spacer and the old \(M\) advanced it by \(m\), then \(M K^{-1}\) is identical in both tables. The numerical successor \(F\) and the square \(X=MK^{-1}F\) also agree. The new \(K,M\) commute, and \(K\) is noncrossing in numerical order since its only nontrivial cycles are consecutive three-site blocks. The [fifteen-square completion criterion](a-hidden-full-root-with-one-height-per-clock-cycle.md) applies. Take the odd root \(D\) on each \(X\)-cycle, with table phases \(D, A=DM^{-1}, K\) and identity.

Write \(s_j=G_{j+1}\) and \(t_j=G_{j+m+1}\), keeping both seams modulo \(2m\). For \(j=\pi i\) the exterior \(X\)-cycle is \((A_j^0,s_j,R_i^0,Q_i^0,t_j)\). Each of the two internal phases has the old \(m\) three-cycles. The following four sets of cap curves coexist for every \(\pi\).

* In phase 0 and in phase 1 use the positive triple of height bands \(A_i,Q_i,R_i\), with the ordinary band in each case taken at square 2, slot 1, at raw address shifted by \(A^{-1}\) to read the indicated height.
* At phase 2 use the single positive height band \(A_i\).
* Use the two positive spacer-height bands \(s_j,t_j\) in each column.

For the last claim one can trace only the distinguished height ports. Denote their positive and negative ends by \((u,+),(u,-)\) in the physical height index \(u\). Between consecutive such ends the two disk returns have fixed lengths in the base table. From the [literal return computation](verify_private_triple_height_ribbon.py) their transitions are
\[
 (u,+)\longmapsto (uM^{-1},-),\qquad
 (u,-)\longmapsto (uK D^2 K^{-1},+)=(u M F K^{-1},+).
\]
Here the old slot address differs from the physical height index by \(A\). Hence each positive end in a cycle of \(F K^{-1}\) is immediately followed, among the distinguished ends, by the negative end at its \(M^{-1}\)-image. On the first two phases \(F K^{-1}\) fixes each site. The triple curves turn within separate two-end disks there. Its one other cycle goes through the last phase of every real block and through every spacer in numerical order. The negative \(A_i\) end follows the positive \(Q_i\) end, so the single \(A_i\) turn stays inside its source gap. The negative end of \(G_\ell\) follows the positive \(G_{\ell+m-1}\) end. The turn from the negative end of \(G_\ell\) to the positive \(G_{\ell+m}\) thus occupies the interval of one numerical gap. The second turn uses the corresponding opposite gap. These spacer intervals have disjoint interiors and contain the singletons in the source gaps. This gives simultaneous planar turns with bounded length per gap, including at the two seams. The underlying \(D\) root has bounded orbit length and the table uses \(11m\) sites, so the sum of native cap costs is \(O(m)\).

After these caps the exact based presentation has
\[
            h_{A_i}=1,\quad h_{Q_i}=x_i,\quad h_{R_i}=x_i^{-1},\qquad
            h_{s_j}=r_j,\quad h_{t_j}=r_j^{-1}.
\]
The \(2m\) letters \(x_i,r_j\) are independent. Each internal triple and each displayed exterior five-cycle has freely trivial product in its chronological \(X\)-order. The [odd-cycle state elimination](two-prefix-trees-in-the-lift-of-one-odd-state-cycle.md) gives one independent involution per orbit and no further relation among heights. Consequently the full group is
\[
                          F_{2m} * (*_{3m} C_2).
\]

The [native checker](verify_private_singleton_spacers.py) traces all four cap sets for every permutation through size four. On \((012)(345)\) it then sews every cap, contracts a forest of zero-word bands and computes every boundary image, using its complete edge set. Based in the main component at its height loops, the folded image is exactly \(F_{12}\) on the six positive and six spacer heights. All other boundary images are trivial in this example. This last image computation is a six-column certificate. The simultaneous caps and group calculation above hold in every degree. A peripheral word still requires an embedded simultaneous filling with a charged based diagram to be used for a sphere count.
