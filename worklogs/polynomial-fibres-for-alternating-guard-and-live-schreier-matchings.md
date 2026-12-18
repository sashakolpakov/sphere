# Polynomial fibres for alternating guard and live matchings

In the [offset packet action](offset-packet-returns-in-the-two-generator-mother.md), arrange \(2h\) addresses in cyclic order \(B_0,A_0,B_1,A_1,\ldots,B_{h-1},A_{h-1}\), with \(h\) even. Let \(K\) cycle the guard sites \(B_i\) in numerical order and fix the live sites \(A_i\). Let \(p\) restrict to any noncrossing perfect matching \(u\) on the guards and any perfect matching \(\phi\) on the live sites. **For each fixed guard matching, at most \(O(h^{589})\) live matchings can pass.** The exponent here is an explicit coarse constant. In particular this entire family has exponential inventory after allowing the guard matching to vary.

## Two circuit systems before the end modification

Write \(s=(0\,1\,\ldots\,h-1)\) and \(t=u s\). The old positive returns \(W(pK)\) kill every guard letter. On the guards these are the face words of the one-vertex rotation \(s\) with matching \(u\). Noncrossing makes the dual graph a tree and the face words eliminate its edge letters from the leaves. The same rotation count gives \(c(t)=h/2+1\); in particular the rotation \(t\) with edge pairing \(u\) is a tree. The live letters \(X_i\) have just the identifications \(X_{\phi i}=X_i^{-1}\) at this stage, so their free rank is \(h/2\).

Temporarily use the two unswitched \(F\) rotations in the packet formula and include its missing \(G\)-pair. The central \(F\)-cycle is the given alternating numerical order, and the other rotations are the pairs \(\{A_i,B_{i+1}\}\) on the second copy. Traversing such a bivalent vertex connects central \(A_{\phi ti}\) to central \(B_{t\phi i}\) and reads \(X_{ti}^{-1}X_i\) in that direction. Indeed \(q=p S p\), where \(S\) is the clock on the \(2h\) addresses, sends \(B_{i+1}\) to \(A_{\phi ti}\) and \(A_i\) to \(B_{t\phi i}\). The two guard endpoints carry the identity, while \(X_{\phi ti}=X_{ti}^{-1}\). The effective chords are \(A_j\leftrightarrow B_{dj}\) with
\[
                          d=t\phi t^{-1}\phi.
\]
Taking the previous central port after each traversal gives one family of circuits of \(d^{-1}\) and one of \(s^{-1}d\). The latter runs from \(A_j\) across its chord to \(B_{dj}\) and then to \(A_{s^{-1}dj}\). Relabel it by \(x=\phi j\). Its circuit permutation and letter become
\[
 e t^{-1},\qquad X_x^{-1}X_{t^{-1}x},\qquad
 e=\phi t^{-1}u t\phi.
\]
Since \(t^{-1}x=e x_{\rm next}\), the word is cyclically the product of \(X_{ex}X_x^{-1}\) at its successive darts \(x\). Opposite directions of an \(e\)-edge now have inverse labels. The words are the ordinary face boundaries of the rotation map with vertices the cycles of \(t^{-1}\) and edge involution \(e\), evaluated in these labels.

Let \(c\) be the number of components of this map and \(g\) the sum of their genera. Its \(h/2+1\) vertices and \(h/2\) edges give \(2c-1-2g\) faces. In each component their binary boundary sum is zero, also after evaluating the edge labels. The second circuit family therefore gives rank at most \(c-1-2g\). The first gives rank at most \(c(d)\).

Restoring the actual wrap takes exactly two changes, interchanging two \(F\)-targets and deleting one \(G\)-pair. At each change the return circuit permutation is multiplied on one side by a transposition. All unaffected circuits have the same letters. At most two new circuits can enter the binary relation span, even when the two changed positions have nontrivial labels. Thus the true rank gain over the uncut system is at most four.

## The number of components and the inverse reading

Let \(c_1\) be the number of components of the map \((t,\phi)\). In the uncut chart send each \(X_i\) to the binary basis element of its component. This respects the live matching and kills every chord label \(X_{ti}^{-1}X_i\). The preceding rank comparison implies \(c_1\le4\) at success.

There are \(h/2+1\) vertices and \(h/2\) edges also in \((t,\phi)\). While it is disconnected, choose a nonbridge in one cyclic component and any edge of another component; every vertex is incident with a dart. Replace these two pairs by cross pairs joining their ends across components. This merges the components even if the second edge was a bridge, and there is always a cyclic component before the last merge because the total cycle rank is \(c_1-1\). At most three switches thus give a matching \(\phi'\) for which \((t,\phi')\) is a tree.

For a tree, \(d'=t\phi't^{-1}\phi'\) has two cycles. Bipartition its vertices. At one class of vertices keep the rotation \(t\), at the other use \(t^{-1}\). Every system of rotations of a tree has a single face. The square of its contour permutation agrees with \(d'\) on the darts of the first class. Reverse the choice of the class to obtain the same result on the other darts. Each class is one cycle. The three switches change at most twelve values of \(\phi\), so at most twenty-four values of \(d\) differ from those of \(d'\). This gives \(c(d)\le26\).

Triviality of the true return quotient now forces
\[
          h/2\le 4+c(d)+c-1-2g\le29+c.
\]
Writing \(v=h/2+1\) gives \(v-c\le30\). Hence at most sixty \(t\)-vertices are in components of \((t^{-1},e)\) with more than one vertex. Single-vertex components have even degree since all their darts are paired there. In particular the tree \((t,u)\) has at most sixty leaves. Its sum of \(\deg-2\) over vertices of degree at least three is the number of leaves minus two, hence at most fifty-eight. There are at most 118 vertices in the union of the nonsingleton components and the vertices of degree different from two. Their total number of darts is at most \(2\cdot118+58=294\). On every other vertex \(e\) pairs the two darts of that vertex, so \(e=t\) there.

For fixed \(u\) the rotation \(t\) is known. Choosing at most 294 exceptional darts and permuting their images gives \(O(h^{294})\) possibilities for \(e\). Put \(a=t^{-1}ut\). The pair \((t,a)\) is connected, since \(\langle t,a\rangle=\langle t,u\rangle\). Replacing the action of \(t\) at at most 294 darts leaves at most 295 components in \((e,a)\). The involution \(\phi\) exchanges the two named involutions \(e,a\). The image of one dart determines its values by propagation on a whole component, so there are at most \(h^{295}\) readings. This proves the claimed bound. There are at most \(4^{h/2}\) noncrossing guard choices.

The [signed verifier](verify_guarded_star_prefix_tours.py) checks both uncut circuit systems against the native words, tests the end-modification rank estimate, and compares the true reduced binary rank with the dense and shortened prefix-register actions.
