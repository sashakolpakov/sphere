# Density amplification for spherical fourth-matching cosets

Fix a connected planar anchor (1,A,B). For K<=S_q and a fourth
permutation D_0, suppose a fraction delta>0 of D_0 K gives spheres.
Put lambda=log(1/delta), with natural logarithms. Then every actual
subgroup L<=K admitting an epimorphism onto A_m with

    m >= 120(1+lambda)

has actual support larger than m^2/60. Combining this with the
orbit potential gives, for an absolute constant C,

    log |K| <= F(K) [C+log(2+lambda)],
    F(K)=sum_(K-orbits O) (|O|-sqrt(|O|)).                    (1)

The weighted refinement below permits C=7. We first give the
simpler unweighted version, with constants 300, 200 and 12.
The same statements hold when
the counted endpoints are mod-two homology spheres. They concern
the density in one group coset, not an arbitrary spherical set
without such a group specified.

## Amplification on a natural block system

Let J act on I with an epimorphism phi:J->A_m and an equivariant
surjection b:I->[m]. Assume each fibre has t slots, so d=mt.
Let sigma_1,sigma_2,sigma_3 be any fixed permutations of I. Call
h in J successful if the cycle-indicator matrix of the three
sigma_c h has full rank d over F_2. Let delta_J be the successful
fraction. It is enough below that the counted successful elements
have this necessary property.

For m>=200 set k=floor(m/200), and assume

    t < m-3k-4.

Then

    delta_J <= (100t/m)^k.                                 (2)

The sigma_c need not preserve b-fibres.

## Stabilizers with repeated source blocks

After fixing any tuple of at most 3k actual source slots, let r
be the number of their distinct b-values. Its pointwise stabilizer
still maps onto A_(m-r). Prove this one actual slot at a time.

For a slot in a new source block, first fix its base point in the
alternating image. The resulting subgroup maps onto A_(m-r-1),
and its orbit on that slot has size at most t. Fixing the actual
slot therefore cuts its image by index at most t. This is smaller
than the minimum proper subgroup index m-r-1, so the image does
not shrink further.

For a further slot in an ALREADY fixed source block, no new base
point is fixed. The current subgroup already preserves that fibre,
so again its orbit on the slot has size at most t. The additional
point stabilizer has image index at most t in A_(m-r), and this
image remains full. The stated t bound leaves all these alternating
degrees at least five and makes every index comparison strict.

Consequently conditioning uniform h on a complete tuple of actual
images leaves a uniform coset with the indicated full alternating
image on unused bases. Multiple previously exposed actual points
in one block are permitted. This extends the distinct-block
exposure lemma in
[the support audit](audit-of-alternating-section-support-and-cycle-exposure.md).

## Sampling from a successful endpoint

Independently sample k uniform pairs (x,c) from I times {1,2,3}.
At each sample explore the cycle of x under sigma_c h for at most
three steps. Call the sample good if that cycle has length at most
three and every SOURCE block used by the cycle is disjoint from
all blocks used by prior good samples. Repeated blocks within the
current cycle are allowed. Acceptance requires all k samples good.

For a successful h, let S be the number of short-cycle slot-colour
pairs. Full rank gives at least d+2 total cycles, because each of
the three cycle families sums to the all-ones row. Cycles of length
at least four then imply

    d+2 <= S+(3d-S)/4,     hence S>=d/3+8/3.

For a fixed block B and one colour, the union of short cycles
meeting B contains at most 3t slots: assign each such cycle a slot
of B and use its length bound three. Across three colours, B
spoils at most 9t short slot-colour choices. After s good samples
there are at most 3s excluded blocks. Therefore, for this fixed
successful h and ANY previous good samples, the next good-sample
probability is at least

    (d/3-27st)/(3d) = 1/9-9s/m > 1/16,

since s<k<=m/200. Averaging over h gives

    Pr[all samples good] >= delta_J * 16^(-k).              (3)

The random sampling does not condition h to be successful on the
upper-bound side below.

## Upper bound under full exposure

Condition on any complete transcript of earlier good samples,
including all actual h-values exposed to certify their cycles.
At most 3s actual sources and 3s source blocks have been exposed.
The transcript imposes only these actual image equations: its
short-cycle and disjointness facts are already determined by
the recorded points and colours. Thus h is uniform on a coset
of their actual point stabilizer. The preceding lemma applies.

If the next sampled source is in an old block, it fails. Otherwise
follow its sigma_c h trajectory until it first meets an old block
or repeats one of its own blocks. Meeting an old block fails;
a good short cycle must repeat an own block within three steps.
Before that first repeat all new source bases are distinct.

At step j+1, j=0,1,2, the union of its own j+1 source blocks has
(j+1)t points. Its sigma_c-preimage meets at most that many target
blocks. Conditional on the actual values already exposed, a new
source base has a uniform image among at least m-3s-j unused
target bases. Thus the conditional chance of the own-block repeat
at that step is at most

    (j+1)t/(m-3s-j).

Summing gives an upper bound 6t/(m-3k-2) for the next good-sample
probability. For later conditioning, expose the rest of an accepted
cycle even if an own-block repeat occurred before closure. This
adds at most three actual point constraints per sample, and the
repeated-block part of the stabilizer lemma justifies them.

Multiplying the conditional bounds and combining with (3),

    delta_J <= [96t/(m-3k-2)]^k <= (100t/m)^k.

The last inequality holds for m>=200: k<=m/200 gives
m-3k-2>=0.975m. This proves (2), with no independence assumption
between colours or between success and the explored values.

## Passing from a coset density to section support

For ANY subgroup J<=K, partition D_0 K into translates D_0 a J.
At least one translate has spherical fraction at least delta.
The representative a need not itself produce a sphere. This
averaging can be applied directly to every subgroup needed in
the proof; density is not multiplied or lost along a subgroup
chain.

Let L<=K map onto A_m, where m>=300(1+lambda), and suppose its
actual support has size p<=m^2/200. Work on that support, so
the permutation action is faithful even if the ambient q is much
larger. Apply the unaffected-stabilizer and small-index arguments
from the support audit. Their hypotheses hold since m>=300 and
p<m^2/200<binom(m,2). They produce J<=L, still mapping onto A_m,
fixing the complement of a nonempty affected set I, with an
equivariant map to m natural points and equal fibre size

    t=|I|/m <= p/m <= m/200.

Choose a translate D_* J whose spherical fraction is at least
delta. As J fixes outside I, killing the outside generators in
the positive presentation gives three fixed first returns sigma_c
followed by h in J. Spherical endpoints satisfy the rank hypothesis
of (2). Its t condition holds, and so

    delta <= (100t/m)^floor(m/200) <= 2^(-floor(m/200)).

Taking logarithms yields lambda>=floor(m/200)log 2. But

    floor(m/200)log 2
       >= (m/200-1)log 2
       >= (1/2+(3/2)lambda)log 2 > lambda.

This is a contradiction. Hence every such section requires
p>m^2/200, as claimed.

## Orbit-potential consequence

The [orbit-potential induction](orbit-square-root-amortization-of-alternating-sections.md)
uses the support statement for actual subgroups, which the last
section supplies uniformly with

    c=1/200,     M=ceil(300(1+lambda)).

For clarity, each step takes a primitive block quotient P of
degree m on a largest orbit and passes to its kernel H. The
potential drop is at least m-sqrt(m). Nongiant P costs less than
five times this drop by the primitive order bound |P|<=4^m.
If m<M, then

    log |P|/(F(G)-F(H))
       <= log(m!)/(m-sqrt(m))
       <= log m + log m/(sqrt(m)-1)
       < log M+2
       <= log(1+lambda)+log301+2.

For giant quotients m>=M, the support bound supplies a potential
drop at least

    (1/sqrt200)(1-1/sqrt M) m^(3/2).

This includes coupled orbit actions and nontrivial kernels, by
the unaffected-orbit argument in the cited induction. Thus the
charge coefficient for log|P|<=m log m is at most

    (2/e) sqrt200/(1-1/sqrt M) < 12,

using sup_(x>=1) log x/sqrt x=2/e and M>=300. The small-degree
coefficient is less than 8+log(1+lambda), and the nongiant one is
less than five. Every quotient step is therefore paid by
12+log(2+lambda) times its potential drop. The kernel chain
telescopes, proving (1) with C=12.

The statement gives a quantitative restriction on dense spherical
portions of group cosets. It does not imply that an arbitrary
spherical family has positive density in a small collection of
such cosets, and does not settle unrestricted sphere growth.

## Weighted sampling improves the constants

For a sampled cycle of length ell<=3, accept it independently with
probability

    w_1=1,   w_2=1/3,   w_3=1/9.

Reject longer cycles. These weights are
w_ell=(4/3)(1/ell-1/4) for ell<=3. The total weighted acceptance
mass of a rank-successful endpoint is at least

    (4/3)[sum_c c(sigma_c h)-3d/4] >= d/3+8/3.

The left side with all cycle lengths included is no larger than
the actual nonnegative weighted mass, since lengths at least four
contribute nonpositively to that expression.

A short cycle has total slot weight ell*w_ell=(4-ell)/3<=1.
For one colour, the short cycles meeting a specified block B can
be assigned distinct slots of B. Thus B spoils at most t weighted
mass per colour, and at most 3t across all colours. After s accepted
cycles, at most 3s old blocks spoil at most 9st mass. The next
weighted good-sample probability at a successful h is therefore

    >= 1/9-3s/m.

Use k=floor(m/60) with m>=120. For s<k the last expression is
greater than 1/18, so the lower acceptance probability is now
delta_J*18^(-k). Accept/reject coins are independent. Conditioning
on a complete accepted transcript still leaves h uniform on its
actual-image coset, since the coin likelihood is constant once
the observed cycle lengths are fixed.

For the upper bound, let r be the number of old source blocks
and put M=m-r. Multiply the reciprocal-cycle inequality (C) in
the support audit, after subtracting 1/4, by 4/3. Its right side
is nonnegative, so it also bounds w_ell for ell>=4, when w_ell=0.
Using exactly the same first-own-block-repeat and actual-closure
events gives

    P(next weighted good sample | full history)
      <= t/(3M)+2t/(9(M-1))
         +2/(3M)+2/(9(M-1))+1/(9(M-2))
      <= (5t/9+1)/(M-2)
      <= 14t/[9(M-2)].

All these events are stopped if an old source block is met. An
accepted new cycle avoids those blocks, so stopping does not lose
any counted acceptance, and all required new-base exposures are
valid. The last inequality uses t>=1.

For k=floor(m/60), m>=120, we have m-3k-2>=14m/15.
Combining upper and lower bounds gives

    delta_J <= [28t/(m-3k-2)]^k <= (30t/m)^k.                (4)

The same actual-stabilizer lemma applies under t<m-3k-4. Now if
an alternating section has support p<=m^2/60, its affected fibres
satisfy t<=m/60 and hence (4) gives delta<=2^(-floor(m/60)).
When m>=120(1+lambda),

    floor(m/60)*log(2) >= (1+2lambda)*log(2) > lambda,

a contradiction. This proves the stronger support statement in
the opening paragraph.

Finally substitute c=1/60 and M=ceil(120(1+lambda)) into the
same potential induction. The large-giant charge coefficient is

    (2/e) sqrt60/(1-1/sqrt120) < 7.

The small-degree coefficient is at most
log M+2 <= log(1+lambda)+log121+2 < log(1+lambda)+7,
and the nongiant coefficient remains below five. Thus (1) holds
with the stated constant C=7.
