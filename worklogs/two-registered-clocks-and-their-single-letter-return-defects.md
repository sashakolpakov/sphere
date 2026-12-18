# Two registered clocks with one surviving letter per unpinned orbit

Use the [fixed plane rotation presentation](a-fixed-rotation-and-two-banks-of-involutions.md). There is a family on \(5n+1\) edge names in one fixed connected reference. If \(n=c\ell\), it records at least \((c-1)!\ell^{c-1}\) distinct matchings after doubling the names. Every filled group is explicitly \(F_{c-1}\). Each member of a specified free basis is the label of one **single** edge. Filling a given basis element can be done with one new edge whenever the simultaneous old rotation remains planar. This last qualification affects whether the construction can yield spheres with the matching retained.

## What a parallel fixed edge does

Write \(G(r,u)\) for the presentation, and suppose its switched map \((r,d_u)\) has planar components. It has one free potential \(P_v\) at each vertex of the switched map, with one potential set to 1 in each component. An edge from \(v\) to \(w\) reads \(P_v^{-1}P_w\) after the face fillings. The remaining relations are the cyclic forward \(u\)-words in these differences. These substitutions follow by integrating on a spanning tree of each component and using the planar face words on the remaining edges.

To kill a selected \(z_i\), put one new edge \(j\) parallel and adjacent to the switched edge from \(+i\) to \(-ui\), extending \(u\) by the fixed point \(j\). In the switched map the strip between the old and new edges is a digon, so \(z_j=z_i\). The old face presentation survives after eliminating this digon, and the fixed-point relation sets \(z_j=1\). This works simultaneously for any set of distinct switched edges, at exactly one name per edge. The underlying *reference* adds the chords joining those specified corners, so it is a plane reference whenever those chords can be inserted there simultaneously. In particular it is always possible for chords that join original components along a forest, since each bridge joins two separate plane maps at prescribed corners. Arbitrarily many of these may meet a single component.

In contrast, a genuine block projection of both rotations and the seam permutation carries the fine group **onto** the coarse group. Send each fine generator to its edge name downstairs. The cycle and face words project to powers of closed coarse returns, and all coarse generators are hit. A nontrivial fixed coarse group must therefore have at least one transition or rotation changed beyond genuine block lifting in any successful repair.

## An exact assembly on two directed clocks

Use \(n\) module names \(i\), put \(\pi\) equal to the numerical rotation on each of \(c\) consecutive blocks of \(\ell\) names, and distinguish one index \(o\). Begin with separate rooted reference components:

* At a hub \(A\) put \(n\) loops \(a_i\), in the order \((+a_i,-a_i)\) over increasing \(i\).
* At a hub \(B\) put \(n\) loops \(b_i\), in the order \((-b_i,+b_i)\) over increasing \(i\).
* At each module \(i\) put an edge \(s_i:V_i^2\to V_i^1\) and an edge \(t_i:V_i^1\to V_i^2\). Each module is a two-edge cycle.

For any permutation \(\eta\) commuting with \(\pi\) and fixing \(o\), take the disjoint seam cycles
\[
                         (a_i,\ s_i,\ b_{\eta i},\ t_{\pi i}).
\]
On switching, \(a_i\) goes from \(A\) to \(V_i^1\), \(s_i\) from \(V_i^2\) to \(B\), \(b_{\eta i}\) from \(B\) to \(V_{\pi i}^2\), and \(t_{\pi i}\) from \(V_{\pi i}^1\) to \(A\). Each of the two switched components is a star with two parallel, oppositely directed edges at every leaf. At \(A\) its leaf pairings join \(-a_i\) to \(+a_{\pi i}\); at \(B\) they join \(+b_j\) to \(-b_{\pi j}\). In the displayed rotations these are consecutive dart pairs within each numerical block apart from one pair enclosing that block. Thus all pairings are noncrossing and both components are planar. This also covers blocks of length one or two.

Root the potentials independently at \(A\) and \(B\), and call the two leaf potentials at \(i\) respectively \(X_i,Y_i\). The displayed words become
\[
           X_iY_i^{-1}Y_{\pi i}X_{\pi i}^{-1}=1.
\]
Exactly one difference \(X_iY_i^{-1}\) is free per \(\pi\)-orbit, independently of the \(X_i\), by direct elimination around the orbit. No additional relations occur.

Add fixed edges parallel to every switched \(a_i\) and to the switched \(b_{\eta\pi^{-1}o}\). These \(n+1\) chords in the original reference join \(A\) to every module and join \(B\) to the module at \(o\). Their component graph is a tree, hence the reference becomes connected and planar. Its prescribed corners are independent of \(\eta\), since \(\eta\) fixes the distinguished orbit pointwise. The new fixed returns kill every \(X_i\) and \(Y_o\). The exact native group is free on the common \(Y_i\) of each of the \(c-1\) remaining orbits. The single letter \(z_{b_{\eta\pi^{-1}i}}\) reads \(Y_i\) for any representative. At the given fixed reference every seam permutation determines \(\eta\) by reading the successor of \(s_i\). This supplies exactly the stated factorial and phase choices, and the [bipartite matching substitution](a-fixed-rotation-and-two-banks-of-involutions.md#arbitrary-permutations-become-bipartite-perfect-matchings) preserves their full groups.

Adding one fixed edge parallel to this distinguished \(b\)-letter for each remaining orbit kills all generators at linear algebraic cost. For those insertions to realize a plane reference, the additional \(B\)-to-module chords must be compatible with the already connected reference. Joining \(B\) to those modules creates multiple internally disjoint paths from \(A\) to \(B\); the rotations at the two hubs must give opposite cyclic orders on them. This order condition is where the arbitrary orbit registration enters. The initial reference with one pin has no such condition. The construction localizes the repair to individual generators but does not produce the factorial sphere count.
