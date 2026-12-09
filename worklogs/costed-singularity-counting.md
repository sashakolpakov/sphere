# What the independently derived singularities do and do not count

The continuous construction here is the actual piecewise-linear height on the
native sphere in [the private-height note](private-height-saddles-and-their-attaching-circles.md).
It does not use an interval-orbit algorithm or a published logarithmic-width
argument. The geometric input is the physical birth rim in the link of each
private hub, with its later face identifications checked.

Give ordinary vertices height zero, the working vertex height one, and the
private hubs increasing heights a_1,...,a_n in (0,1). Each hub's strict lower
link is its original embedded rim circle. A small level cut on its link has an
incoming annulus and two outgoing disks. Thus ascending through that vertex
adds an index-two handle; descending adds a one-handle. Above all private
heights the superlevel is a regular neighbourhood of the native maximum graph.
If that graph has cycle rank g_0, the superlevel genus at every regular level is

    g(t) = g_0 + #{j : a_j > t}.

In particular its integrated excess genus is exactly sum_j a_j, equal to n/2
for a_j=j/(n+1). This is an actual singularity calculation on the constructed
sphere, independent of the number of historical hub visits. It identifies an
O(n)-genus handlebody. It does not yet price its marked attaching curves.

## A direct test for a proposed height-only cost

Let C_d be a simplicial circle with d edges. Its suspension L_d is a sphere
with 2d triangles. Cone L_d from an interior vertex p to obtain a ball. Put p
at height zero, the vertices of C_d at height -1, and the two suspension
vertices at height +1. The strict lower link of p is C_d. For every d this
has precisely the same local annulus/two-disk handle change and the same
critical height. Subdivision in the equator changes neither statement.

Nevertheless any tetrahedral ball filling the prescribed boundary L_d has
at least d/2 tetrahedra: its 2d boundary triangles each require a tetrahedral
face, and each tetrahedron has at most four such faces. The same estimate
applies to a generalized tetrahedral filling when boundary triangles remain
distinct face occurrences. Extra interior vertices do not change the count.

Consequently no cost depending only on the number, indices and normalized
heights of these singularities can pay for arbitrary marked relative
replacements. The missing datum is the boundary marking and its geometric
identifications. This does not obstruct sharing that boundary with adjoining
pieces: a relative forest replacement can internalize many of those faces.
That is precisely the kind of additional saving the lower-bound construction
needs. The independent real-width and finite unit-sector accounts are in
[the measured-interface note](independent-measured-interface-resolution.md).

## The amount of entropy actually needed

Let F_n be a family of distinct recoverable matching records, and suppose a
relative construction gives a marked sphere for each record using at most
N_n tetrahedra. Assume the existing finite-marking recovery: a fixed unmarked
triangulation of at most N_n tetrahedra has at most exp(C N_n) n^C records,
for an absolute C, and assume log n=O(N_n). This last condition is automatic
for the native records: their linearly many distinct protected reference
edges must fit amongst at most 6N_n tetrahedral edges. Counting sizes costs
at most another factor
N_n+1. Hence some exact size m_n <= N_n has at least

    |F_n| / [(N_n+1) exp(C N_n) n^C]

unmarked triangulations. If log|F_n|/N_n tends to infinity, this is
superexponential in m_n along the obtained sizes. The finite number of
triangulations at any bounded size forces m_n to tend to infinity along a
subsequence. A claim at every large size would separately require controlled
padding; it is not supplied by this pigeonhole step.

In particular, for log|F_n| >= n L(n) and N_n <= n K(n), it is enough that
L(n)/K(n) tends to infinity. Factorial-scale entropy L(n) comparable to log n
is not a necessary target. Conversely, a smaller input family does not help
unless its geometric cost decreases faster than its logarithmic count.

The current one-sided construction supplies an especially direct possible
test: Q=O(n+H), where H is its total historical hub visits, by the exact
lower-record account in [the child-inventory note](far-hub-child-inventories.md).
Thus a family with log|F_n|/(n+H_n) tending to infinity would already suffice
after the ordinary half refunds. No such estimate is asserted here. Shared
relative replacements can succeed even when this raw-visit test does not.
