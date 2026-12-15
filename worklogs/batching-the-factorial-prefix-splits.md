# Batching the guarded prefix splits

For positive cycle words, the [guarded permutation construction](factorial-partner-orders-killed-by-one-prefix-sweep.md) can kill an entire batch of target generators at one prefix. Fix positive batch sizes \(b_1,\ldots,b_k\) summing to \(m\). On \(4m+1\) numbered sites there are at least

\[
                  \frac{m!}{\prod_s b_s!}
\]

distinct successful partner involutions using just \(k\) forward prefixes and one fixed reverse support, in addition to \(W(T)\). The supports depend only on the batch sizes. The partner involution records which labels entered each batch. Equal sizes \(b=m/k\) give logarithmic count \(m\log k-O(m)\), so even slowly growing \(k\) supplies superexponential *algebraic* multiplicity per original site. For polynomially many batches this is a factorial-order count.

## The batches

Retain the fixed dummy at zero and the consecutive first endpoints of all \(m\) targets. Partition those labels into ordered batches of the prescribed sizes. For one batch of size \(b\), append to the right-hand end of the row

\[
  u_1,r_1,u_2,r_2,\ldots,u_b,r_b,v_b,v_{b-1},\ldots,v_1.
\]

The guard bands pair \(u_i\) with \(v_i\). The target bands join the chosen first ends to the \(r_i\). Retain the one forward prefix ending at \(r_b\). The right-hand block over all batches together with zero is one reverse support. On that support exactly the guards are complete and are mutually noncrossing. Their boundary words kill them all by peeling the leaves of the dual tree of regions. Equivalently the fixed noncrossing permutation swapping the two ends of every guard gives singleton guard relators. All these readings use the [prefix boundary-word calculation](factorial-partner-orders-killed-by-one-prefix-sweep.md).

Just before adding the batch the completed band surface has one boundary component. Starting from the free append interval, read the selected first-end intervals in boundary order. Assign their partners to \(r_1,\ldots,r_b\) in the reverse of this order. At the retained midpoint no new guard is complete. The \(b\) target bands can be inserted successively with a split at every insertion: the corresponding chords on the original boundary circle form a nested matching. The dual graph on the resulting \(b+1\) boundary components with one edge for each of these bands is a tree. Each split replaces one vertex by an edge. After earlier generators are killed, a leaf boundary word contains exactly one new target letter or its inverse. Delete that letter and continue peeling. Thus one snapshot kills all \(b\) current targets in the full group.

At the completed batch each new guard \(i\) crosses the new targets ending at \(r_t\) for \(t\ge i\), crosses no old band and crosses no other new guard. The mod-two intersection matrix on old bands, new targets, and new guards therefore has form

\[
 \begin{pmatrix}M&B&0\\ B^{\mathsf T}&H&C\\0&C^{\mathsf T}&0\end{pmatrix}
\]

with \(M\) nonsingular by induction and \(C\) triangular with ones on its diagonal. The last, first, and middle equations in turn show its kernel is zero. The initial disk gives the empty matrix. The intersection-form radical of a connected orientable surface with boundary has dimension one less than its number of boundary components, so the one-boundary invariant is restored. Finally, the partners at the numbered \(r_i\) recover each set of selected first ends, proving the multiplicity claim.

In fact the remaining first ends keep their original numerical boundary order throughout. Denote the first end matched to \(r_i\) by \(p_i\). In the completed local block the return \(KT\), starting at \(p_i\), successively visits \(u_{i+1},v_i,r_i\) and continues to the numerical successor of \(p_i\) if \(i<b\). At \(i=b\) it visits \(v_b,r_b\) and continues to the same successor. At the entrance to the appended block the visit to \(u_1\) skips to the site immediately after \(v_1\). Thus deleting the completed endpoints from the face walk recovers the former order of all other sites. In each batch it suffices to take its selected labels in decreasing *numerical* order, with no computation on the previous surface.

This identity also removes the dependence on earlier target relations. On a later midpoint prefix, every completed old target letter at \(p_i\) is followed by guard letters and its inverse at \(r_i\). Once the guards vanish, the entire detour freely cancels. The old right blocks skip with a guard letter only. Thus, with just the guards killed, each snapshot already kills its own batch independently. Its surviving relators can equally be read using only the cycle on the two ends of its selected targets in their numerical cyclic order. These shorter supports depend on the allocation and can interleave at the first ends for different batches.

## Factorial families among strict bipartite matchings

There is a variant in which *every* chord crosses from the first half of the row to the last half. Use an ear \(e\) at the outermost ends. For any \(\pi\in S_m\) put the two half-rows in the orders

\[
 \begin{aligned}
 &e,\ A_1,\ldots,A_m,\ G_m,\ldots,G_1,\\
 &A_{\pi(1)},G_1,A_{\pi(2)},G_2,\ldots,A_{\pi(m)},G_m,e.
 \end{aligned}
\]

Pair symbols with the same name. A single reverse support containing site zero, the tail \(G_m,\ldots,G_1\) of the first row, and all of the second row completes precisely the nested guards and the ear. Their boundary words kill them all. After completing the first \(j\) forward target–guard pairs, the restricted intersection matrix of guards against targets (in arrival order) is triangular: \(G_i\) crosses \(A_{\pi(t)}\) exactly when \(t\le i\). There are no guard–guard intersections. The matrix with blocks \(H,C; C^{\mathsf T},0\) is nonsingular, giving one boundary. Including the next target and stopping before its guard therefore splits that boundary. Its word kills that new target once earlier generators vanish. The ear remains incomplete throughout these forward snapshots. This gives \(m!\) successful fixed-point-free involutions on \(4m+2\) sites, each joining opposite halves, with one fixed reverse support and \(m\) fixed forward supports.

## Cost of synchronizing the batches

For equal batches, a simultaneous material realization containing the numbered partner row with at most \(\exp(O(N))\) readings at size \(N=o(m\log k)\) would yield the sphere lower bound. Regenerating an entire linear-size cap at every midpoint gives \(O(mk)\). The batched proof supplies the cyclic order of the newly addressed first ends on the incoming boundary and the count after one cap. It does not supply a relative triangulation that transports the other first ends to the next cap at the required cumulative cost.

There is an actual sphere carrier for the *allocation data* at \(O(m+m\log k)\) by [relative stable binary partitions](../edge-partition-forest-routing.md#the-cost-for-prescribed-class-sizes) and the [named class-tree conversion](stable-routing-by-bisecting-trie-depths.md#reading-named-letters-in-chronological-order). Starting in the original first-end order, stably split by successive bits of the batch name, in disjoint consecutive packets at each depth. The sum of packet widths at a depth is \(m\). The stable output gives the prescribed within-group order, reversed by starting with the reverse original list if desired. Adding \(k\) reference strands and joining each output group to its reference gives the fixed oriented-edge readout of all original batch names. This alternative represents every allocation in a genuine sphere without requiring its native midpoint caps. More generally choose binary prefix codes for the names of lengths \(\ell_s=\lceil\log_2(m/b_s)\rceil\), possible by the Kraft inequality. In a packet tree implementing those bits the sum of widths over internal nodes is \(\sum_s b_s\ell_s\). The relative binary-port cost is additive over those nodes, giving a carrier at \(O(m+\sum_s b_s\log(m/b_s))\). Numerical ordering of the leaves can be fixed by a once-for-all renaming of batch references for these prescribed sizes. The reference conversion uses \(O(m+k)\) more tetrahedra. This reaches the scale of the logarithm of the allocation count to within constants and the additive linear term.

There is an algebraic limit to replacing all stages by just one additional support after the guards vanish. Fix their pairing \(T_G\), extended by the identity on the target darts, and any multiplier \(U\) independent of the target matching \(T_A\). On the target darts let \(V\) be the first return of \(UT_G\). For \(UT_G T_A\) the first return is precisely \(V T_A\), since \(T_A\) acts only at target darts. Once guard letters vanish, these target cycles give its words, with opposite signs on matched darts. Draw a multigraph with a vertex per target-containing cycle and an edge for each target joining the vertices of its positive and negative occurrences. Its signed incidence matrix is the abelianized relation matrix. Killing all target generators requires full column rank and hence a forest; peeling also proves sufficiency. Inverting the insertion of a forest edge merges its two boundary cycles. Deleting any order of forest edges therefore shows that adding the bands to the cycles of \(V\) had to split a boundary at every step. Each target matching is consequently a noncrossing pairing internal to each cycle of \(V\). There are at most \(4^m\) possibilities in total. Taking a union over exponentially many allowable \(U\)'s preserves that exponential bound. This test concerns the presentation consisting of the guard erasure and one remaining word system.

The [direct verification](verify_batched_guarded_prefixes.py) reconstructs the boundary order for each batch, checks triviality by cyclic free reduction and singleton elimination in the actual cycle words, and verifies the strict bipartite construction through \(m=6\).
