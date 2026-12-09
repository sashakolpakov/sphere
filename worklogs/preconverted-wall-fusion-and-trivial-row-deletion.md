# Preconverted wall fusion and deletion of trivial closed rows

This audits the proposed local update for a working edge XY with fine wall tips l,r. Use the guard-ended initializer when l,r must be disposable. The ordinary cap table is

    A X Y l, A X Y r, Q X Y l, Q X Y r,

with the two QXY faces paired. The six true names are distinct before the indicated operations. Source order lives in the untouched passive AB interval.

The native [wall verifier](verify_preconverted_wall_updates.py) starts from actual open-strip extraction caps. It checks two immediate full visits, then two partial visits followed by two full visits. It checks each actual Pachner/flatten/collapse predicate, physical axis equality or inequality, and spherehood after every mutation.

## Convert the back cap

The two tetrahedra QXY*l and QXY*r form the bipyramid on the actual QXY face. Its 2-to-3 move replaces them by

    [l,r] * (QX + XY + YQ).

The fresh physical red axis d=lr has degree three. An old exterior edge with endpoints l,r is a different physical edge. The live XY now has degree three, with link A,l,r. Its A-side two caps are unchanged. The row's blue cyclic word is (Q,X,Y).

## A partial visit fuses the actual axes

Suppose only X is selected, as occurs on a parent/child boundary of a rooted connector. Clone AX to a fresh live X'. The old X becomes the current bin name R through shadow-tree contractions elsewhere. The new back pair is

    R X' Y l, R X' Y r.

Convert its actual RX'Y face by another 2-to-3 move. It gives a fresh red axis d'=lr and sectors on RX', X'Y and YR. At this moment d and d' are physically DISTINCT.

The old shadow edge RY has exactly two incident tetrahedra: one on d and one on d'. Its link is the standard two-edge circle from l to r. The opposite edges d,d' are distinct. The two R-side exterior facets are distinct because they carry different physical red axes, and the same holds on the Y side. An R-side facet cannot be a Y-side facet since R and Y are distinct. Hence the 2-to-0 edge flattening is legal.

Flatten RY. It identifies d and d' as ONE physical red edge without identifying any true vertices. Its boundary maps splice the two blue cycles by removing their common RY edge.

For an arbitrary intervening block, the exact oriented cyclic-word substitution is

    (Q_0, ..., Q_h, X, Y)
        -> (Q_0, ..., Q_h, R, X', Y).

Reverse both words for the opposite orientation. Thus every partial visit adds one sector to the same physical red row. The new live X'Y again has degree three and link A,l,r.

In the native fixture, successive partial visits give wall degrees four and five. Both RY edges have degree two and has20=True, and the two saved red-edge references become equal after each flattening.

## A full visit closes the old row

Clone both AX and AY, first at X for definiteness. The old shadow XY has degree three and link X',l,r. Its five true vertices are distinct, so its parameter star is an embedded triangular bipyramid. The ordinary shadow collapse is legal and identifies old X,Y with the new bin R while preserving both fresh live tips.

The old red row loses exactly its XY sector. Its cyclic word becomes

    (Q_0, ..., Q_h, R).

The new live X'Y' has its two A caps and two R caps. Converting the latter produces a DISTINCT fresh red lr axis with blue cycle (R,X',Y'). Future partial visits extend this fresh active row.

If h=0, the old closed row has two sectors. Its two blue Q_0--R edges are physically different despite equal endpoint names. A 2-to-0 move at the old red axis is legal: it deletes the two sectors and coalesces those two blue spokes. It does not identify Q_0 with R or l with r. Do this before an archive merger that might identify Q_0 with current R.

If at least one partial visit occurred, the closed row has length at least three and there is no degree-two deletion. After two partial visits the native row has degree four and has20=False. A following immediate full visit produces and deletes its own new degree-two row, leaving that earlier degree-four row intact.

## Exact amortized charge and its limit

There is one active physical axis per original working edge. Partial visits fuse into it. A full visit with no intervening partial visit produces no persistent closed row: its two-sector old row is immediately deleted.

Every persistent closed row therefore contains at least one partial visit. If its intervening partial count is k>=1, its sector count is k+2. The total persistent closed-row sectors are at most three times the total partial count, and the number of such rows is at most that count. This does not give a linear global row bound. Membership runs of the child bin set inside the parent bin set can still produce many nontrivial rows.

## One guard-axis collapse has the right local support

Before the child archive's own-bin merger, an active wall has a simple blue cycle of distinct true non-fine vertices. Its red-axis star is an embedded polygonal bipyramid. The axis is ordinarily collapsible; native active axes of degrees three, four and five all have hasCollapseEdge=True.

Its star contains neither A nor B and has only l,r as fine corners. In the guard initializer these are disposable, not source stations. Such a collapse contains no passive AB cell and no protected source corner. Source order and the true bin endpoints of source spokes survive, as in [the guard forest custody statement](guard-wall-forest-and-source-index-custody.md).

This supports one chosen eligible axis for a guard-pair forest. It does not license collapsing every parallel axis: after identifying its two guards, the remaining axes on that pair are loops. The local predicate also does not by itself prove a uniform order for a collection of walls whose earlier guard identifications might change later link charts. Larger closed components remain explicit work.

## Collective collapse of the active guard forest

For the active axes AFTER the complete decreasing-bin schedule, the local condition closes under all required guard contractions. Choose the one active axis for every original working edge, and no closed-row axis. Their guard pairs form the forest in the linked guard note.

Each selected active row has actual star d_e*C_e, where C_e is a simple blue cycle of distinct true bin and final live-working vertices. Its first bin station is the child's own bin or a later full visit; the remaining bin stations are strictly later partial visits in the decreasing schedule, without repetition. The final live endpoints are fresh and distinct from all bins. No station is A, B or fine. Selected stars have disjoint tetrahedron sets: they come from disjoint cap families and the local updates never mix different families.

Contract chosen axes in ANY forest order. Earlier contractions identify only guard names, so the two ends of each remaining forest edge are still different true guard classes. Its blue cycle is unchanged and contains no guard class. A facet paired by a guard-axis collapse has one guard and two blue corners. An INTERNAL facet of another selected axis has two distinct guards and one blue corner. They cannot be the same physical facet. Thus no earlier collapse removes a cell or alters an internal pairing of another selected star.

Every remaining star still has distinct parameter vertices and its polygonal-bipyramid chart. Its boundary triangles have distinct true vertex sets, so it is embedded. Ordinary contraction is legal by the two-bank argument. This proves the collective operation inductively, with no added tetrahedra.

All removed cells avoid A, B and distinguished fine sources. The passive AB cells and their maps, and protected source-bin spokes, remain unchanged. Only guard aliases and guard-to-blue directions coalesce. This supplies the guard-forest custody conclusion for these actual active axes.

The chosen active axes disappear. Every unchosen closed axis on the same original guard pair becomes a loop at the resulting guard class. Its cells and blue cycle remain. Nothing here licenses contracting those loops or bounds their number linearly. This is the exact remaining closed-wall inventory after the active-forest deletion.

## Arbitrary bin order and independent audit

Root independently audited the collective active-axis argument. Distinct remaining guard classes, unchanged simple blue cycles and disjoint internal facets supply the embedded-star condition at every contraction.

The final active-cycle argument does not require numerical decreasingness. In any ordering of the bins, the child node's own bin visits both ends of its parent edge, so a last full event exists. The final active cycle begins at that event's permanent bin, continues through the distinct subsequent partial-event bins, and ends at the two fresh final live tips. These true names are distinct in any bin order. Thus the collective active-forest deletion extends to [arbitrary bin processing order](arbitrary-bin-order-in-clone-first-pooling.md). Decreasing order remains useful for the earlier one-row-per-cell and terminal-role bookkeeping, unless that separate certificate is correspondingly updated.
