# Exponential count when every return meets at most two opposite returns

The later [odd-run row registration](odd-run-row-bootstrap-certificate.md) improves the mixed-case rational-homology bound below to C^s p!, where p counts only columns with actual support at least three. It does not charge their number of opposite neighbours. Nonzero signed incidence guarantees the required odd run even when the actual multiplicity is even.

Let G be a bipartite four-coloured crystallization of a rational homology three-sphere, with 2s native vertices. Fix the opposite colour pair 01|23. Suppose every 01 cycle meets at most two 23 cycles. Then the number of such unbased coloured graphs of size 2s is at most C^s, for an absolute constant C. There is no bound on the lengths of either family of cycles.

The proof combines the homology presentation with the actual planar vertex-link maps. It does not require disk surgeries, a simplification history, or a bound on individual return lengths.

## The incidence graph is a cycle

Write k=g_01=g_23. The signed k-by-k opposite incidence matrix D has zero row and column sums and rank k-1 over Q. Both kernels are spanned by the all-ones vector. These facts are established in the [opposite-cycle presentation](fixed-sheets-in-planar-chart-registration.md).

Assume k>1. No column can be zero, since its coordinate vector would then be an additional kernel vector. A column supported on at most two rows must therefore meet exactly two distinct rows r,t, and have the form

    a_c (e_r-e_t),  a_c != 0.

Make a multigraph H whose vertices are the k rows and whose k edges are the columns, joining their two rows. Scaling its nonzero columns turns D into an oriented incidence matrix of H. The rank condition says that H is connected. It has k edges and k vertices, so it is unicyclic.

The equation D times the all-ones vector = 0 gives a nowhere-zero circulation on H, with signed edge weights a_c. A leaf is impossible: its only incident edge would give a nonzero entry in that row sum. Thus every vertex has degree at least two. Its average degree is two, so every vertex has degree exactly two. H is a cycle, allowing the two-edge multicycle when k=2.

Consequently each 23 row also meets exactly two 01 columns. The cyclic order of these columns around H supplies one common cycle on the column set. For k>=3, any colour-2 or colour-3 edge that joins different columns joins neighbours in this cycle: it lies in one 23 row, and that row contains just its two incident columns.

## Two planar maps now register their own vertices

In the planar 012 link chart, cap the 01 face cycles and contract their disks to vertices. The colour-2 edges become the edges of a connected planar multigraph M_2. Its k vertices are precisely the 01 cycles, with degree 2 ell_c at a cycle of return length ell_c. Loops and parallel edges are permitted. The same construction in the planar 013 chart gives M_3, with colour-3 edges. Each map has s edges.

The simple nonloop support of each M_i is a connected spanning subgraph of the same cycle on the columns. For k>=3 it is therefore either the entire cycle or a spanning path. Close a path by joining its endpoints. Each planar map now determines that cycle on its own vertex set. Identifying their cycles has at most 2k possibilities. This replaces the arbitrary permutation of equal-length return cycles in the general two-chart code. For k=2 there are at most two vertex identifications, which is already a constant bound.

Rooted connected planar maps with s edges have exp(O(s)) possible codes. After recording M_2, M_3 and one of the at most 2k vertex identifications, match their boundary half-edge slots at every identified vertex. The two orders are the cyclic orders of the same 01 cycle, so at most 2(2 ell_c)=4 ell_c choices suffice, including a reversal. Also record a bounded number of phase bits per cycle to name alternating colours 0 and 1. These data reconstruct all four native matchings. Incompatible choices may be discarded.

Since sum_c ell_c=s and 4 ell <= 4^ell for every positive integer ell,

    product_c (4 ell_c) <= 4^s.

The phase bits and the polynomial factor 2k are also absorbed by exp(O(s)). This proves the bound.

If k=1, each planar map has just one vertex. There is no permutation of cycles to register, and their two cyclic slot lists have at most 4s alignments. The same exponential bound follows directly.

## Scope

This includes the all-3+3 length-three sector, but is substantially broader: arbitrary long cycles and unequal multiplicities are allowed. Rational homology is enough; the stronger integral cofactor condition a_c=+1 or -1 is unnecessary here. The conclusion is a count of combinatorial coloured graph types, not just of the manifolds they represent.

The unrestricted sphere problem still permits a return to meet three or more opposite cycles. Then its signed column is no longer an edge incidence vector, and the common cycle used to register the two planar maps need not exist. The following extension charges the exceptional part explicitly.

## Extension: charge the exceptional columns and their neighbouring rows

Call a column exceptional when it meets at least three actual opposite rows. Let p be the number of exceptional columns, let r be the number of distinct rows they meet, and put q=p+r. For each fixed s and q, the number of these crystallizations is at most

    exp(O(s + q log(2+q))).

In particular the count is exponential in s whenever q=O(s/log(2+s)). Neither good nor exceptional columns have any length bound. The row neighbourhood is defined by actual geometric incidences; even incidences can cancel in the signed matrix but still carry native matching data.

The case q=0 is the theorem above. Suppose p>0 and k>1. The good columns form a proper subset of the columns of D. Every proper column subset is independent, since the only dependency is the all-ones vector. Their weighted edge-incidence graph F is therefore a forest on the k row vertices, with k-p edges.

Every leaf of F lies in the exceptional row neighbourhood. Otherwise its only good edge would give a nonzero row sum. Every isolated row also belongs to that neighbourhood: a zero row contradicts the one-dimensional left kernel. Thus the number of leaves, and separately the number of isolated rows, is at most r. In a forest, the sum of degrees at vertices of degree at least three is at most three times the number of leaves. In particular that branch incidence sum is at most 3r.

Call a row special if it lies in the exceptional neighbourhood or its F-degree differs from two. Mark the set C consisting of every exceptional column and every good column incident to a special row. The sum of F-degrees at special rows is at most 3r+2r=5r: use the branch estimate for degree at least three and the exceptional-neighbourhood size for all remaining special rows. Hence

    |C| <= p+5r <= 5q.

Form the abstract common support K on all columns by joining two distinct columns whenever they meet a common row. Every colour-2 or colour-3 edge has its endpoints in one row, so the simple supports of both planar maps M_2 and M_3 are subgraphs of K.

An unmarked column is a good forest edge whose two ends are ordinary degree-two rows with no exceptional incidences. Outside C, the graph K is consequently a disjoint union of paths. They have no cycles because F is a forest. Every such path has its ends adjacent to marked good columns: every tree of F ends at special rows. Each marked good column offers at most two incidences leading into these paths, so there are O(q) paths.

Consider one such path with its two marked end vertices included. The connected spanning support of M_i can omit at most one edge of this path. Two omissions would isolate a nonempty interval of unmarked vertices, which has no neighbours elsewhere in K. Thus after deleting C from M_i there are only O(q) path pieces, with singleton vertices allowed. Each original path is recovered by joining at most two of these pieces. A missing first or last attachment to C does not add an internal piece.

Here is a complete alignment code. Encode the two rooted planar maps and mark C in each, at O(s) cost. Identify their marked vertex sets in at most |C|! ways. In each map, specify a pairing of the O(q) ends of the unmarked path pieces to complete the common paths; arbitrary pairings and reversals give an upper bound exp(O(q log(2+q))). Match the completed paths between the two maps, again with exp(O(q log(2+q))) possibilities, and choose their directions. Corresponding vertices on a matched path are now identified in order. Incorrect lengths, incidence attachments or other incompatibilities can be discarded. Finally align the cyclic slots at every vertex as in the first proof, at exp(O(s)) cost.

This specifies every vertex and every native matching. A path can contain arbitrarily many vertices or arbitrarily large return disks, but it introduces no further permutation of those vertices. No geometric contraction of the path is required. This proves the stated bound.

If P denotes the total number of native vertices on exceptional columns, then p+r<=2P. Thus the weaker but sometimes convenient condition P=O(s/log(2+s)) also gives an exponential sector. The neighbourhood bound is stronger: repeated incidences can make P much larger without increasing q.

## Consequence for a superexponential construction

Summing over q<=Q and over the bounded choices of an opposite colour pair changes the estimate only by polynomial factors. Thus a family whose logarithmic count is Omega(s log log s) cannot place most of its members in a sector with q=o(s log log s/log s). At that scale the displayed code would have length o(s log log s). More generally, the sectors q=O(s/log s) are exponentially bounded. This is a necessary branching condition on any eventual family of the corresponding crystallizations; it does not show that the current clock construction meets or fails it.

The source of possible extra subgroup entropy is therefore more specific than large return multiplicities alone. It must survive the columns with at least three opposite neighbours and the registration of their row neighbourhoods, or some other uncontrolled part of a conversion to these crystallizations.

## Independent review

The upper-bound agent independently audited the cycle proof and the extension. In the extension it also supplied the improvement from total exceptional occurrence count to the number of exceptional columns plus distinct neighbouring rows. The path-completion inverse was checked including missing attachments at marked endpoints. The estimates count coloured combinatorial graphs and do not assume that the support paths have been geometrically removed.
