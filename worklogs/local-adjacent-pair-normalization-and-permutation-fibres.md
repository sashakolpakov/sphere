# Local adjacent-pair normalization and exact permutation fibres

A rooted matching on `2m` cyclic sites can be changed into an alternating
permutation matching by swapping only the two sites of individual adjacent
pairs. The fibre over `sigma in S_m` is **exactly**

    2^(m-c(sigma)),

where `c` counts all cycles, including fixed points. Both directions cost
`O(t+m)` in actual registered sphere or ball hosts. An additional linear
cycle weld makes the permutation full without increasing its degree.
The resulting matching-to-full-cycle fibres lie between `2^m-1` and
`(m+1)2^(m-2)`, sharply. These statements give polynomial comparisons of
cheap-host probabilities; they do not provide new cheap arbitrary tangles.

## Adjacent pairs, orientation and the exact inverse

Number the rim sites `0,...,2m-1`, and fix the adjacent matching

    E = {{2i,2i+1}: 0<=i<m}.

For an input matching M, the multigraph `E union M` is a union of
alternating circuits. A coincident E/M pair is a two-edge circuit with
two distinct edge occurrences. Orient each circuit so that at its
least-indexed E-block the M edge leaves site `2i`, the first site of
that block. Every block now has one outgoing and one incoming M-end.
Let `epsilon_i` be zero or one according to which old site is outgoing.
The directed M edges define a permutation

    sigma(i)=j  iff  the outgoing end of block i
                       is paired to the incoming end of block j.

The alternating circuits are precisely the sigma-cycles. The orientation
rule says `epsilon_min(C)=0` in every cycle C. Conversely, given sigma
and these bits, reconstruct M by the pairs

    {2i+epsilon_i, 2 sigma(i)+1-epsilon_sigma(i)}.

Every site occurs once, and following its alternating circuit recovers
the stated orientation and sigma. Thus the remaining `m-c(sigma)` bits
are independent and give the exact fibre. This includes one- and
two-block circuits without an extra orientation factor.

Swap the two adjacent sites in block i exactly when `epsilon_i=1`.
The new physical endpoints are `A_i,B_i` in that order, and the matching
is now `A_i--B_sigma(i)`. Each swap is a fixed two-strand braid in a
private boundary collar over that block. The collars are disjoint,
their exterior foot maps are literal, and their total mesh is `O(m)`.
The input tangle may be knotted. A stable binary partition converts
the alternating endpoints to two ordered banks, and its inverse restores
the alternating rim, also at linear cost. These are the actual relative
charts in [the matching/port conversion](one-normalized-quarter-row-and-registered-matching-cost.md#input-and-the-distinction-between-a-matching-and-its-knotting).

If the input is a spatial rim-and-chord graph in a sphere, first remove
a neighbourhood of the open rim path. Its neighbourhood and complement
are balls, and the clipped chords have the ordered boundary chart at
`O(t+m)` cost. This is the existing
[spatial rim-to-port construction](expanding-theta-port-reduction.md#from-a-sphere-to-an-involution-port).
Neither direction assumes that a closed spatial rim is unknotted.

## The induced probability measure

Put `D_m=(2m-1)!!` and

    a_m = 4^m / binom(2m,m) ~ sqrt(pi*m).

Under uniform M, the probability of sigma is

    mu_m(sigma)=2^(m-c(sigma))/D_m,
    mu_m(sigma)/(1/m!)=a_m*2^(-c(sigma)).                 (1)

In particular, for every subset A of `S_m`,

    mu_m(A) <= (a_m/2) * |A|/m!.                       (2)

This is the requested `O(sqrt(m))` comparison with the uniform
permutation measure. There is no reverse pointwise polynomial bound:
the identity has `m` cycles. Conditional on being a full cycle, however,
mu is exactly uniform, and

    mu_m({full cycles}) = a_m/(2m) ~ sqrt(pi)/(2sqrt(m)). (3)

As a consistency check, summing the fibres gives
`sum_sigma 2^(m-c(sigma))=D_m`; equivalently use the elementary insertion
recurrence for the cycle enumerator
`sum_sigma x^c(sigma)=x(x+1)...(x+m-1)` at `x=1/2`.

## A degree-preserving Foata weld

Write each sigma-cycle with its maximum first and arrange these cycles
by increasing maxima. Delete the parentheses to obtain a word w.
This is a bijection from permutations to linear words containing every
label once: the inverse cuts immediately before each left-to-right
record maximum. Let beta be the full cycle whose cyclic word is w.
Every beta has exactly m sigma-preimages, one for each linear start.
Alternatively, adjoining one new sentinel before w makes the map
injective at degree `m+1`.

There is a linear geometric implementation. If the cycle maxima are
`r_1<...<r_f`, put `rho=(r_1 ... r_f)`. Then

    beta = rho sigma,

with composition from right to left. Only arrows ending at a maximum
are redirected. In the spatial port model retain the standard indexed
rim gamma. Route the arrow formerly ending at `r_i` beside the rim
interval from `r_i` to `r_(i+1)`. These intervals partition the rim, so
one extra track per rim edge suffices. The old arrow itself is used
once. Bounded vertex patches separate the through tracks from the
actual endpoints and from other edge roles. All patches and actual
edge-tube frontiers cost `O(t+m)`. If `f=1`, do nothing. Parallel graph
edges and loops retain their distinct physical germs.

The inverse is linear geometrically as well, for any chosen linear
start of beta. The record maxima split the actual beta-circle into
the cycle blocks. Close each block by a parallel reverse track along
that block's own interval, replacing the edge to the next block.
These intervals have disjoint interiors; singleton blocks use a fixed
local loop chart. The indexed rim remains outside those private
tracks. Thus both the forward weld and each inverse have `O(t+m)`
cost. One may pass between these spatial graph hosts and registered
ball ports by the same open-rim-path construction above.

## Sharp composite fibres and cheap-host probabilities

For a full beta let `r_j` be the number of record maxima in its linear
word starting at label j. The composite matching-to-beta fibre is
exactly

    f(beta) = sum_(j=0)^(m-1) 2^(m-r_j).                (4)

For a word starting at j, at most `m-j` labels can be record maxima.
Consequently `f(beta)>=sum_j 2^j=2^m-1`. Equality holds for the
increasing cycle. Exactly one linear word starts at the global maximum
and has one record; every other word has at least two. Hence

    2^m-1 <= f(beta) <= (m+1)2^(m-2).                  (5)

The decreasing cycle attains the upper bound. These formulas include
`m=1`, when both bounds are one.

For precision, let Q_m(t) be the uniform matching fraction with a
registered matching-ball host of size at most t. Let P_m(t) be the
uniform `S_m` fraction with a registered permutation-ball host of
that size, and F_m(t) the corresponding fraction among full m-cycles.
The cost includes the whole ball, actual endpoint charts and strands;
arbitrary knotting is allowed. With an absolute C, enlarged to absorb
the finitely many chart conversions, (1)--(5) give

    Q_m(t) <= (a_m/2) P_m(C(t+m)),
    P_m(t) <= F_m(C(t+m)),
    Q_m(t) <= a_m*(m+1)/(4m) F_m(C(t+m)),
    Q_m(C(t+m)) >= a_m*(1-2^(-m))/m F_m(t).            (6)

The second inequality uses the exact m-to-one Foata map. The third
uses the largest composite fibre. For the last, every inverse of a
cheap full-cycle port is cheap at the enlarged bound, and the smallest
composite fibre is `2^m-1`. In particular the full-cycle and matching
cheap fractions compare in both directions with only `O(sqrt(m))`
loss after a linear cost change. Combining the second and last also
gives the reverse polynomial host-probability comparison with P_m.
That reverse comparison uses a geometric weld; it is not a pointwise
comparison of the original probability measures.

An independent exhaustive check enumerated all 146,599 matchings
through `m=7`. It reconstructed every input from sigma and its bits,
checked all exact fibres, and checked the two sharp composite extrema.
The matching totals at each size were
`1,3,15,105,945,10395,135135`; the permutation-image counts were `m!`.
The proof and the physical relative charts above, rather than this
finite check, establish the all-size statements.

Words independently audited the exact fibres, both sharp extrema and
every coefficient in (6). The reverse Foata tracks have bounded load
on the disjoint beta-block interiors, including the identity segments
in the two-bank graph model; finite endpoint charts leave the indexed
rim unchanged. This audit also confirms the distinction between the
geometric reverse comparison and a reverse pointwise measure bound.
