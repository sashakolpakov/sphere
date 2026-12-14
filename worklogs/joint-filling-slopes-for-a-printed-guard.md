# Joint filling slopes for a printed guard

For a single switch, the two core meridians form a basis of the peripheral torus. In the specified print chart, the integral linking of the residual red circuit with the blue numerical bigon is multiplied by $ad/(ad-bc)$ under a joint change of meridians. Consequently, in a sphere filling the linking vanishes exactly when one end takes the other core's meridian. The statement concerns fixed curves in the common compact exterior.

## Curves and measurements

Use the eight-site chart, switch the ears starting at 0 and 12, and denote their common tip by $P$. The reference filling takes the short seam at $m$ and a transverse route through the polygon hub at $t$. Before the latter filling, flip one of the two $t,h,P$ faces. Its opposite guards are the source guard $g$ and target guard $G$. Through the successive $t,g,P$, $k,g,P$, and $u,g,P$ faces, propagate the new corner to $v$. Write $J$ for the two true $vG$ edges. Choose the hub route through the other target guard, so that $tG$ retains one true realization, and bisect it at $x$. A sufficiently small regular neighbourhood of the two filling cores misses the marked circuits.

Write $b_0$ for the other source guard. Orient $T=g,P,b_0,g$, $L=g,P,x,g$, and $D=g,x,P,b_0,g$. As oriented chains $D=T-L$. Let $M$ and $R$ be the two seams' filling cores, represented by the bigons from $m$ and $t$ to their respective cap centres. Set $h=\operatorname{lk}(M,R)$, orient the cores, and choose each positive meridian using the ambient orientation. The reference measurements have the following form, where $d_m=\operatorname{lk}(M,D)$, $j_t=\operatorname{lk}(R,J)$.

| Circuit | Link with $M$ | Link with $R$ | Link with $J$ |
| --- | --- | --- | --- |
| $T$ | $d_m$ | 0 | 0 |
| $L$ | 0 | 0 | $-h d_m j_t$ |
| $D$ | $d_m$ | 0 | $h d_m j_t$ |
| $J$ | 0 | $j_t$ | |

All three numbers $h,d_m,j_t$ have absolute value one. One way to calibrate the last sign is to divide the product of the measured $J,D$ and $M,R$ coefficients by the product of the $M,D$ and $J,R$ coefficients. This cancels each measuring circle's choice of first-edge meridian. For the two print choices these quadruples are respectively $(1,-1,1,-1)$ and $(-1,-1,-1,-1)$. Both quotients equal $+1$. The checker computes the integral coefficients from the abelianised two-component exterior, using actual edge indices for the bigons. It also cuts the true link of $G$ along the $t,g,P$ circuit and checks that the old and new $u$ stations, and the old and new $v$ stations, occur in different components. [Native checker](verify_printed_guard_joint_slopes.py)

## Change of meridians

The compact exterior of the two Hopf cores is a torus product. Transport the positive meridians $\gamma=\mu_M$, $\lambda=\mu_R$ to a common cross-section. Orient preferred longitudes along their cores. They represent $h\lambda$ at $M$ and $h\gamma$ at $R$. The input meridians for the new solid tori are
\[
a\gamma+b\lambda,\qquad c\gamma+d\lambda,\qquad \Delta=ad-bc.
\]
Gluing produces a sphere precisely when $|\Delta|=1$, by the genus-one Heegaard diagram. When $bc\ne0$, the rational surgery matrix on the original Hopf cores and its inverse are
\[
 A=h\begin{pmatrix}a/b&1\\1&d/c\end{pmatrix},\qquad
 A^{-1}=\frac h\Delta\begin{pmatrix}bd&-bc\\-bc&ac\end{pmatrix}.
\]
For disjoint exterior curves with core-linking columns $e,f$, subtract $e^{\mathsf T}A^{-1}f$ from their old linking. This follows by correcting a spanning chain in the exterior by the two rational meridian disks to cancel its punctures. If one surgery leaves its meridian fixed, the one-component formula gives the same inverse expression with the corresponding row and column zero.

For $D,J$, the columns are $(d_m,0)$ and $(0,j_t)$. The new linking is therefore
\[
 h d_m j_t\left(1+\frac{bc}{\Delta}\right)
 = h d_m j_t\frac{ad}{\Delta}.
\]
Pure $\lambda$ at $m$ and $\gamma+q\lambda$ at $t$ give zero for every integer $q$, as does the reciprocal family. With both $a,d\ne0$, an even product gives zero modulo two while the integral obstruction remains. For example $(a,b,c,d)=(1,1,1,2)$ gives linking of absolute value two. Reversing either meridian changes numerator and determinant together.

The formula applies to other charts carrying the same marked integral measurements. Constructing a short spanning disk for $D$, transporting the same proxy through subsequent writes, and bounding the total cost of the two traversals each require additional geometric information. In particular moving the proxy from $tG$ to $mG$ changes the marked curve, so the calibration must be repeated for that choice.

## Transferring a source slot to the guard

Two finite variants illustrate the dependence on the marked curves. Propagate one step further through the source face $v,g,P$, with $m,G$ opposite. Then $gP$ has degree three and admits a 3–2 move. In the eight-site chart the resulting source route at $m$ goes through $G$. Bisect the true $mG$ on the routing side, obtaining $x_m$. The residual $g,x_m,P,b_0,g$ links the $vG$ bigon once modulo two for the pure transverse filling at $m$ and the seam filling at $t$. Both choices of printed guard and all four transverse hub arms gave that value.

There is also a 2–3 move at the source $m,v,P$ face with opposite corners $G,b_0$. The source slot in the $mv$ order becomes $G$; the original $vu$ order still has its source and target $P$ stations. The red circuit now uses $g,G,b_0,g$. Its linking with the two true $vP$ spokes is odd for each of the same transverse $m$ fillings. In the reversed filling it bounds the three native faces obtained by coning its three edges to $m$. Performing the analogous shift through $tkP$ produces a second true edge $G b_0$. The two circuits using those distinct edges differ by a bigon with odd linking in both fillings.
