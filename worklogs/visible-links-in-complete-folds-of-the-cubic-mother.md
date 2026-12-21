# Reading a complete fold by the opposite tree

Use the signed rotation and the complete two-vertex fold in
[the shortening theorem](shortening-complete-folds-and-counting-their-imprimitive-lifts.md).
There are $k$ pairs of poles, $2n$ darts and $n$ occurrences. Each pole of
type $x$ has degree $2d_x$. Cyclic shifts between opposite poles may
preserve or reverse order, and passages across a pair read opposite
letters in opposite directions. Orient the alternating word circuits.
The fixed involution is α and the passage involution is ψ. At a pole,
a dart is called entering if reached by α and departing if reached by
ψ. Both involutions swap entering and departing. Assume the words
are the full $k+1$ circuits of a complete fold as in the cited worklog. We require a connected plane rotation and total
signed exponent zero for each generator, as in that theorem.
In particular the repeated-face splices terminate at a connected
rotation with two darts at every pole.

**Theorem.** If $d_x\le3$ for every $x$, there are at most $C^n$ unlabelled
records. Thus this includes the six-occurrence case. More generally
the bound is

$$
                    C^n (2n)^b,\qquad b=\sum_{x:d_x\ge4}(d_x-2).
$$

All the claims are about the permutation data. The parameter b can
also be replaced by the number of explicitly supplied paired links
in any successful scheme below. In particular no bound on d_x is
needed if legal comparisons suffice.

## A second plane graph, recorded without its letters

We first prove there is a local perfect matching θ on the darts at
every pole with the following properties.

* Each θ pair has one entering dart and one departing dart. The
  pairs are noncrossing in the pole rotation. ψ carries the matching
  at one pole onto the matching at its opposite.
* Let C be the directed cycles obtained using θ instead of ψ,
  i.e. the permutation αθ on entering darts. Make a graph G with
  vertices these cycles and ports the visits to θ pairs, one per
  entering dart, in the order on C. Join a visit to its opposite
  visit using ψ, so the edge involution on entering darts is θψ.
  G is connected and plane.
* Traversing an edge of G from the visit at the signed pole x
  reads x. The image of the loop group at a vertex under this
  reading is the entire free group F_k.

For the proof, undo the repeated-face splices in reverse order.
At the end of shortening, match the two darts at each pole. Then
C consists of one directed cycle since the connected underlying
rotation is 2-regular. G is the rose, with one edge per letter.

For a single inverse splice, first leave the split poles separate.
The restored visits alternate across a pair of new poles z_1 on the
inside and (z^{-1})_1 on the outside. The surviving poles, including
z_0 and (z^{-1})_0, are unsplit at this stage and each lies entirely
on one side, with both subscript-zero poles outside. Undo any reversal
of the inside rotation, preserving all the old θ matches. Each old
fixed edge expands to a path through the restored passages. No circuit
consists entirely of such passages, since shortening did not lose a
word. In each old C cycle these new passages change side. The segments
on the inside between successive changes pair the darts at z_1.
They are disjoint paths in the inside rotation with the old θ pairs
resolved locally. This matching is noncrossing by the plane condition,
and pairs one entering and one departing dart. Use its ψ image at
(z^{-1})_1. The ψ correspondence is cyclic, so this, too, is
noncrossing. On joining the two parts of each pole, the new and old
matches occupy separate cyclic intervals. This verifies the local
conditions, including when some of the new segments are single
fixed links.

Each old C cycle that changes side is replaced by one outside
cycle and one inside cycle for each inside segment. In fact θ
closes each inside segment, and on the outside it joins the
adjacent outside ends that used to be connected through that
segment. An unaffected cycle stays intact. In G, each extra inside
cycle has one new edge to the corresponding outside cycle. Contract
all the new edges to recover the previous abstract graph. This
proves connectivity and preserves rank k. The face permutation is
(αθ)(θψ)=αψ, giving the k+1 original words. Hence G is plane.

For the group assertion let I be the indicator of the inside on new
C vertices. Replace each edge label x from v to w by

    z^(−I(v)) x z^I(w).

This only conjugates loop readings at a base vertex. All new edges
read 1 and can be contracted. On the old edges the substitution is
x → z^(−I(x)) x z^I(x^{-1}), where the indicators refer to the
surviving signed poles. The indicators on both old poles of z are
zero. This substitution is a free automorphism fixing z, with inverse
obtained by negating the exponents. Hence surjectivity persists.

## Comparing visits

Work now in the original fixed-link rotation. Represent each pole
by a disk of its cyclically ordered darts and draw the disjoint θ
segments. This only uses noncrossing orders. At either pole, build
a forest of extra links among the segments, joining distinct local
components by arcs that avoid the segments and earlier links except
at their ends. Endpoints of links are separate interior positions
on the segments. Each link is mirrored at the opposite pole using
the same identification ψ. A collection of segments joined by
links in one pole will be called a local block. The local forests,
including the endpoint orders, correspond exactly on opposite
poles.

Use the graph of αθ cycles with all currently added links as the
global components. Restriction to one pole gives the local blocks,
possibly with further identifications through the exterior. A
comparison is legal when two different local blocks at one pole
belong to the same global component and admit a new local link
between them. Its mirror is always drawable by the cyclic
correspondence. Install both links. The first link does not join
global components. The other may join two. No list of the
comparisons or their times will be sent.

The following observation is convenient. In the disk, a pair
of blocks can be joined if they touch a common complementary
region. One may choose the ends on θ segments, since each region
meeting a side of a tree link also meets segments. With just two
local blocks a joining link always exists. Indeed the adjacency
graph of the blocks is connected by taking arcs between their
interiors and recording the blocks met in order. In particular
arbitrary local forests can be completed to trees.

**Small-degree lemma.** At a pole with d ≤ 3, if distinct local
blocks belong to the same global component then some legal
comparison is available there.

Only three separate θ segments need consideration. If the two
in the same global component do not touch a common region, they
are separated by the third segment. If the third belongs to the
same global component an adjacent pair suffices. Otherwise the
two darts of this third segment are joined outside the disk by
the remainder of its αθ circuit. That circuit has no other visit
to this disk. The first two segments, being in the same component,
admit a path in the exterior between one endpoint of each, by
taking a simple path between the segments. It cannot visit the
third segment or its component. The two exterior paths are then
disjoint with interlaced ends, impossible for a plane rotation.
Equivalently, suppressing the paths gives a one-vertex rotation
with two interlaced loops. This proves the lemma.

First take d_x−2 arbitrary paired links on each letter with
d_x ≥ 4, leaving two local blocks per such pole. These will be
given explicitly. Now install legal comparisons until none is
available. Form a quotient of G whose vertices are the global
components and whose edges are the pairs of opposite local
blocks. The edges really are a quotient since the two local
forests correspond, and the edge labels still define a map
onto F_k on loops. The quotient is connected. By the small-degree
lemma and the two-block observation it is folded, since two outgoing
edges with the same signed letter at one vertex would permit a
legal comparison. A connected folded graph with this loop image
has one vertex. Indeed in a folded graph inverse adjacent letters
give a backtrack, so closed walks can be freely reduced. Every
single signed letter therefore has a closed realization of length
one at the base vertex, and connectedness leaves no other vertex.
There is exactly one edge per letter. Thus every local forest
has become a tree. This argument does not require the initial
explicit links to be productive folds.

## Decoding from the anonymous G

Encode G with its rotation but without its letters in O(n) bits,
using a spanning tree and the pairing of remaining ends on its
contour. The ports of G are now known sites. At each such port
give the ordered incidences of the extra links along its directed
θ segment and the side of each incidence, initially without their
other endpoints. The two opposing segments correspond by a G
edge, so one order bit per edge suffices for transporting all
these additional incidences to their opposite incidences.
All lists, flags, and degrees require only O(n) bits. Give
explicitly one endpoint correspondence per initial paired link,
also marking the source incidences and the initial incidences by
bits. This costs at most (2n)^b choices. The mirror is known.

For the comparison history, select a spanning forest F by adding a
link precisely when it joins two different global components,
including a forest of the initial links first. The final F is a
tree on the αθ cycles. Mark all the links belonging to it at
their ends. Every other link is called a terminal pair. On each
legal comparison the link at its testing pole is a terminal pair,
and its entire tree path consists of previously installed links.

The terminal pairs have a two-colour noncrossing division on a
contour of F. Indeed the graph of αθ cycles with all extra links
is plane, by the local constructions in the disks. Splice the
cycles along the F links using two parallel sides of each tree
edge, joining two cycles at every step. This gives one simple
circuit. The non-tree links are still disjoint, and lie on its
two sides, so those on each side do not interlace. In rotation
terms the splice takes a small band along each chosen link and
keeps its two boundary arcs where it joins the old cycles.
Each incident position on the former cycles still occurs once.
The resulting order is the tree contour in the local C orders
with a possible reversal per C, recorded by one bit per vertex.
The side of every terminal pair is marked. A high-degree tree
vertex may be expanded to a trivalent tree in its prescribed
order with all new internal edges visible from the beginning.

Use the linear-bit decoder of
[the partly visible forest](reading-cancellations-in-a-partly-visible-schreier-forest.md)
once per colour. As soon as the tree path of a terminal pair
is visible, the pair is recoverable. Give its mirror through
the known G incidences. All supplied and subsequently recovered
tree links are visible. Iteration finishes because at the first
unrecovered comparison of the true order, its testing link has
all of its path visible. The decoder never needs that order.

Finally, the trees at each pole identify the θ visits belonging
to it. The cyclic order of the original darts is obtained from
the boundary of the local tree of θ segments with the added
links, since its only leaves are the original darts and their boundary
order is the original one, up to a single orientation bit. The
α connections are the adjacencies on C, and ψ is recovered from
the G edges, sending entering to departing at the opposite
segment. This proves the stated bound.

## Where the remaining issue first appears

For d=4 the local argument really can encounter a barrier.
Take parallel θ segments with endpoints in the order
A B D C C D B A. The exterior matching can have pairs
(1,4),(2,3),(5,8),(6,7) in this numbering. It is noncrossing
and yields one αθ cycle on A,C and another on B,D. If B,D have
already been linked, the two still separate A and C in the
disk. A,C cannot be joined inside it without crossing the
middle block. This is a local obstruction. Whether it persists under a change
of the matching depends on the opposite pole and the global
fold sequence.

[Checks of the resolutions, comparisons and obstruction](verify_visible_fold_chains.py).
