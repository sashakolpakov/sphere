# Moving a leaf query within its otherwise inert interval

Use the fixed original query forest of the [sparse clock family](sparse-antichain-clocks-for-the-gaussian-program.md). Let x be a selected leaf. Its original interval I contains no other position that is ever queried. Choose a replacement position w in I, possibly an added position in its fixed initial padding. Regard w as a protected DATA position throughout the modified word program; x becomes an inert position. In particular a dirty guard operation is not allowed to consume w or separate it from the adjoining unsplit data block. This is a hypothesis about the intended material implementation, not a consequence of calling a dummy a proxy.

Replace the query of x by the query of w at the same semantic temporal prefix and depth. Make this change in disjoint one-use intervals. Every other queried position keeps its original query depth.

## The queried routing is unchanged

Until the selected query, the portion of I containing x and w is an intact ordered block. Every earlier data pivot is outside I. Whole-arm dirty moves transport this block without splitting it. In particular x and w enter the same clean packet when the selected query is due.

All other positions that will ever be queried lie outside the interval between w and x. Cutting at w rather than x therefore sends each such position to exactly the same left or right arm. It only changes the distribution of inert positions. Dirty transitions depend on the designated arm indices, not their numerical widths. Induction over the temporal tree proves that ALL queried positions have the same semantic temporal addresses and depths, after the fixed renaming x↔w. No later pivot has to be guessed or rescheduled.

This is a claim about queried-slot routing. Packet lengths and numerical offsets from packet centres generally change. The original Gaussian width formula is not asserted for the modified words. That formula was used to count the input clock records; their number and distinctness survive this fixed renaming. A material scheme accepting arbitrary positive arm lengths can therefore use this routing lemma without proving a second Gaussian estimate.

## Positive arms and finite choices

At the word level both output arms can be kept nonempty by placing one protected inert sentinel immediately before and after each scheduled query position in the initial registers. These sentinels have no query clock. Before that query no other pivot lies between it and either sentinel, so the three positions stay in one intact block. Their cost is O(Q)=O(n). This does not prove a native guard initializer: source pillows, shield flanks and any added sentinels still need a compatible physical placement.

For a fixed proxy choice in each selected interval the clock records remain distinct. If the proposed geometry chooses w from at most K fixed original/padded positions per interval, for an absolute constant K, pigeonholing the proxy-choice table costs at most K^q=exp(O(n)). The [bounded padded-length mask](guard-contacts-on-a-parent-leaf-reference.md) supplies such a constant candidate count under its linear accessible-stock hypothesis. Common padding profiles can likewise be fixed at exponential cost when they are of the stated offline-stock type. No independent h-ary query time is added.

The resulting family thus retains h^q exp(-O(n)) clock records with the same complementary fixed-depth table and the renamed selected leaves. The material obligation is to provide the protected proxy's actual source, its native query flanks, and the relevant readable record. An auxiliary guard that can be selected by an intermediate dirty transition does not satisfy the lemma, even when there are no intervening data queries in I.

The crossings agent independently checked the queried-slot induction, the independence of dirty arm indexing from inert widths, and the two-sentinel positive-arm construction. It confirmed that the original Gaussian estimate counts the fixed input clocks and need not be re-proved for the modified numerical widths. This review retains the explicit physical protection and native-flank hypotheses.
