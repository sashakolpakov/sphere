# A logarithmic integral of the actual owner cycles

This note derives a sharper geometric accounting quantity directly. It uses
the native successor moves and relative ball replacements, not an external
interval-pairing algorithm.

## Keep the gate charges separate

Let G be the occupied owner-arrow graph and w_e the number of actual b
children carried by arrow e. Choose a forest F for whole-owner mergers.
Realize the other arrows by consistently ordered individual child peels.
The [physical stable-bank proof](consecutive-successor-bypass-blocks.md#few-individually-peeled-gates)
gives one active row of length 2w_e for each e outside F. Its intact bank
contacts form a simple planar graph on the two bank wedges per active row.
Every other bank sector is in an O(n+Lambda) initial exceptional inventory.

Here simplicity requires the proved unique-forest-path and ordered interval
clipping argument. A shared true owner name alone would not suffice. Root
read the direct-parent, continued-spoke and link-sphere arguments, and
crossings independently checked the following sharpening.

Retain the individual row and certificate lifetimes in the
[finite repair estimate](independent-measured-interface-resolution.md).
A simple planar graph admits an orientation with outdegree at most five:
repeatedly remove a vertex of degree at most five and direct its remaining
edges away from it. Such a vertex exists in every nonempty subgraph by
Euler's inequality. For any contact run of length ell incident to the bank
of gate e, ell<=2w_e. Charge its log(1+ell) term to its outgoing endpoint.
Each bank receives at most five charges, and each gate has two banks.
The constant row/certificate inventory is absorbed by log(1+w_e), since
every occupied w_e is at least one. Therefore

    N = O(n+Lambda + sum_{e outside F} log(1+w_e)).

All constants are absolute. The initial exceptional inventory is charged
once by the lifetime proof, not in every shortening round. The statement
includes F=G when G is a forest, with an empty sum. It retains the original
station-edge decoder through every relative replacement.

## The direct continuous identity

Take F to be a descending Kruskal forest. It is simultaneously a
maximum-weight forest for w and for log(1+w), because both order edges in
the same way. More directly, for every threshold t its restriction spans
the graph containing all edges of weight greater than t. Thus

    L(G,w) := sum_{e outside F} log(1+w_e)
            = integral_0^infinity beta_1(G_{>t}) / (1+t) dt.

All original vertices are retained when computing beta_1, including
isolated vertices. This follows by integrating each rejected edge's
indicator 1_{t<w_e}/(1+t). For integer weights an equivalent expression is

    L(G,w) = sum_{k>=1} beta_1(G_{>=k}) log((k+1)/k).

The same forest minimizes the sum of rejected transformed weights. The
integral is consequently a precise logarithmic scale potential for the
actual weighted owner graph. Its geometric meaning is supplied by the
relative replacements and planar bank accounting above. There is no
identification of a real width with a tetrahedron count after a shortcut.

## What remains for the lower bound

On the independently counted leaf-cut family, Lambda=O(n) and the input
logarithmic count is Omega(n log h), where h=Theta(log n). It is now enough
to establish L=o(n log h) on a subfamily retaining this input entropy.
An expectation estimate under uniform codes would suffice. It is not
necessary to control the arithmetic mean of the rejected widths: rare
large widths receive only their individual logarithmic charges.

One elementary forest keeps only a heavier incoming occupied arrow at
each owner. In the degree-two family this yields the sufficient bound

    L <= sum_q log(1+min(d_rank(q),d_time(q))),

where a missing donor has weight zero. The sum is sufficient, not an exact
formula for the optimum. Another available forest contains all occupied
time edges, which are vertex-disjoint cap triples in the separated family.

The [balanced-priority restriction](balanced-leaf-priority-entropy.md)
retains the required entropy and has deterministic logarithmic Cartesian
height and linear total logarithmic subtree size in every leaf. A valid
comparison of the actual donor widths with those quantities is still
missing. This note does not assert the superexponential sphere theorem.

The [staggered occupancy grid](staggered-occupancy-grid.md) rules out a
uniform O(n+Lambda) bound for L on arbitrary inputs: it has n=8d^2,
Lambda=14d^2+d-3, and a subdivided square grid of cycle rank (d-1)^2
whose edges all have weight at least d. Hence every forest rejects
logarithmic weight at least (d-1)^2 log(1+d). This concerns this specific
cost functional; it is not an obstruction to other relative fillings
or a result about the counted leaf-cut family.
