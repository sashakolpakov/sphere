# Pinned rank cuts can tolerate imports of unpinned separators

Consider a uniform ordering of the k ordinary keys, possibly with a
reserved greatest sentinel queried last. The policy sees only earlier
queries, the current query, and any private random bits independent of
the unread order. Nonworking sealed copies considered below do not
contain the sentinel. A list owns an interval in the order of the
currently pending keys; its slots partition that interval into ordered
nonempty intervals. Assign one material bookkeeping token to each
internal boundary between adjacent occupied slots. The usual
[separator inventory](sparse-sentinel-cohort-retirement.md) permits
at most T distinct tokens up to the end of the program.

Immediately after the online decision that first assigns a token to
a sealed nonworking copy, choose a real cut b between the two neighboring
occupied slots. Fix this cut for that token for the rest of its life.
An old separator can keep its original cut when its offset in the list
changes. Whenever a query splits a copy, an old separator surviving
between two remaining slots can be retained with its fixed cut between
their target intervals. The choices consume disjoint old gaps on the
two banks, as in the separator inventory. A surviving token thus has at
most one next copy, containing pending keys on both sides of b.

Allow an unsealed structural child of a sealed parent to be expanded
into its ordered list of slots. The parent already contained all those
targets, so this replaces one slot by subslots without enlarging its
interval. The old parental cuts remain outside the replacement.
Pin each imported separator upon its first entry into the sealed
family. The argument also permits refinements inside a slot with no new
tokens and restrictions or pruning of an interval. It requires that
after first pinning, the token's successive supporting intervals be
nested as sets of surviving original ranks. In particular, a branching
sealed child with pinned internal separators cannot be expanded into
a larger parent using this argument alone.

Fix the pinning time of one token and condition on the revealed
filtration immediately after that action. The unqueried ordinary keys
still have a uniform relative permutation; this remains true at an
online stopping time, by summing over the past histories giving that
time. Let x>b be a later query to the token's then-supporting copy
while the token is present immediately before the query. An earlier
post-pinning query z with b<z<x is impossible. At z's time the
ancestral interval held x and a smaller-than-b witness that survives
to the x query, so it contained z too. A query to that interval splits
its daughters at z, permanently putting x and the witness on opposite
sides. This contradicts their later common token support. Thus x is a
new least queried rank on the right side of b in the initial supporting
interval. By reflection, a query on the left is a new greatest rank on
that side. This includes the final visit which destroys the token.

The conditional expected number of such visits is at most 2H_k, where
H_k is the kth harmonic number. Sum by the online token births, or by
deterministic chronological candidate slots truncated to the available
token budget. At a visit to a sealed copy of degree d, all its d−1
current separators are pinned. The expected number of visits with
d≥H≥2 is consequently at most

    2 H_k E[T] / (H−1).

An actual cut can survive as several different physical slot
presentations along this history, but its token and fixed rank value
do not duplicate. If a removed branching child exports a previously
pinned token into a strictly larger support, the monotonicity used at z
can fail. An estimate on the number of such resets, or a different rule
avoiding them, is still required before the full small-branch
suppression bound follows.

Root independently checked the record proof. At the earlier hypothetical
query z, both the later x and a still-surviving witness across b belong
to the same ancestral supporting interval. Its order-convexity among
pending ranks forces z to be a query through that copy. The ensuing
split separates x from the witness. This contradicts preservation of
the token at the later query, without requiring immutable slot names.
The fresh uniform suffix at an online pinning time and the harmonic
record sum give the displayed expectation. Reusing the estimate after
an enlargement of the support is not justified by this review.
