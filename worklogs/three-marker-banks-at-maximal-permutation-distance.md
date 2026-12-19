# Three marker banks at maximal permutation distance

The [single-cycle count](one-full-cycle-and-three-fixed-permutation-distances.md) admits the following fixed choice with excess \(m-1\) on \(3m\) sites. The full native group has one telescoping equation per packet. With one marker of each type per moving cycle this gives positive triangular words, including for independently chosen cycle orientations.

Write \(T=(0\,\dots\,m-1)\) and name the sites \(s_i,e_i,t_i\). All permutations act rightmost first. Let

\[
  P_A=\prod_i(s_i\ e_i),\qquad P_C=\prod_i(e_i\ t_i),\qquad
  P_B=(T,T^{-1},T)
\]

on the three banks in the displayed order. These arise from the prescribed tree factors and joins

\[
\begin{array}{lll}
 X_A=P_A,& X_B=T_t,&X_C=\prod_i(e_i\ t_{Ti}),\\
 U_A=\prod_i(e_i\ s_{Ti}),& U_B=T_s,&U_C=P_C .
\end{array}
\]

Indeed \(X_A,X_C\) attach each \(s_i,e_i\) to the tree of \(t\)-sites. Direct multiplication gives \(P_B=X_B U_A^{-1}X_A\) and \(U_B=P_B U_C^{-1} X_C\). The relevant lengths are \(m,m-1,m\). The differences \(P_A P_C^{-1}, P_B P_C^{-1},P_B P_A^{-1}\) have respectively \(m,m+1,m+1\) cycles: the first consists of the triples \((s_i,e_i,t_i)\); the second is \(T_s X_C\) and the third is \(T_t U_A\). Thus all three pair distances are the required sums. Here \((|P_B|-|X_B|)/2=m-1\).

Vary a permutation \(B\) with exactly \(m\) cycles. Set \(L=B P_B\). The numerical tests are precisely that \(L\) is full and that both \(P_A,P_C\) are noncrossing matchings in its order. Give sites in the same \(B\)-cycle the same letter, denoting the three banks by \(x_i,z_i,y_i\). Pin \(x_0=1\). The fixed-word theorem applied to the displayed differences gives exactly the words

\[
             x_i x_{Ti}^{-1}\ z_i y_{Ti}^{-1}\ y_i z_{T^{-1}i}^{-1}=1.
\]

In particular, putting \(d_i=y_i z_{T^{-1}i}^{-1}\), the group condition says that \(d_i x_i\) is a common element \(g\). Every candidate passing this test and the numerical conditions gives an unmarked sphere at \(6m\) tetrahedra with at most \(144m\) readings at this fixed labelled input.

## Three-cycles and the two fixed-point equations

Suppose each \(B\)-cycle contains one site of each bank. Define permutations \(p,q\) by \(y_i=x_{p i}, z_i=x_{q i}\), and put \(r=q T^{-1}\). Changing generators to \(x_i=g b_i\) gives

\[
                 b_{r i}=b_i b_{p i}\qquad(0\le i<m).
\]

Indeed the common-element relation becomes \(b_{p i} b_{r i}^{-1} b_i=1\), and the pin eliminates \(g=b_0^{-1}\). This computation is independent of every triangle orientation. For example, at \(p=r\) all letters vanish for every permutation \(p\). This gives a factorial stock before the noncrossing and full-cycle tests.

There is a passing subfamily of exactly \(\mathrm{Cat}_m\) choices at maximal excess: set \(p=r\), allow any \(p\le T\), and take the positive orientation defined below. In that case \(L\) runs from \(s_i\) to \(t_{p^{-1}Ti}\), to \(e_{p^{-1}Ti}\), and then to \(s_{Ti}\); it is full. The two wheel tests below reduce to \(1,p\le T\). Distinct choices give different named cycles, hence \(S_{6m}\ge\mathrm{Cat}_m/(144m)\) within this family.

Call the orientation on triangle \(i\) positive if it reads \((s_i,t_{p^{-1}i},e_{q^{-1}i})\), and negative otherwise. In any passing chart the sign is constant on every \(\langle p,r\rangle\)-orbit. In the fixed naming put

\[
              V_0=p r^{-1},\qquad U_0=p^{-1}r p .
\]

On each orbit of sign \(\epsilon=\pm1\), define \(U=U_0^\epsilon,\ V=V_0^\epsilon\). Then **both** \(U,V\) are noncrossing prefixes of \(T\).

For the first assertion about the signs, consider \(E=P_B P_C=T_s X_C\). In the map of \(B\) with \(E^{-1}\), the \(s\)-cycle is a hub with its sites in \(T^{-1}\) order. Each triangle has one spoke and an incoming and outgoing nonhub port. The \(E\)-pairs connect \(e_j\) to \(t_{Tj}\), hence form directed circuits of the station permutation \(q T^{-1}p^{-1}=r p^{-1}=V_0^{-1}\) when followed from \(t\) to \(e\). Remove the hub rotation, keeping its sites fixed by that factor. The two boundary returns of each circuit are its two opposite cyclic traversals, with each spoke inserted into exactly one traversal according to the triangle sign. This also holds for a loop and for two parallel edges: on each side the next nonhub edge is the next circuit edge, or the previous one on the other side.

Suppose there are \(c\) circuits of which \(k\) have both signs. Then \(c-k\) returns miss the spokes, and the first return \(M\) to the spokes has \(c+k\) cycles. Restoring the full \(T\) gives

\[
       c(BE)=c-k+c(MT)\le c-k +m+1-c(M)=m+1-2k.
\]

The inequality is the transposition triangle inequality at the full cycle. The numerical conditions require \(c(BE)=c(LP_C)=m+1\). Thus \(k=0\) and \(M^{-1}\le T\). On a positive circuit \(M=qT^{-1}p^{-1}=r p^{-1}\) by following a spoke into the \(t\)-port and then through the \(e\)-port; on a negative one it is the inverse. This gives exactly the claimed prefix \(V\).

For the second chart interchange the roles of \(s,t\). Its hub is \(T_t\), and its pairs join \(e_j\) to \(s_{Tj}\). In the station names of the triangles these circuits are the cycles of \(r\); once again no circuit can carry both signs. In the hub's numerical \(t\)-names, the positive first return without the hub rotation is \(p^{-1}r^{-1}p\) (from \(t_i\) through the \(e\)-port at station \(p i\), then through the paired \(s\)-port). On a negative circuit it is the inverse. Equality therefore gives the prefix \(U\). Together the two circuit invariances give constancy of sign under \(r\) and \(p r^{-1}\).

## What the numerical registration still costs

On each positive component the definitions give \(p^2=V p U\). Relabel its triangular generators by \(p^{-1}\); the presentation is \(b_{U i}=b_i b_{p i}\). On a negative component put \(a=p^{-1}\); then \(a^2=U a V\). Reindex the old equations at \(p^{-1}i\) and invert all generators to obtain \(b_{V i}=b_i b_{a i}\). These are exactly the equations of the [pure twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md), allowing the coefficient pair to switch on negative components.

For a passing component the group generated by its two coefficients is transitive there. Indeed for a solution \(a^2=H a Q\) attach independent free symbols \(g_i\) to the \(\langle H,Q\rangle\)-orbits. The substitution \(b_i=g_i^{-1}g_{a i}\) satisfies \(b_{Qi}=b_i b_{a i}\). Triviality forces \(a\) to preserve every such orbit. It follows that the joint \(U,V\)-orbits are precisely the joint \(p,r\)-orbits. There are at most \(4^{2m}\) choices of the labelled prefixes and at most \(2^m\) choices of signs. On each resulting component the two restrictions are prefixes in the restricted order of \(T\). For each pure-square solution there is at most one recovery of \(p,r,q\) on that component with the specified sign, and these recover \(B\).

Consequently the count of all passing three-marker triangles is bounded by \(2^m4^{2m}\) times the largest product of the fixed-pair pure-square counts on the components. The additional requirement that \(B P_B\) be full still applies for lower bounds. Arbitrary \(B\)-cycles with \(m\) parts obey the first telescoping formula without a restriction on the number of markers of any one type in a part.

[Permutation, first-return, and word checks](verify_three_marker_banks.py)
