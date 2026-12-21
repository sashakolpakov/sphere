# Tight chains for square systems with two independent orders

Take the [two cyclic orders on the same vertices](two-orders-on-the-same-vertices-in-the-commuting-test.md).
There are $v$ vertices, $v-1$ squares and $n=4(v-1)$ slots.
The two edges per square in A come from the matching $s$, those in B
from $X$. The four slots form one alternating circuit. Each bank
has its own vertex rotations making it a connected plane map.

For a subset of squares $F$, take the graphic ranks $r_A(F),r_B(F)$
on the two banks and $r_G(F)$ on the union of the two graphs.
Require the $v-1$ square rows of (1) of the cited construction
to be independent over the binary field. This holds at every pass
by the cofactor calculation. Then
$$
                    r_A(F)+r_B(F)-r_G(F)\ \ge\ |F|.             \tag{1}
$$
Indeed the binary span of the edge incidences on either bank
contains the square rows, since the two edges there add to the
square row. The dimension of the intersection of the two spans
is the left side of (1), by the dimension of their sum.

Call a subset tight if (1) is an equality. The empty and full
sets are tight. The number of inputs up to renaming admitting
an ordering with every prefix tight has logarithm at most
$$
                         O\left(\sum_x d_x\log(2d_x)\right),      \tag{2}
$$
where $d_x$ are the positive vertex degrees. For example one can
fix the degree list in this estimate. In particular this gives
an exponential bound at bounded degree. The encoding counts each input by choosing one certificate.

## A bridge at every tight step

At a prefix use the partitions of the vertices by components of
the A edges processed and by components of the B edges processed.
Call these the bank blocks. Use also the **joint components**,
those of the union of the processed banks. A step joining $q+1$
different joint components has sum of bank rank increases
$$
                              d=q+1
$$
by tightness. Here $0\le q\le3$.

At least one new edge on one of the banks is a bridge among that
bank's edges through this step. Otherwise on each bank after
contracting the earlier blocks the two new edges would be loops
or a parallel pair. The new square row would then sum to zero on
each old block of each bank, so would belong to both old edge
spans. By tightness their intersection is the span of the old
square rows, a contradiction.

## A sufficient certificate for the full group

For one application take a possibly different order of the squares.
In each square choose either bank as its owner and distinguish its two
edges $e,f$. Maintain a forest $T$ on the vertices, initially empty.

1. The ends of $f$ are already connected in $T$. The ends of $e$
   are in different components. Add $e$ to $T$.
2. On at least one bank one of the two edges of this square is a
   bridge among the edges of the squares through this step on that
   bank.

There is no need for the bridge to be in the owner bank, nor for the
component containing $f$ to meet $e$.

Use the external $g,h$ products of the two-order construction.
On bank A read the $h$'s in reverse vertex order and on B the
$g$'s in forward order. On each bank the oppositely directed
values at the ends of an edge are inverses. In a plane map with
these vertex products every bridge has trivial value. Indeed,
the values can be integrated on the faces. Assign potentials
along a spanning tree of the dual. The other edges form a tree
in the primal, since a cycle there would separate the dual tree
and the size is correct. At a leaf of the primal tree the vertex
product forces the remaining edge to have its prescribed value,
by telescoping of the successive face differences. Continue to
the end, component by component. A bridge has the same face on
both sides.

Delete squares in reverse processing order. A bridge forces all
four $g,h$ values of its square trivial. Deletion leaves the same
product equations on the remaining plane maps. Once all these
values vanish the internal rectangle calculation gives one value
$w$ per vertex and the equation
$$
                        w_i^{-1}w_{si}=w_{Xi}^{-1}w_{sXi}
$$
for every square. Equality on the ends of one edge on either bank
implies equality on the ends of the other edge on that bank.
Reading forwards along $T$ proves that all values agree.

This certificate also gives a tight order. At every step the
$T$ partition refines both bank partitions. Indeed on the owner
bank $e$ is present, and on the other bank its two ends are
connected through the old component of $f$. Make a bipartite
multigraph $H$ on the A and B blocks with one edge per component
of $T$ between its containing blocks. Its components are exactly
the joint components. Then $H$ is always a forest.

In fact let $U,V$ be the components joined by $e$, and $W$ the
one containing $f$, allowing $W=U$ or $V$. Suppose the owner is A.
In $H$, $U,V$ cannot be parallel edges. Otherwise on A both new
edges would be internal, and on B the two would be internal or
join the same two old blocks. No bridge would be possible. Now
identify the left ends and the right ends of $U,V$ and replace
the two edges by one. If they shared an endpoint the cycle rank
is unchanged. Otherwise the cycle rank either stays the same
or rises by one, according as their components were distinct or
equal. Finally identify the B end of $W$ with the common B end
of $U,V$. This too cannot decrease cycle rank. This is precisely
the update of $H$. Its final graph has one edge, so it was a
forest throughout. Counting vertices, edges and components in
$H$ gives equality in (1) at every step.

## Chords within the old components

Return now to **any** tight order. For each step on each bank draw one
chord for each edge whose ends are already in the same bank block.
These are ordinary splits of a cycle of the current rotation times
the processed matching. This follows by the plane equality, or by
deletion of the unprocessed edges. There is one extra convention.
When the two edges join the same two distinct bank blocks, draw
**two virtual chords**, one joining their two sites on each block.
Use just one of the actual edges for the bank merge forest. In
every other case use all actual edges that join blocks for that forest.

On the four slots of a square take connected components of the
chords of both kinds from both banks. These groups are exactly
the classes of slots belonging to the same old joint component.
Indeed each chord stays in one such component, so there are
at least $q+1=d$ groups. With no virtual chords we have $4-d$
ordinary chords, a proper subset of a four-cycle, giving exactly
$d$ groups. A parallel pair is possible on at most one bank by
the bridge assertion. In that case there are $5-d$ chords, two
disjoint virtual ones and at most one ordinary one, since the
other bank has a bridge. At most one chord is redundant, even
if two coincide. Thus again there are exactly $d$ groups.


## Parallel layers

For every chord, ordinary or virtual, take the path in the earlier
merge forest of its bank between the vertices of its endpoints.
Require its square to follow the squares of that path. Give each
square layer one plus the maximum layer among its required
predecessors, using zero for an empty maximum. The layer order
preserves all the chord descriptions above.

Indeed on either bank the marked merge edges form a forest.
Every ordinary chord stays internal by its path. For a pair
of virtual chords both internal paths remain, and the chosen
merge edge joins the two blocks, so the second crossing is
still parallel to it. Thus at every layer the previous bank
blocks are the components of the marked forest edges already
processed. The marked edges of that layer on these blocks form
a forest.

For joint components the corresponding argument is as follows.
In the original order choose $q$ edges in each joining square
connecting its $q+1$ groups as a tree. They make a single forest
throughout the original order. At the start of any reordered
layer, each group of a square in that layer is connected by prior
edges since its chords have their paths. Induction thus identifies
the joint components after each layer with those of the chosen
joint forest. Consequently in each layer the joining squares form
a hyperforest on the input joint components. Explicitly the
bipartite graph of input components and joining squares, incident
once per group, is a forest. Each square with just one group
takes place inside a single input.

## Decoding the chord groups

All vertex slots and both cyclic orders at each vertex are given
locally. The initial cost, apart from some time marks below,
fits (2). This includes an ordered listing of positive degrees
and the local permutation of each slot list. Also give at each
slot its role in the four positions of its square, the partition
of these positions into groups, and the ordinary and virtual
chord types there. This finite alphabet does not name any other
site or square.

Consider a layer with its input joint components already read.
A group is active if one of its chords has a path using the
immediately preceding layer. At layer one call every group with
a chord active. At layers above one every square has at least
one active group by the definition of the depth. A square with
no chords, hence four singleton groups, is always in layer one.
A passive group needs an anchor, for which
one specified slot is sufficient. We account for these below.

In each bank all the chords of the layer are noncrossing splits
on the starting cycles, including the virtual chords. One way
to see this is to keep just the earlier edges and this layer and
contract the earlier components for the purpose of counting joins.
The current connecting edges form a forest except for the parallel
copies just described. To check the chords at one starting component
one can delete the rest of the forest, keeping the pairs of edges
to adjacent components. At each such neighbour both contacts are
on the same cycle, since after one joining transposition the
second must split. Pairing these contacts at the starting component
has exactly the effect on its cyclic order of a split, with the two
arcs from the other cycle inserted. The other neighbours are
distinct by the forest property. Thus any two crossing chords at
the starting component would contradict plane equality on this
submap. Ordinary internal splits obey the same argument.

Use the [marked split code](tight-chains-of-prefixes-in-the-free-mother.md#coding-noncrossing-splits-using-the-marks)
on each bank. Mark every slot initially in layer one. In later
layers mark the slots used at the immediately preceding layer.
Each active group has a chord on some bank with a mark on each
of its two closed arcs. Indeed before the preceding layer its
ends were in different bank blocks by the merge path. The only
arrows that could have changed since then leave marked sites.
Read such a chord to begin each active group. The choices of
which chords to begin with are made by the encoder. For passive
groups the additional paid anchor marks supply a starting site.
In the following rounds mark the known sites on both banks and
read chords with a reached endpoint. A marked endpoint belongs
to both closed arcs. This reaches the entire group after a
constant number of rounds, including singleton groups supplied
by anchors. The chord components themselves give the grouping.
A constant number of marking flags per slot suffices. All chords
on a given bank are disjoint as pairs of slots, so doing them
in rounds preserves the noncrossing split property.

The cost is linear apart from the change of the sum of logarithms
of cycle sizes during splits. To check its amortization, after
splitting perform the merges on the forest of bank blocks. For
a virtual pair the actual transpositions $(a\,c)(b\,d)$ replace
the virtual splits $(a\,b)(c\,d)$ by applying $(a\,d)(b\,c)$
afterwards. Thus at most two merges are performed for each forest
edge. They are indeed merges. The number of splits and the number
of merges have each been increased by one per virtual pair,
and the final cycle count is prescribed by planarity. At a
forest join of coarse sizes $P,Q$, each of the at most two
merged pairs of cycles has one size at most $P$ and the other
at most $Q$, since the four ends before the first join are in
four different cycles in the virtual case. To see the latter
directly, virtual splitting separates the two ends on either side.
Any earlier forest joins to other blocks attach disjoint cycles
and cannot identify them. Each loss of logarithmic potential is
therefore at most
$$
              \log P+\log Q-\log(P+Q).
$$
These losses sum to $O(n)$ by telescoping on the coarse
components, with the factor of two allowed. The final cycle
potential is $O(n)$ too. This proves the required total cost
for the split descriptions.

## Joining anonymous inputs and paying for the anchors

Here are the naming and timing details of the code. At each
layer, for each output component having some activity, root
its incidence tree of inputs and joining squares at a largest
input, by total number of slots. This includes the one-input
case with just internal activity. Every other input is a child
at that layer. A child of size $s$ is contained in an output of
size at least $2s$. Consequently
$$
                  \sum_{\text{children}}\log(2+s)=O(n).          \tag{3}
$$
Charge the logarithm uniformly over its slots. For a fixed slot
the sizes at which it is so charged at least double, and
$\sum_{j\ge0}(j+1)2^{-j}$ is finite.

Give the parent group at each child input by one local slot
position, costing (3). This also supplies its anchor if passive.
Every remaining passive group is on the parent side of a joining
square, since a square with only one group has an active group.
Mark one such slot at its original vertex, with the absolute
layer $t$ of its use at cost $O(\log(2+t))$. This is affordable.
At layer one this is constant cost. At every later layer there
is an active group at a different input of that very square,
necessarily a child. That input already contains the chain of
$t-1$ preceding squares ending just before this layer, by the
merge paths used for the dependencies. It therefore has size
at least $4(t-1)$, and a child serves its parent square only
once. The cost again fits (3).

To specify an output component recursively, read its last
active layer and the rooted ordered incidence tree of that layer.
Read its input components with their own histories in traversal
order. Blank layers are omitted. An input of size $s$ has last
active layer at most $1+s/4$ by the same predecessor argument,
so each child's last layer is affordable by (3). For the root
input one flag says whether it was active at $t-1$. If not,
at $t>1$ some child was active then, so the cost of giving the
root input's last layer explicitly is charged to that child.
Use layer zero for an original single vertex and specify the
final layer once. All incidence-tree shapes together cost
$O(n)$, since a nontrivial node in this recursive history
contains at least one square at that stage, and a joining square
has at most four groups.

For clarity, the order of a node's children needs no permutation
record. Decode the input components first and give each one its
current chord-group data including the parent-slot mark if any.
At an input node use the groups other than its parent that belong
to joining squares, ordered by least local slot in a deterministic
traversal of that decoded input. At a joining square order the
other groups by their first role among the four positions.
Local slot types identify the parent role and the number of
children. Using this convention to order the incidence tree
matches each group to the intended square. The positions in
that square give both full matchings. There is no circularity
in choosing the traversal. Input labels can be fixed recursively
from their histories before their outgoing attachments are used,
with leaves ordered by the initial local positions. The time
marks at original slots do not participate in this labelling.
After the layer, update the two permutations by the actual edges.
This reconstructs the input up to renaming and proves (2).

[Checks](verify_mixed_closure.py) reconstruct both permutations and test the layer and size charges.
