# The quantitative target for a reusable stable-grouping junction

This is a conditional reduction for the framed chord route. It
identifies the needed uniformity and permits arbitrarily expensive
preparation depending only on the arity. It does not provide the
missing junction.

A stable g-way grouping takes an ordered list of m fine source lanes,
each assigned one of g destination groups, and sends them to the g
output bundles. Within each bundle the original source order is
retained. Require the actual framed tangle, its tube-side markings,
and its boundary ports, rather than just the list of destinations.

Suppose there are arbitrarily large integers g for which every such
junction admits the required relative filling with cost

    a_g m + B_g,

where B_g is finite and independent of m. All repair, periphery and
marking costs specific to this junction must be included. Suppose
also that the rest of a coarse box and its bundles cost at most
C m + D_g, with C independent of g and D_g finite. The box must
deliver each blue child the global source order restricted to that
child. That is the ordering needed for the recursion below. These
are the geometric hypotheses under investigation.

## The recurrence and its uniform leading coefficient

Fix g first. For simplicity let n=n_0 g^L, with n_0 fixed depending
on g. At a node with m lanes, divide the source and target orders
into g equal consecutive blocks. Use a stable grouping on each of
the g source blocks, the coarse box, and recursively route inside
each of the g target blocks. The grouping cost is a_g m+gB_g.
Consequently the complete relative cost satisfies

    T_g(m) <= g T_g(m/g) + (a_g+C)m + gB_g+D_g.

Stop at n_0 and use any finite, fully marked filling there, for
example the quadratic direct chord carrier. There are n/n_0 leaves
and (n/n_0-1)/(g-1) internal nodes. The constant-sized preparation
at every node and the leaf costs therefore sum to O_g(n). At every
nonterminal level the total number of lanes is n. Hence

    T_g(n) <= ((a_g+C)/log g) n log n + O_g(n).

No uniform bound on B_g, D_g or the base-case cost was used. They
may grow extremely quickly with g. The order of limits is essential:
fix g and then let n grow, before choosing larger g.

The power-of-g restriction is inessential. Split each ordered block
as equally as possible and stop when its size is at most n_0, chosen
at least g. At a fixed level the child sizes still sum to n, and
every continuing branch has length at most log_g n+O_g(1). Each
internal node has at least two children, so there are O(n) nodes.
The same leading bound, with a different O_g(n) term, holds for
every integer n.

If the routed holes form a subset of the n input slots, their
number is at most O(n) with a uniform constant in the existing
factorial two-star family. The same conclusion holds with that
constant in the leading coefficient. Its untouched exterior and
intrinsic input readout have O(n) cost.

## When this proves the requested lower bound

Assume the resulting spheres recover at least n!/exp(O(n)) inputs
with a fixed finite flag palette, independently of g. Forgetting
those marks has at most exp(C_0 N) multiplicity for N tetrahedra,
with C_0 uniform in g. The logarithm of the cumulative unmarked
sphere count at N<=T_g(n)+O(n) is then at least

    n log n - O(n) - C_0 N.

For fixed g, the attainable logarithmic count per tetrahedron is
therefore bounded below, up to uniform factors and the fixed mark
loss, by log g/(a_g+C). In particular the condition

    a_g = o(log g)

along an unbounded sequence of arities suffices to make these rates
unbounded. For the cumulative count this also gives a qualitative
all-large-size statement. Fix any desired rate, choose g attaining
a larger limiting rate, and bound the cost by
c_g n log n+K_g n for all n. Consecutive values of this bound have
ratio tending to one. Monotonicity of the cumulative count then
extends the lower rate to every sufficiently large tetrahedron
budget. Its logarithm divided by the budget tends to infinity.
A prescribed explicit rate, or a bound at every exact tetrahedron
size, would require additional quantitative estimates or padding.

Thus a thin improvement such as a_g=O(log g/log* g) would suffice.
Expensive arity-dependent setup alone is not an obstruction. A
growing palette, unpriced source-order restoration, or a further
per-lane factor depending on g would, however, have to be charged.
Binary grouping repeated log g times gives a_g=O(log g) and does
not meet the condition.

Root derived this recurrence and entropy calculation. The grouping
hypothesis, the coarse-box interfaces and their recursive gluing
require their actual geometric proofs. A theorem for words or for
abstract parallel rails does not satisfy these hypotheses.

The routing agent independently audited the fixed-g summation,
balanced rounding and extension of the cumulative rate across
budgets. The [coarse-box theorem](coarse-moment-chords-with-parallel-lanes.md)
supplies its exterior and parallel-lane inventory, with a uniform
coefficient on m. Any arity-dependent cost per lane for returning
a marked patch to a junction belongs in a_g. The external native
readout uses the same finite roles for every g; no internal-library
palette is needed for that inverse. For several native components,
sum h_i log h_i <= h log h bounds their combined recursion cost.

There is an existing direct source for the same coefficient target:
[positive words in a fixed marked handlebody](../fixed-scaffold-word-enrichment.md).
Its stable sorting tangle has already been meshed at
C m log(g+1)+B(g), with the whole ambient sphere and a uniform finite
palette. For that source ANY proper tangle with the stated endpoint
matching is acceptable: internal knotting and framing do not change
the word read in the fixed handlebody. This is weaker than replacing
the canonical native framed tangle and should be used when it helps
the geometry. It does not permit intersecting strands or a free
permutation of their boundary points. The word source and its
counting transfer are pre-existing results, not a new lower bound
from the present recurrence.
