# Simultaneous height caps on the split exterior

Take any of the \(2m!/(m+2)\) one-face orders of the [split exterior clock](the-split-exterior-clock-and-its-surface-word.md), with \(m\) even. Write \(k=4m+1\), \(u_i=2i,\ v_i=2i+1\), and let \(\alpha\) interchange the two banks of \(m\) indices according to the chosen bijection. Write \(\sigma(v_i)=v_{\alpha(i)}\) and let \(\theta\) transpose \(v_i,u_{i+1}\) for \(0\le i<m\). In the native boundary already carrying the private product and singleton caps, \(3m\) additional mutually disjoint caps of total size \(O(m)\) give precisely
\[
 x_{u_i}=1\quad(0\le i<2m),\qquad
 x_{v_{\alpha(i)}}=x_{v_i}^{-1}\quad(0\le i<m).
\]
The exact filled group is
\[
 F_1 * \left(\mathop{*}_{2k+m} C_2\right)*\pi_1(N_{m+1}).
\]

## Position of the four feet

Keep the height bands \(e_j\) from \(S_j\) to \(B_{\sigma(j)}\) and the private zero bypass from \(f_j\) to \(g_j\). The latter goes across two genuine bands with mutually inverse voltages at the indicated framings. Its middle turn is private to \(j\). On the common disk, in decreasing numerical order of \(j\), the retained feet occur cyclically as
\[
                        B_j,\ f_j,\ S_j,\ g_{\theta(j)} .
\]
This is the [symbolic 17-slot return and three private 31-slot sectors](the-packet-orders-of-the-two-list-height-caps.md). In the reversed numerical walk, the \(R\) slot gives \(B_j\). At the numerical \(Q_j\) slot attach the first sector at its old neutral band and the second sector at port 26 of the first. The bypass foot at port 23 of the second sector precedes the selected source at its port 28. The unexpanded large-disk slot of \(R_{\theta(j)}\) occurs at numerical \(A_{\theta(j)}\) and gives the other bypass foot. The third private sector contains the turn between the opposite ends of the two bypass bands. Only the order at these feet is used. For illustration reparameterize the circle to put \(B_j=-68j\), \(f_j=B_j+23\), \(S_j=B_j+28\), and \(g_{\theta(j)}=B_j+51\), modulo \(68k\).

## The turns

In the pair \(e=u_i,\ o=v_i\), take \(B_o\) as coordinate zero. Then \(B_e=68,\ S_o=28,\ S_e=96\).

* If \(i<m\), the bypass \(f_o,g_o\) goes from \(23\) to \(-17\). The source arc runs from \(28\) to \(23\), takes the bypass, and goes from \(-17\) to \(96\). The target arc runs directly from \(0\) to \(68\).
* If \(m\le i<2m\), the bypass goes from \(23\) to \(51\). The source arc runs directly from \(28\) to \(96\). The target arc runs from \(0\) to \(23\), takes the bypass, and goes from \(51\) to \(68\).

In each case the turns on the common disk are nested or disjoint, and all lie in the window \([-17,96]\). Consecutive windows are shifted by \(136\). Add a second lane to \(e_{u_i}\) and join its target \(68\) directly to its source \(96\). At \(68\), in positive order, the main lane precedes the unit lane. At \(96\), the unit lane precedes the main lane. This is the reverse ordering required at the two ends of one orientable band. The unit turns fit on these sides without any alternation. Every turn traverses a bounded number of old sectors. The sector subdivisions in different windows have bounded overlap.

Each coupled pair \(i,\alpha(i)\) thus gives a four-band curve, with the two intervening bypasses having empty word. Starting with \(e_{u_i}\), its word is
\[
 x_{u_i}x_{v_{\alpha(i)}}^{-1}x_{u_{\alpha(i)}}x_{v_i}^{-1}.
\]
The even units impose the displayed inverse equations. In the [exterior surface relator](the-split-exterior-clock-and-its-surface-word.md), each \(q_i=x_{v_i}^{-1}x_{u_{i+1}}\) consequently becomes \(x_{v_i}^{-1}\). These \(m\) remaining odd heights give the full set of surface generators prior to adjoining the exterior square root. The last unused height gives \(F_1\). The other \(2k+m\) independent involutions are unaffected by these height words. The count concerns possible input orders with all these native caps. Distinguishing them as unmarked spheres still requires a recoverable pairing.

The [cap check](verify_split_exterior_height_caps.py) follows the common disk and the \(k\) private turns, doubles the even lanes with the indicated orientation, and checks every simultaneous cap for all orders through \(m=7\).
