# Four returns after a second bipartition

Start with the [six return words on three permutations](two-puncture-torus-returns-in-the-four-involution-cubic-action.md). Suppose their images \(X,Y,Z\) are all involutions and their joint matching graph is bipartite as well as transitive. All three exchange the two parts and have no fixed points. On one part of size \(m\), the exact return test now uses a pair of arbitrary transitive permutations \(A,B\), together with a third free generator \(t\) whose action is the identity. Put
\[
             c=ab^{-1},\qquad d=a^{-1}b,\qquad k=cd.
\]
The four families whose first returns must normally generate the point stabilizer are
\[
                      a^2t,\qquad b^2t,\qquad kt,\qquad ct^{-1}d .
\]
Each step contains one occurrence of the identity-action generator. In particular the last two words have identical permutations, while their actual lifted words retain \(t\) at different sites and with opposite signs.

Indeed the singleton returns of \(x,y\) impose their squares. The parity kernel in \(C_2*C_2*\mathbb Z=\langle x,y,z\mid x^2=y^2=1\rangle\) is free on \(a=xz^{-1}, b=yz^{-1}, t=z^2\), by the two-coset Schreier presentation. Use the named involution \(Z\) to identify the two parts. The actions of \(a,b\) on the chosen part may be prescribed freely. Conjugation by \(z\) sends \(a,b\) to \(a^{-1}t^{-1},b^{-1}t^{-1}\), and fixes \(t\). Thus \([x,z]=ata\), whose opposite-part conjugate is an inverse up to cyclic rotation. The same calculation applies to \(b\). The two puncture words reduce to \(cz,cz^{-1}\). They exchange the parts, and their squares are \(kt,ct^{-1}d\). Each orbit meets the chosen part, giving precisely the asserted first returns. Transitivity of the four-return action is transitivity of \(A,B\).

## An involutive rotation gives a quaternion presentation

If \(A^2=1\), all conjugates of \(a^2t\) are singleton returns. Eliminate \(t=a^{-2}\) in the underlying groupoid, including the \(a^2\)-loops at the sites of two-cycles. The last two words now become
\[
     ab^{-1}a^{-1}ba^{-2},\qquad ab^{-1}ab.
\]
The first is cyclically conjugate to the inverse of the second. The full test consequently has exactly **two** free-group return families on \(A,B\):
\[
                         b^2a^{-2},\qquad ab^{-1}ab .
\]
Imposing the two words themselves presents \(Q_8\): write \(b^2=a^2\) and \(b^{-1}ab=a^{-1}\). Then \(a^4=1\), all words reduce to \(a^i b^j\) with \(0\le i<4\) and \(0\le j<2\), and the two basic quaternion units realize all eight elements.

## Exponential count for the quaternion specialization

There are at most \(C^m\) simultaneous conjugacy classes of the transitive quaternion-specialization actions having a finite stabilizer quotient, for an absolute \(C\). This holds with fixed points of \(A\) and arbitrary \(B\).

The connected Schreier graph on \(m\) sites has fundamental rank \(m+1\). Write \(c(P)\) for the number of cycles including fixed points. The available lifted relations number
\[
                 c(B^2)+c(AB^{-1}AB).
\]
Finiteness of the quotient requires at least \(m+1\) rows on abelianization. Make an orientable ribbon map on \(2m\) darts \((i,+),(i,-)\) with vertex rotations \(B,B^{-1}\) on the respective shores and edge involution \((i,+)\leftrightarrow(Ai,-)\). There are \(2c(B)\) vertices and \(m\) edges. The face step switches shores; squaring it on the plus shore gives \(AB^{-1}AB\) up to cyclic order or inversion. Thus there are \(c(AB^{-1}AB)\) faces. There are at most two connected components, because movement on the unsubscripted sites by \(A,B\) is transitive and there are two copies of each site. If \(l\) is the component count and \(g\) is their total genus, Euler gives
\[
       2l-2g=2c(B)-m+c(AB^{-1}AB).
\]
Since \(2c(B)-c(B^2)\) is the number of odd \(B\)-cycles, the row requirement gives
\[
        2g+1+\#\{\text{odd cycles of }B\}\ \le\ 2l\ \le\ 4 .
\]
In particular \(g\le1\). Oriented maps with \(m\) edges, at most two components and total genus at most one have an exponential count up to isomorphism. For instance a tree–cotree decomposition reduces a connected orientable map to a one-face map with at most two edges outside its spanning tree. Encode the plane tree, the at most four extra attachment corners, and the noncrossing chords of the remaining edges in the unique face. The first and last choices are exponential; interspersing the chord endpoints among the old corners costs at most another exponential factor.

The canonical sheet swap reverses the rotations and commutes with the edge involution. Its images of one dart per connected component determine it, giving at most \((2m)^2\) choices. Choose the plus shore of the bipartite vertex graph in each component, at most four choices. Reading the edge crossing followed by this sheet swap recovers \(A\) on the plus shore, and the plus rotation recovers \(B\). This proves the count. Exchanging \(a,b\) in the four-family proof gives the corresponding conclusion with \(B^2=1\): for example, substitute \(t=b^{-2}\) and note that the last two returns again become one inverse pair after cyclic conjugacy.

The [checker](verify_second_parity_cubic_returns.py) compares the parity reductions on native presentations, checks the eliminated quaternion words and verifies the Euler count and necessary row inequality on the involutive specializations it tests. The four-family model with both \(A^2\) and \(B^2\) moving permits additional registrations.

## An unconstrained two-word specialization

The freeness calculation used only the involutions \(X,Y\) and the common bipartition. The six-word model also allows \(Z\) to exchange the parts without being an involution. Prescribe its plus-to-minus map as the identity and its minus-to-plus map as any \(T\). Prescribe the plus-to-minus maps of \(X,Y\) as \(A,B\), their reverse maps as the inverses. Then \(a,b,t\) act on plus by \(A,B,T\), and the same four return words apply. In particular \(T=A^{-2}\) enforces the singleton elimination for **arbitrary** \(A,B\), realizing the two quaternion words without imposing an involution on \(A\). On this larger specialization the first word acts by \(B^2A^{-2}\), so its cycle count depends on both permutations. The orientation-double bound above uses the involutive assumption to replace this count by \(c(B^2)\).

If the first quaternion word acts identically, \(A^2=B^2\) is a central clock in the permutation group. Its equal-length cycles give a transitive quotient action generated by two involutions. After choosing one origin per cycle, each lift of one of the named generators is a translation between the clock cycles and has at most the common clock length choices per cycle. The two-involution quotient is an alternating path or polygon. Thus this specialization has at most exponentially many classes before the sphere test. If the second word acts identically, \(B\) reverses the cycles of \(A\). Its action on the set of these cycles is a single cyclic permutation by transitivity, and all cycles have the same length. On choosing origins the lift of \(B\) is a reversal followed by one translation on each cycle, again giving at most exponentially many classes.
