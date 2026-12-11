# One spatial representative for a group of interval writes

In the [recoverable sparse-interval family](sparse-interval-writes-on-an-antichain.md), put the base sites on a chronological path from the outside vertex. For each node \(v\) with any writes, choose a representative site \(r_v\) in its dyadic interval. Put all of \(v\)'s writes in one group in ordinary site order. Make a second path from the outside vertex by sorting the groups by \(r_v\), breaking ties by a fixed ordering of nodes. These two paths form a Hamming tree.

For a marker \(c\) owned by a node \(v\) of height \(j\) at site \(i\), let \(H(c)\) count the strict ancestors of \(v\) whose representatives lie between the beginning of the interval of \(v\) and \(i\), inclusively. Let \(S(c)\) count the proper descendant nodes whose closed span of writes and representative contains \(i\). Each of the two ideals of \(c\) uses at most \(2+H(c)+S(c)\) intervals on the marker path. Start with the one interval consisting of all groups with a representative in that spatial prefix. Remove the \(H(c)\) ineligible ancestor groups. Each removal can increase the number of intervals by at most one. For a proper descendant group whose span misses \(i\), all its writes and its representative lie on the same side of the cutoff, so its provisional membership is correct. For each of the remaining \(S(c)\) descendants, the true membership is a prefix of the group. Changing from the empty or entire group to that prefix costs at most one extra interval. The owning group itself accounts for the remaining one. Disjoint nodes never enter the prefix, and the base-site contribution is one interval.

Consequently the strict-and-inclusive tree cost satisfies

\[
 M\le 2L+4\sum_{c}\bigl(3+H(c)+S(c)\bigr).
\]

Both exceptional counts are per *group*, regardless of its number of writes. The deterministic estimate allows repeated heights at different sites, several heights at one site, and coincident representatives. The distinct-site rule within each individual node is the rule of the input stock. The [checker](verify_grouped_interval_windows.py) tests both literal permutation ideals on 444 schedules and representative choices, including cyclic windows that wrap.

## Fixed dictionaries with a growing number of choices

Let \(L=2^d\), take an integer \(2\le K\le d/4\), and activate heights \(j\ge J=\lceil2\log_2d\rceil\). At every active node choose \(k_j=\lfloor 2^j/d\rfloor\) writes. Restrict their positions to one cyclic window of length \(m_j=Kk_j\) within that node, with wrap permitted. Its starting site is the representative. For all sufficiently large \(d\), there is a *fixed* choice of the windows and a substock of at least \(\exp(c n\log K)\) distinct ordinary permutations with

\[
             M=O(n(1+K)),\qquad n=\Theta(L),
\]

for absolute constants. In particular \(K\) can tend arbitrarily slowly to infinity independently of the available depth.

Choose the starting sites independently and uniformly, then choose a uniform \(k_j\)-subset in each window. At a height-\(j\) query a fixed strictly higher ancestor of height \(a\) has probability at most \(2^{j-a}\) of placing its representative in the query's spatial prefix. Its window choices are independent of that query. Thus \(\mathbb E H(c)\le1\) even conditional on the query site. At each active lower height \(a<j\), only the node containing that site could contribute to \(S(c)\). If its window does not wrap, the span is inside the window. The probability that the window wraps or covers the specified site is at most \(2m_a/2^a\le2K/d\). This bound is also conditional on the higher query site, by independence. Summing gives \(\mathbb E S(c)\le2K\).

There are between \(L\) and \(2L\) events. Each fixed placement has the same number of schedules. At every active height the log count is at least \((L/2^j)k_j\log K\ge L\log K/(2d)\), and there are \(d-O(\log d)\) such heights. All choices decode from the permutation. Markov's inequality followed by averaging over placements now gives fixed windows for which at least half of those schedules obey the displayed cost up to an absolute factor.

The [annular construction](annular-sector-compression-for-donor-cut-trees.md) therefore gives size \(O(n\sqrt{1+K})\) on this substock. Its proved log count has order \(n\log K\). The representative tree removes a dependence on the full hierarchy depth, but the square-root estimate here still exceeds the log count as \(K\) grows.
