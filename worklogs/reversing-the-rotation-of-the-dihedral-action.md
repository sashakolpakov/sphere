# Binary characters when a reflection reverses the rotation

Use the [native presentation for the unrestricted three-bank action](two-plane-charts-for-unrestricted-dihedral-returns.md). Suppose \(P,L\) are perfect matchings on \(2m>0\) sites, forming \(k\) alternating polygons, including possible two-site polygons. Put
\[
 T=LP,\quad R=PLP,\quad Q=T^{-2}P,\quad A=FL,\quad B=FP=AT,\quad J=AR=BQ.
\]
Suppose \((F,P)\) and \((F,L)\) are connected at permutation Euler equality, so \(a=c(A)=c(B)\). Write \(H\) for the normalized native group.

**Reversing theorem.** If \(RAR=A^{-1}\), then \(\dim\operatorname{Hom}(H,\mathbb F_2)\ge k\) when \(J\) has a fixed site and is at least \(k-1\) otherwise. Thus two polygons prevent a pass for all their lengths, loop positions and auxiliary labels.

**Commuting version.** If \(RAR=A\), put \(b_*=\#\operatorname{Orb}(B,Q)\) and \(a_*=\#\operatorname{Orb}(A,R)\). Then
\[
 \dim\operatorname{Hom}(H,\mathbb F_2)\ge k+b_*-a_*
 -\mathbf1_{\{R\text{ fixes no }A\text{-cycle as a set}\}}. \tag{1}
\]

## The same four terms in both cases

Write \(u_i=u_{[i]_F}\), normalized to one on a root cycle, and \(w_i=u_i^{-1}u_{Pi}\). Set \(G_i=w_{T^{-2}i}w_{T^{-1}i}w_iw_{Ti}\). An equivalent presentation uses these \(u\)'s and one \(z\) per \(A\)-cycle, one \(z\) set to one, with
\[
                          G_i=z_{[Li]_A}z_{[i]_A}^{-1}. \tag{2}
\]
Indeed the [three-bank formula](two-plane-charts-for-unrestricted-dihedral-returns.md#native-word-elimination) uses \(H_i=w_iw_{Ti}\), \(C=RLR=PT^3\), \(E_i=H_{Ci}H_i^{-1}\) and reversed products around \(F'=AC=FT^4\). Direct substitution gives \(E_{Ri}=G_i,\ E_{T^{-2}i}=G_i^{-1},\ G_{Li}=G_i^{-1}\). In the commuting case \(F'=RFR\), so the relators are reversed products of \(G\) around \(F\). In the reversing case \(J=FT^2\) is an involution and \(F'=T^{-2}F^{-1}T^2\). Reversing the cycle and inverting all increments gives the same relators up to inversion and cyclic reindexing. The third Euler test \((A,C)\) holds since \(R\) conjugates this pair to \((A,L)\) or \((A^{-1},L)\). The face-potential lemma for \((A,L)\), whose face cycles are \(F\), now gives (2) with the indicated normalization.

## Constructing the characters

In each polygon choose a \(T\)-orbit \(i_j=T^j i_0\), with \(j\) modulo the half-length \(s\). The remaining sites are \(Pi_j\). Over the binary field there is one \(w_j\) per \(P\)-edge. Let \(\rho\) be the involution induced by \(R\) on the \(A\)-cycles. Its number of nonfixed pairs is \(p=a-a_*\). Take \(z\) constant on each such pair, zero on every fixed vertex. This gives \(p\) parameters when a fixed vertex can be used as root and \(p-1\) otherwise.

Put \(Z_j=z_{[i_j]_A}\). Since \(RL=T^{-2}\), (2) at \(i_j\) asks for \(w_{j-2}+w_{j-1}+w_j+w_{j+1}=Z_{j-2}+Z_j\). Impose the sufficient equations
\[
                        w_j+w_{j+1}=Z_j+c_{\cal O} \tag{3}
\]
with a separate constant for each polygon \({\cal O}\). Adding two equations two positions apart gives (2). The other half of the polygon gives the opposite directions of the same \(L\)-edges. At odd half-length, the sum determines \(c_{\cal O}\), leaving the initial \(w\) free. At even half-length the sum requires \(\sum Z_j=0\) but leaves both \(c_{\cal O}\) and the initial \(w\) free. Thus the space of pairs \((w,z)\) has dimension at least \(p+k\), less one if no fixed root exists. Each \(c_{\cal O}\) is determined by that pair.

It remains to realize the \(w\)'s by \(F\)-potentials. Euler equality for \((F,P)\) gives exactly the \(a-1\) independent face tests on the \(B\)-cycles. They pair \(w\) with the differences \(\beta_i+\beta_{Pi}\) of functions on these cycles. The tests are independent modulo constants since the dual incidence graph is connected.

For every \(\beta\) constant on \(\langle B,Q\rangle\)-orbits, its test already vanishes. Write \(\beta_j=\beta_{i_j}\). Then \(\beta_{Pi_j}=\beta_{j-2}\) because \(QP=T^{-2}\), so by (3) the test reads
\[
 \sum_{{\cal O},j} w_j(\beta_j+\beta_{j-2})
     =\sum_{{\cal O},j}\beta_j(Z_j+Z_{j+1})=0. \tag{4}
\]
For the last equality lift a single nonfixed \(A\)-pair indicator to the integer function \(\sigma\) taking \(+1,-1\) on the two cycles and zero elsewhere. Lift an orbit indicator \(\beta\) to its integer indicator. The permutation \(J=AR=BQ\) negates \(\sigma\) and preserves \(\beta\). Thus \(\sum_i\sigma_i\beta_i=0\) over the integers. On the other half of each polygon \(\sigma_{Pi_j}=-\sigma_{i_{j-1}}\) since \(R=PT\). Splitting the sum gives \(\sum_{{\cal O},j}\sigma_{i_j}(\beta_j-\beta_{j-1})=0\). Reduction modulo two and linearity prove (4).

There are \(b_*-1\) independent automatic tests, leaving at most \(a-b_*\) others. The dimension estimate proves (1) for either symmetry. Each surviving pair determines a unique normalized \(u\), by integration on the connected \(F,P\) graph. Different pairs give different \(u\), since \(u\) determines \(w\) and connectivity of \((A,L)\) determines the normalized \(z\) in (2).

In the reversing case \(J\) is an involution. Each of the two matching graphs \((J,R)\) and \((J,Q)\) has \(|\operatorname{Fix}(J)|/2\) paths. Each path carries one cycle of the product and each alternating circuit carries two. Since \(JR=A,\ JQ=B\) have equal cycle count, the graphs have equal numbers of components. Thus \(b_*=a_*\). The paths of \((J,R)\) give exactly the \(\rho\)-fixed vertices. This proves the reversing theorem.

## The orbit defect for a commuting star

When \(a=2k+1\) and precisely one \(A\)-cycle is \(\rho\)-fixed, (1) requires \(b_*=1\) on a pass. It is possible to satisfy this orbit requirement at the level of the following labels.

Use odd half-lengths \(s_i\equiv3\bmod4,\ s_i\ge11\). Let \(\rho\) fix \(o\) and exchange \(v_i,v_i'\). Prescribe plus-side labels \(a_j=[i_j]_A\) on polygon \(i\) by \(a_2=v_i,\ a_3=v_{p(i)},\ a_8=v_{q(i)}\), with all others \(o\). Take \(v_0=o,\ p(1)=q(1)=0\), and \(1\le p(i),q(i)<i\) for \(i>1\). Minus-side labels follow by \(R i_j=P i_{j+1}\). For any rotation on these classes commuting with \(R\), \(J=AR\) is transitive on the \(2h\) root sites. Here \(h=\sum_i(s_i-3)+2\) is even and \(R\) is the antipodal power of \(A\), making \(J\) its coprime \((h+1)\)st power there.

Every \(\langle J,Q\rangle\)-orbit meets the root. Otherwise a plus member must have both \(a_j,a_{j+1}\) nonroot since \(Q i_j=R i_{j+1}\). This requires \(j=2,\ p(i)>0\). The \(Q\)-step reaches a minus site on \(v_{p(i)}'\), and \(J\) then reaches a plus site on \(v_{p(i)}\). Avoiding the root would force that site to occupy position 2 of polygon \(p(i)\). Repetition strictly decreases the index. An orbit consisting only of minus sites cannot avoid the root either, since \(J\) exchanges the nonroot shores. Hence \(b_*=1\). This calculation does not supply the two simultaneous Euler equalities.

## Nonabelian words conditional on the two loop positions

Keep the preceding labels in the commuting case. Suppose both Euler equalities hold and the \(P\)-pairs based at \(i_0,i_4\) in every polygon are loops on the \(F\)-vertices. Then the normalized native group is trivial. The conclusion uses the exact order of the increments in (2).

In one polygon index \(w_j=w_{i_j}\), \(G_j=G_{i_j}\), with indices periodic. Equation (2) says
\[
 w_jw_{j+1}w_{j+2}w_{j+3}=G_{j+2}
                    =z_{\rho a_j}z_{a_{j+2}}^{-1}.
\]
The two \(P\)-loops imply \(w_0=w_4=1\). Hence \(G_2=G_3\). As \(a_0=a_1=o\), this gives \(z_{v_i}=z_{v_{p(i)}}\). Induction up the parent tree kills every unprimed label.

Set \(y_0=1,\ y_{j+1}=y_jw_j\) on integer indices and put \(h=y_s\). Then \(y_{s+j}=h y_j\) and \(y_{j+4}=y_jG_{j+2}\). Write \(s=4d+3\). Suppose the primed labels of all earlier indices are already one. In this polygon the only possibly nonidentity \(G_{j+2}\) is at \(j=2\), where it equals \(z_{v_i'}\). The stride-four path from \(0\) to \(4d+4=s+1\) uses reduced starting indices \(0,4,\ldots,4d\), missing \(2\). Thus \(1=y_{s+1}=h y_1=h\). The stride-four path from \(0\) to \(4s\) uses every residue once since \(s\) is odd. It gives \(z_{v_i'}=y_{4s}=h^4=1\). This proves the induction.

Now all \(G_j=1\), whence \(h=1\) and \(y_{j+4}=y_j\). The \(y\)'s are \(s\)-periodic as well, so all equal \(y_0=1\). All original \(w\)'s vanish on the chosen \(T\)-orbits and hence on the opposite orbits by \(w_{Pi}=w_i^{-1}\). The connected \(F,P\) graph and root normalization kill all \(u\)'s. This verifies normal generation over arbitrary groups. The [partial reflection count](recovering-dihedral-orbits-from-partial-reflections.md) bounds all realizations of these lists with the loop conditions by an exponential, even allowing arbitrary choices of the two parents. The [binary checks](verify_dihedral_orbit_recovery.py) attain the bounds of the reversing theorem.
