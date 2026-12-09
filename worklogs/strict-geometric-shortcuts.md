# Strict contraction with a constant-factor denser anchor set

The forward tree permits any increasing list of anchor stations. Fix an
integer q >= 1. Start at a=1 and repeatedly replace a by
`a + max(1, a // q)`, stopping before the endpoint. Include the native
endpoint anchors. This is `geometric_depths(distance, denominator=q)` in
[`forward_tree_model.py`](forward_tree_model.py); q=1 is the existing dyadic
policy. Explicit depths also pass directly to the material chord routine.

For an integer station j, let a be the greatest anchor at most j. If a<q,
the next station is itself an anchor. Otherwise, when j is not an anchor,
\[
j-a < \lfloor a/q\rfloor \le a/q,
\qquad j-a\le j/(q+1).
\]
Thus every surviving visited old station has new depth at most
\[
4+j/(q+1).
\]
The near bank uses at most two entrance edges and the far bank at most four.
There are O(q log(d+2)) internal marks on a path of length d. For fixed q,
the aggregate chord budget has the same asymptotic bound as the dyadic rule.
The frozen-suffix marks can be added unchanged, with this rule restricted to
the fresh prefix. A last visited old mixed station is a branch or payload
station and hence is already anchored by the frozen rule.

## What contracts, and what does not

Take a visited unary corridor with no side payload, lying between old
depths a and b=a+L. Any anchor in its interior cuts off all its preceding
pieces: these have neither a side branch nor a payload to keep them alive.
Only the suffix following the last such anchor can survive on either bank.
Apart from a bounded endpoint convention, the total length of its two
surviving copies is therefore at most
\[
2\min\{L,b/(q+1)\}+O(1).
\]
For q>1 this gives a strict factor less than one on the b term. It is
**not** a contraction by that factor on L: the preceding depth a remains in
the estimate. Nor can it be applied to a run with side branches, which may
leave a nonempty suffix in several separate chunks.

The [fixed-separator potential](level-sweeps-and-fresh-prefix-cost.md#cost-at-one-ordered-separator)
does use the depth estimate directly. If H is the fresh mixed-chain length
at one ordered cut and j of its stations are visited, then
\[
H'\le H-\frac{q}{q+1}j+O(1).
\]
It bounds all visits mixed across that one cut by O(k) in a k-query phase,
including unary visits. Summing over all cuts is still quadratic. A bound
on the aggregate fresh-prefix cost must account for immigration into smaller
spatial blocks and for their changing entrance prefixes; neither of the
displayed contractions by itself supplies that bound.

The integer residual inequality has been checked for q=1,...,8 and path
lengths below 300. The default 15-write model totals remain Q=112 for the
original policy and Q=103 for the frozen-level policy. These are regression
checks on the implementation, not evidence for a total-cost asymptotic.
