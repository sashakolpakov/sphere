# Multicurve registration fits the refined genus budget

This tests the proposed scale `Q = n + sum_i g_i log(g_i+1) + p log(p+1)`. For the actual combinatorial surface data below, registration of cut pieces has at most exponential entropy in Q. This is a counting theorem, not a construction of compatible three-dimensional fillings at that cost.

## Precise data and bound

Take a connected oriented cellular map M with n incidences, fixed finite marks, and an embedded marked multicurve gamma. Its actual combinatorial length is L: count edge crossings and tracked segments, and charge at least one token per component disjoint from the drawing. Resolve a passage through a vertex using its indicated corners. Assume bounded local degree, or charge the full affected incidences in L. The overlay then has size `N=O(n+L)`.

Cut along gamma, obtaining connected surfaces S_i of genera g_i. The connected gluing graph Gamma has one vertex per piece and one edge per cut circle, allowing loops and parallel edges. Put `p=|E(Gamma)|-|V(Gamma)|+1`. The counted object includes the literal cut-boundary charts and their gluing, and hence reconstructs `(M,gamma)` up to marked oriented isomorphism. Pieces and curves have no arbitrary external names.

For a prescribed genus profile and p, the number is bounded by

```
C^N (2p-1)!! product_i (2g_i)!,             (1)
```

where `(-1)!!=1` and C depends only on the fixed encoding conventions. Its logarithm is

```
O(N + sum_i g_i log(g_i+1) + p log(p+1)).    (2)
```

Root choices and summing over size/genus profiles add only `exp(O(N))`. Thus `L=O(n)` gives the proposed Q scale.

## Codes for the pieces

Keep the actual polygonal cut boundaries and their ordered corner occurrences. Add marked auxiliary arcs to connect any disconnected drawing inside a piece, then cap its boundary circles by marked faces. Total auxiliary size is O(N). In an original disk face, cutting by disjoint arcs produces disks; empty annuli or other regions from curves avoiding the original drawing need only linearly many connecting arcs. Mark the auxiliary edges for deletion by the decoder.

A capped piece is a connected rooted map of genus g_i and size N_i, with marked boundary faces. It has at most `C_0^(N_i)(2g_i)!` codes. For completeness, contract a primal spanning tree, encoding its plane contour and the interleaved non-tree darts at exponential cost. Delete a dual spanning tree from the resulting one-vertex map. The remaining one-face core has 2g_i edges. Its 4g_i endpoint positions cost an exponential mask, and their pairing has at most `(4g_i-1)!! <= 2^(2g_i)(2g_i)!` choices. All deleted edges are noncrossing chords in the sole complementary disk. This gives the [factorial genus code](bounded-genus-band-inverse-with-few-source-components.md), separately for each piece.

Boundary-face and auxiliary-edge marks, and a chosen incoming boundary dart, fit the exponential factor. Empty elementary pieces use constant templates. Combined piece cost is therefore `C_1^N product_i(2g_i)!`.

## Only the non-tree cuffs cost factorially

Choose and root a spanning tree of Gamma. A rooted oriented map has a deterministic traversal of its darts and faces, giving an order of the cuffs in each piece. Discover its child pieces in that order and supply their codes recursively, rooting each child at its incoming cuff. This is a rooted plane discovery tree of exponential count. No independent permutation of named pieces is required: each piece is supplied where it is encountered.

Mark cuffs as incoming-tree, outgoing-tree or non-tree. These flags, size delimiters and the discovery tree cost O(N) bits. Tree gluings now pair known outgoing cuffs to known child incoming cuffs. The remaining 2p non-tree cuffs have `(2p-1)!!` possible pairings.

Each cuff gluing has at most twice its boundary length possible cellular identifications. Their product is `exp(O(N))`, since total cuff length is O(N). Discard mismatched lengths and inadmissible orientations. This proves (1).

No extra integer Dehn twist remains for this object: cutting the actual drawing and identifying its cyclic boundary slots reconstructs the combinatorial map. If another retained drawing or an independent ambient marking distinguishes twists, its arcs through the collars must also be encoded. Twists relative to omitted data are not covered by (1).

## Consequence and the exact scope caveat

If the source is recoverable from these data, its entropy is O(Q); registration of the pieces alone cannot exceed that accounting scale. Realizing the same sources at tetrahedron cost comparable to Q cannot yield unbounded entropy per tetrahedron. A superexponential construction in this class therefore needs actual completion size `o(Q)` along its chosen family, or additional recoverable data outside the model with their own justified cost. This is necessary, not sufficient: a particular family may have much less than the maximum entropy.

In the native packet model, a surface K specified by A and C does not specify the additional involution U. A matching of packet stars or dart occurrences remains uncoded unless it is represented by the actual cuff identifications or by the embedded marked drawing. The same applies to an independently specified meridian system, homology basis or filling slopes. The theorem cannot discard such registrations. Once they are represented by an actual O(n)-length overlay and its cut charts, the same count applies.

The words agent independently audited the piece bound, canonical cuff traversal, non-tree pairing and absence of a residual twist parameter under the actual-chart hypothesis.
