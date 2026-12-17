# Bare state arms at arbitrary translates of a prefix tree

Use the [two-tree criterion](two-prefix-trees-in-the-lift-of-one-odd-state-cycle.md), with odd \(b=3k\), each height represented once positively and once negatively, and \(t\) its independent order-two exterior state. Consider the named positive and negative arms of the original exterior state letters at any fixed number \(s\) of centres in the native universal cover. The equality partition of all their endpoints has at most \(\exp(O_s(k))\) possibilities, for all the simultaneous tree orderings and choices of centres. The centres can be arbitrary group elements. This counts bare state arms and their cross-chart equalities. Other state-height products and diagrams may add further observations.

Put \(\delta=(b+1)/2\), and index exterior positions modulo \(b\) in \(X\). Let \(v(h)\) be the \(M\)-cycle of the dart at position \(h\), the prefix vertex immediately before that site. Write \(P_v\) for its group coordinate. A positive state \(z_j\) is named from dart \(u=Xj\) by the known numerical predecessor \(S^{-1}u\); a negative state \(z_l^{-1}\) is named from \(u=Dl\). These are the based bare-state registrations up to their fixed reference identifications: the positive state chart transports the sheet by \(P^{-1}\) on blocks and the negative one by \(D^{-1}\), where \(SP=X\). [Native address paths](two-registered-arms-on-the-private-triple-sheets.md)

Both readings have the form \(P_v^{-1}tP_w\). If \(h\) is the position of \(u\), their positive and negative vertex pairs are respectively
\[
             (v(h),v(h+\delta-1)),\qquad (v(h),v(h+\delta)).
\]
Take \(h=j+1\) or \(h=l+\delta\) in the signed normal form, using \(2\delta=1\pmod b\). At a common centre equality is precisely equality of both vertex indices by free-product normal form.

The cycles of \(M\) form a noncrossing partition of the numerical \(S\)-order and of the exterior \(X\)-order. These are the vertex visits on the contours of the two plane trees. At each vertex the two cyclic orders on its own visits are its \(M\) rotation. Encode the partition in numerical order. For each class \(v\), take its positions \(h\) in cyclic order, with both signed named arms at each one. The two targets occur at consecutive sites \(h+\delta-1,h+\delta\). Their combined list for all visits to \(v\) is cyclically ordered, with occasional consecutive repetitions. Its target partition is therefore a restriction of a noncrossing partition with possible doubling of sites. It takes \(O(k)\) bits over all the classes because their list lengths sum to \(2b\).

For centres \(g,h\), a collision satisfies
\[
            h^{-1}g=P_{v'}^{-1}t\,(P_{w'}P_w^{-1})\,tP_v.
\]
If \(g=h\), use the common one-centre identification slot for slot. If \(h^{-1}g\) is a nonidentity pure height word, necessarily \(w'=w\) and \(P_{v'}^{-1}P_v=h^{-1}g\). At most one ordered pair \((v',v)\) has that displacement: a path in the tree reading the reduced word must start with its uniquely occurring oriented first edge. Specify these two numerical vertex classes. Interleave their two target-sample lists in cyclic \(X\)-order. Two cyclic origins and a binary shuffle cost \(O(k)\) bits, including ties which can be placed consecutively. Their joint partition by target vertex is noncrossing, giving all the cross-centre comparisons.

If the middle word is nontrivial, both copies of \(t\) survive. The outside syllables specify \(v',v\) uniquely. Orient each height edge outward from the root and use its signed label as a positive generator. Each \(P_w\) is positive in this choice. Distinct nonempty prefix vertices have different final letters, because each individual height labels only one tree edge. For \(w'\ne w\) the middle word has an uncancelled, uniquely determined split into its positive part and its inverse-positive part, including empty parts. At most one endpoint class per centre participates. Specify two slot representatives or that the intersection is empty. All remaining group differences give no collisions. These data for the \(\binom{s}{2}\) pairs determine the entire record with no bound on the lengths of the shifts.
