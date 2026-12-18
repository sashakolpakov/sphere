# Three quaternion return words in the six-block mother

Let \(F=F(r,u)\). On any transitive \(d\)-sheet action of \(F\), take the first returns, at all sheets, of the three words
\[
       q_0=r^2u^{-2},\qquad
       q_1=ru^{-1}r^{-1}u^{-1},\qquad
       q_2=u^{-1}rur .
\]
These permutations on the sheets may be nonidentity. For each cycle, transport its return loop to a common root and take the normal closure in the point stabilizer. There is a transitive action of the native \(K=F(t,a)\) on \(12d\) sheets whose filled stabilizer is **isomorphic** to this three-word quotient. Thus triviality proves a sphere. The additional assumption that all three permutations \(q_j\) have order dividing four is sufficient for the constructed action to factor through \(G_{4,4}=\langle t,a\mid a^4=(tat^{-1}at)^4=1\rangle\). All cycles of native \(a\) have length exactly four. [Native sphere and quartic group dictionary](two-fourth-powers-suffice-in-the-native-mother.md)

At most twelve unrooted input actions yield any one unrooted \(K\)-action in this construction. In particular, if \(M_d\) is the number of unrooted successful pairs in the order-dividing-four sector, then
\[
                 M_d\le 12\cdot24\cdot(12d)\,S_{12d}.
\]
Here \(S_k\) counts unmarked sphere triangulations and \(24k\) is the native flag-root multiplicity. This supplies a sufficient lower-bound test; estimating its successful stock requires further work. [Flag-root multiplicity](two-fourth-powers-suffice-in-the-native-mother.md)

## From the rank-seven subgroup to a free group on two shores

Use the right-coset, path-order convention of the [six-block presentation](the-compulsory-six-block-action-of-the-native-mother.md#seven-permutations-in-the-block-fibre). Write \(L\triangleleft K\) for the kernel of the regular \(S_3\) block action. It has index six, free generators \(X_i,Y_i\) for \(i\) modulo three and \(Z\), and nine native return families
\[
 X_i,\qquad B_i=U_iY_{i+2}^{-1}X_{i+2}U_{i+2},\qquad
 C_i=Y_iX_{i-1}U_{i-2}^{-1}Y_{i-2},\qquad (U_0,U_1,U_2)=(1,1,Z).
\]
Inducing a transitive \(L\)-set to \(K\) multiplies its size by six. Its nine-family filled stabilizer is precisely the native two-family filled stabilizer upstairs.

Form the quotient \(D\) of \(L\) by \(X_i^2=1\) and \(B_0=B_1=C_0=C_1=1\). Denote the three involutions \(X_0,X_1,X_2\) by \(i,j,c\), respectively. The first three word identities give \(Y_2=cZ,\ Y_0=i,\ Y_1=ci\). The fourth reduces to \(cZ^{-1}cZ=1\). Substitution leaves the presentation and two words
\[
 D=\langle i,j,c,Z\mid i^2=j^2=c^2=1,\ [c,Z]=1\rangle ,
 \qquad P=B_2=Zicj,\qquad R=C_2=cZji.
\]
Set \(r=ic,\ u=cj,\ v=Zc\), so \(i=rc,\ j=cu,\ Z=vc\). Substituting gives the split extension
\[
      D=F(r,u,v)\rtimes\langle c\rangle,\qquad
      crc=r^{-1},\quad cuc=u^{-1},\quad cvc=v,\quad c^2=1 .
\]
Put \(D^+=F(r,u,v)\). All three of \(i,j,c\) exchange its cosets, and \(P,R\) preserve each coset. On a transitive \(D^+\)-set induced to \(D\), the first returns of \(P,R\) are therefore exactly four word families on the original shore, obtained by transporting paths on the other shore by \(c\):
\[
 \begin{array}{c|cc}
        & P & R\\ \hline
     1  & v r^{-1}u & v u^{-1}r^{-1}\\
     c  & v r u^{-1} & v u r .
 \end{array}
\]

The maps used here preserve the filled stabilizer, including the relations used to form \(D\). In the induced action the three \(X_i\) have no fixed sheets, so their first returns are the squares \(X_i^2\). The four specified \(B,C\) words act identically and therefore contribute themselves as first returns. The kernel of \(L\to D\) lies in the \(L\)-stabilizer and is killed there: its normal generators conjugated by a traversal of the sheets are exactly these returns up to conjugacy inside the stabilizer. This follows also by writing an arbitrary conjugator as a stabilizer element times a sheet representative. After this quotient the point stabilizer is contained in \(D^+\). Representatives of its cosets in \(D\) lie on the two shores, giving the table above with no additional return groups.

## Elimination, fourth powers, and recovery

Given any transitive \(F(r,u)\)-set of size \(d\), pull it back to \(D^+\) by the epimorphism fixing \(r,u\) and setting \(v=u^{-1}r\). Its kernel is normally generated in \(D^+\) by \(v r^{-1}u\). This word acts identically on the chosen shore. Its single-step returns over that shore kill the entire kernel inside the point stabilizer by the same conjugator decomposition. The other three families, in the order \(cPc,R,cRc\), become
\[
       u^{-1}r^2u^{-1},\qquad
       u^{-1}ru^{-1}r^{-1},\qquad u^{-1}rur .
\]
These are cyclic conjugates of \(q_0,q_1,q_2\), respectively. Conjugating a word changes the starts and access paths of its cycles and preserves the full family of based first returns up to conjugacy. This proves the asserted stabilizer isomorphism. Imposing \(v r^{-1}u\) on the first shore leaves its opposite-shore word \(cPc\) as an active physical return.

The two inductions have degrees two and six. An \(a\)-step on the original six blocks has period two and its two-step first return is some \(X_i\), of period two throughout the induced \(D\)-action. Thus every native \(a\)-cycle has length four. The six \(w=tat^{-1}at\) returns on the blocks are \(B_i,C_i\). Four act identically, and the two others restrict on the shores to the identity and the three displayed conjugacy classes. Therefore the order of \(w\) is exactly the least common multiple of the orders of \(q_0,q_1,q_2\). This verifies the power condition even when the orders differ.

An unrooted transitive action corresponds to its conjugacy class of point stabilizers. A \(K\)-class of subgroups inside \(L\) splits into at most six \(L\)-classes since \(L\) is normal of index six. In \(D\), conjugacy splits into at most two \(D^+\)-classes for the same reason. For the two fixed quotient maps, conjugacy of full preimages implies conjugacy of their images. This proves the factor twelve in the count.

## The eight-sheet case and the extra square relations

Killing the three words in \(F\) gives \(Q_8\). The first makes \(r^2=u^2\) central, and the second makes \(rur^{-1}=u^{-1}\). Thus \(u^4=r^4=1\), and the quotient has at most the eight normal forms \(r^i u^j\) with \(0\le i<4,\ 0\le j<2\). Two basic quaternion units realize eight elements and also satisfy the third relator. Every successful stabilizer is contained in this fixed kernel, so \(8\mid d\). On the regular \(Q_8\)-set itself the stabilizer is exactly the kernel, normally generated there by the relators transported over all eight sheets. This gives a successful output of degree 96.

The undirected regular Schreier graph of \(r,u\) is \(K_{4,4}\). Name its red vertices \(A=1,B=-1,C=ru,D=-ru\) and blue vertices \(0=u,1=r,2=-u,3=-r\). Following the three words by right multiplication from each quaternion element gives the following unordered blue pairs for each red pair. A string \(ij\) denotes one pair of blue vertices.

| Red pair | Blue pairs |
|---|---|
| \(AB\) | \(01,23\) |
| \(CD\) | \(03,12\) |
| \(AC,BD\) | \(01,02,03,12,23\) |
| \(AD,BC\) | \(01,03,12,13,23\) |

These are 24 distinct quadrilateral families in a further fibre. The [two-word quaternion construction](four-returns-after-a-second-bipartition.md#an-unconstrained-two-word-specialization) has 16. Its two words occur here by choosing its variables as \(a=r,b=u\) and taking cyclic conjugates or inverses. The square table counts distinct base walks; no independence of their normal closures on a given fibre is assumed. The [symbolic check](verify_three_quaternion_returns.py) evaluates the six-block words in the semidirect product and traces this table in \(Q_8\).
