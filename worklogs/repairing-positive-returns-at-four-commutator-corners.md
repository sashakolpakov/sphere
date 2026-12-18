# Repairing positive returns at four commutator corners

Let \(t,v\) be a connected pair of permutations with \(q=c(t)=c(v)\) on \(m\) sites. Read each \(t\)-cycle as a positive word in the names of the \(v\)-cycles, as in the [positive return theorem](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md). Write \(K=t^{-1}vtv^{-1}\). A table with trivial group gives a sphere when \(c(K)=m+2-2q\). The following operations apply also to nontriangular presentations.

## One occurrence can split a commutator cycle into four

Insert a fresh site \(z\) after \(i\) in \(t\) and after \(j\) in \(v\). This inserts the existing letter of column \(j\) at one corner of the row containing \(i\). If that letter is trivial modulo the other unchanged rows, the normal closure is preserved. More generally a set of insertions preserves it whenever their ordered products at each single modified corner are trivial modulo the unchanged rows.

Set
\[
       \alpha=K^{-1}i,\qquad \beta=vt^{-1}j,\qquad
       \gamma=vi,\qquad \delta=vj.
\]
If these four old sites are distinct, the first return of the new commutator to the old sites is \(K(\alpha\,\delta\,\gamma\,\beta)\). Indeed extend the permutations by fixing \(z\) and replace \(t,v\) by \(t(i\,z),v(j\,z)\). Their commutator, with the same convention, is exactly
\[
       K(\alpha\,z)(\beta\,z)(\gamma\,z)(\delta\,z).
\]
Deleting \(z\) from its cycle gives the claim. If \(\alpha,\beta,\gamma,\delta\) occur in this order on a single \(K\)-cycle, that cycle splits into four. The degree increases by one, so the deficit \(m+2-2q-c(K)\) decreases by two.

For simultaneous moves take disjoint four-site corner sets and distinct fresh sites. The same calculation commutes across these disjoint supports. For \(h\) moves the increase in \(c(K)\) is exactly \(3h\) if and only if the product of the \(h\) cycles \((\alpha\,\beta\,\gamma\,\delta)\) is a prefix of \(K\) in transposition length. Thus one check certifies the full repair of a deficit \(2h\). Marking and deleting the new sites recovers the original pair, at a cost at most \(2^{m+h}\) in inverse multiplicity. The transfer then uses \(30(m+h)\) tetrahedra if the repaired positive group is trivial.

## Comparing different old columns

Fix an old row corner \(i\) and old column corners \(j,k\) on different sites. Adjoin sites \(a,b,c,d\). In \(t\), insert \(a,b\) in this order after \(i\), and add the cycle \((c\,d)\). In \(v\), insert \(a\) after \(j\), \(c\) after \(k\), and add \((b\,d)\). If \(u_j,u_k\) are the old column generators, the new row sets the new column name to \(u_k^{-1}\). The old row gains \(u_j u_k^{-1}\). The reverse order of the two \(t\)-insertions gains \(u_k^{-1}u_j\). A comparison can therefore use two distinct letters whose equality follows independently of the edited row. It can also implement an intentional change to that row, with no other relations.

Put \(\beta_l=vt^{-1}l,\ \delta_l=vl\). For six distinct old corners the first return on the old sites is \(KQ\), with every new commutator cycle meeting the old sites. The two possible multipliers are
\[
 \begin{array}{c|l}
  \text{order after }i& Q\\ \hline
  a,b&(\alpha\,\beta_k\,\gamma\,\beta_j)(\delta_j\,\delta_k)\\
  b,a&(\alpha\,\delta_j\,\gamma\,\delta_k)(\beta_j\,\beta_k).
 \end{array}
\]
For a local verification use \(t'=\!t(i\,a\,b)(c\,d)\) and \(v'=\!v(j\,a)(k\,c)(b\,d)\), with \(a,b\) reversed in the second case. In the first case the successive old images before the final \(K\) are \(\beta_k,\gamma,\beta_j,\alpha\) from \(\alpha,\beta_k,\gamma,\beta_j\), and \(\delta_k,\delta_j\) from \(\delta_j,\delta_k\). In the second case \(\alpha,\delta_j,\gamma,\delta_k\) go to \(\delta_j,\gamma,\delta_k,\alpha\) and \(\beta_j,\beta_k\) exchange. This also gives the rule for disjoint simultaneous six-corner sets. Here \(m\) increases by four and \(q\) by one per comparison, so an increase of two faces preserves the numerical equality and an increase of four repairs a deficit of two.
