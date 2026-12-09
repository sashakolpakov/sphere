# Local base-interval traffic has a harmonic mean bound

This estimate concerns the unrestricted [complementary packet family](complementary-packet-cuts.md), with B=2^h bases and h ordered slots per base. All (h!)^(B/2) pivot arrays are equally likely. Choices at different gates are independent; the two pivots at one gate are complementary. It does not assume that the full routing process is a binary search tree.

At every gate, each incoming packet has r=h-j+1 live slots. Its selected slot is uniform among those r slots, conditional on all choices at smaller spatial heights. This is true in the right packet as well, since its pivot is r+1-k. Each output concatenates the two prefixes, or the two suffixes, in their previous orders.

For a slot x of base b, let L(b,x) be the number of slots in its current unqueried interval of that original base, immediately before x is selected. Intervals are bounded by previously queried slots of the same base. Define

    Q_base = sum over b,x of L(b,x).

Every one of the Bh slots is eventually selected. The last packets have one slot and their forced pivot consumes it.

## The first-hit lemma

Fix a nonempty contiguous range J of d original slots in one base. Until the first selection from J, all its slots lie consecutively in one live packet. Initially this holds. A pivot outside J puts all of J into the same prefix or suffix, and concatenation with another packet cannot insert a slot inside J. This proves the invariant through every earlier round.

Condition on the complete history through any such round, before the next choices. If J has not been hit, its packet has deterministic length r and each x in J has conditional selection probability 1/r. Consequently the contributions of that round to the event "x is the first selected member of J" are equal for all x in J. Summing over the possible first-hit rounds and histories preserves equality. A first hit is certain, so each x has probability exactly 1/d.

This argument allows arbitrary correlation with the paired packet and with the rest of the history. It uses the fresh uniform choice at the current gate, not independence of the completed query trees of different bases.

The same proof applies when corresponding gates in spatial siblings use equal or complementary pivots. Condition on all choices at smaller heights, without exposing any current-height choice first. Every current gate still has a uniform marginal pivot. A range belongs to one spatial node at that height, so the sibling coupling does not change its equal hazards. The exact mean below therefore also holds in either restricted family of size (h!)^(B/4).

## Exact expectation

The selected slots recursively divide each original base into intervals. This defines an ordered binary query tree for that base after suppressing rounds in which its current packet pivots in another base. A slot i is an ancestor of a different slot j precisely when i is the first selected slot of the closed range between i and j. Before the first hit that range is together; a first hit at an intermediate slot separates i and j forever, whereas a first hit at i leaves j in its descendant interval.

The first-hit lemma gives

    P(i is an ancestor of j) = 1/(|i-j|+1).

The interval size L(b,i) is exactly the number of descendants of i, including i itself. Therefore, writing H_h=sum_{d=1}^h 1/d,

    E sum_x L(b,x)
      = h + 2 sum_{d=1}^{h-1} (h-d)/(d+1)
      = 2(h+1)H_h - 3h.

Linearity over bases gives the unconditional exact formula

    E Q_base = B [2(h+1)H_h - 3h] = O(Bh log(2+h)).

The formula also holds at h=1, when the bracket is one. No exact joint random-BST law is needed. In particular this result makes no assertion that material routes or archived fan paths have logarithmic depth.

## The logarithmic interval budget is linear

The same first-hit argument determines the expected number N_k of query-tree intervals of any specified size k. For a proper internal interval [a,b] of k slots, its two immediately adjacent outside slots must both be selected before any member of the interval. Conversely, that condition makes [a,b] one of the query intervals. In the range of k+2 slots the first hit must be one of its two endpoints, with probability 2/(k+2). Conditional on that hit and the complete history, the remaining range is still together in one packet and its first hit is uniform; it must be its other outside endpoint, with probability 1/(k+1). Thus the required probability is 2/((k+1)(k+2)).

A proper interval meeting one end of its base has just one outside neighbour, so its probability is 1/(k+1). For k<h there are h-k-1 internal intervals and two end intervals. Hence

    E N_k = 2(h+1)/((k+1)(k+2))  for 1<=k<h,
    N_h = 1.

This uses the conditional first-hit lemma again, rather than a claimed independence of entire query trees. In particular

    E sum_x log(2+L(b,x))
      = log(h+2) + 2(h+1) sum_(k=1)^(h-1) log(k+2)/((k+1)(k+2))
      = O(h),

since the series with summand O(log k/k^2) converges. Over all B bases, the expected logarithmic interval budget is O(Bh). Markov selection retains at least half the codes at twice that expectation. To impose both this bound and the previous linear-width bound simultaneously, use four times each expectation; the union bound still retains at least half.

There is an exact tail-integral interpretation. For one base the expected number of query intervals of size at least k is

    E N_(>=k) = 2(h+1)/(k+1) - 1,  1<=k<=h.

Summing these tails gives the harmonic linear-width budget. Weighting them by `log((k+2)/(k+1))` instead gives the logarithmic budget, with an additional `h log 2` constant. Equivalently, for the step function F(t) counting all query intervals with L>t,

    sum log(2+L) = Bh log 2 + integral_0^infinity F(t)/(2+t) dt.

The proved tail bound E F(t)=O(Bh/(1+t)) on 0<=t<h makes this integral O(Bh). This continuous expression is simply the exact integral of the discrete length profile. It requires no interval-pairing algorithm or outside logarithmic-potential analogy. Its relevance to tetrahedron cost comes from the separate, actual relative-ball shortening theorem below.

## The entropy survives selecting the inexpensive arrays

By Markov's inequality, at least half of all pivot arrays satisfy

    Q_base <= 2B [2(h+1)H_h - 3h].

The [matching inverse](complementary-matching-decoder.md) distinguishes every such array on the fixed ordered banks. Forgetting the binary child orders and each bank's cyclic origin and direction has inverse multiplicity at most 2^(B-1)(2h)^B. Thus the inexpensive subset still has

    log(number of unlabelled marked matching classes) = Omega(Bh log h).

The finite-role cubic-graph and Schreier-action conversion in [the subgroup construction](complementary-matching-schreier-actions.md) applies to this subset with its existing exponential inverse cost. The harmonic restriction therefore retains superexponentially many subgroup conjugacy classes on O(Bh) darts as well. It does not turn those actions into spheres by itself.

For either spatial-sibling restriction, replace the array count by (h!)^(B/4) throughout. Its inexpensive half has the same asymptotic logarithmic count. The upper-counting agent independently checked the first-hit argument, the ancestor sum and this Markov selection; no census fit enters the estimate.

The [independent enumeration check](verify_base_interval_expectations.py) reads only the existing packet generator's slot birth heights and reconstructs their interval trees. It verifies the exact width mean and every expected subtree-size count for all unrestricted, equal-sibling and opposite-sibling arrays through h=3 (including all 1,296 unrestricted arrays at h=3). This checks the correspondence with the repository's actual generator; the all-size bounds are proved above.

## A geometric target that would suffice

Put n=Bh. Suppose a sphere realization of these inexpensive matchings preserves the required base/matching readout and has the following actual decomposition:

* O(n) fixed tetrahedra and mixed fan rows;
* O(n) initial compatible bank-interface runs;
* bounded physical blue-edge multiplicity within every row, and the required edge-simple bank rims;
* at most O(n+Q_base) mixed sector occurrences.

Then [shared turn shortening](recursive-shortening-of-native-fan-turns.md) gives a relative triangulation with

    O(n [1+log(2+Q_base/n)]) = O(n log log h)

tetrahedra for large h, retaining the protected readout. The input entropy is Omega(n log h); subtracting the exponential cost of forgetting a finite palette at the output size still leaves an unbounded ratio of logarithmic count to size. Since log h is asymptotic to log log n, this would yield, for an at-most-size count along the construction's size sequence,

    log S(N) = Omega(N log log N / log log log N).

This paragraph is a conditional reduction, not a sphere lower-bound theorem. Its missing point is geometric: local base intervals must really support the identity records, their mixed sectors must have the stated compatible maps, and later switches must preserve the protected readout. The [passive base-path pages](passive-trunk-with-base-paths.md) currently split their internal witness vertices at later slits. Nor does this estimate bound the older global owner-routing traffic Q. It offers a different budget, charging only the current interval of the original base.

There is a stronger conditional target using [individual row and run lifetimes](inhomogeneous-shared-fan-shortening.md). If O(1) rows and initial compatible interface runs per queried base interval have lengths O(1+L(b,x)), with O(n) fixed inventory and bounded multiplicity, the new relative bound is O(n) on a positive fraction of the codes. It would yield log S(N)=Omega(N log log N) along the size sequence. This additionally requires charging the lengths of EVERY interface run with bounded multiplicity; a linear number of arbitrarily long runs is not that condition. The required geometric carrier remains missing in both versions.
