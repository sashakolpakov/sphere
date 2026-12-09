# An exponential bound for permutations with many viable handle orders

Root the two orders of a paired dipole at the distinguished edge 0.
Number its g handle packets by their final order in the first rotation.
For an input permutation sigma, let O(sigma) be the set of orders in
which those final handles can be introduced, one at a time, preserving
the old second-bank cuts and choosing any successful terminal triangle
at each step. Gaps in BOTH rotations may vary. Count a birth order once
if any history realizes it.

There is an absolute C such that

    sum_(sigma in S_g) |O(sigma)| <= g! C^g.

Fix a birth permutation theta of the named handles. Restrict the final
first rotation to its successive sets of born handles. These explicit
rooted linear orders prescribe every first-rotation insertion gap;
in the E return use the inverse orientation as usual. At each stage
its gap transports to an endpoint gap computable from the decoded
old history. The [three-tree proof](three-return-trees-bound-all-rooted-terminal-dipole-cuts.md)
uses only this knowledge of p. None of its tree budgets, phase tests
or bounded local inverses depend on where p lies. Hence that same C^g
bounds the number of histories for the prescribed theta. A history
and theta uniquely determine the final second order with the actual
handle names. Sum over theta; existentially forgetting multiple
histories only decreases the count.

In particular there are at most C^g/eta rooted input permutations
having at least eta times g! viable birth orders. At density
eta>=exp(-K g), the count is exponential. This permits different
viable order sets for different input permutations. Equivalently the
uniform mean number of viable orders of a random rooted input is
at most C^g, out of g! possible orders. The bound gives no upper
estimate better than g! on the number having just one viable order.

A useful sufficient condition has a direct cost sum. Suppose the
handles of each input admit a rooted forest such that every ordering
of parents before children is viable. If n_v is the size of the
descendant subtree rooted at v, there are exactly g!/product_v n_v
such orders: interleave the independent child trees by a multinomial
coefficient and argue recursively, first adjoining a dummy common
root for the forest if needed. Consequently the inputs admitting
such a forest with sum_v log(n_v)<=K g number at most (C exp K)^g.
The forest and even its shape may depend on the input; neither is
encoded in the proof.

The statement requires actual freedom to construct the input in
each counted order. A partial order on formal substitutions, or a
reordering of a fixed list of cuts on an already complete source,
does not by itself give this freedom. It is possible that rare
input-specific birth orders, or schedules that do not preserve
earlier cuts at all, yield a much larger sphere family.

## A factorial target compatible with this bound

At g=2s, suppose a two-handle stage exchanges its two new labels
between the two final packet orders, retaining all previous packets
when both new ones are deleted. In birth-time labels the terminal
transport is P=(1 2)(3 4)...(2s-1 2s). With arbitrary first order W,
the physical transport is W^{-1} P W. These are precisely the
(2s-1)!! fixed-point-free involutions. For a specified physical
matching, its compatible pair-consecutive birth orders number exactly
2^s s!: order its s pairs and orient each. The accounting identity

    (2s-1)!! times 2^s s! = (2s)!

shows why even a construction working for every such batch order
could evade the birth-order density estimate. This is a target with
no solution for the geometric cost of a general batch. At a single
age-cycle (1 ... g), deleting only the next birth usually changes the
old second order by relocating the letter 1. Deleting the two fresh
letters of the paired scheme preserves both old orders exactly.
