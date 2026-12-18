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

## The exact number of exceptional transpositions needed for a forest

For fixed \(h\) and \(p\), let \(\rho=m-c(hp)+o\) be the free rank detected above. It is also the smallest number of transpositions that can be specified separately so that every remaining transposition splits a cycle of the modified permutation. More precisely, partition \(p=p_0p_1\) into disjoint submatchings. The minimum of \(|p_0|\) over decompositions for which \(p_1\) is noncrossing within the individual cycles of \(hp_0\) equals \(\rho\). Here \(|p_0|\) counts pairs.

Choose a spanning forest of the multigraph of the cycles of \(hp\). Use its edges for \(p_1\) and its cotree edges for \(p_0\). Undoing \(p_1\) merges one cycle at each step and leaves \(hp_0\). In reverse the forest therefore splits cycles throughout. Conversely, if \(p_1\) splits cycles of \(hp_0\) throughout, undoing it merges a cycle at each step. Its edges in the multigraph of \(hp\) are a forest: any cycle would force its last used edge to have both ends in the same merged component. At least \(\rho\) edges must be left outside.

Writing \(t=|U|\), the number of named matchings with detected rank at most \(s\) is consequently at most
\[
 \sum_{j=0}^{\min(s,\lfloor t/2\rfloor)}
       \binom{t}{2j}(2j-1)!!\,3^{\,t-2j}
 \ \le\ \exp(O(t))\,t^s
 \qquad(t\ge1).
\]
Record the \(j\) exceptional pairs. The modified permutation \(hp_0\) is then known, so a ternary code on the other sites records the remaining noncrossing pairs. In particular even allowing \(s=O(t/\log t)\) independent abelian relations to be supplied afterwards only admits exponentially many matchings on this fixed template. On the period-17 family a matching with \(m\) pairs has \(\rho=m\). Specifying its pairs separately attains the minimum.

For a full \(h\), this upper estimate has the correct leading term uniformly in every even \(s\le t/2\). Choose \(2s\) active sites, fix all the others, and choose a perfect matching on the active sites whose product with their induced clock is full. For \(s>0\) the [full-cycle matching formula](factorially-many-common-involutions-preserving-full-return-clocks.md) gives
\[
                  \binom{t}{2s}\frac{(2s-1)!!}{s+1}
\]
choices. The case \(s=0\) gives the identity. Their detected free rank is exactly \(s\). Since \((2s-1)!!\ge s!\ge(s/e)^s\) and \(s\log(t/s)=O(t)\), the logarithm of the number of matchings of exact detected rank \(s\) is \(s\log t+O(t)\). In the period-17 construction the same matchings also pass both native clock tests. Set \(t=2k\) and \(s\) equal to an even integer asymptotic to \(k\log^* k/\log k\). After the at-most-\(17k\) simultaneous-conjugacy loss, their logarithmic count is \((1+o(1))k\log^* k\). Every one maps onto \(\mathbb Z^s\). Thus the iterated-logarithm gain in this family comes with a measured number of independent surviving Schreier classes.

## A nonabelian quotient when the two first-return clocks agree

Keep the fixed-point stock and give the charged \(r\)-steps the free weights \(x_u\) with \(x_{p u}=x_u^{-1}\), one independent name per pair, and \(x_u=1\) at fixed sites. The \(b\)-steps are neutral as before. Let \(F=b^{-1}r_0\) and \(G=r_0^{-1}b^2\). Suppose that \(F,G\) induce the same cyclic first-return table \(h\) on \(U\) and that \(hp\) and \(a\) are full on their respective sets. These hypotheses hold for the period-17 stock above. If \(f=hp\), set \(W\) equal to the cyclic word of the \(x_u\)'s in the order of \(f\). Then
\[
                  Q\twoheadrightarrow F_m/\langle\!\langle W\rangle\!\rangle .
\]
Indeed every \(r^2\)-step and \(E\)-step freely cancels. The \(C=Fp\) returns read \(W\) and empty words. To read \(a\), conjugate by the neutral \(b\) and follow \(b a b^{-1}=r^{-1}b^2=pG\). From a starting site \(u\in U\) it follows \(G\) to \(h u\), then moves to \(p h u\). Its weight is \(x_{hu}\), since the inverse \(r\)-step at the active site has the same weight as its forward step. Under the change of return origin \(u\mapsto hu\), this is precisely the walk \(v\mapsto hpv\) with successive weights \(x_v\). The only \(a\)-return therefore imposes \(W\) again. Every name is attained by a based path using the neutral clock \(b\).

In fact \(Q\) surjects onto the free group of rank \(\lceil m/2\rceil\). Here is a free-group argument for any cyclic word with each name occurring once in each sign. If no two pairs alternate, the word freely cancels and all names survive. Otherwise orient and rotate to write it \(x A y B x^{-1} C' y^{-1}D'\), with \(A,B,C',D'\) free of \(x,y\). Make the additional substitution \(x=C'B\). The resulting word is \(C'BA\,y\,B B^{-1}C'^{-1} C' y^{-1}D'\), conjugate to \(D'C'BA\). The generator \(y\) is free, and the remaining word still has each remaining name once in each sign before reduction. Induction gives one free generator per two deleted names, plus all names of a final nonalternating word. Thus the period-17 registrations with \(m\) transposed pairs have both the quotient \(\mathbb Z^m\) and a free quotient of rank at least \(m/2\).

[Direct signed-word check on both native clocks](verify_square_root_flow_words.py)
