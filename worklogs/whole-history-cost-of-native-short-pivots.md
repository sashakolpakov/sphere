# Price an entire history of actual short native destabilizations

Fix L. In a native sphere chart with its full two-ball alpha system,
allow successive single-pair destabilizations with alpha length
2<=l<=L: a native singleton beta, or one of the prescribed wave
disks constructed in the [four-flag](odd-pivot-matching-with-long-opposite-returns.md)
and [six-flag](short-row-matching-from-signed-row-conservation.md)
lemmas. Use the full crossing grid in each cap, retaining every old
blue trace with red crossings. The [cellularity lemma](cellular-sphere-core-after-odd-pivot-matching.md)
makes each positive-genus output an actual four-colour sphere chart;
in particular no cellular repairs or blue doubling are performed.
Treat a proposed final genus-zero move by stopping instead at genus
one, which has an exponential dictionary.

If an N-flag input admits such a history ending at M flags and genus
q>=1, the count at these parameters is at most

    exp(O_L(N+M)) q!.

The bound has no factor for the number of rounds or for the sum of
intermediate chart sizes. With M=O(N), it suffices to reach order
N/log(2+N) genus for an exponential sector bound. No existence of a
history reaching those terminal bounds on every sphere is proved.

## Crossing count pays the connected grid moves

For a native singleton whose beta has d flags, l+d-1 old crossings
are deleted. The l-1 other blue passages through the red core and
the d-1 other red passages through the blue core have their ends
on alternating pairs of sides of the punctured-torus boundary.
Draw corresponding parallel strands across the replacement disk as
a full (l-1) by (d-1) grid, preserving their orders on the four
intervals. Hence the change of total flag count I is

    Delta I = (l-2)(d-2)-2.

For l>=4, both the old crossing-star patch and the new grid are
connected; d is even and at least 2. The usual bounded-width grid
compiler takes O_L(1+d) connected reversible local edits. Its frame
has the at most L old red-core slots and their outside stubs, and
the cursor scans the beta circuit, replacing each slot with its
constant-length row and attaching incoming frontier edges. A temporary
cursor-to-frame pointer joins the end stubs locally. This is the
[finite grid compiler](short-return-generalized-dipole-sweep.md).
Unchanged outside corners and any self-identifications of port edges
are carried with their original port identities. In particular the
number of edits is O_L(Delta I+3).

For a wave first overlay the chosen blue dual gamma as a new curve.
It follows a bounded number of alpha subarcs and retained subarcs on
its assigned B. Every old crossing on a retained B subarc except
O_L(1) endpoint sites gives a transverse crossing on gamma. Thus its
whole carried route has O_L(1+delta) occurrences, where delta is its
actual red degree. A bounded-degree cursor follows this native route
in the local ribbon graph, inserts parallel crossings on the approached
red strands and joins them in order; its retained starting pointer
closes the path. Temporary crossing/side/curve roles distinguish
gamma and the unchanged old track. All edits have connected bounded
support in both directions. The full red multicurve has mod-two class
zero, so delta is even and at least 2 given its single pivot contact.

Now remove the alpha and gamma. Counting the added delta contacts
before the ordinary singleton formula gives

    Delta I = l(delta-2).

Equivalently, all l old blue passages and delta-1 other red passages
remain, while l original alpha contacts are lost. The cap is a
connected bounded-width grid. The overlay and cap together cost
O_L(1+delta)=O_L(1+Delta I). On every surviving true blue circle
these moves replace specified intervals of slots in their original
cyclic order; two different outside blue names are never joined.
Clearing zero-flag traces carries no crossing-graph data.

For l=2 the two old alpha slots meet distinct beta circles (odd
matching). Their lengths a,b become one circle of length a+b-2.
In the width-one grid the other a-1 slots are just carried around
the splice in old or reversed order, without changing their
opposite alpha paths; cyclic strand directions can be chosen once
per circle. The raw splice has Delta I=-2. Reverse reconstruction
must reach two possibly distant cuts. We price that distance below,
rather than claiming a bounded connected inverse splice.

There are at most k-1<=N such genus-decreasing moves in total. The
sum of 1+d or 1+delta over all non-length-two grid moves is O_L(N+M):
sum their bounds by the change of I, add the 2 per intervening
length-two move, and telescope. This also bounds the number of
individual slot changes and changes of log row potential at these
moves.

## A logarithmic price at each two-slot splice

Use as working state the connected crossing graph with its two local
pairs of opposite strand germs. Globally orienting the blue circles is
unnecessary: at each native occurrence distinguish its two blue germs
and use the same side convention on its tower. A reversed piece of a
spliced circle retains all its interior unoriented adjacencies. Colour
phases on the original red and blue circles cost O(N) when recovering
the native input. No cyclic reorientation of all slots in a long circle
is a grammar operation.

Write Psi=sum_B log(1+deg B). A two-slot splice drops it by

    log((a+1)(b+1)/(a+b-1)) >= log(1+min(a,b))-log 2.

At every other move its possible increase is O_L(1+d) or O_L(1+delta).
Only the deleted true beta, if any, and the O_L(1+d) or O_L(1+delta)
changed slots can affect it: surviving blue strands retain their
individual circles and are continued in the original cyclic order
through the grid. A unit insertion or removal changes log(1+degree)
by at most log 2. As Psi_initial<=N and Psi_final>=0, the total of
log(2+min(a,b)) over all two-slot splices is O_L(N+M).

The two splice sites can be reached and their marker lists reorganised
with expected work of this logarithmic order, using a bounded-degree
auxiliary graph. Fix the true entire history independently of the
following height choices. Give every born slot an independent geometric
height H with Pr(H>=j)=2^(-j), j>=0. Untouched occurrences retain their
heights. Across a width-one splice retain the surviving slots from
both rings; their true opposite alpha continuation and their within-piece
adjacencies are the same, regardless of which beta name is retired.
For a genuine grid all its new interior vertices may be fresh. Thus
at each predetermined state the heights on the current slots are still
independent with this law. Give a slot one vertical tower through height
H, with at level j a doubly linked circular list of exactly the slots
on its beta circle of height at least j. A one-member list can use a
self-loop. The marked side at a tower determines which local germ
a level-j link follows. All vertices have uniformly bounded degree.

Here are three elementary edit estimates.

1. In an interval of n consecutive slots, the end slots can be joined
   inside the tower graph in expected O(log(2+n)) steps. From each
   endpoint climb, advancing inwards on level j to the first slot that
   can ascend, until the maximum height in the interval. Connect the
   first and last maxima on that level. Conditional on the level-j
   member set, its level-(j+1) subset is independent fair thinning.
   The expected number scanned from either end before the first retained
   member, including a failed scan, is at most two. This applies from
   the first level-j member on that side, which is exactly the one at
   which the climb arrives. The probability level j is present is at
   most min(1,n*2^(-j)). The terminal segment on the maximum level is
   charged to its failed thinning scan. Summing proves the estimate.
   A grammar walk may guess the path and stop at the correct endpoint;
   the bound concerns a witnessing derivation and requires no comparison
   oracle or numeric coordinate.
2. At two designated cuts of a circle, split it into rings of positive
   sizes a',b', or reverse this join. Only levels present on BOTH sides
   change adjacency. Use up to four linked cursors, one at the first
   and last available slot of each side. Ascend by scanning inwards
   over that side's current-level members to their first/last tower
   continuing upwards. A side can be scanned only to its known other
   endpoint. If either side has no continuing tower, all higher levels
   need no edit. The conditional fair-thinning bound gives constant
   expected scans at each level where both sides are present; this
   event depends only on lower levels and the current member sets.
   Its probability is bounded by min(1,min(a',b')*2^(-j)). The
   total expected scan and link work is O(log(2+min(a',b'))).
   Save next-level cursors before replacing the old cross-cut links;
   only the two cyclic adjacencies at the cuts change at each involved
   level. The endpoint-location path from item 1 is needed when,
   in the reverse direction, the cuts start far apart. In the forward
   direction the deleted red digon itself locates them. Remove its two
   slots before the join (or add them after the reverse split).
3. Insertion or deletion of one slot at a known position costs O(1)
   expected work. Deletion splices its known two links on each tower
   level. For insertion, ascend from the position looking for neighbours
   at the next level as above, only through the independent new height.
   Conditional on the current-level set the first next-level neighbour
   takes at most two expected steps, even on a short ring with no such
   neighbour. The costs are summed against the geometric upper tail
   of the inserted height. Empty rings and self-loops take only the
   corresponding number of tower steps. Entirely removed or born rings
   can also be scanned once, with linear expected total tower size.

All scans can retain a bounded number of temporary pointers to their
starting sites and other frontiers. Advance a pointer to a neighbouring
slot by a connected bounded-degree replacement that retains the two
endpoint germs until the needed links have been retied. Thus guessing
a site and subsequently bringing another site close by these paths
does not use a rule with disconnected support. At an ordinary grid
the incidence compiler already visits each changed native slot.
Delete and insert its auxiliary slots via item 3. Keep base edge
port registers for the bounded number of current scan positions.
Alternatively insert a new consecutive segment one slot at a time
between its two indicated old germs. All untouched outside circles
and adjacencies persist. Tower edits and bounded-width grid edits
come from a fixed finite connected port-graph grammar, in either
direction. The degree bound is independent of widths and heights:
each tower level has two vertical neighbours, two cyclic neighbours
and only a fixed number of temporary ports.

The expected total auxiliary work across the predetermined history is
O_L(N+M), by the crossing telescope and the log-splice potential.
Count also the total size of the terminal towers, with expectation
O(M). Choose a realisation within a fixed multiple of this total bound.
The terminal heights cost O_L(N+M) bits by a composition on the
canonically numbered rooted terminal slots; their links are determined
by the actual terminal circular orders and heights. The complete
genus-q meridian diagram has at most exp(O(M)) q! codes by the planar
cut-sphere argument. Start from such an augmented terminal graph.
The [connected graph-grammar endpoint estimate](../positive-dipole-descendants.md#counting-additions-with-arbitrary-colours)
bounds all endpoints of O_L(N+M) local edits from it by exp(O_L(N+M)).
Erase temporary roles and supply original colour phases. This proves
the stated bound; there is no per-stage payment for an unchanged
surface or a permutation of pivot times.

## Independent review and provenance

The skip-tower access and small-side splice method adapts the existing
[positive-dipole history dictionary](../positive-dipole-descendants.md#counting-additions-with-arbitrary-colours).
Here the changing native grid degrees and their exact crossing increments
pay for the intervening positive-size or negative-size reductions.
Root independently checked the fixed-history iid conditioning, the
reversible pointer implementation, the cost of specifying the terminal
towers, both telescoping budgets and the even positive wave degree.
It checked the external endpoint theorem directly: it allows a fixed
finite set of connected-left-side port-graph productions and bounded
degree, including loops, multiple edges and the finitely many local
coincidence patterns of the cursor edits. The productions need not
increase size. [Sleator–Tarjan–Thurston, Theorem 2.3](https://www.cs.cmu.edu/~sleator/papers/evolving-structures.pdf#page=5)

Only inputs admitting the prescribed bounded-L history to M flags and
genus q have the proved exp(O_L(N+M)) q! estimate. Existence of
histories to linearly many terminal flags and sufficiently small genus
for every sphere remains unproved.
