# Future-cut records in whole packets

This is a statistic of the counted input family, not yet a bound on native
owner transfers. It is independent of the AHT interval-pairing argument.
Root derived the estimate; locate independently checked the conditional
record calculations, including the weak-record extension, and the packet
incidence accounting.

Use the [balanced padding-free family](stripped-single-cut-inputs.md#a-padding-free-family-whose-data-order-decodes-every-choice).
There are B=2^ell superleaves, a groups of ell original leaves per
superleaf, and L=a ell B original leaves. Independently assign the levels
1,...,ell bijectively to the leaves in each group. The number of codes is
(ell!)^(L/ell); all are recovered from the ordinary data permutation.
The complete word has 4L+C entries, with C<=L.

At level j, reveal the leaves assigned levels at most j, including their
assigned levels. The remaining r=ell-j values in each original group are
a uniform bijection onto j+1,...,ell, independently between groups.
Every child packet used at a level-j node is already determined by this
revealed information. Its uncut middle gaps therefore form a known list
of positions, although their future cut levels remain unexposed.

For one such packet P, let m(P) be its number of uncut gaps and R(P) the
number of strict suffix minima in their future-level list, ordered by
time within P. Repetitions from different groups are permitted and are
not new strict records. The empty list has R=0.

## Records under independent group permutations

After reversing the list, consider its ith variable X_i, with the
remaining levels relabelled 1,...,r. Condition on X_i=x. Suppose k of the
preceding i-1 positions belong to its group. For r>=2, the probability
that all of these k values exceed x is

    (r-x)_k / (r-1)_k <= ((r-x)/(r-1))^k,

where the subscript denotes a falling factorial. In any other group with
k_g preceding positions the corresponding probability is

    (r-x)_(k_g) / r_(k_g) <= ((r-x)/r)^(k_g).

The groups are independent. Since k<=r-1, their product is at most

    (r/(r-1))^k ((r-x)/r)^(i-1)
    <= e ((r-x)/r)^(i-1).

Averaging over x and using a left Riemann sum for u^(i-1) gives

    P(X_i is a strict new minimum | revealed information) <= e/i.

For r=1 only the first position can be a strict record; r=0 is empty.
Consequently, with H_0=0,

    E[R(P) | revealed information] <= e H_(m(P)),
    E[log(1+R(P)) | revealed information]
        <= log(1+e H_(m(P))).

This does not assume that the packet's entries are independent or that
all of them come from one original group. Packet membership and its
ordering may depend arbitrarily on the already exposed lower levels.

## Summing over every packet

Include both child packet lists at every active internal node. Their
total number is K=2C<=2L. At a fixed level j each still uncut middle pair
lies in exactly one of these child packets. Exactly aB(ell-j) leaves
have such a gap there. The total number of future-gap occurrences is
therefore exactly

    sum_P m(P) = sum_(j=1)^ell aB(ell-j) = L(ell-1)/2.

The membership of packets changes as more levels are exposed. The
preceding conditional bound is applied separately at each level, which
is sufficient by linearity of expectation. Use H_m<=2 log(1+m) and the
increasing concave function f(m)=log(1+2e log(1+m)). Padding the list to
2L packets with zero-size packets, Jensen's inequality gives

    E sum_P log(1+R(P))
      <= 2L log(1+2e log(1+(ell-1)/4))
      = O(L [1+log log(ell+1)]).

Markov's inequality retains at least half of all balanced codes with at
most twice this expected cost, for ell>=2. Their logarithmic count is
still Omega(L log ell), and their complete input length is at most 5L.
Thus the whole-packet record statistic, unlike a bound just on a single
native leaf, has the quantitative saving needed for a thin
superexponential construction.

## Ties can be retained at only a linear additional cost

The same order of saving holds for weak suffix records, counting a
position whenever its level is at most every level to its right. Let
W(P) denote their number. In the preceding conditional calculation,
other groups now have r-x+1 available values at least x. In X_i's group
the value x has already been removed; overcount its available values
by r-x+1 as well. The same factor e bounds the correction. The right
Riemann sum gives, for r>=2,

    P(X_i is a weak record | revealed information)
      <= (e/r) sum_(u=1)^r (u/r)^(i-1)
      <= e(1/i+1/r).

Thus E W(P)<=e H_(m(P))+e m(P)/r. For r=1 all remaining labels agree,
so W=m and the same inequality holds directly. For r=0 the packet has
no future gaps and makes no contribution.

At each level j<ell the total m/r over its child packets is aB. Hence

    sum_(P with r>0) m(P)/r = aB(ell-1) <= L.

Apply conditional Jensen and log(1+A+B)<=log(1+A)+B. The complete
expected weak-record potential is bounded by

    E sum_P log(1+W(P))
      <= 2L log(1+2e log(1+(ell-1)/4)) + eL.

Consequently repeated cuts at one future height may be counted
separately without losing the O(L[1+log log(ell+1)]) estimate. This
extension still counts future cut levels, not actual owner cards.

## A different size statistic: original bands met by a packet

At a fixed level j, the total number of incidences between child packets
and original monotone superleaf bands is exactly B(aj+1). In each band
there are precisely aj designated gaps already cut. They divide its
data into aj+1 pieces. Every such cut puts the two sides in different
increasing runs, either immediately or at the fresh packet boundary;
later stable insertions retain a descent between them. No other
adjacency of data from that original band is split. An increasing
packet cannot leave a rank band and then reenter it. Its band incidences
are therefore in bijection with these pieces.

There are 2(B/2^j)[1+a(2^j-1)] child packets at this level. In particular,
for a=1 their mean number of original bands is exactly (j+1)/2. A
uniformly bounded mean band-span cannot be used in place of the record
lemma. This first-moment identity alone does not determine its
logarithmic moment. The optional packet observer in
[the generator](single_ancestral_cut_family.py) checks these incidences
without exposing hidden labels to the data-word decoder.

The unresolved step is geometric and combinatorial: an actual donor is
bounded by surviving suffix records of HIGH query episodes, whereas the
records here concern future cut heights within a revealed packet. These
are different lists. In particular, cuts inside material inserted by
ancestors may affect HIGH episodes without cutting this packet's own
original data gaps. Moreover the [two-wide-donor construction](packet-records-and-actual-donor-widths.md)
now rules out a pointwise bound even for the smaller actual donor using
the two-sided weak-record counts of the neighboring packets. Both
actual widths can grow arbitrarily with those counts fixed. A global
accounting or a different geometric realization would be necessary;
this note does not prove the sphere lower bound.
