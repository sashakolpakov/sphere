# A nine-sheet lift with two unknown permutations

For fixed permutations \(P,Q,R,S\) on \(f\) letters, consider the simultaneous equations
\[
       k^3=Q k^2 P,\qquad
       w^2=S w\, k^3 R k^{-2} R^{-1}k^{-3}.                         \tag{1}
\]
Call an ordinary solution rigid if, in every wreath product \(K\wr S_f\), it has only the voltage-free lift when the four coefficients retain their voltage-free lifts. Suppose the coefficients act transitively and
\[
          |Q|+|P R|+|Q P^{-1}|+|R|+2|S|=2f-2,                      \tag{2}
\]
where \(|A|=f-c(A)\). Each rigid solution gives a sphere action of the [three-block mother](a-twisted-square-in-the-three-block-mother-action.md) with \(54f\) tetrahedra. At fixed coefficients each unmarked sphere has at most \(1296f\) readings. For \(R=S=1\), the second equation determines \(w\) uniquely as a word in \(k\). The first equation then gives an independent sufficient test at the same cost for *any* connected planar pair \(P,Q\).

## The nine-sheet base

Give the images of \(0,\ldots,8\) in order:
\[
 \begin{aligned}
  y&=(2,7,8,1,5,4,0,3,6),\\
  z&=(6,4,5,1,7,8,0,3,2),\\
  d&=(8,1,7,2,3,6,5,0,4).
 \end{aligned}
\]
Direct substitution gives \(d^2=ydz\). The pair \(y,z\) is transitive and \(c(y)+c(z)+c(y^{-1}z)=3+3+5=11\). Every base row \(i,di,zi\) satisfies \(zi\notin\{i,di\}\).

For a lift \(D(i,j)=(di,X_i^{-1}j)\) use the same inverse-voltage convention for the other two lifts. All their voltages are trivial except for \(P,R\) on the \(z\)-arrows at 5 and 8 and \(Q,S\) on the \(y\)-arrows at 4 and 7. Thus the ordinary voltage equation in row \(i\) is \(X_i X_{di}=X_{zi}\), with coefficients on the right side only in rows 5 and 8:
\[
                 X_5X_6=P X_8 Q,\qquad X_8 X_4=R X_2 S.
\]
Take \(a=X_1,\ v=X_2,\ k=v a v^{-1}\). In rows \(1,3,4,2,7,6,0\), respectively, solve
\[
 X_4=a^2,\quad X_3=a v^{-1},\quad X_7=a^3v^{-1},\quad
 X_5=k^3,\quad X_0=k^{-2},\quad X_6=k^{-5},\quad X_8=k^{-3}.
\]
The two remaining equations are \(k^{-2}=P k^{-3}Q\) and \(k^{-3}v^{-1}k^2v=R v S\). The first is the cube equation in (1). In the second put \(w=v^{-1}R^{-1}k^{-3}\). This gives its displayed square equation. All substitutions are reversible in any group. In particular \(v^{-1}=w k^3 R\), \(a=v^{-1}kv\). With trivial coefficients the only solution is the identity, including over nonabelian groups, so the base passes.

The supported \(z\)-arrows lie on the same base \(z\)-cycle, and the supported \(y\)-arrows lie on two separate \(y\)-cycles. In \(y^{-1}z\) the \(P,Q\) occurrences lie in the cycle with sites \(\{1,2,4,5\}\). The \(R\) occurrence lies in \(\{0,8\}\) and the \(S\) occurrence in \(\{7\}\). Each base cycle of total voltage \(A\) lifts to \(c(A)\) cycles. Thus the left side of (2) is precisely the total loss from \(f\) copies of the base cycle counts. Connectivity follows because deleting the four supported arrows leaves a connected undirected base graph. Euler's formula gives (2) as the exact planarity test. Fix a common full clock for the lifted \(Y,Z\), which exists by the [planar common-clock lemma](realizing-selected-permutation-cycles-in-the-six-word-action.md).

A further lift of \(D\) to \(K\) over the \(9f\) letters is equivalently a lift of each \(X_i\) to \(K\wr S_f\) above its fixed permutation. The same substitutions give (1) there. The filled group is trivial exactly at the rigid solutions, by the universal lifting test in the three-block construction. The numbered \(D\) recovers \(a,v\), hence \(k,w\). The fixed-clock reading bound is \(144\cdot9f\).

## An observable distinction between roots and rigid roots

Let \(f=2m\), \(P=Q=J\) a perfect matching, and \(R=1\). Take \(S\) to cycle one representative of each pair and fix its partner. Condition (2) holds. In every group with \(J^2=1\) the cube equation is equivalent to
\[
                         k^5=1,\qquad JkJ=k^{-1}.
\]
Indeed writing \(c=JkJ\) gives \(k^3=c^2,\ c^3=k^2\), hence \(k^9=c^6=k^4\). The square equation remains \(w^2=S w k^{-2}\). If \(5\) divides \(m\), the first equation alone has at least
\[
                        \frac{m!}{5^{m/5}(m/5)!}
\]
named solutions on this same fixed coefficient table. On the representatives take any permutation consisting entirely of 5-cycles, and use its inverse on the partners. This count is before the square and rigidity tests. The general four-coefficient criterion (1) retains both of those tests.

In fact this particular three-coefficient specialization has **no rigid completions**. Work in the abstract group
\[
 G=\langle j,k,w\mid j^2=k^5=1,\ jkj=k^{-1}\rangle.
\]
Writing \(b=w k^2\) identifies \(G=D_5*\langle b\rangle\), with \(D_5\) of order ten. The coefficient \(s=w^2k^2w^{-1}=wbw^{-1}\) is conjugate to \(b\), and \(H=\langle j,s\rangle=C_2*\mathbb Z\) as seen by sending \(k\) to one. In the prescribed index action \(H\) is transitive. Its graph on \(j\)- and \(s\)-cycles is a tree, with \(2m\) edges and \(m+(m+1)\) vertices. Its point stabilizer \(H_0\) is therefore generated by conjugates of powers of \(s\) stabilizing sites, since \(j\) has no fixed sites.

Let \(G_0\) be the stabilizer at the same point. Rigidity requires \(G_0\) to be normally generated by \(H_0\). Indeed the quotient by its normal closure assigns group differences to the coset arrows using transports from the transitive coefficient subgroup \(H\). All \(H\)-arrows have trivial voltage and every stabilizer element appears as a loop voltage. Filling *all* stabilizers of the conjugates of \(\langle b\rangle\) in \(G_0\) already kills \(H_0\). The free-product subgroup theorem leaves the \(D_5\) point stabilizers as free factors and a free group of rank \(2m-o_{D_5}-c(b)+1\), read from the orbit incidence graph for the two free factors. If any \(D_5\) point stabilizer is nontrivial this quotient survives. Otherwise all its orbits have size ten, \(o_{D_5}=m/5\), while \(c(b)=c(s)=m+1\). The remaining free rank is \(4m/5>0\). Thus the plentiful pentagon roots from this specialization do not contribute to the lower bound.
