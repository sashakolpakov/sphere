# Balanced leaf priorities retain the factorial entropy

This is a restriction of the [independent leaf-cut family](independent-original-leaf-cuts.md).
It concerns the combinatorics of the chosen gaps. A comparison with actual
donor widths remains to be proved.

## Fix the Cartesian shape, retain its heap orderings

For each original leaf, order its h designated gap slots from left to right.
Fix the binary tree obtained by recursively splitting this ordered interval
at a middle slot. Write s_v for the number of slots in the subtree of v.
Allow precisely the bijections from levels 1,...,h to the slots that increase
strictly from parent to child. Their minimum-Cartesian tree is this fixed
balanced tree. Conversely every permutation with that minimum-Cartesian
shape is one of these heap orderings.

The number of such assignments is exactly

    h! / product_v s_v.

Indeed the root must have the smallest label. Choose which s_left labels
go left, which remaining labels go right, and recurse. The binomial
coefficient cancels the child factorials, proving the product formula by
induction. Every assignment still gives legal cuts and the ordinary-word
decoder recovers it, so no labels are required in the output.

The fixed shape has height at most ceil(log_2(h+1)). Moreover

    sum_v log(1+s_v) = O(h).

For example, at depth d there are at most 2^d vertices, each with subtree
size at most ceil(h/2^d). Summing by distance from the last occupied level
reduces the estimate to a constant times h*sum_{k>=0}(k+1)/2^k.
Consequently product_v s_v <= exp(C h) for an absolute constant C.
Independent choices at all 2^h leaves therefore leave at least

    (h! exp(-C h))^(2^h)

different ordinary permutations. Their logarithmic count is still
Omega(h 2^h log h), with n=(3h+2)*2^h and Lambda=5h*2^h+1.
Both logarithmic Cartesian height and linear total logarithmic subtree
size now hold deterministically, throughout this entire counted family.

## The corresponding expectation in the unrestricted family

For comparison, take a uniform assignment of all h levels to one leaf.
Let S_j be the minimum-Cartesian subtree size at the slot carrying level j.
The j positions carrying levels at most j are a uniform j-subset of the
h slots. Their j+1 complementary gaps each have expected size
(h-j)/(j+1). The subtree at the distinguished level-j slot consists of that
slot and its two adjacent complementary gaps. Hence

    E S_j = 1 + 2(h-j)/(j+1) = 2(h+1)/(j+1)-1.

Concavity of log then gives

    E sum_j log(1+S_j)
      <= h log(2(h+1)) - log((h+1)!)
      <= h log(2e).

This calculation uses actual gap priorities, with no surrogate random-order
assumption. Neither this expectation nor the balanced restriction bounds
the material card widths by itself. A sufficient next lemma would charge
each rejected gate width polynomially to a bounded number of these subtree
sizes, with bounded total use of each subtree; alternatively, a bound by a
fixed power of Cartesian path length would suffice for a thinner result.

## A heavy cycle with the fixed balanced Cartesian shape

The balanced restriction does not give a pointwise polynomial bound in h
on the smaller donor width, or on every edge rejected by a maximum forest.
The following construction retains the balanced Cartesian shape at every
original leaf. It leaves open a global amortized or expectation bound for
the logarithmic cycle integral.

Use H=4j+3 full levels, j>=4, and the original minimal base of 2H+2
entries, with gaps after positions 2,4,...,2H. All H gap priorities are
heap orderings of the middle-split balanced binary tree. Take the rightmost
construction node P of height j, with m=2^(j−1) original leaves in each
child. Every ancestor of P inserts ranks below the entire rank band of P.

Let a be the middle slot (root of the balanced gap tree), l its left-child
root, r its right-child root, and r_l,r_r the two children of r. Prescribe
these initial heap labels in the leaves below P, then complete any
topological ordering of the remaining balanced tree.

* In P's left child, a has label 1, r has label 2, labels 3 through j−1
  occupy a topological initial segment of the subtree at r_r, r_l has
  label j, and l has label j+1. This is legal: the r_r subtree has j
  vertices, and all ancestors of each prescribed vertex occur earlier.
* In P's right child, a has label 1. The leaf in position m/2 (zero-based)
  has l labelled j; all others have l labelled j+1. Put the intervening
  labels in a topological initial segment of the right subtree. There is
  enough room, so no gap before a is cut before the indicated l cut.

Write the packets at P as L_i,c_i,D_i, with one-based indices. In the
right child, its first old increasing run is intact up to level j. It
contains the prefixes through a in all its leaves in order, with the
intervening first caps. At level j only the exceptional l cuts this run.
Its two pieces D_1,D_2 each contain at least m/4−1 complete level-one leaf
pairs whose l gaps are cut at the later level j+1.

In the left child, its first old run also remains intact. At level two,
the second run contains the intervals from just after a to r in the
even-numbered leaves (zero-based), with intervening caps. At levels 3 through j−1 this
second run remains intact: all their cuts lie beyond r in r_r. Induction
gives exactly these intervals for the second old run of P's left child.
The level-j cuts at r_l divide it. L_1 is the first old run, and L_2,L_3
are the first two pieces of the second. All ranks in L_2,L_3 lie below
the data in the rightmost quarter of this child. Together they increase.

For each complete level-one pair in that rightmost quarter, choose y to
be the first entry after gap a in its left leaf. Its preceding entry
is permanently followed by that pair's first cap, whose rank exceeds y.
This bond occurs in L_1; y remains unqueried throughout L_2,L_3. Later l
cuts insert ranks below P on either side of the bond, so different pairs
give distinct upper episodes. Their last upper queries eligible for y
remain those preceding entries: later L_1 queries are above y, and L_2,L_3
are below y. There are m/8 witnesses.

Put p_2=last(L_2), p_3=last(L_3). For each query along the increasing
sequence from p_2 through L_3, the largest later lower query following
each witness episode is the preceding member of the sequence. The exact
paid-population formula gives weight at least m/8 to every such edge.
On the right, the same post-gap witnesses in complete pairs of D_1 and D_2
give weights at least m/4−1 to p_2→c_2, c_2→c_3, and p_3→c_3. No free
endpoint population is used. The two paths

    p_2 → c_2 → c_3,
    p_2 → all entries of L_3 in order → c_3

therefore form a cycle all of whose weights are at least m/8. Every owner
forest rejects at least one edge of weight at least 2^(j−4), although
every leaf's Cartesian height is O(log H) and its total logarithmic
subtree inventory is O(H).

Completing the levels above j+2 preserves these certificates. New ranks
are below P, and projection onto its old word keeps the same order. New
low queries can further split upper episodes but cannot join distinct
ones. Each specified collector lies in P and exceeds every inserted low
rank, so it stays the largest lower query in the relevant suffix. The
witnesses stay unqueried at the specified times. Thus one can check only
the active height-(j+2) word while specifying full height-H priorities.

[The structural verifier](verify_balanced_priority_heavy_cycle.py) checks
the full heap condition in every leaf, constructs that active word, and
computes directed gate weights using the audited upper-run bijection.
Its default j=5 certificate also compares every displayed gate weight
with a separate replay of the full successor tree. This certifies the
construction, not its frequency. Root's completed run has 7,040 entries
and a sixteen-edge cycle with minimum weight eight, against the proved
lower bound two; all sixteen weights agree with the separate tree replay.

This refutes a bound on each rejected weight by a fixed power of H, hence
also by a fixed power of the Cartesian height. It does not refute L=O(n)
on the entire balanced family: one expensive cycle can be charged to
many participating leaves. A useful proof must exploit aggregate support,
witness reuse, or the rarity of simultaneous large cycles. The balanced
entropy count itself is unchanged.

The upper-bound agent independently audited the packet inductions, the
distinct occupied witness episodes, and the persistence of their collectors
under all later low-rank insertions. It separately reran the minimal-base
certificate and its full-successor replay, obtaining the same sixteen-edge
cycle and weights. The active word is a value-band projection of the full
construction, not its initial chronological segment.
