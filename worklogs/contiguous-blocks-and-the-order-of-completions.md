# Contiguous blocks and the order of completions

Use the [middle-letter path](one-middle-letter-and-a-partition-of-the-schreier-path.md)
on $n$ spatial positions. Partition them into $m$ nonempty consecutive
blocks. Identify all block boundaries with one another, leaving every
internal gap a singleton. Write $W_j$ for the product of the signed
middle letters or blanks in block $j$ in spatial order. The generation
test is exactly that the $W_j$ form a free basis. Indeed the consecutive
boundary differences in the test are the $W_j$ conjugated by their
preceding block products, an invertible triangular change.

Here blocks may be split and reassembled in arbitrary temporal order.
A long partially filled block can cancel the same long words many
times. Its contribution to the following estimate is still only
linear in its size.

**Theorem.** There is a canonical permutation $a$ of the $m$ blocks
depending only on the order of edits and the partition. Insert the
**whole** factors $W_j$ in order $a$. The sum $R$ of the lengths
of the changes of insertion prefix satisfies
$$
                 R\le L+6n,\qquad I(a)\le L+7n.                 \tag{1}
$$
Here $D,L$ are the break count and middle length of the original
path. For prescribed $a$, at most $C^{n+d}$ orders with partitions
have $D\le d$, for an absolute $C$. The letters are witnesses and
are never counted.

The new order uses the original basis words, with no hypothesis on
their lengths. It can differ from the original order of completions.
Thus a gain from interleaving the blocks with unbounded log count per
$n+D+L$ would already give that gain in whole-block orders with the
same block words and their original measuring alphabet.

## The order of events

An edit inserts one position. A nonsingleton block is a **wall**
between its first and last edits, including the state immediately
after the first edit. Keep its opening and closing as events. Also
keep every singleton edit. Temporarily omit the intermediate edits
of walls. Add starting and ending events at exterior coordinates
$0,m+1$. The other coordinates are block indices $1,\ldots,m$.

The current walls divide the line into regions. Initially there is
one region. Opening a wall ends one region and starts two. Closing
a wall ends two regions and starts their union. Distinguish regions
by their starting event and their two bounds. In each record its
start, the singleton edits inside it in order and its end, including
the exterior events. This gives queues of events, with a split or
merge occurring in several queues.

Order all events by repeatedly taking the enabled one of smallest
coordinate. An event is enabled if all its predecessors in the
queues have occurred. The queues are acyclic because the original
timeline respects them. Every such ordering preserves the regions
and their queues. Indeed an incoming region of an enabled event has
already started and has not ended. Splitting or merging the indicated
intervals gives exactly the prescribed new regions, by induction.
An opening and closing of the same wall cannot be simultaneously
enabled. While a wall is active the region
touching it on a given side has a sequence of successors touching
it on that side, ending at its closing event. This orders opening
before closing. A remote event on one side can move in or out of
the lifetime if it shares no such dependence. The argument below
uses only the actual lifetime in the new order.

**Each active wall is crossed strictly at most once, from left to
right.** In the new order a wall cannot have an event to its right
and then an event to its left while it stays active. Otherwise
consider the first such left event after the right event. It was
already enabled when the right event was taken, since all intervening
events on the right change only queues on that side. This contradicts
the choice of smallest coordinate. The asserted crossing rule follows.
Define $a$ by keeping the singleton edits and closings in this order.

## Local products

At a state between events, the complete blocks inside a region
are exactly the complete blocks it inherited at birth, together
with the singleton edits made there so far. At a merge include
the newly complete block in the new region. These data depend only
on the queues, by induction from the initial empty region.

Between two successive events in a regional queue use the prefix
function $H(z)$ given by the product of the complete blocks of
the region **strictly before** coordinate $z$. A left endpoint has
prefix one, a right endpoint the entire product. This convention
applies also to the coordinate of a newly completed block in the
new region. Charge $d(H(x),H(y))=|H(x)^{-1}H(y)|$ between the
coordinates of the two events. Write $T$ for the sum of these
charges in all regions.

In the canonical event order, project the cursor to each current
closed region interval by clamping outside coordinates to the
nearest end. Between successive events of one queue its projected
movement has no detours. Indeed, an intermediate excursion outside
to the left is possible only from the left endpoint at the start,
since crossing the active left wall right to left is impossible.
An excursion to the right can only finish at the right endpoint
at the end, by the same rule. All intermediate events are outside
the region. Thus after removing constant steps the projection
makes at most one step between the given coordinates.

The prefix change in the complete-block list over each global step
uses the complete blocks in the half-open interval between its ends,
inverting for a leftward step. Inserting the current factor does
not change its own strict prefix. Splitting this product by regions
costs at most the sum of the projected lengths, hence at most $T$
over the whole traversal. Omitting the opening events, which insert
no complete factor, can only shorten the variation. Therefore
$R\le T$.

## Accounting for the original partial words

We show $T\le L+6n$ using the original timeline, including all
intermediate edits. Extend the motion to the exterior endpoints.
The first step costs zero with no positions inserted, and the
last costs at most $n$.

In a wall take the maximal inserted prefix and suffix, possibly
empty. Call their words $p,s$ respectively. They are disjoint
until closing. They grow only by appending to $p$ or prepending
to $s$. Thus changes in $p$ and $s^{-1}$ in the metric $d$ have
total length at most the block size, including growth from empty.

In each region replace the value $H$ at the left endpoint by
$s^{-1}$ of its left wall, and at the right endpoint by
$H(\mathrm{right})p$ of its right wall. Use empty words at exterior
ends. At each step after the edit, use these adjusted endpoints
for the clamped projection of both cursor positions. This charges
an exposed suffix on entering from the left, a prefix on leaving
to the right, and the inverse products in reverse motion.

The adjusted lengths over all projections of a step are bounded
by the middle length of the step with two possible corrections
at departure. To see this, read the crossed positions in spatial
order. Inside a region all complete blocks read together, even
over any empty blocks. An exposed suffix at the left and prefix
at the right read in this same piece. Every wall crossed completely
has some inserted and some missing positions. The missing positions
cut the pieces on its two sides apart. Indeed a missing run there
has at least one flanking gap internal to the block whenever it has
inserted positions on both sides in the list. Unattached interior
runs can be ignored. The same separation applies on approaching
an edit in a wall since its target is still missing. If there is
no complete block in a segment the exposed ends still read together
across the empty blocks.

* At departure from a wall, the cursor may omit part of the exposed
  prefix or suffix that it has just extended. The omitted positions
  are all in the new extension. On a leftward step the edit itself
  is excluded and can be one of these positions. This costs at most
  $n$ over all departures.
* At a closing edit the new region starts at the block coordinate,
  meaning just before the complete block. Moving this to the actual
  edit position costs at most the block length, hence at most $n$
  altogether.

These corrections follow by the triangle inequality on the affected
end of a product. A step staying in the same partial wall has zero
clamped movement.

Between two successive events of a regional queue the complete
prefix function is fixed. Apply the triangle inequality along
the projected cursor in the original order. At intervening edits
include changes of the adjusted endpoint where the cursor stands,
costing at most $n$ altogether by the monotone growth just proved.
Return from the adjusted to the ordinary endpoint values at births
and deaths. The two ends adjacent to a wall at opening use disjoint
parts of its word, and so do the two at closing. This costs at
most $2n$ over all walls. Together with the exterior step and
the departure corrections this gives $T\le L+6n$. The inventory
$\sum_j |W_j|\le n$ now gives (1).

## Recovering the original permutation

Record the block lengths as a composition of $n$. The following
inverse uses no letters or group information.

First recover the canonical events backwards from $a$. Flag which
events are openings. A reversed completion is given by $a$ and
creates a wall if its block has size greater than one. A reversed
opening removes a current wall. Specify it by direction and rank
among walls from the previous cursor, using unary. Across the whole
reverse traversal every wall is strictly crossed at most once, so
this takes $O(n)$ bits. Now read all the regional queues from these
canonical events.

Next recover the original sequence of edited blocks forwards.
At each step regard regions and walls as alternating slots on a
line. Indicate the signed displacement in slots from the cursor.
A wall target needs one bit to specify an intermediate edit or
closing. For a region target, its queue gives the next singleton
or opening. At a closing advance both incoming queues. Thus the
same regions and their successors are recovered successively.

Each strictly intervening wall has an internal missing run in the
sense of a run of missing positions of that block, possibly touching
one end. If the missing run has inserted positions on both sides
in the crossed list, its break is charged in $D$. A break can serve
at most two walls since any wall entirely between those two
successive inserted positions would itself have an inserted position.
At most the two extreme intervening walls can lack a flank. Hence
the number of strictly intervening walls per step is at most twice
its break count plus two. The unary displacements use $O(n+D)$ bits.

Finally record the min Cartesian tree shape in each block with
priority the local insertion time. The next edit in any remaining
missing run is the root of the corresponding unprocessed subtree.
In local time encode the target run by direction and unary rank
from the previous local edit. A missing run passed strictly between
these two edits has active flankers. During the intervening global
motion the block is unchanged. Some step must traverse the run
and both flankers, since any intermediate cursor is outside the
block. The one possible exception is a run adjacent to the previous
edit when that position is excluded by the half-open convention.
The two flankers give a break since the two distinct gaps around
that run are internal singletons. These charges are disjoint
between different local runs, blocks and local time intervals.
Thus the final data take $O(n+D)$ bits as well. The reconstructed
block sequence interleaves these local orders uniquely, proving
the count.

[Checks of the queues, projected costs and all three inverses](verify_contiguous_block_completions.py)
