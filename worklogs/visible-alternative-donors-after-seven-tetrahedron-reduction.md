# Visible alternative donors after seven-tetrahedron reduction

Fix an untouched black root and four named colours. Let \(A\) be the prime donor of size four in the marked replacement criterion, and select \(q\) of the other seven distinct cap-rooted simple donors of size four, where \(1\le q\le7\). Each puncture has seven tetrahedra, and a substitution adds three black/white pairs. A host is \(A\)-reduced if it has no exposed \(A\) away from its root. Write \(V\) for the radius of the series of \(A\)-reduced sphere atoms. Assume the series of all rooted sphere atoms has positive radius. Then \(0<V<0.075\). [Marked criterion](marked-seven-tetrahedron-replacements.md) · [Donors and their unique joint reduction](odd-four-edge-cuts-and-recursive-chamber-replacements.md)

**At full upper exponential rate there are asymptotically \(q\) immediately interchangeable alternative punctures on the reduced host per deleted \(A\).** More precisely, if the input has \(m\) pairs, \(\ell\) counts all \(A\)-deletions, and \(j\) counts the exposed alternatives on the resulting host, the densities concentrate at
\[
 \frac{\ell}{m}\longrightarrow\theta=\frac{2V^3}{1-V^3},
 \qquad \frac{j}{m}\longrightarrow q\theta .
\]
Here concentration means that either density differing from its specified value by any fixed positive tolerance defines a family of strictly smaller upper exponential rate. It suffices to take subsequences realizing the upper rate. Conditional on the remaining forest data, all \(q^j\) assignments of types to these \(j\) disjoint punctures occur with equal multiplicity.

## A finite counting identity before taking any radius

At **every** input size \(m\), the sum of \(j\) over all rooted atoms is exactly \(q\) times the sum of \(\ell\). The same identity holds conditional on any fixed jointly reduced core and replacement forest shape. In this statement no growth assumption is required.

Indeed joint reduction by all \(q+1\) donors represents each original input by its core and a forest over the eligible chambers, with arbitrary independent donor labels on its nodes. To fix the shape while changing labels, number each donor's seven slots by a deterministic colour traversal from its cap, using the same shore order for every donor. A uniform input on that shape assigns independent uniform labels. Visit the nodes in postorder. Select a node if each child subtree uses only \(A\), allowing an empty subtree. The selection is decided before reading the node's own label. A selected node labelled \(A\) is deleted by ordinary \(A\)-reduction, and these are exactly its \(\ell\) deletions. A selected node with any other label survives and is exposed when its children have been removed, and these are exactly the \(j\) alternative sites. For each selected node the \(q\) alternative labels have \(q\) times the combined probability of the single \(A\) label. Summing conditional expectations gives the finite identity.

There is also concentration conditional on *any* fixed joint forest shape, even if its number of selected nodes \(K=j+\ell\) is random. Use one independent sequence of uniform labels at the selected nodes and another at the other nodes. This samples the original independent labels because each selection is decided from previously read data. If \(K=k\), then \(\ell\) counts occurrences of \(A\) among the first \(k\) terms of the first sequence. Removing the condition \(K=k\) in a tail bound and summing over \(k\) gives, for \(L\ge1\) and \(\epsilon>0\),
\[
 \Pr\{K\ge L,\ |j-q\ell|\ge\epsilon K\}
 \ \le\ 2\sum_{k\ge L}\exp\!\left(-\frac{2k\epsilon^2}{(q+1)^2}\right).
\]
Here the summands are the two binomial Chernoff tails at distance \(\epsilon/(q+1)\) from the mean fraction \(1/(q+1)\). Averaging over forests preserves the bound. The radius calculation below supplies the positive density of these trials in the full-rate regime.

## Marking the alternatives which are physically exposed

Apply joint reduction by \(A\) and the \(q\) alternatives. The result is a uniquely reduced core with an ordered replacement tree at every chamber except the root. A donor is exposed exactly when its seven child slots are empty. Thus a joint forest represents an \(A\)-reduced host precisely when all its leaves with donor labels are alternatives. An internal \(A\) can occur with a nonempty child slot. This condition accounts for an \(A\) which would be exposed by subsequently erasing an alternative.

Let \(J\) count jointly reduced cores. Let \(D(t,u)\) count one slot of an \(A\)-reduced host by added pairs, with \(u\) marking exposed alternative leaves. The positive equations are
\[
 D=1+t^3\big((q+1)(D^7-1)+qu\big),\qquad
 H(t,u)=\sum_{h\ge1}[z^h]J(z)\,t^hD^{2h-1}.
\]
The term \(D^7-1\) requires a nonempty child. Put \(v=tD^2\). Solving the slot identity gives
\[
 D(1-(q+1)v^3)=1+(q(u-1)-1)t^3,\qquad
 v(1-(q+1)v^3)^2=t(1+(q(u-1)-1)t^3)^2.                 \tag{1}
\]

For \(0\le t\le0.08\), \(0.9\le u\le1.1\), and \(1\le D\le1.01\), the iteration defining \(D\) maps this interval into itself. Its derivative in \(D\) is at most \(56(0.08)^3(1.01)^6<0.031\). The positive slot branch therefore exists there and is analytic near \(V\). The map \(t\mapsto v\) increases strictly, since \(D\) has nonnegative coefficients and constant term one. At \(u=1\), the host sum gives \(\operatorname{rad}J=VD(V,1)^2\): if the argument were strictly inside or strictly beyond that radius at \(t=V\), monotonicity and continuity would give the wrong radius for \(H(t,1)\). The same reasoning for \(u\) near one gives the perturbed radius \(V(u)\) of \(H(t,u)\) by holding \(v=\operatorname{rad}J\) fixed in (1). Possible endpoint convergence is immaterial.

Logarithmic differentiation in \(u\) yields
\[
 -\frac{V'(1)}{V}=\frac{2qV^3}{1-7V^3}.                  \tag{2}
\]
Consequently this is the exposed-alternative density per pair in full-rate \(A\)-reduced hosts. For example the upper tail at density \(a\) has upper exponential rate at most \(u^{-a}/V(u)\) for \(u>1\). For \(a\) strictly above (2), the logarithmic derivative at one makes this bound strictly smaller than \(1/V\). For a density below (2), take \(u<1\) for the lower tail.

Now restore the arbitrary outer forest of deleted copies of \(A\). The previous single-donor substitution applied to \(H(\,\cdot\,,u)\) gives radius \(R(u)=V(u)(1-V(u)^3)^2\) near \(u=1\), since the seven-slot branch is subcritical there. Marks still count only the exposed alternatives in the erased host. Hence
\[
 -\frac{R'(1)}{R(1)}
 =\frac{1-7V^3}{1-V^3}\,\frac{2qV^3}{1-7V^3}
 =q\theta .
\]
Applying the same two tilts proves the assertion for \(j/m\). The separately marked single-donor calculation gives the assertion for \(\ell/m\). A union bound gives simultaneous concentration. [Outer substitution and deletion density](marked-seven-tetrahedron-replacements.md#density-on-any-family-attaining-the-full-rate)

## The exact bit budget on these sites

Fix the jointly reduced core, all internal nodes and child positions of its forest, and the locations of the \(j\) exposed alternative leaves. Substituting any one of the \(q\) alternatives at each leaf keeps the size, the sphere, the \(A\)-reduction condition and all the other specified data. Colour propagation and the untouched root distinguish all \(q^j\) graphs. Thus these sites carry exactly \(j\log_2 q\) freely writable bits in the counting sense. Recovering their original labels also costs \(j\log_2 q\) bits on the complete family. For instance with \(q=2\), prescribing \(k\) of the labels at fixed sites selects exactly a \(2^{-k}\) fraction.

The same counting obstruction covers size-preserving switches depending on the whole forest. Let \(\mathcal O\) be any set of \(A\)-reduced hosts of size \(r\), such as an orbit under allowed size-preserving PL moves. For fixed \(\ell\), each \(H\in\mathcal O\) has exactly
\[
 F(r,\ell)=\frac{2r-1}{2r-1+7\ell}\binom{2r-1+7\ell}{\ell}
\]
inputs whose \(A\)-erasure is \(H\). If an encoding of a subset of these inputs has outputs in \(\mathcal O\) and every output has at most \(2^{-k}F(r,\ell)\) preimages, summing over \(\mathcal O\) bounds the encoded fraction by \(2^{-k}\). The statement holds in each orbit and for their disjoint union. For \(k\ge c\ell\) with fixed \(c>0\), the deletion density above shows an exponential rate loss around the full-rate density. It applies in particular to independent shape interchanges and to arbitrary changes of an existing palette within a closed set of hosts at the same size. An encoding using smaller outputs or degrees of freedom outside the specified orbit would require a new inverse count.

## Could a smaller odd prime carry a replacement label?

There is no odd-prime sphere atom on three black/white pairs. Three parallel edges would give a two-edge cut around their endpoints. Two distinct doubled neighbours of one chamber give a nontrivial odd four-edge cut around those three chambers. Thus each chamber has neighbours with multiplicities \(2,1,1\), and the underlying graph is \(K_{3,3}\) with a doubled perfect matching. Name this matching the diagonal. Together the four colour permutations hit the diagonal six times. Each permutation of three letters has zero, one or three fixed points, so some colour hits all three positions. Deleting that colour leaves the simple graph \(K_{3,3}\). The corresponding vertex link would supply a cellular sphere embedding of this graph, which is impossible. At size two the doubled four-cycle does give a sphere atom. Its cap has two double neighbours and its three-chamber replacement has the separate associative ambiguity described in the [two-plus-two chamber grammar](two-two-chamber-cores-and-associative-patch-grammar.md).
