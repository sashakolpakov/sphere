# Relocating a singleton in the parked-pair array

Let two distinct names $d,f$ occur only in consecutive pairs $df$, apart from one unary row $f$. Assume the paired copies occur in the same cyclic order at both names once the unary is ignored. The unary can move to **any position** in the $f$ occurrence rotation while leaving all words and all other rotations intact.

In the positive turn graph, all edges at the outgoing pole $O_d$ are parallel edges to $I_f$. Every edge at $I_f$ belongs to this bundle except the unary edge from $O_f$. Consequently the unary is a bridge. Delete it. At its endpoint in the main component choose the corner required by the new $f$ rotation. At $I_f$ choose the corner required by the reverse occurrence order. The detached two-vertex component can be embedded in the first face with the second face as its outside face. Reinsert the bridge. Both prescribed rotations are now realized. The argument uses only two positive poles and their incoming partners; it also covers disconnected ambient arrays. The group is unchanged.

There is a second move if one pair is itself a complete, two-letter row. Its closing turn runs from $O_f$ to $I_d$. **If that closing turn is a bridge in the full turn graph**, the two sites of this row can move together to any joint paired position in the two occurrence rotations. Remove the unary bridge as above and remove the closing bridge. Move the closing edge ends to the selected corners of the two disconnected components and reinsert it. Inside the parallel bundle move the paired edge to the same position at $O_d$ and the opposite position at $I_f$. The retained paired edges still run in opposite orders round the two poles. Restore the unary with its required two corners. This proves the move directly on positive arrays. All rows retain their old words.

## Applying the moves to two visits per bank

Start with the [parked-packet array](verify_parked_two_visit_packets.py) for a marked terminal slot of the [matching construction](reading-pairs-from-the-two-daughters-of-a-detached-clock-gap.md). Write $d$ for its extra stationary letter and $g$ for its trailing guard. After removing complete foreign payloads, the old row is $gdf$, the postpass gives the unary $f$, and the parked row is $df$. If the marked endpoint ranks are $a<b$, the pair is parked during all intervening ranks. The two endpoint occurrences of $f$ must be retained.

Move the unary $f$ immediately beside the parked row in its occurrence rotation. Outside $[a,b]$, every gap row reading this slot now has the entire triple $dfg$. In increasing rank before $a$ these triples are consecutive on one side of the stored outer triple. In decreasing rank after $b$ they are consecutive on the other side. The other occurrences of the three names are the named prepass, the moved unary, the parked pair, and the endpoint or interior ranks. Consequently the [aligned relator erasure](projecting-chord-relations-along-a-spanning-tree-of-pins.md#erasing-an-aligned-copy-of-an-arbitrary-relator) removes all the exterior triples. Neither marked occurrence is touched. Inside the rank interval the only potentially numerous remaining occurrences of this slot are single $g$ sites.

For a slot satisfying the global closing-bridge test, move the parked $df$ to immediately before the $df$ in the outer row. Erase that copy from the outer row, producing a genuine $g$ singleton. Its unrestricted consecutive erasures remove every other $g$ of this slot. Test other closing edges on the resulting array. The procedure stops when none of the remaining closing edges is a bridge. The discrepancy with simply counting singular points matters here: the unary-bridge test is automatic, whereas the closing-edge test depends on paths through the entire chart.

## The local obstruction for a remaining pair

If each marked endpoint reads $dfg$, the individual guard-pole neighborhood after the exterior erasures has a particularly simple boundary calculation. Include the outer triple, the parked pair, the unary, the two endpoints, and $p$ intervening occurrences of $g$. Label the left and right external ends of each occurrence by $l,r$. Up to reversal and cyclic rotation the boundary containing the external ends is

$$
 l_a,r_a,r_1,\ldots,r_p,r_b,l_b,l_p,\ldots,l_1.
$$

This follows by following the positive slot rotations at outgoing poles and the reverse slot rotations at incoming poles. Joining $r_j$ to $l_j$ locally would separate the external ends at $a$ from those at $b$. Equivalently, contracting the *inner* parked pair cuts the ordered list of parallel copies between the endpoint positions, making them the first and last elements of the resulting linear list. The intervening folded chords separate them. This calculation concerns a fixed neighborhood. A path through the rest of the chart can affect its global bridge test.

The [physical verifier](verify_relocating_parked_guard_pins.py) moves all unaries, erases the exterior triples from the actual occurrence rows, tests global bridge separation, and verifies planarity again after every full-pair relocation. The residual cost depends on the unmatched interior guard occurrences. No superexponential inventory satisfying a sufficiently small residual charge follows from the local moves alone.
