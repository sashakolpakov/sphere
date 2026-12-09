# Branching traffic under ordered median imports

In the [far-list median policy](weighted-median-consolidation-of-the-newborn-far-list.md),
give the k−1 targets after the initial rank zero a uniform random
order. Count a station as branching when at least two of its
structural child slots and its possible native-gap slot are
occupied. The expected total branching visits over the whole
execution are O(k log k), although a median station can receive
outside child groups and expand its complete support. This bound
does not count a long chain of physically unary stations.

## The fixed inner blocks

Record the slot order of each nonworking station by an auxiliary
binary concatenation tree. A leaf of this tree is one *slot* of the
physical station, not the descendants below the child in that slot.
When a median C accepts a new structural side group, the entire old
slot list of C stays together, including its native gap. Insert one
binary marker for the concatenation with the new outer slot. Use
two concatenations if both sides are added. Store the birth rank
cut b between the two lists and the then-pending rank word W that
they jointly occupy. Choose the cut strictly between the two
integer endpoint ranks. A concatenation onto an empty list needs
no marker. One original native gap alone likewise needs none.
Temporary F-side lists from median construction are omitted after
that construction, before the next query. The old children under C
remain intact. The O(k) list-construction operations in the
far-list ledger therefore create O(k) such binary markers.

When an ordinary query traverses a station, restrict its old slot
list to the two banks. A nonselected slot goes entirely to at
most one bank; a selected slot may have a lower and an upper
continuation. At a given bank these stay at the end abutting the
selected rank. Removing a detached terminal chunk removes an
interval abutting that rank end, including when the actual selected
slot is structural. Thus the surviving rank-set at each station
daughter is an ordered subinterval of the old unspent rank word,
possibly empty. The same statement applies to each *old block*
in its concatenation tree by intersection. The induced pruned
concatenation trees on the two sides give the new slot
representations. Subsequent concatenations add slots on the outside
of the old block and never reinsert a lost target *inside* its
representation.

In particular an old structural slot cannot expand its target
set while it still belongs to this nonworking station: a child
may accept new siblings when it is an old working-root child (or
a first-step copy), or after a native terminal detachment makes it
a root child. In either situation its older incoming edge from a
nonworking parent is absent before the import. When two copies of
one old station are later placed one underneath the other, their
old lists are still separate lists. The inner copy enters the outer
copy as one new structural *slot*, not a merger of two old slot
lists. These properties are why a fixed inner W can be used even
when the complete physical station's support later broadens.

## Record charge

Charge the one visit to the working root and the native terminal
boundedly per query. At any other visited branching station,
choose its traversed structural slot and a different occupied
slot. In the station's pruned concatenation tree choose their least
common binary marker. Both of this marker's old sides are occupied:
the query q belongs to one inherited slot of its birth word W and
some other pending y to the opposite side. If q>b, y<b. A
post-birth query at z in W with b<z<q strictly earlier than q is
impossible. Immediately before that earlier query the ancestor
copy leading to the current marker still contained the two pending
original W targets y and q. Its restriction was order-convex in
the then-pending original W targets. Consequently it also contained
z. That query split its rank banks between y and q. No descendant
inner block can put them together again. Later ambient imports add
new outer slots only. Thus q is a strict lower record in the
post-birth order of the initially pending right part of W. The
case q<b gives an upper record on the left.

At any time at most one extant copy of the marker can straddle b:
when a copy splits at a pivot its two continuing rank supports are
disjoint and ordered. A query can consequently charge a fixed
marker at most once. Conditional on its creation and the observed
prefix, both fixed rank sets have uniform remaining relative order.
The rule chooses medians from current masses and does not inspect
unseen arrival times. The expected number of possible charges is
at most 2H_k, since an ith element in a uniform order is the new
extreme with probability 1/i. Summing over the O(k) online-born
markers and adding the O(k) root and terminal visits proves the
claim. The expectation need not condition on the complete future
list of marker sites.

The same proof gives O(log k) expected charge per online-born
inner-block marker in another policy that preserves the stated
restriction, nonexpansion of old structural slots, and distinctness
of the new outside slots. A policy that transfers the internal
children of one old slot into the middle of a different old list
must verify those conditions separately. Arbitrary future-informed
choices need not have the conditional uniform order used here.

## One-slot gathering, geometric anchors and a single dominant lift

The [one-root-slot rule](one-working-root-slot-by-adjacent-attachments.md)
has the same inner-block accounting, including its optional local
dominant-child lift and internal two-bank anchors. Detaching a
selected forward continuation on a bank only trims the selected
end slot of an old list. Each exposed nonworking direction keeps
a restriction of its old slot order. When a dominant child J of
an exposed A is promoted, the old incoming A→J slot is removed.
The lower and upper A remnants are separate physical directions
holding respectively the old slots before and after that *whole
child interval*. Within each old W these are disjoint convex
restrictions, with the complete A native gap on its proper side.
Neither retained A list contains a hole. Only after the old
incoming edge is removed does J receive the two possible outer
A slots. Its own old ordered block stays intact. The later global
star or binary-median gather adds only endpoint concatenations at
its chosen receiving pieces; each was exposed to the root before
acquiring a larger support. The fresh headers and the pure far
wrapper are suppressed before the next query, so their short-lived
lists do not enter the branching tally.

There are O(1+s) exposed pieces and new concatenations at a write
with s anchors. The marker supply is therefore O(k+S) on each
execution with S total anchors. If all choices are online, charging
each marker conditional on its birth and then summing gives

    E[branching visits] = O((k+E[S]) log(k+1)).

The exposed-prefix law permits the source end to depend on the
observed query just processed, since that choice and the current
mass comparisons do not fix the future ranks. A deterministic
upper budget for S can of course replace its expectation. The
estimate charges *visits* only. It does not treat an unvisited
arc at a high-degree station as multiple cheap physical operations.

Root independently audited the distinction between an immutable inner
block and the complete station that later receives imports. An old
structural slot loses its old incoming edge before it can import a
new outside group, so that operation cannot expand the slot inside
its former parent's marker. Separate copies re-enter only as new
outer slots; they do not reconstruct a deleted middle part of an old
marker. This preserves the convexity needed for the earlier-query
contradiction. The record charge and its conditional expectation can
then be summed over the deterministic O(k) marker budget without
conditioning on future birth sites. The statement bounds branching
visits only; it gives no bound on the intervening unary corridors.
