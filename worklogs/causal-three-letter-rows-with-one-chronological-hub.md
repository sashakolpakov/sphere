# Causal three-letter rows with one chronological hub

Let \(\pi\) be full on \(n\) sites and \(\phi\) any function on them. Consider the positive native incidence table with one hub \(E\), one generator \(x_t\) per site, and the following \(n\) cyclic rows:

\[
                       (x_t,\ x_{\phi t},\ x_{\pi t},\ E).
\]

The hub rotation may be chosen separately for every input. A singleton row at \(E\) or a seed variable may be added. In particular, after these two pins, the group is trivial whenever \(\phi(t)\) already lies among the sites known to be trivial as the \(\pi\)-orbit is traversed. This includes causal address sequences that choose any earlier site as the middle letter. Such algebraic input sequences have factorial growth. **There are only exponentially many distinct \((\pi,\phi)\) up to isomorphism on this causal class admitting native planar rotations.** More generally an arbitrary set of \(d\) unpredicted steps costs at most joint additional information \(O(d\log n+n)\). Here the middle letter may have unbounded multiplicity.

Use the [native incidence model](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-one-occurrence-of-a-pinned-variable). For a row word \(f\) and variable rotation \(r\), an occurrence \(z\) is an edge from the black copy of its variable to the white copy of the variable at \(f(z)\). The black rotation is \(r\) and the white rotation is \((f^{-1}rf)^{-1}\). Thus the incoming row corners at a white variable and the outgoing ones at its matching black variable have opposite cyclic orders under the true occurrence correspondence. The common noncrossing condition gives a planar graph with these rotations. For an upper bound its plane components, edge-role flags, marks for the hub and any pin rows, cost only \(O(n)\) bits. One elementary code for a rooted connected planar map records a spanning plane tree, the distribution of cotree ends in its corners, and their noncrossing matching in the complementary disk. Isolated components and their ordering add at most exponential inventory.

Write the ordered variable roles of an event \(t\) as \(A_t,B_t,C_t,E_t\). In its internal two edges write \(I_t=A_tB_t\), \(J_t=B_tC_t\). The outgoing star at the black hub ends at the white \(x_t\) at event \(t\). The incoming star at the white hub starts at the black \(x_{\pi t}\) at the *same* event. Align the two hub rotations with one origin and one orientation, omitting a marked pin if present. Their event positions now serve as names. At position \(t\) one can read the white \(x_t\) and the black \(x_{\pi t}\). Edges from the two hubs touch each variable once on their respective sides because \(\pi\) is full.

Suppose the matching between the white and black \(x_j\) has been learned. The outgoing hub spoke at the black \(x_j\) belongs to its unique \(C\)-corner. To synchronize its two cyclic orders, just specify the corresponding incoming \(C\)-corner on the white \(x_j\). This costs at most its degree many choices. Degrees over all variables sum to \(O(n)\), so the product of all these choices is at most \(\exp(O(n))\). Equivalently one may mark an origin at every white variable in the plane code before learning any opposite assignments. Once synchronized, the matching \(B_t\)-corners identify \(I_t\) and \(J_t\) for every \(t\) whose middle letter is \(x_j\). The black end of \(I_t\) is \(x_t\), anchored at hub position \(\pi^{-1}t\). The white end of \(J_t\) is \(x_{\pi t}\), anchored at position \(\pi t\). Enter the assignment

\[
                         \pi^{-1}t\longmapsto\pi t
\]

and record that its middle vertex is \(j\). These entries have distinct keys.

Choose a seed site and supply its predecessor position, costing \(O(\log n)\) bits. As soon as \(\pi^{-1}t,t\) are known, the two copies of \(x_t\) are known and can be synchronized. Whenever \(\phi(t)\) is among the sites already synchronized (the current \(t\) is also allowed), the lookup at \(\pi^{-1}t\) gives \(\pi t\) and records \(\phi(t)\). This determines the next correspondence. At any exceptional step one may supply \(\pi t\) directly at \(O(\log n)\) cost and mark that step. At the end all sites are synchronized and every \(\phi(t)\) has been recovered from the two internal edges. This proves the information bound, even when the causal order and good rotations are chosen after seeing the input.

The motivation is the [single-anchor shortened daughter](one-deferred-mate-gives-factorially-many-finite-cyclic-height-groups.md#a-single-persistent-even-anchor-gives-trivial-group). The argument here concerns a new sparse positive incidence table. It does not identify its rotations with those of the original phase construction.
