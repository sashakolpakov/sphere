# An abelian quotient for permutation square-root registrations

Use left-composed sheet permutations. In the [two-word stabilizer test](the-triangular-stabilizer-of-two-schreier-clock-words.md), let \(b\) be the full cycle, \(C=byb^{-1}\), \(E=a^{-1}C\), and \(r=bC\). Then
\[
          r^2=b^3E,\qquad C=b^{-1}r,\qquad a=CE^{-1}.
\]
These are also identities of words in the free clock group when \(y=ba^{-1}\). Conversely \(a=b^{-1}r^{-1}b^3\), so \(b,r\) form a free basis. The filled stabilizer \(Q\) imposes the based first returns of \(a,C,E\). Indeed the native words in the clock construction are conjugate up to inversion to \(C\) and \(E\), and it already fills the full \(a\)-return. Suppose throughout that \(a\) is a full cycle.

**Matching fixed points of \(b^3E\).** Fix \(b,E\). Let \(U\) be a set of fixed points of \(b^3E\). Fix the square root on its invariant complement and let the square root vary by an arbitrary involution \(p\) on \(U\). Set \(r_0=r\) on the complement and \(r_0=1\) on \(U\). Write \(h\) for the first-return permutation of \(b^{-1}r_0\) on \(U\), \(m\) for the number of transpositions of \(p\), and \(o\) for the number of orbits of \(\langle h,p\rangle\) on \(U\). Then
\[
                   Q\twoheadrightarrow
                \mathbb Z^{\,m-c(hp)+o}.
\]
Hence every success has \(c(hp)=c(h)+m\). In particular there are at most \(3^{|U|}\) choices for \(p\) over the fixed data, with fixed points of \(p\) allowed.

To prove the quotient, use additive Schreier edge weights in \(\mathbb Z^m\). Give all \(b\)-steps weight zero. Give the \(r\)-step at the two ends of transposition \(j\) the two weights \(e_j,-e_j\), choosing either orientation. Use zero on all other \(r\)-steps. Each \(r^2\)-step, hence each \(E\)-step, now has weight zero. A \(C\)-step out of \(i\) has the weight of the \(r\)-step there. The full \(a\)-return has weight zero, since \(a=CE^{-1}\) and it uses every \(C\)-step once. The map from the based stabilizer onto \(\mathbb Z^m\) before filling is surjective: reach the tail of a charged edge and return from its head using only powers of the full clock \(b\).

Only \(C\)-returns remain. Its first-return permutation on \(U\) is \(hp\), since \(p\) acts only on \(U\). Form a multigraph with vertices the cycles of \(hp\) and one oriented edge for each pair of \(p\), incident with the cycles containing its endpoints. The \(C\)-return weights are exactly its signed incidence rows. Loops have zero column and cycles avoiding \(U\) give zero rows. Its components are the orbits of \(\langle hp,p\rangle=\langle h,p\rangle\), fixed isolated sites included. The quotient by the rows is free of the stated rank, by eliminating the edges of a spanning forest.

If that rank is zero, the multigraph is a forest. Multiply \(hp\) on the right successively by the transpositions of \(p\). Each joins distinct current cycles: their initial vertices lie in different components of the already used subforest. Thus \(c(h)=c(hp)-m\). In reverse, each transposition splits one cycle of \(h\) or of the preceding partial product. No chord can join two original cycles. Within any original cycle, an alternating pair of chords would put the second chord's ends in distinct cycles after the first split. The chords therefore give a noncrossing partial matching independently in each \(h\)-cycle. In the order of that cycle, specify left endpoint, right endpoint or unmatched site at each position. This gives the \(3^{|U|}\) bound. When \(hp\) is a full cycle the incidence graph is a single vertex, so the entire \(\mathbb Z^m\) survives. The [period-17 square root](factorial-registrations-passing-both-nonlinear-cycle-tests.md) illustrates the difference between counting full clocks and counting trivial stabilizers.

**Pairing cycles of any common length.** More generally take any stock of disjoint pairs of cycles of \(b^3E\) interchanged by \(r\). Give the \(r\)-steps on one cycle of pair \(j\) weight \(e_j\), those on its mate weight \(-e_j\), and all other steps zero. Again \(r^2,E\) are neutral. For each \(C\)-cycle record, in column \(j\), the number of its visits to the first cycle of pair \(j\) minus its visits to the second. If \(V\) is this matrix of visit counts and there are \(m\) pairs, the same argument gives
\[
                         Q\twoheadrightarrow
               \mathbb Z^m/\langle\text{rows of }V\rangle.
\]
Thus a successful registration requires that the rows generate the full integral lattice. In particular at least \(m+1\) cycles of \(C\) must meet the paired stock if \(m>0\), since the sum of their vectors vanishes. For longer cycles, separate visits to the same cycle can enter different rows, so the forest argument for singletons does not carry over.
