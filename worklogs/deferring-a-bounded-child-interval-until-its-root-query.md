# Deferring a bounded child interval until its first query

This is a word-level reduction for the
[binary-parent clock mask](binary-parent-masks-remove-the-handedness-selection-gap.md).
It permits a chosen child root to occupy the parent's nearest data
position until its query, even when that child has queried descendants.
It does not supply the required native source refill.

The geometry agent proposed a simpler one-sided version: defer only
the original slots STRICTLY BETWEEN the activating parent p and its
chosen child root x. Keep x and every slot farther from p than x in
place. The deferred word together with x is one contiguous block
containing no earlier query. The same proof below applies to this
smaller block. It makes x the parent's nearest remaining original
data site and requires refill only on the parent-facing side of x.
This version suffices for the current proposed source extension.

Fix disjoint original child intervals I_x of length at most K, whose
first queried slots are x. The intervals and their original ordered
contents are common to the fixed query-forest family. Initially replace
each I_x by the single data symbol x and, if needed, a fixed bounded
number of permanent unqueried padding symbols. These padding symbols
remain attached to this same block until x. Immediately before the
clean event querying x, restore the omitted original slots on their
correct respective sides of x and in their original order. Keep any
extra padding symbols unqueried thereafter.

The modified program uses the SAME queried original identities, query
depths, and semantic temporal addresses as the original. Clean pivots
are the prescribed identities from that original program; their new
numeric offsets need not obey the old Gaussian counting window.

## Induction by ordered blocks

Before x, no original slot of I_x is queried. This follows from the
query forest: x is the interval root and all other queried slots there
are its descendants. The whole interval is contiguous in its current
ordered packet. An outside data pivot is either before or after that
entire block and sends it wholly into the same half. A dirty move sends
an entire arm unchanged. Thus replacing the block by one symbol changes
no queried identity's semantic side at any earlier transition. The
source-index pairing of packets is unchanged.

Every nonempty original half at such an outside pivot remains nonempty:
an intact collapsed interval contributes its retained representative x.
At the query x itself the original slots are restored before splitting.
Thus the original positive data halves are already retained by this
word operation; extra padding is needed only if a material flank rule
requires it.

When x is the next pivot, refill its block before taking the split.
The restored slots have exactly their original relative order with x
and with every outside slot in the packet. Their semantic L/R split
therefore agrees with the original program, including descendants on
BOTH sides of x. No slot is restored after it was due to be queried.
Continue by the same induction for other still-collapsed blocks.
Disjointness ensures that refill of one block does not change another.

This argument uses routing by pivot identity and ordered whole arms.
It does not apply a width-profile inverse to modified packet lengths.
Empty data halves can be supplied with unqueried padding for a material
scheme that requires positive arms. Such padding must be included in
the material stock rule and cannot become an extra queried slot.

## Cost and inverse

At most K original positions are restored for each retained child.
There are O(n) disjoint retained intervals, so any native refill costing
O_K(1) per interval gives O_K(n) total additional geometry. The original
Gaussian family is counted BEFORE this modification; no second random
width estimate is required. Its original ordered words and fixed forest
are still available to the logical inverse. If the material report
recovers x's original clock, replay those original words and restore
the same queried-slot record. The modification need not preserve its
old numeric offsets as material annotations.

Because K is fixed, finite local choices and the ordered placement of
the at most K restored slots cost only exp(O_K(n)) marking ambiguity,
provided their actual output occurrences are locally recoverable. This
last provision cannot be replaced by independently naming every slot
in the whole output.

## Required geometric extension

The unproved native step must keep the actual data reference on x while
its interval is collapsed, preserve the inert flanks until refill, and
insert valid fine sites and their H/D source pages on BOTH sides of x.
For the one-sided version only the parent-facing fringe is refilled;
the other side retains all its original sites and sources throughout.
The refill must preserve the existing tag edge and the actual working
source spokes of x, then allow all its later descendants to use ordinary
sources. Stellar refinement of a formal word alone proves none of
these physical edge and facet identifications. An explicit relative
replacement and custody proof remain necessary.

## Independent review

The inverse agent independently checked the contiguous-block induction,
preservation of every earlier positive half, restoration of the two
descendant sides, and reuse of the original fixed forest without the
modified material offsets. It also checked that the release and
completed-sibling inverses extend to selected nonleaf roots under their
stated actual-report hypotheses: their descendants have fixed clocks,
and strict query ancestry excludes them before the selected root.

## Independent inverse review

The inverse agent checked the whole-block induction, preservation of earlier positive halves, and replacement on both sides before the pivot at x. Complementary original depths remain fixed, so restoring the original logical words at decoding does not require storing the compressed program's numeric offsets. Release and completed-sibling causality extend to selected roots with queried descendants: their descendants have fixed strictly later clocks, whereas eligibility of each unrevealed selected root is governed by its own parent and designated release fork. The native refill still has to retain the existing w tag, original source spokes, and valid pages for every reinserted slot.
