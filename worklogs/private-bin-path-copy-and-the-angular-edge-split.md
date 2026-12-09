# A private bin path: constant copying cost, angular contraction cost

For one permutation block the ordered physical root-bin path can
register every label. A private copy of that path, with one marked
attachment to each final working vertex U_j, would retain the word
after the original bin vertices are contracted. There is a precise
local copying gadget. Its remaining cost is the angular division
of each old path-edge star, not the size of the new private graph.

## A small actual vertex chart suffices to make the private ports

At each bin R_j, suppose an ACTUAL disk D_j in link(R_j) has been
supplied, with its incoming path-edge direction, outgoing direction
and final-tail direction U_j on its parameter boundary. Count its
triangles and boundary edges, including their physical occurrences.
A tree in the link does not by itself supply this small disk chart.

Clone R_j over D_j to a private p_j:

    R_j*D_j -> p_j*D_j union (R_j p_j)*boundary(D_j).

This is the ordinary relative boundary-disk cone replacement and
costs |boundary D_j| extra tetrahedra. Every chosen old port edge
R_j x stays on the exterior, and there is an actual triangle
R_j x p_j using that SAME old edge. There is also a new p_j U_j
edge at the final-tail port.

The supports must be supplied disjointly or with an audited order.
Private occurrence refinements resolve bounded overlaps at O(g)
cost; an arbitrary high-degree overlap is not declared bounded.

## Copy one old path edge using its two actual pages

For e=R_j R_(j+1), the two endpoint clones provide pages

    e*p_j,   e*p_(j+1)

on the same physical e. Insert a 0-to-2 pillow between those pages.
It adds two tetrahedra and creates the degree-two private edge
p_j p_(j+1). Centre one pillow tetrahedron at its private z_e.
Two children have corners

    p_j p_(j+1) z_e R_j,
    p_j p_(j+1) z_e R_(j+1).

They preserve the private edge through any later legal contraction
whose two endpoints are old bin vertices: each has only ONE such
endpoint, so cannot be deleted by that contraction. No private
vertex is selected. The same bounded centring of a chosen p_j U_j
cell protects that attachment. This is the edge-copy mechanism
audited in private-copy-of-the-indexed-cubic-matching-graph.md.

Thus, given the small vertex disks, copying and protecting the
ordered path and its U_j attachments costs

    O(g + sum_j size(D_j)).

The old edge degree does not enter the number of newly inserted
private cells. The copied path survives the NEXT legal old-blue
contraction. This is a positive local statement, not yet the desired
bound on the ordinary cells left after all blue contractions.

## The pillow divides the old angular traffic

The two selected pages cut the old circular link of e into two
angular intervals. Write a_e,b_e for their old ordinary sector
counts. The pillow splits e into two DISTINCT physical copies,
carrying these two intervals, plus bounded pillow/guard sectors.
For an original degree q edge, a_e+b_e is its ordinary degree.

A forest can select at most one of these parallel e copies. After
that copy is collapsed, the unselected copy becomes a loop at the
merged bin vertex. Its old sectors are not removed by that collapse.
Even selecting the better copy leaves at least

    min(a_e,b_e)

ordinary sectors on the other. A legal forest contraction and its
linear exceptional repair do not turn this remaining loop into a
second forest edge. This is exactly the angular-splitting issue in
the earlier private cubic graph construction.

If the two endpoint ports approach a common actual sector, or if
their shorter angular interval has a supplied bounded size, the
gadget leaves only bounded ordinary traffic on that edge. More
generally it gives a useful conditional contribution

    O(g + sum_j size(D_j) + sum_e min(a_e,b_e)),

in addition to the other unselected cohort-edge traffic. Neither
the small number of new private cells nor a small number of chord
endpoints alone bounds the last sum.

## What the incoming/outgoing link trees still need to prove

At a bin, the incoming and outgoing chord-end trees can connect
the relevant DIRECTION vertices using few disk-corner arcs. They
do not automatically specify a common angular sector at both
ends of the next root edge. Pass-through pages can lie between
the two selected sectors even when no chord starts or ends there.

The generic parameter obstruction is e joined to a long link
circle, with the two endpoint port pages placed far apart around
that circle. Each endpoint can have a bounded local port chart,
while both complementary angular intervals are long. The pillow
still costs two cells and copies the edge, but leaves the long
unselected loop just described. This is a local-book obstruction,
not a claim that every such arrangement occurs in the restricted
sparse-run source.

For that source the concrete remaining condition is a simultaneous
choice of endpoint disks and pages whose total shorter angular
interval count is small. A coherent common-sector rule would
settle it positively. The planar ordering of pass-through pages
is useful, but order preservation alone is not a bound on the
distance between the two chosen pages in that order.
