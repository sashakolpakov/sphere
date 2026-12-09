# A long opposite meridian can block disjoint short-row packing

Use the native bipartite four-colour chart. An alpha curve is an alternating
01 cycle, a beta curve an alternating 23 cycle, and their common flags are
their actual transverse intersections. Length below counts flags, on both
shores. A collection of alpha curves has disjoint supports if no beta curve
meets two members of the collection.

## The cost of a given packing

Fix L. In the short-row extraction of
[the uncontracted core](keeping-the-uncontracted-beta-side-of-a-sphere-core.md),
suppose a disjoint-support set R of alpha curves of length at most L is
already supplied. Use only the previously justified local fillings
(primitive cancellation or the intrinsic longitude when the residual
frontier is a torus). The total flag and annotation cost of this single
extraction is O_L(N) for an N-flag input, even when some beta curves are
arbitrarily long.

Indeed the co-core slides, or the capped linear combination for a torus
longitude, use at most a constant depending on L parallels of each
supporting beta curve. The connectors follow the selected alpha and its
cap, whose relative combinatorics has size O_L(1). Thus all new crossings
are charged to O_L(1) times the sum, over the actual supporting beta
names, of their original numbers of occurrences. The names used by
different rows are disjoint. The sum is at most N. The neighbourhood cuts
cross each excluded strand at most twice, hence have O(N) total crossings.
The boundary repair fingers use the path-of-arcs construction in the cited
note, so these crossings likewise have bounded total reuse. Each
separate retained-row chart has genus bounded in terms of L, since the
local handlebody rank is at most L/2. The fixed-genus drawing dictionaries
and the marked whole-patch inverse have exponential total cost in these
inventories. This is a cost statement for the stated one-step extraction.
It requires an independent estimate of the number of rows in the packing
before it can give a fractional genus drop.

If a disjoint-support packing of eligible length-at-most-L rows is maximal
and has r members, their at most Lr supporting beta names hit every eligible
row. The following spheres show that even a single such name can hit all
rows in a bigon-free chart.

## A family with genuine singleton intersections at one common name

For m at least two, start from two simple circles alpha and B on a sphere
meeting transversely in 2m points. For example take alpha to be an equator
and B a small periodic graph around it alternating between its two sides.
Their union is a connected cellular diagram; both disk systems divide the
sphere into two disks. Colour their edges alternately by 0,1 on alpha
and 2,3 on B using the boundary sides of the opposite circle. The result
is a contracted bipartite chart of the genus-zero splitting of S^3.
The following moves are all inverse proper 23 two-dipoles. An odd
consecutive subpath of an alpha cycle has a 0-edge and a 1-edge as its
two exits. Cut these edges, put one new flag on each side, and close each
side to an alpha cycle using its new flag. The two new flags are joined
in both colours 2,3. They lie on distinct daughter 01 cycles, which is the
properness condition. No old 23 edge changes.

First cut off a single original flag as a one-flag subpath. This produces
a two-flag alpha leaf. The other cycle has one new flag w followed in
cyclic order by 2m-1 consecutive original flags. While this run of
originals has at least three flags, cut off its first original flag x as
a singleton. On the continuing cycle a fresh flag w' occupies its place
between w and the remaining originals. Cut off the consecutive triple
(w,w',y), where y is the next original flag. This produces a four-flag
alpha curve. The continuing cycle again has one new flag followed by a
run of original flags, shorter by two. Stop with one original flag and
one new flag in the continuing cycle.

Every final alpha has length two or four and meets the original B exactly
once. The splitting history has 2m terminal alpha curves and 2m-1
splits. Each split creates one beta digon. Its ends lie in opposite
daughter alpha cycles and remain in distinct descendants until the end.
Equivalently, joining final alpha vertices across beta digons gives a
tree: splitting one vertex partitions its old incident edges and joins
the two new vertices by a single edge. Thus every pair of opposite
curves meets at most once. In particular no alpha/beta bigon exists,
including one with other curve segments in its interior.

The final chart has 6m-2 flags, 2m alpha names and 2m beta names.
Precisely one beta has length exceeding two, namely B of length 2m.
Every nonempty disjoint-support alpha packing has size exactly one.
This defeats a uniform packing estimate based on the number of long
opposite names even after all cancellable bigons have been removed.
The marked proper dipoles recover the genus-zero input at exponential
cost in the flag count; the example supplies no lower bound for
unrestricted encodings of spheres.
