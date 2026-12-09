# Tree fibres of the monotone cohort disk complex

The embedded gap-disk complex has a continuous height map whose
regular fibres are trees. Its bin events collapse one connected
incoming subtree and expand one connected outgoing subtree. There
are only twice as many noninitial fibre-edge births/deaths as gap
disks. This describes actual geometry inside the supplied complex,
but does not price the relative ribbon registration at a bin event.

Use the exact physical cohort-edge distinction and the embedded
midpoint disks of `sparse-run-cohort-disks-as-free-expansions.md`.
Let P be the original bin path, K the full disk complex, and B
the number of fresh return chords/disks. Orient all cohort edges
from the larger numerical bin to the smaller one.

## A compatible height map

Give bin vertex b height b and interpolate strictly monotonically
on each physical cohort edge. A gap disk has boundary consisting
of its fresh chord f and an old path I between the same endpoints.
Both boundary arcs are strictly monotone in height. Parametrize
the disk as a bigon foliated by intervals joining the equal-height
points on its two boundary arcs. This supplies a continuous height
map on the disk with no interior critical point.

The height maps agree on shared edges. Disk interiors are disjoint,
so they define a continuous map H:K->[1,g]. One can make it PL
by subdividing each disk at its boundary-bin levels. This is an
existence construction; the subdivision may have the full old
perimeter cost and is not declared a cheap mesh.

At a noninteger height t, P contributes one point. Read the gap
disks in birth order. A disk spanning t adds one point on its
fresh return chord and one interval from that point to the already
present point on its older parent path. It is a leaf expansion of
the fibre graph. Disks not spanning t add nothing. Therefore

    H^(-1)(t) is a connected tree

for every regular t. The graph is actually embedded in K: its
different interval interiors lie in different embedded gap disks.
The tree contains one vertex per active cohort edge and one edge
per gap disk whose chord spans t.

## The connected incoming and outgoing clusters

Fix an interior bin b. Just above b, consider all active cohort
edges whose lower endpoint is b. The original path supplies one
such edge. If f is a later chord ending at b, the LAST edge of
its older parent path also ends at b. The fibre interval of f's
disk therefore joins its point to an older point of this same
class. Recursing in birth order proves that all incoming-ending
points, together with these intervals, form a connected subtree
F_b^- of the full fibre tree.

Every edge of F_b^- is the fibre interval of a chord ending at b.
As the height reaches b, this subtree contracts to the actual bin
vertex b. Disk intervals attached to it from chords spanning b
remain attached; their return-edge points do not disappear.

Just below b, the FIRST parent edge of a chord starting at b
likewise starts at b. This gives a connected outgoing subtree
F_b^+, which expands from b. The critical fibre is the common
tree obtained by replacing the relevant incoming or outgoing
subtree by that bin vertex. Pass-through branches attach to b
at the critical level.

At g there is only the outgoing expansion, and at 1 only the
incoming contraction. These are the endpoint versions of the
same argument. Every noninitial fibre edge is born at the upper
endpoint of its chord and dies at the lower endpoint. Thus the
total number of these edge births/deaths is exactly 2B. Together
with the g bin levels this is O(g+B), not the sum of disk
perimeters.

## What the inherited turn controls

A disk passing through b approaches it along one incoming cohort
edge of its parent path and leaves along one outgoing edge. Its
attachment therefore has a specific physical two-edge turn at b.
The initial turn-type bound in
`initial-ribbon-change-blocks-in-the-sparse-hierarchy.md` is
O(g+B), plus word-end types. Many disk intervals can use the same
turn type. Their actual cyclic order and the attachment of old
stacks must still be retained, not replaced by their multiplicity.

Between consecutive bin heights, the abstract fibre and all its
attachment edges are constant. The corresponding part of K is
literally a tree times an open interval. Its supplied ambient
embedding gives cyclic orders in transverse edge disks, hence
a ribbon-tree product on each such regular slab. A sufficiently
small relative neighbourhood of that product has disk fibres.
This is a local product statement, not a claim that the products
already match across every critical bin with a small mesh.

At b, contracting an incoming ribbon subtree induces an order
on its external branches. The outgoing expansion has another
specified attachment chart. The embedded bin neighbourhood
provides a comparison, but the number of incoming/outgoing edges
does not bound the cost of that comparison: arbitrarily many
pass-through disk intervals can be attached to them. This is
the remaining regular-neighbourhood registration question.

## Source feet and both directions of replacement

Use the source fingers in
`gap-neighbourhood-source-ports-and-the-marked-collar.md`.
Give a bin-to-foot stub the constant height of that bin. These
O(m) disjoint actual fingers add their fixed port charts at bin
events and do not change any regular fibre tree. They remain
marked during both the incoming collapse and outgoing expansion.

In the forward direction, the tree-fibre description organizes
the old gap neighbourhood into source-free regular slabs and
bin-event charts. It does not replace the old frontier by an
arbitrarily chosen disk product: its two side collars and marked
source feet still have the supplied actual maps.

In the reverse direction, the free disk/chord order reduces K
with its source fingers to the bin-path comb. The tree-fibre
description makes clear that only O(g+B+m) combinatorial events
are essential. To obtain a size bound, one must still provide a
small mesh or common ribbon tree comparing the actual event
frontiers with the chosen comb neighbourhood. No cost below
m log log g is deduced here from the event count alone.

## The event matching has a planar dipole certificate

There is nevertheless an exact ordered-matching statement at a
bin, stronger than an arbitrary comparison of two abstract trees.
Intersect the embedded K with a small sphere linking b. Suppress
the degree-two subdivision points inside individual disk-corner
arcs. The resulting embedded planar graph has three kinds of edges.

The directions of cohort edges ending at b are joined by the
corners of disks whose return chord ends at b. They form the tree
F_b^- proved above. Directions of edges starting at b are joined
by the analogous disk corners, giving the disjoint tree F_b^+.
Every other disk that actually meets b passes through b in its
parent path. Its corner joins one incoming direction to one
outgoing direction. Disks spanning height b without containing
b on their boundary do not enter this link graph at all.

Contract F_b^- and F_b^+ AS TREES IN THIS PLANAR GRAPH. If there
are p pass-through corners, the quotient is the planar graph
with two vertices and p parallel edges. For p>=2 the cyclic
orders at its two vertices are opposite; this follows directly
by walking the boundaries of its consecutive bigon faces on
the sphere. The p=1 case has a unique matching, and p=0 imposes
none. Thus the pass-through disk branches have an actual
order-preserving matching after reversing one boundary
orientation. There is no unrecorded arbitrary permutation.

Source-finger directions are disjoint from this link graph and
lie in its complementary faces. Mark their actual face/sector
ports before the planar contractions. An unmarked bigon between
parallel arcs is a candidate common product region; a marked
face must retain its ports.

This planar contraction is an order certificate, not an instruction
to identify the incoming physical cohort edges in the ambient
triangulation. Their separate directions can be retained in small
tree-neighbourhood charts. Nor does it price the removal of the
many unmarked parallel arcs against the original exterior. It
supplies the exact two-sided ribbon matching required by such a
joint replacement, while leaving its relative mesh cost explicit.
