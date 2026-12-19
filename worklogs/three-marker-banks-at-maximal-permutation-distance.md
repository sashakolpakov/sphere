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

For arbitrary cycle lengths, let \([u]\) denote the \(B\)-cycle through any marker \(u\). Replace the old letter on each cycle by \(g b_{[u]}\). The presentation becomes

\[
                   b_{[e_{T^{-1}i}]}=b_{[s_i]}b_{[t_i]}
                          \quad(0\le i<m),
\]

with no remaining pin: the old one eliminates \(g=b_{[s_0]}^{-1}\). In relation order write \(z_i'=e_{T^{-1} i}\) for the output marker. The two numerical wheels have respective ordinary edges \(z'_i\)--\(t_i\) and \(z'_i\)--\(s_i\); their hub spokes are \(s_i\) and \(t_i\) respectively, both in the same numerical order.

## Pure output cycles at positive density

Take \(m=2k\), with the numerical order \(T(i,0)=(i,1),\ T(i,1)=(H i,0)\) for a fixed \(k\)-cycle \(H\). Choose any \(v\le H\) and put \(R=v^{-1}Hv\). In \(R\)-order concatenate the following lists to form \(L\):

\[
 (e_{i,1},e_{i,0},s_{i,0},t_{i,0},s_{v i,1},t_{v i,1}).
\]

The matchings at the zero sites are adjacent after restricting to the appropriate two banks. Removing them leaves, in either diagram, an alternating list of \(e_{i,1}\) and the input marker of index \((vi,1)\). Pairing matching indices is noncrossing precisely at \(v\le R\), equivalent by conjugation to \(v\le H\).

The \(B\)-cycles are the \(k\) pure output singletons \(e_{i,0}\) and the \(k\) five-cycles

\[
 M_i=(e_{i,1},\ s_{H i,0},\ t_{i,1},\ s_{v i,1},\ t_{v i,0}).
\]

The relation at \((i,0)\) reads \(b_{M_{H^{-1}i}}=b_{M_{H^{-1}i}}b_{M_{v^{-1}i}}\), killing every five-cycle letter. The relations at \((i,1)\) then kill the pure output letters. The image of \(t_{i,0}\) under \(L\) reads back \(v i\). This gives \(\mathrm{Cat}_k\) distinct named passing actions, with one half of their \(B\)-cycles pure output.

## Output-only cycles of unbounded length

Keep the same two numerical sites per packet. Give their relation markers the following names:

\[
 (a_j,c_j,b_j)=(s_{j,0},z'_{j,0},t_{j,0}),\qquad
 (u_j,z_j,d_j)=(s_{j,1},z'_{j,1},t_{j,1}).
\]

Choose \(\sigma^{-1}\le H\) and let \(q=c(\sigma)\). Choose a set \(J\) such that both \(J\) and \(H^{-1}J\) meet each \(\sigma\)-cycle exactly once. On the \(z\)-sites set \(Bz_j=z_{\sigma j}\). At each packet place the following remaining cycles of \(B\):

\[
\begin{array}{c|l}
 j\notin J &(a_j,c_j,b_j,d_j),\ (u_j)\\
 j\in J &(a_j,d_j,u_j,b_j,c_j).
\end{array}
\]

There are \(2k\) cycles in total. In the group presentation the zero row of packet \(j\) reads \(K_j=K_j^2\) for its nonsingleton packet letter \(K_j\). After these letters die, each one row equates its \(z\)-cycle letter with the letter on \(u_j\). Every \(z\)-cycle has a representative in \(J\), where \(u_j\) already has trivial letter. This kills the group.

Here are the three cycle counts proving passage. Start at \(B_0\), the permutation using the two-cycle-list choice in every packet, with the same \(z\)-cycles as \(B\). Recover \(B\) by left multiplication at the roots by the disjoint factors \((c_j,d_j)(b_j,a_j,u_j)\).

* In \(B_0P_B\) the \(d\)-sites give one cycle in \(H\) order. Every other cycle traces the lists \(a_j,u_j,c_{Hj},z_{\sigma j},b_{\sigma j},a_{\sigma j}\), giving \(q\) more cycles. The triples \(b_j,a_j,u_j\) are consecutive in the indicated order, so each root three-cycle just rearranges this consecutive substring, preserving its support. The root transpositions join the common \(d\)-cycle to all \(q\) others: \(c_j\) lies in the cycle corresponding to \(H^{-1}j\). Thus \(BP_B\) is a full cycle.
* Write \(E_s=P_BP_C\). In \(B_0E_s\) every \(b_j\) is fixed, while a trace from \(a_j\) runs through \(u_j,c_{Hj},d_{Hj},z_{\sigma H j}\) to \(a_{\sigma H j}\). At a root the three-cycle turns the singleton \(b_j\) into the digon \((a_j,b_j)\), removing \(a_j\) from its previous cycle. The transposition splits off a singleton \(c_j\), because \(c_j\) still points to \(d_j\). The net gain is one cycle per root. Hence \(c(BE_s)=k+c(\sigma H)+q=2k+1\).
* Write \(E_t=P_BP_A\). In \(B_0E_t\) there are \(k\) fixed \(c_j\), \(k\) digons \((a_j,b_j)\), one common cycle on the \(d_j\), and \(q\) cycles alternating \(u_j\to z_{\sigma j}\), \(z_j\to u_j\). At a root the three-cycle replaces the digon by a fixed \(a_j\) and inserts \(b_j\) into the cycle of \(u_j\). Its transposition inserts the formerly fixed \(c_j\) into the common \(d\)-cycle. This gives \(c(BE_t)=2k+1\).

Both wheel equalities hold in the full \(BP_B\) order, as required. The cycles on the named \(z\)-sites recover \(\sigma\). The nonsingleton \(u_j\)-sites recover \(J\). Taking \(\sigma=H^{-1}\) gives one output-only cycle of length \(k\), with a choice of any one root.

More generally suppose that \(k=dq\) and all chosen cycles of \(\sigma\) have length \(d\). A simultaneous transversal always exists. The bipartite multigraph on the cycle partition \(\Pi\) and its translate \(H\Pi\) has one edge per index between its two blocks. Both sides are \(d\)-regular, so Hall's condition holds. A perfect matching gives exactly a possible \(J\). The number of named registrations in this uniform family is therefore the sum, over the noncrossing partitions into \(q\) blocks of size \(d\), of the numbers of perfect matchings of these multigraphs, counting edge multiplicity. In particular it is at least
\[
          \frac{1}{(d-1)q+1}\binom{dq}{q}.
\]
Indeed the unique prefix with a given partition reads its blocks in the ambient cyclic order. Decomposing at the block of the first index gives the ordinary generating function \(C(x)=1+xC(x)^d\) for these partitions, with \(x\) marking blocks. All named registrations give unmarked spheres with the same \(144m\) reading bound.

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
