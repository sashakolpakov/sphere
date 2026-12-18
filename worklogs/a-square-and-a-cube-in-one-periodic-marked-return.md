# A square against a cube in periodic interval words

Take twelve-site numerical columns. The three source intervals occur as \(c\,b^8a^3\) and the targets as \(a^3b^8c\), where exponents here specify widths. They do not wrap between columns. Denote the corresponding column permutations by \(C,B,A\), acting from the left. The target-start phases are \(0,3,11\). In that order the three first-return words in traversal order are
\[
                  c,\qquad b b b a,\qquad a b b b b a b .
\]
Their target phases are respectively \(11,0,3\). Indeed the paths of phases up to the next start are \((0)\), \((3,5,7,9)\), and \((11,2,4,6,8,10,1)\). Every phase is used. The base arc group is trivial: killing \(c\) and using \(a=b^{-3}\) from the second word leaves \(b^{-1}\) from the third. Both data words together have exponent matrix of determinant of absolute value one.

Write \(e\) for forward numerical successor on the columns. Choose \(C=e^{-1}\). The two other marked transports in phase order are
\[
                     P=A B^3,\qquad Q=B A B^4 A.
\]
The marked first return is noncrossing in reverse order exactly when
\[
                  |PQ e^{-1}|+|P|+|Q|=n-1.
\]
In fact its cube on phase zero has column action \(PQC\). Composing its inverse with the inverse numerical cycle on all marks leaves the phases invariant and gives the identity, \(P^{-1}\), and \(Q^{-1}\) there. The condition is the usual equality of transposition lengths.

Set \(X=BP\). Eliminating \(A=PB^{-3}\) gives the matching constraint
\[
                           X^2=Q B^3 .
\]
Conversely any \(B\) with \((BP)^2=QB^3\) gives both prescribed transports. On choosing \(g\) equal to the marked first return, the [mother-group quotient](normal-generation-on-the-marked-orbits-of-an-interval-exchange.md) has the following exact presentation:
\[
         \left\langle b_i\ \middle|\
          b_j b_{Bj} b_{B^2j} = b_{Pj} b_{PXj}
                           \quad (j=0,\ldots,n-1)\right\rangle . \tag{1}
\]
The \(c\)-arrows die individually. The \(b^3a\) arc from \(j\) eliminates \(a_{B^3j}\) as the inverse of the left side of (1). Equivalently the \(A\) step from a site \(i\) follows three backwards \(B\) arrows and a \(P\) step with trivial word. After this replacement the \(Q\)-arc is \(B^{-3}\) followed by two \(X\) steps, each \(X\) step from \(j\) reading \(b_{Pj}\). Starting the arc at \(B^3j\) gives (1).

The second data word is nonprimitive in the free group on the two data letters. Setting \(x=ab^4\) rewrites its one-relator quotient as \(\langle x,b\mid x^2=b^3\rangle\), which maps onto \(S_3\) by a transposition and a three-cycle. Killing a primitive element of a rank-two free group would give an infinite cyclic group. The square/cube comparison therefore differs from the [two-word example with a common full clock](split-registrations-at-one-noncrossing-interval-return.md). The following estimate rules out a choice of especially plentiful cube roots.

## The case \(B^3=1\)

With marked returns prescribed, at most exponentially many permutations \(B\) with \(B^3=1\) can have trivial group (1). Indeed \(Q=X^2\). In each orbit of \(\langle B,X\rangle\) the subgroup \(\langle P,Q\rangle\) must be transitive if the group passes: use the [component potential argument](intersection-with-the-return-subgroup-in-periodic-schreier-actions.md) on the separate data words, after removing the singleton \(c\) family. The orbits of \(\langle P,Q\rangle\) are thus already known. Their two cycle families form a forest since \(P,Q,(PQ e^{-1})^{-1}\), suitably ordered, minimally factor the full \(e\) by the noncrossing equality. On each component of \(m\) names this gives \(|P|+|Q|=m-1\).

Impose additionally that each side of (1) be one. In the mod-two abelianization of this quotient, the right sides identify the letters in each \(PXP^{-1}\)-cycle and thus leave \(c(X)\) independent letters. The left sides give at most \(c(B)\) independent equations, since each \(B\)-orbit has length one or three. The original group can be trivial only if \(c(X)\le c(B)\) on this component. Now let \(o_X\) count the odd cycles of \(X\). Using
\[
                  |Q|=m-2c(X)+o_X,\qquad P=B^{-1}X
\]
gives
\[
       |P|+|B|+|X|-2(m-1)
                       = c(X)-c(B)-o_X+1 \le 1.
\]
The left side is nonnegative and even because the two permutations act transitively. It is zero. Hence \(B,X\) are rotations of a connected plane bipartite map on this component.

The unlabelled rooted rotation pairs cost at most exponentially many choices in \(m\). For each pair evaluate \(P,Q\). Since their prescribed action is transitive on this component, one dart image fixes a labelling isomorphism, giving at most \(m\) choices. Multiplying these estimates over predetermined components proves the bound. This argument allows any cycle structure for \(X^2\) and excludes the cube-root matching shortcut even when the fixed return action is nonregular. Estimating (1) when both power permutations are nontrivial requires a further argument.

The [word check](verify_square_cube_interval_returns.py) verifies the phase transports, noncrossing equality and abelianizations of both presentations for 617 systems, and compares triviality whenever either simplification eliminates all generators.
