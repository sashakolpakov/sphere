# A square presentation on the white vertices of the universal comparison tree

Use the [universal involutive comparison](a-universal-involutive-comparison-for-the-mother-group.md), writing \(S=A,\ R=D,\ F=SP\). The white vertices below are the \(R\)-cycles; write \([i]\) for the white vertex at site \(i\). Let \(o_P,o_F\) count components of the two marginal actions \(\langle P,R\rangle,\langle F,R\rangle\). Take the two marginal permutation maps to have planar components. This condition follows for any successful chart from the [four planarities](complementary-planar-maps-in-the-four-page-clock.md) applied with comparison \(R\) in the chart and its chart with \(P,F\) interchanged. All white degrees are at most four.

Because \(S\) pairs all sites except one, suppressing its degree-two vertices gives a tree on the white vertices, with one fixed halfedge. For each paired site \(k,\ell=Sk\) put
\[
           v=[k],\quad w=[\ell],\quad u=[P^{-1}k],\quad z=[P^{-1}\ell].
\]
Let \(H\) have one generator \(W_v\) per white vertex, and the following words:
\[
     W_v^{-1}W_z W_w^{-1}W_u\quad\hbox{at a tree edge},\qquad
     W_v^{-1}W_u\quad\hbox{at the fixed halfedge }k .
\]
If \(G\) denotes the four positive return group, then
\[
                      G*F_{o_P+o_F}\ \cong\ {\mathbb Z}*H .
\]
In particular this residual presentation depends on the reassigned white endpoints, independently of the phases within the white rotations.

### Integration along the two marginal maps and the old tree

For \(P,RP\), the assignment \(x_i=g_{[i]}^{-1}g_{[Pi]}\) respects both sets of rows. In each component the graph with one arrow \([i]\to[Pi]\) per site is connected on its white vertices. The arrow differences generate all the words \(g_{\rm root}^{-1}g_v\) there. The two-row presentation itself is free of rank \(c(R)-o_P\) under the planar assumption. Indeed form its bipartite row-incidence map using the \(P\)-cycles and \(RP\)-cycles with opposite signs. It has \(c(R)\) face boundaries. Eliminating a spanning tree of row relations leaves, per planar component, the free group on its face boundaries with their one product relation. Equivalently this is the planar case of the [two-row elimination](free-words-on-a-folded-mother-group-comparison-tree.md#the-first-three-systems). The map to the root differences is therefore a surjection of free groups of the same finite rank, hence an isomorphism. One new arbitrary left root per component permits using the full collection of \(g_v\). The same holds for \(F,RF\) with potentials \(h_v\).

Thus adjoining \(o_P+o_F\) free roots to the shared group gives the presentation
\[
             g_{[i]}^{-1}g_{[Pi]}=h_{[i]}^{-1}h_{[Fi]}\quad\text{at every site}.
\]
Set \(W_v=h_v g_v^{-1}\). With \(k=Pi\) the equation becomes
\[
              g_{[Sk]}=W_{[Sk]}^{-1} W_{[P^{-1}k]} g_{[k]}.
\]
Use one direction per old tree edge to eliminate all \(g\)'s except a single free root. The opposite directions give exactly the square words above; the fixed site gives the two-letter word.

### Exponential count when every square shortens

If one reassigned endpoint of each tree edge is one of its two old endpoints, its square cyclically reduces to at most two letters. Build a graph \(L\) on all the white vertices with one equality edge for the remaining two letters of each shortened square, omitting tautologies, and the analogous edge at the fixed halfedge. Then \(H\) is free of rank \(c(L)\), its number of components including isolates. Hence \(G=1\) exactly when
\[
                         c(L)=o_P+o_F-1 .
\]
For the converse, \(G\) embeds in a free group by the stable presentation, hence is itself free, and the equality makes its abelian rank zero.

The total inventory of successful charts satisfying this shortening condition, with both marginal maps and the comparison tree allowed to vary, is at most \(C^h\) on \(h\) sites in the unique-fixed-site normalization. In particular the endpoint coincidences can be freely mixed between the two marginals. To prove this, use the arrows \([i]\to[Pi]\) and \([i]\to[Fi]\) in their respective marginal maps. Each arrow is a prescribed turn around a permutation cycle. The corners at a square give the pairings \(u\to v,z\to w\) in the first map and \(u\to w,z\to v\) in the second. Once a reassigned and an old endpoint agree, the remaining equality is represented by a direct arrow in one map and a two-arrow walk through the cancelled corner in the other. The fixed-halfedge equality has a direct arrow on both sides. Mark the chosen walks, in either direction as needed. Each arrow belongs to one square or the fixed-site return, and there are boundedly many incident arrows per white vertex. The edge flags and which halfedges continue through a corner cost \(O(h)\) bits. Each map now reads the same \(L\), as in the [shortened-square path decoder](shortened-square-relators-in-planar-map-registrations.md).

Make a bipartite incidence graph of the \(P,R\) and \(F,R\) components with one edge for each shared \(L\)-component. It is connected since \(S=FP^{-1}\) and the neutral comparison is connected. The displayed equality makes this graph a tree. Supply rooted planar marginal components in its traversal order, flagging each parent port and ordering the children by their ports in the rooted component. This costs \(O(h)\) bits in total by the rooted planar map bound. A port is a component of the marked \(L\) in that map. At each shared port align a single white vertex, then give a bounded-degree graph isomorphism along a rooted traversal. For \(n\) white vertices, the image of the first vertex and bounded neighbor choices cost \(O(n)\) bits. Thus all port alignments cost \(O(h)\), even with automorphisms or multiple edges in \(L\). Supply the rotation phase at each identified white vertex at bounded cost. The resulting two marginal site tables determine \(P,F,R\), hence \(S=FP^{-1}\). The unique fixed site roots the numerical clock. This proves the count.

### Propagating other registrations

There is also a decoder when only some squares shorten. Jointly name some white vertices in the two maps, identifying their cyclic phases. A square with any three of its four white occurrences jointly known determines the fourth correspondence. For example, from a matched site \(i=P^{-1}k\) the two charts give \(k=Pi\) and \(\ell=Fi\) on opposite charts. If the white vertices at both \(k,\ell\) are matched, transfer those sites and compute \(j=P^{-1}\ell=F^{-1}k\) across the two charts. This matches the white vertex at \(j\) with its rotation phase. Starting at a matched target \(k\) instead uses the inverse steps. The opposite corner to any missing occurrence has both of its neighbors known.

Scan all currently matched sites, as both sources and targets, until the closure stabilizes. If \(b\) initial white correspondences determine all others by these square closures, the number of such registrations is at most \(\exp(O(h))h^b\): record the two planar map inventories, a bitmap of seeds in the first map, and the partner and bounded phase per seed. This bound applies when the bootstrap property holds, without requiring the square words to shorten literally. For the connected part of this estimate one may equivalently encode small spanning sets inside the equality graph first.

The [verifier](verify_white_vertex_square_presentation.py) compares the stabilized binary ranks on 12,042 marginally planar normalized charts through degree seven and checks 634 of their substitutions as actual cyclically reduced free words. It finds 6,154 charts with zero binary rank and literal shortening at every tree edge.
