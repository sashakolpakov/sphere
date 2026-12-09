# A fixed balanced tree and a rank path test both growth bounds

For d>=2 let T_d be the fixed ordered binary tree on d leaves
obtained by splitting each interval into halves of sizes floor(d/2)
and ceil(d/2). Assign its internal vertices ranks 1 through d-1
in preorder. Assign its leaves, in left-to-right order, ranks
d-1+pi(i) for a permutation pi. This is a min-heap labelling.

The material record consists of a privately rooted and ordered
copy of T_d, a disjoint rooted path with 2d-1 rank stations, and
one internally disjoint tether from each tree vertex to its rank
station. All paths may be subdivided. Finite edge roles distinguish
left from right. Vertex flags distinguish ranks and tree vertices
from subdivisions. Let A(n) count pairs (d,pi) for which some
triangulated three-ball containing this marked graph has at most
n tetrahedra. Each pair is counted once, irrespective of embedding.

There is an absolute C>1, enlarged between estimates if necessary,
such that for sufficiently large n

    S_n <= C^n A(ceil(C n)),
    A(n) <= C^n sum_{j<=2n} S_j.

An exponential bound for this catalogue is equivalent to an
exponential bound for all uncoloured sphere triangulations. An
unbounded logarithmic count per tetrahedron for either gives it
for the other. The earlier sparse-run source uses varying internal
labels. This theorem concerns the separate subfamily with fixed
internal preorder.

## From a small port to a ranked tree ball

Use the [linear port reduction](expanding-theta-port-reduction.md).
For each sufficiently large n it provides a common d=Theta(n) and
at least S_n/C^n distinct numbered permutations with sphere ports
of size O(n). Its axial strand and end charts give the equivalent
disk-port model at the same order of cost. This is a ball with
ordered input and output sites on two end disks and disjoint proper
strands with the specified permutation. Its lateral annulus has no
strand endpoints. The size of both ends is included.

Glue an extra ball along the input disk. In that ball take a disk
drawing of the plane tree with its leaves just inside the input
sites in leaf order. Short disjoint stubs join the leaves to the
sites. Join each internal vertex to the contour of a thin plane
neighbourhood at its first preorder visit. Open the contour beside
the root. Following it gives the internal rank stations in preorder.
Continue the path around the remaining contour near the root and
out to an unused rim gap. Each leaf stub crosses the contour once.
Lift these crossings inside separate small three-balls. The tree,
rank path and tethers now have the required incidences.

For the relative size bound, the tree, contour, stubs, connectors
and root exit have O(d) arcs and crossings. Draw the ordered input
sites along one side and use the free side for the root exit.
Planarize the drawing and triangulate complementary regions at
cost O(d). A bounded-thickness prism over this disk lifts each
crossing in its own constant-size box. Relate the site edge to
the actual input diameter by a collar, identifying sites in the
given order. Cone the boundary of each half-disk prism, sharing
one linearly meshed rectangle on the diameter. This accommodates
the end's triangulation at O(d+size of the input end) cost.

Continue the rank path across the port's lateral annulus to the
output disk. A simple arc of length O(n) and a narrow collar
suffice. Join it to the first output site from the unused side of
the output diameter and follow all d sites in order. These are
the final d ranks. Each leaf tether continues along its own port
strand to the specified rank. The lateral arc avoids all strands.
The input ball glued to the port along a disk is a ball of size
O(n). Distinct pi are distinguished by the resulting marked
records. This proves the first inequality.

## Counting the doubles

Double a witnessing ball along its boundary. The double is a
triangulated S³ with twice its size. Mark the chosen copy and its
graph roles, including the roots, rank stations and left/right
incidences. Finite simplex and flag marks cost at most C^n. An
isomorphism of marked tables yields the same tree, ordered ranks,
and leaf permutation. This proves the second inequality without a
choice of canonical embedding or minimum-ball algorithm.

The catalogue is a common target for both bounds. Its exponential
estimate would settle the unrestricted upper problem. The supply
of small balls needed for a superexponential lower bound remains
unproved.

Here the literal size 2n on doubling uses the repo's generalized
face-pairing convention. For an abstract simplicial sphere, a fixed
derived subdivision handles cross-copy coincidences, so a constant
multiple of n replaces 2n. Finite roles on the subdivided graph
retain each decoder.

By the [collapsible-ball count](terminal-working-trees-inside-one-readout-ball.md#collapsibility-and-the-exact-sparse-family-entropy),
at most exp(O(n)) catalogue entries admit a collapsible simplicial
ball with at most n tetrahedra. Thus a uniform linear replacement
of each ranked-tree realization by a collapsible realization carrying
the same decoded permutation would imply the unrestricted exponential
sphere bound. Conversely, superexponential catalogue growth forces
unbounded ratios between these two minimum costs along a sequence
of catalogue entries.
