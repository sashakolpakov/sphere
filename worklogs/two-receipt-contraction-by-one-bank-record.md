# Two receipt paths can be replaced by one pending bank record

This is a reference-graph reduction with an explicit geometric obligation. It targets the one-for-one source transfer seen in the single-pocket attempts. It does not assert that two suitable pockets already fit a bounded native chart.

Suppose two older witnesses Q1,Q2 have distinct receipt paths to guards g1,g2. At the current temporal node the two guards have actual private archive flags in their spatial order. Cut each receipt path once, giving one Q-side and one guard-side endpoint for each path. Reconnect the two Q-side ends to each other, through a marked bank core L_out. Reconnect the two guard-side ends through a second marked bank core L_in. The two arcs now have four retained external reference ports.

Treat (L_out,L_in) as ONE new unresolved switch pair. A recovered pairing of these cores, followed by one of the three four-port smoothings, reconstructs both original Q-to-guard receipts. The correct smoothing exists by undoing the two reconnections; it preserves all old exterior separator and event-core incidences. Thus recording the two old guards need not leave two new unresolved records. A single new bank-pair record is enough.

The new record must have the same usable format as an ordinary pending event: one bank belongs to a recoverable ordered birth rail, the other has a retained attachment to a fresh guard, and its four reference ports survive. The old Q vertices can remain as old core ports; they must not be deleted or identified. The new green connection is not assumed to exist. Its eventual recovery uses the same delayed decoder as other unresolved events. Backward decoding first resolves this newer record, restores the two older receipts, and then uses their archive order to resolve the older events. The dependency is strictly forward in birth time.

If the two processed guards are chosen consecutively in the selected ordered guard list, no arbitrary pairing of old guards is transmitted. Pair first with second, third with fourth, and so on; a list origin or a leftover choice has at most the already allowed linear/exponential cost. The two guards need not be adjacent along the full data rim, however, and this distinction is a geometric cost issue.

## The strict contraction if the native batch is supplied

At a node with P pending guards, choose the physical child containing p≥P/2. Process its guards in consecutive pairs, leaving at most one unmatched guard unchanged. If each pair creates at most one new pending event, the total after processing, before ordinary new births, is at most

    P - 2 floor(p/2) + floor(p/2)
      = P - floor(p/2) ≤ 3P/4 + 1.

Summing by temporal depth, the additive one per node contributes only O(B) over the full B-leaf tree, and ordinary births contribute O(n), where n=Bh. The geometric series gives O(n) total pending visits and O(n) batches. The usual unary-age and ordered-interleaving inverse therefore costs exp(O(n)); local smoothings add only a constant factor per batch. Terminal pending records are O(B) under the usual O(B) per-depth ordinary-birth bound, so their unrestricted terminal pairing cost is exp(O(B log B))=exp(O(n)).

If a batch costs a(h) tetrahedra, with the other established costs linear, this route retains the clock entropy exp(c n log h) whenever a(h)=o(log h). A constant-cost batch would suffice. The format and inverse, rather than just the number of geometric cuts, define what counts as a new pending record here.

The unresolved native obligation is to make the Q-side reconnection, the guard-side reconnection and the new usable bank/guard record with the claimed cost, while preserving both data children and all older cores. Consecutive guards can have a long interval of data between them. Nor does repairing two interior receipt halves suffice if the construction splits two exterior Q-side attachments again. That would fail the claimed two-to-one contraction.

## Native progress and remaining induction

The [first-live spatial fold](two-receipt-first-live-spatial-fold.md) now supplies both bank arcs under a precise source-sector hypothesis. Its ordinary two-parity chart and shields retain the outside old witnesses on one arc, the two archive flags on the other, and one new ear/guard record. Root read and reran that full chart. A second inherited-source check verifies the needed entrance sectors at a later first fold when the two older birth guards choose RIGHT and LEFT respectively. A separate [archive chord](paired-receipt-archive-chords.md) also supplies the guard-side reconnection independently of interval length.

The missing step is consequently a recursive geometric invariant and scheduling theorem, rather than the abstract two-to-one inverse. In particular the appropriate entrance sectors must recur with a finite reserve of accessible source pages, both spatial parities and the archive order must survive, and any guard-orientation choices must preserve the counted data family.
