# Degree-weighted bin connectors retain full word entropy

The [harmonic path estimate](logarithmic-depth-in-the-bin-extraction-tree.md)
can be strengthened to charge the ORIGINAL degrees of every working
vertex used by a bin connector. This addresses a possible high-degree
cost in local pooling. It does not bound later geometric degrees after
the working tree has been modified.

## A deterministic degree inventory

Use the actual uncontracted extraction tree: an artificial working
root, one working node v per nonempty visit, and one archive leaf at v.
Let c_v be the number of source sites retired at that visit. Let C_v
be the set of distinct labels in v's descendant source interval,
including its own label. The recursive-minimum description gives

    c_v >= 1,     sum_v c_v = m.

Deleting those c_v sites leaves at most c_v+1 nonempty intervals.
Each supplies at most one immediate working child: its first later
visit. Hence, in the tree including archive leaves,

    degree(v) <= c_v+3 <= 4c_v.

The artificial root has degree one, and every archive leaf has
degree one. There are at most m archives.

For each bin b let P_b be the union of the original root-to-archive
paths for all archives of that bin. This is a specified connected
subtree containing any minimum connecting subtree for that bin.
Define its original degree volume, summed over bins, by

    V = sum_b sum_(x in P_b) degree_original(x).

A working node v belongs to P_b exactly when b belongs to C_v.
Each archive belongs only to the connector for its own label. Thus

    V <= g + m + 4 Z,
    Z = sum_v c_v |C_v|.

In particular this volume counts incident edges leaving the chosen
subtree as well as its internal edges. It is stronger than just
counting the connector's edges.

## Balanced words give a harmonic expected volume

Take a uniformly random balanced word of length m=gr, with r copies
of every label 1,...,g. For a position p with w_p=b, its extraction
node is the component I_b(p) left after deleting every label <b.
That node's own removed sites all have label b. Therefore

    Z = sum_p |labels appearing in I_(w_p)(p)|.

For b=1 there are at most g distinct labels in this interval.
For b>=2, condition on w_p=b. The remaining N=m-1 positions contain
K=(b-1)r lower labels. When one scans away from p in either direction,
the conditional sequence is sampling without replacement. Extend a
scan beyond its boundary, only for the estimate, to a uniformly random
ordering of all N remaining positions. The actual number of consecutive
non-lower labels is bounded by the number before the first lower label
in that full ordering. Its expected value is

    (N-K)/(K+1) <= g/(b-1).

This identity also follows by symmetry: the N-K other items occupy
the K+1 gaps before, between and after the lower items, with equal
expected gap sizes. There is no independence assumption between the
left and right scans. Consequently

    E[|I_b(p)| | w_p=b] <= 1 + 2g/(b-1).

Bounding the number of distinct labels by interval length and using
P(w_p=b)=1/g gives

    E Z <= (m/g) [g + sum_(b=2)^g (1+2g/(b-1))]
        <= m (2+2H_(g-1)).

Since g<=m,

    E V <= m (10+8H_(g-1)).

Together with the already proved E Q_0 <= m(2+2H_(g-1)), Markov's
inequality retains at least half the balanced words with

    Q_0 + V <= 2m (12+10H_(g-1)) = O(m log(g+1)).

The selected family has size at least

    m! / [2(r!)^g] >= g^m / [2(m+1)^(g-1)].

Its fixed-g entropy rate remains log g. If only the unlabelled bin
partition is recovered, dividing by at most g! still leaves that rate.

## A parent-shifted weight also has only polylogarithmic expectation

The initial tetrahedral inventory may charge a working node for its
children's operations. The following bound covers that additional
combinatorial weight. Give the artificial root the full label set, and
put

    Z_parent = sum_v c_v |C_parent(v)|.

For a position p with label b>1, inspect the labels of the two boundary
sites of I_b(p), omitting a boundary when the interval reaches the end
of the word. At least one boundary exists in a balanced word. Let a
be the maximum of these one or two labels. Then a is EXACTLY the
label of the parent extraction node. Indeed both boundary labels are
less than b, all interior labels are at least b, and the last boundary
to be deleted before the b-visit has the larger label. No intermediate
label can occur in a component strictly between those two visits.

For each a<b, balanced-label symmetry gives

    P(parent label = a | w_p=b) <= 2/(b-1).

It suffices that a be the first lower-than-b label in one of the two
scans. This bound does not require the two boundary labels to be
independent, nor that both boundaries exist.

Condition more fully on the interval I_b(p), all its letters, and the
one or two boundary labels. If a>=2, its parent interval consists of
I_b(p), the boundary sites labelled a, and possible outward extensions
beyond those sites up to the next letter <a. A boundary labelled <a
already stops that side. In the still-unseen positions at least
(a-1)r-1 letters are <a: none were inside I_b(p), and at most one was
the OTHER exposed boundary site. The without-replacement gap bound
therefore bounds the expected length of each outward extension by

    m / ((a-1)r) = g/(a-1).

Actual scans can be truncated by the outside ends; this only shortens
them. As before, each scan is bounded by a full random ordering of
the still-unseen pool, and linearity avoids any independence claim.
Thus, conditional on this base information, the expected parent
interval length is at most

    |I_b(p)| + 2 + 2g/(a-1).

For a=1 use the bound g on the number of distinct labels instead.
Averaging the interval-length estimate already proved above and the
parent-label probability bound gives, with H_0=0,

    E[|C_parent(node(p))| | w_p=b]
      <= 3 + [4g/(b-1)] (1+H_(b-2)),       b>=2.

For b=1 the artificial parent has g labels. Put H=H_(g-1).
Summing over b, and using
sum_(j=1)^(g-1) H_(j-1)/j <= H^2/2, yields

    E Z_parent <= m (4+4H+2H^2) = O(m log^2(g+1)).

For example, if a geometric INITIAL radial weight d_v has actually
been proved to satisfy

    d_v <= C [c_v + sum_(working children w of v) c_w],

with the artificial root treated by the child sum, then

    sum_v d_v |C_v| <= C (Z+Z_parent).

It would consequently have expected connector cost O(m log^2 g).
This implication is conditional on that geometric inventory; the
inequality for d_v is NOT asserted here. Any fixed power of log g
in the traffic would still give an O(log log g) coefficient under
the separate shared-fan hypotheses.

Markov selection applied to Q_0+V+Z_parent retains at least half
the balanced family with all these quantities O(m log^2(g+1)),
using the sum of the displayed expectation bounds. This incurs
no additional exponential loss in the family count.

## Exact geometric scope

For a single connector, contracting its working tree can expose
all incident original tree directions. The estimate prices those
directions, including the unselected branches, across all bins.
Thus high ORIGINAL tree degree is not by itself an extra factor g
in this proposed construction.

It remains necessary to relate the actual geometric radial degrees
to this original incidence inventory, retain or restore access for
later bins, and control historical helper cells. A degree bound in
this abstract physical tree is not a degree bound in the ambient
triangulation: other faces can meet the same radial edge. The bound
also does not supply the mixed rows, compatible bank runs or final
inverse required by shared-fan shortening. Those are separate costs.

Root derived the deterministic inventory and balanced-measure argument.

The word agent independently audited this proof. Each surviving
interval has one first later working child, even when its later
minimum is repeated, giving the stated degree bound. A node lies
in a bin connector exactly when that bin occurs in its descendant
source interval, and charging its c_v retired positions proves the
source-position identity for Z. Conditional on w_p=b, ordering the
positions of either one-sided scan first and then the remaining
positions gives a uniform full order with the actual scan as a
prefix. Its first-lower waiting time has mean (N-K)/(K+1), so the
finite-boundary comparison and all displayed constants are valid.
Markov is applied to the sum Q_0+V and needs no independence.
The resulting volume charges each original vertex once per bin
connector. It does not price repeated visits, changed radial
degrees, or historical material introduced by a later operation.

In a separate subsequent review, the word agent checked the
parent-shifted section. The larger nearest-lower boundary label
is the parent label even when both boundaries carry that same
label: both were removed in the same parent visit. Conditioning
on the entire child interval and its exposed boundary labels
imposes no additional restriction on the unseen positions, which
remain exchangeable with their residual counts. At most one of
the exposed boundaries is below a, so K+1>=(a-1)r in the gap
estimate, including the possible K=0 case. The displayed
conditional parent estimate follows by charging the a=1 case
separately, and summing uses
sum_j H_(j-1)/j=(H^2-sum_j 1/j^2)/2. Thus the stated
O(m log^2 g) expectation and simultaneous half-family selection
are valid. The proposed geometric radial-weight inequality
remains an explicit hypothesis, not part of this audit's conclusion.
