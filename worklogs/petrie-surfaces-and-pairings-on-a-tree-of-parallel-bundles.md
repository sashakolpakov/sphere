# Petrie surfaces and signed pairings on a tree of parallel edge bundles

The edge-pairing presentation \(P_h\) splits into surface groups before the last identifications. If these surfaces are spheres and the original plane map is a tree with parallel edge bundles, there is an exact signed-graph test. It also gives an exponential code for every successful pairing in this class, including arbitrarily many surface components. [Universal edge-pairing presentation](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md)

## The surfaces supplying the local groups

Use the rotation \(A\) of the original plane map, its edge reversal \(c\), and a matching \(h\) commuting with \(c\) and exchanging distinct original edges. For a dart \(i\) let \(v(i)\) denote the vertex of its \(A\)-cycle. At first assign an oriented generator \(u_i\) to the \(h\)-edge from \(v(i)\) to \(v(hi)\), with \(u_{hi}=u_i^{-1}\). Write \(K=hAhA^{-1}\). Following a selected cycle of \(K\) reads successive factors
\[
                      u_i^{-1} u_{A^{-1}i}.
\]
Their endpoints agree because \(v(A^{-1}i)=v(i)\) and \(v(hKi)=v(hA^{-1}i)\). The next turns alternate between the previous and next darts of the current vertex rotation. They trace the Petrie polygons of the map \((A,h)\); the mate cycle traces the same polygon in reverse. Equivalently take a disk for each \(A\)-cycle and give every edge band one half-twist before capping the boundary components. This realizes the indicated walks as the face boundaries of a closed surface in each connected component of \(\langle A,h\rangle\). The local presentation before imposing \(c\)-identifications is the surface group after identifying its graph vertices; on a component with \(v\) graph vertices this adds a free factor of rank \(v-1\). The global presentation \(P_h\) is obtained by imposing \(u_i=u_{ci}\). Each orbit of \(\langle c,h\rangle\) has four darts and supplies one such edge identification up to orientation.

The local surface is orientable exactly when the underlying \(h\)-graph is bipartite, since orientation must reverse across every twisted band. In that case reversing the rotations at one shore gives its ordinary oriented map, so spherehood is checked by the Euler count.

## Exact formula in the spherical case

Suppose the simple underlying graph of \((A,c)\) is a loopless tree and its original edges arise by taking one or more parallel copies of each tree edge, called its bundle. Orient each bundle arbitrarily. Suppose also that all \(k\) local Petrie surfaces are spheres. Form a signed graph \(R\) whose vertices are the bundles. Each matched pair of original edges joins their bundles in \(R\), with sign positive if \(h\) matches the tails of their dart pairs, negative otherwise. Loops and repeated edges in \(R\) are retained. Write \(b\) for the number of balanced components (sign product positive around every closed walk) and \(a\) for the number of unbalanced ones.

Then
\[
             P_h*F_{k-1}\cong F_b*\bigast_{j=1}^a C_2.
\]
In particular the sphere test \(P_h=C_2\) is equivalent to \(b=k-1\) and \(a=1\).

Indeed in each local sphere one can integrate the oriented edge generators as \(u_i=g_{v(i)}^{-1}g_{v(hi)}\), after fixing one potential in that component. If the original edge \((s,t)\) is paired to \((s',t')\) in end-matching order, the two \(c\)-identified edge values therefore give
\[
                         g_s g_t^{-1}=g_{s'}g_{t'}^{-1}.
\]
Instead of anchoring every component potential, fix just one root globally. The extra independent left multiplier on each other component cancels from its oriented \(h\)-edge values. This adds exactly \(F_{k-1}\) to the group. The vertex differences across the oriented edges of a tree form a free basis after fixing one global potential. All parallel copies use the same difference. The remaining relations identify those basis elements up to their indicated signs. This gives the displayed free product. Necessity of the two numerical equalities follows from abelianization. For sufficiency, \(P_h\) is a free factor of \(F_{k-1}*C_2\); the free-product subgroup theorem and the same abelianization leave exactly \(C_2\).

## Counting all successful pairings in this sector

Record the \(k\) spherical Petrie charts, retaining their bipartite shores so that the original rotations are recoverable. At each chart vertex record the partition of the incident slots into original parallel bundles. This partition is noncrossing. Indeed two distinct adjacent tree vertices lie in separate components after the given vertex is removed; their incident edge families cannot alternate in a plane disk about that vertex. The same argument allows a subtree between consecutive copies of another bundle. Such partitions cost exponentially in the total number of darts.

Now split each chart vertex by this partition, retaining the cyclic order within each part. The known edge involution is still \(h\), giving a union \(Z\) of oriented ribbon graphs. The vertices of \(Z\) are bundle ends. The old \(c\) exchanges the two ends of each bundle, reverses the cyclic order of its parallel edges, and commutes with \(h\). Thus \(Z\) is the signed two-sheet cover of \(R\). A balanced component has two connected copies in \(Z\); an unbalanced component has a single connected double cover. On any connected source copy, one dart image determines a rotation-reversing, \(h\)-preserving map by following its two known permutations.

Each connected component of \(Z\) has a host among the original \(k\) Petrie charts. On those hosts draw one edge per balanced component of \(R\), joining the hosts of its two copies. An unbalanced component stays in its single host. This graph of hosts is connected: each original \(c\)-edge moves between two bundle ends interchanged by \(c\), hence either stays in a host or crosses one of the displayed edges, and the original plane map is connected. For a successful pairing the host graph has \(k-1\) edges, so is a tree. Root it at the host of the unique unbalanced component.

Encode the rooted tree together with its rooted plane host charts; use the order of the split pieces induced by a canonical dart traversal of each rooted chart to order its children. A finite marking distinguishes each incoming piece and the one unbalanced piece. The mate of an outgoing split piece then lies in its recorded child, with the incoming piece already marked. Record the image of one distinguished dart in its mate. Do the same within the unique unbalanced piece. The product of these numbers of choices is exponential in the total size, since distinct mate pieces have disjoint dart sets. Propagation recovers all of \(c\). Rooted plane charts and rooted plane trees have exponential inventory, as do the splits, shore choices and marked ports. The rooted coding therefore gives at most \(\exp(O(m))\) pairings up to simultaneous relabelling on \(4m\) darts. On a fixed named connected original map, its automorphism group has order at most \(4m\) by dart propagation, so the same exponential bound applies there.

[Verifier against the literal order-two presentations, including disconnected charts](verify_petrie_tree_bundle_groups.py)
