# Strict newest-root compression has a linear-size schedule code

This concerns one assigned-parent directory, not arbitrary paths in the
full working link and not a bound on spheres. The mutable child list of
the current root can be accounted for explicitly.

## The precise directory convention

There are m cyclically ordered unused site leaves, initially children of
one helper root. Each assigned parent pointer specifies an actual face,
not just the true name of the parent. An old helper's assigned children
are ordered around its physical radial, cut at that parent face.

To query a pair, begin with the newest root R. Promote the first leaf
top-down along its assigned-parent path. At a helper h already reached
from R, use the R contact inserted through h's assigned old parent face
and the next assigned child c. The pillow on the h radial does this:

* c detaches from h and becomes a direct child of R;
* the other children of h divide into the two inherited consecutive
  sublists on either side of c;
* the nonempty sublists belong to the two daughter copies of h, both
  assigned directly to R.

The order at R replaces h by the left copy, c, and the right copy, with
empty copies omitted if desired. The face orientations determine the
direction of this replacement. Constant local orientation flags would
give the same counting bound.

Promote the second leaf similarly. Write the pair at R, splitting R into
two sector copies, and retire the two sites. A two-edge tree slit through
one spent endpoint creates the next root R'. Assign the two R copies to
R'. A fresh root thus has at most two assigned children. A fixed number
of additional spent-endpoint directions is harmless if they do not
freely adopt old nodes through previously unassigned contacts.

All accesses use these assigned parents. One cannot instead choose an
old contact to R elsewhere in h's link, jump through an unassigned edge,
or adopt arbitrary new children at a retired origin. Those are different
algorithms. Let S count interior-helper promotions; counting the endpoint
edges too changes S by O(m).

## Retired origins have plane elimination scripts

Give each helper the origin of its newest-root birth; sector copies keep
that origin. An origin gains children only while it is the current root.

Suppose a retired origin starts with d ordered children distributed
between its two retirement lists. A visit detaches one child and splits
the others into two consecutive lists. Every original child can detach
at most once. Until detachment its node and list position remain fixed:
top-down access cannot operate inside it without selecting it first.

Encode one list's future history as a plane hierarchy. A node is either
an untouched interval, or an activation selecting a singleton between
two recursively encoded remaining intervals. There are at most d
activations. Mark the d child positions in original order and use
parentheses and finite node types. This takes O(d) bits, including lengths
and orientation. No activation times or global child names are needed.

When the decoder visits a daughter interval, its script root specifies
the next selected child. Interleavings between different copies come
from the global replay; they need not be stored in the local scripts.

## Current-root arrivals have a paid pointer cost

Let s_j count promotions during pair j. Apart from the initial root, R
starts with at most two assigned children. A promotion replaces a root
child by at most three children, increasing the list length by at most
two. Its retirement list therefore has length

    d_j <= 2 + 2 s_j.

Removing the queried endpoints only decreases that length. Including
the initial list of m sites, the sum of all origin-list lengths is
O(m+S).

Only the starts of the two endpoint paths need extra choices. The first
selects one of at most two root children. Old-origin scripts determine
every subsequent child on that path; local moves update the root list
deterministically. Before the second path, that list has at most 2+2s_j
children. Its starting choice takes O(1+log(1+s_j)) bits. Subsequent path
choices again come from the scripts. Reaching an unused site ends the
path immediately.

For the initial root the two starting choices cost O(log(m+1)), covered
by initialization. All finite flags and self-delimiting lengths take
O(m+S) bits in total: log(1+s_j)<=s_j and there are m/2 queries.

## Replay and consequence

Supply origin scripts in root-birth order and the two starting choices
per query. Start with the ordered sites. Replay promotions using the old
scripts. Each local sector update determines the mutable root list and
the daughter intervals. The reached sites determine the queried pair.
Its write and the new-root slit determine the next two initial children.
When the origin retires, attach its supplied script to the now known
child positions. This reconstructs the entire ordered matching schedule.

For an absolute constant C, the number of unordered matchings admitting
any such schedule with S<=L is consequently at most

    exp(C(m+L)).

Choosing the schedule offline does not evade the bound: every short
schedule has such a code, and forgetting its query order only decreases
the number of outputs. There are (2n-1)!!=exp(n log n+O(n)) matchings on
m=2n sites. Thus all-matchings performance O(n log* n) is impossible for
this strict model; indeed the fraction admitting S=o(n log n) tends to
zero. With constant native cell cost per promotion and query, this model
alone cannot have record entropy divided by cost tending to infinity.

This does not constrain other material contacts retained by the moves.
A shortcut can change the assigned-parent corner or put a previously
unrelated child into an old origin. The fixed consecutive-list script
then ceases to be this decoder. Full 3D lookup paths that can change pole
at each face are explicitly outside the theorem.

The origin idea occurs in the earlier
[rooted tree scheduler](receipt-writes-along-trees-in-a-single-vertex-link.md).
The additional point here is the accounting for children that arrive at
the current root during top-down compression.

The receipts agent independently checked the proof and its physical
splitting convention. In particular, top-down access must detach a child
before changing it internally, and d_j<=2+2s_j accounts for every arrival
at the current root. Their separate nonmonotone-contact implementation
uses unassigned faces and source copies and is not covered here.
