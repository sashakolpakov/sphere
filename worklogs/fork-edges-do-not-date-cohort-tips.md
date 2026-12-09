# A named temporal fork edge does not date every attached receipt

Consider an abstract ordered vertex-split process on the full binary
tree of height h and B=2^h terminal positions, with n=Bh. Initially
there is one working pole. At each fork, keep its old pole on one
side, create a fresh pole on the other, and add a distinct edge between
them. An inherited tip is a distinct material leaf joined by an edge
to its working pole; a vertex split sends that edge to the side of its
specified terminal. Moving a contiguous block of tips preserves its
internal order. The oldest-to-newest fork edges, their directions and
their exact places in the labelled temporal tree may all be specified.

Allow a fork to insert one new tip for each descendant terminal before
splitting its working pole. Within the fork their event ordinals are
the fixed left-to-right order of its descendant terminals. Each tip
may be inserted at a chosen position among the inherited tips of its
own terminal block, without reordering any inherited pair. The two
child blocks are contiguous. A marked root origin gives a linear order
at each pole; placing fork skeleton germs outside its tip interval
also fixes a compatible cyclic order if a ribbon tree is requested.

Give terminal j an intrinsically ordered set of h distinguishable
data tips t(j,1),...,t(j,h). These can be independently named in this
obstruction, or anchored by a fixed oriented path; no free permutation
of indistinguishable data is being counted. For each j choose an
independent permutation of its h temporal ancestor depths. At each
fork insert, for every descendant j, the tip assigned to that fork's
depth, in increasing j order. Insert it at its final position in the
block for j, between the appropriate tips already present. Order the
whole pole list by the terminal indices and then by the tip indices
within each block. At the split retain the whole contiguous child
sublists on the indicated poles. Induction preserves this order.

All histories therefore give exactly the same named fork-edge skeleton,
the same fixed event counts and ordinals at every node, and the same
ordered data-tip incidences at every final pole. The number of distinct
birth-to-data assignments is exactly (h!)^B within the displayed
choices. Its logarithm is n log h-O(n), even if every fork name and
terminal data-tip position is supplied. For the projected forest
alone, contracting an already named deepest fork cannot distinguish
which tips had existed before that fork.

This result concerns the record-tree projection and its stated
order-preserving insertion freedom. It constructs no native sphere
and imposes no arbitrary-insertion hypothesis on the actual gate.
A fixed inherited/born endpoint rule, an actual position on an
immutable historical rail, or a direct connection to an ordered
pending bridge can distinguish the histories. One representative
edge per fork costs O(B log N) bits but it cannot replace such an
event-level constraint in a proof of the inverse.

Root independently checked the terminal-first total ordering, the
stable insertion of each tip at its final position, the contiguous
child splits and the (h!)^B distinct depth assignments. Its review
retains the explicit arbitrary-position insertion freedom and the
scope as an obstruction for the forest projection.
