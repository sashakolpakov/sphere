# A cyclic quotient for the clock-sensitive pentagon letters

A choice of clock makes one half of the role-2 letters sufficient to reduce every regular pentagon root to the same group of order five. This is a statement about the quotient obtained by adjoining unit relators. Its realization by first returns of the flag mother is an additional condition.

Take \(m=5g\), with signs \(+,-\) on each of the \(m\) names. In the [nine-sheet action](a-nine-sheet-cube-and-square-lift-in-the-ternary-action.md) let \(P=Q=J\) exchange corresponding signs, \(S=1\), and set \(R=L_+J\), where \(L_+\) acts by the full numerical clock on the positive names alone. Thus
\[
         R(+i)=-i,\qquad R(-i)=+Li,\qquad JR=L_-.
\]
Here \(R\) is a single cycle on all \(2m\) sheets and \(JR\) has length \(m-1\) in transpositions. The coefficient table is transitive and satisfies the planar width equality. Choose an arbitrary permutation \(\pi\) consisting of \(g\) five-cycles and take \(k=(\pi,\pi^{-1})\) on the two signs. The cube then holds, and the square determines its other root \(w\) uniquely since \(S=1\). This retains the full family of \(m!/(5^g g!)\) ordinary solutions of the [pentagon construction](factorially-many-complete-cube-roots-with-a-free-return-group.md).

Write \(v=X_2\) for the role-2 transport in the nine-sheet substitution. In every group-valued lift, including those on a nonabelian coefficient group, we have
\[
 \widetilde k^5=1,\qquad J\widetilde k J=\widetilde k^{-1},\qquad
 \widetilde v^{-1}=\widetilde k^3 R\widetilde k^{-2}
                  = J\widetilde k^2 L_- \widetilde k^{-2}.
\]
On positive names the last expression is voltage-free. On negative names its ordinary transport sends \(-i\) to \(+ti\), where
\[
                        t=\pi^{-2}L\pi^2.
\]
Adjoin to the native presentation all unit relators for the role-2 letters at the negative origins. The native letters are the voltages of \(\widetilde v^{-1}\). Keep every old relator. The result is \(C_5\) for every \(\pi\).

Indeed, writing \(a=\widetilde k^2|_-\), triviality of the added voltages is equivalent to \(aL a^{-1}\) being the voltage-free lift of \(t\). Write the weight on the arrow of \(a\) from \(i\) as \(h_i\). The equation \(aL=t a\) gives \(h_{Li}=h_i\). Thus all \(h_i\) are the same element \(h\), by numerical transitivity. The relation \(a^5=1\) says \(h^5=1\). Conversely for every such \(h\) this assigns \(a\) uniquely above \(\pi^{-2}\). On the negative names recover \(\widetilde k=a^3\), and on the positive names recover \(\widetilde k\) by the \(J\)-relation. The substitution determines every remaining letter. This characterizes the representing group over every \(K\), proving the claim. A single further unit for a role-8 letter at a negative name gives the trivial group, since \(X_8=\widetilde k^{-3}=\widetilde k^2\). Direct simplification of the augmented native group gave one generator of order five for \(m=5,10,15,25\).

The [singleton-mate comparison](identifying-letters-by-the-cube-of-a-mother-generator.md) with the old coefficient chart cannot adjoin these negative units. Its common-prefix condition requires the old darts \(i,Ci\) on the same cycle of \(W=Y^{-1}Z\), where \(C=Y^{-1}D\). For completeness, inserting a leg on a fixed extra sheet first attaches it to an old vertex of one colour and then at the prescribed vertex of the other. If the two old corners lie in different old faces, joining them decreases the face count, raising the genus. At role 2 on sheet \(s\), the dart \(C(2,s)\) is \((1,v^{-1}s)\). The old four-dart face through \((2,s)\) meets role 1 exactly at \((1,Js)\), since \(W\) carries \((1,Js)\) first to \((5,Js)\) and then to \((2,s)\). A negative name would therefore need \(ti=i\). The full cycle \(t\) fixes no name. The positive units, whose corners do agree, already hold. This leaves a precise realization problem for the nonlinear relation \(aL=ta\): the cyclic quotient alone does not supply a mother action with that filled stabilizer.
