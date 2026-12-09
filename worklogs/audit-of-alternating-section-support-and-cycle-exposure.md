# Quadratic support for alternating sections of a spherical coset

Fix a connected planar anchor (1,A,B). Suppose K<=S_q and every
D in D_0 K gives a sphere. If a subgroup L<=K maps onto A_m,
then, for m>=12,

    q > m(m-11)/5.                                         (A)

Thus every alternating section has degree O(sqrt(q)). The proof
also applies to entirely mod-two-homology-spherical cosets.
It improves the proposed 1/54 coefficient to asymptotic 1/5.

## External inputs and the affected fibres

The Unaffected Stabilizer Theorem says that, for an epimorphism
phi:G->A_m with m>max(8,2+log_2 n_0), the pointwise stabilizer
of all x satisfying phi(G_x)=A_m still maps onto A_m; n_0 is the
largest orbit size. [Babai, Theorem 8.3.5](https://arxiv.org/pdf/1512.03547#page=62)

For m>=9, every proper subgroup of A_m of index less than
binom(m,2) is a natural point stabilizer. This is the r=2 case
of the Jordan-Liebeck small-index theorem. [Theorem 8.4.2 in the same source](https://arxiv.org/pdf/1512.03547#page=64)
We also use that the minimum proper index of A_r is r for r>=5.

Suppose q<=m(m-11)/5. For 12<=m<=15 this gives q<m, impossible
because m!/2>q!. Assume m>=16. Then q<m^2/5, so the unaffected
theorem's strict logarithmic threshold holds.

Let U be the unaffected L-slots and H=L_(U). Then phi(H)=A_m.
Set I={1,...,q}\U, of size d>0. H fixes the complement of I.
For x in I, phi(H_x) is contained in the proper group phi(L_x),
and

    [A_m:phi(H_x)] <= [H:H_x] <= d <= q < binom(m,2).

Hence phi(H_x) is precisely a natural A_(m-1). Define b(x) as
its unique fixed natural point. Conjugation gives

    b(hx)=phi(h)b(x).

Thus b:I->[m] is equivariant and onto. All fibres have a common
size t=d/m<=q/m. There may be several H-orbits, contributing
additively to each fibre; kernel transitivity on the whole fibre
is unnecessary.

## Actual point stabilizers after exposure

For actual x_1,...,x_j in distinct fibres, j<=3,

    phi(H_(x_1,...,x_j)) = A_(m-j).

Inductively let J be the preceding actual point stabilizer. To
fix another slot x, first restrict J to the preimage of the
stabilizer of b(x). This subgroup J_b still maps onto A_(m-j-1).
Its orbit of x has size at most t, so

    [A_(m-j-1):phi((J_b)_x)] <= [J_b:(J_b)_x] <= t.

Since t<m-3 and j<=2, minimum index forces the image to remain
all of A_(m-j-1). Also (J_b)_x=J_x. This proves the induction.

For uniform h in H, conditioning on j specified actual images
from distinct source fibres consequently leaves the next base
image uniform over the m-j unused target bases. This remains
valid for adaptively chosen source slots: each realized history
specifies an ordinary coset of an actual point stabilizer.

## Arbitrary returns and the original short-slot estimate

Kill all generators outside I in the full positive return
presentation. Since h fixes those slots, the three resulting
permutations are sigma_c h, with sigma_c the first return to I
of c^(-1)D_0, c=1,A,B. Each sigma_c is arbitrary and need not
respect b-fibres. The required mod-two cycle rank gives

    sum_c c(sigma_c h) >= d+2                              (B)

at every endpoint, where c denotes cycle count. The two extra
rows come from the two dependencies between the three families,
each of which sums to the all-ones row.

Fix sigma, a slot x, and f=sigma h. Explore x_0=x and
x_(j+1)=f(x_j), stopping at the first repeated SOURCE fibre.
Until then the actual exposed sources have distinct bases.
The preimage under sigma of j+1 old source fibres has (j+1)t
points, hence meets at most (j+1)t target fibres. Therefore the
conditional chance of a first block repeat at step j+1 is at
most (j+1)t/(m-j), for j=0,1,2.

The unused TARGET fibres need not be the unused source fibres.
Taking the sigma-preimage above is what makes the estimate valid
without a block-preservation assumption on sigma.

A cycle of length at most three has such a block repeat. Its
probability is at most

    t/m + 2t/(m-1) + 3t/(m-2) <= 6t/(m-2).

If S is the total number of slots in short cycles across the
three colours, then total cycle count is at most
S+(3d-S)/4. Thus (B) needs S>=d/3+8/3. The expected S is at
most 18dt/(m-2), verifying the original contradiction when
t<(m-2)/54.

## Direct cycle counting improves the constant

Let ell be the cycle length of x under f, and T the first step
at which its source fibre repeats. The first repeated actual
point along a permutation orbit is x_0. Consequently a block
repeat at step j that does not close the cycle implies ell>=j+1.
The following pointwise bound holds:

    1/ell <= 1/4
       + (1/4) 1[T=1]
       + (1/12)1[T=2]
       + (1/2) 1[ell=1]
       + (1/6) 1[ell=2 and T=2]
       + (1/12)1[ell=3 and T=3].                           (C)

For T=1 the first two terms total 1/2, sufficient unless ell=1.
For T=2 they total 1/3, sufficient unless ell=2. For T>=3 the
baseline suffices unless ell=3, when the last term supplies the
difference. This checks every case.

The block-repeat bounds give P(T=1)<=t/m and P(T=2)<=2t/(m-1).
Actual closure requires h(x_j)=sigma^(-1)x_0, one prescribed
slot. Before a block repeat, its base is one of m-j equiprobable
possibilities or is unavailable. Thus

    P(ell=1)         <= 1/m,
    P(ell=2,T=2)     <= 1/(m-1),
    P(ell=3,T=3)     <= 1/(m-2).

Since c(f)=sum_x 1/ell_x, (C) gives

    E c(sigma h)/d <= 1/4 + t/(4m) + t/(6(m-1))
                         + 1/(2m) + 1/(6(m-1)) + 1/(12(m-2)).

Sum for the three colours; no independence is needed. Four times
the resulting upper bound divided by d is

    3 + t[3/m+2/(m-1)] + [6/m+2/(m-1)+1/(m-2)]
      <= 3 + (5t+9)/(m-2).

Our assumed q<=m(m-11)/5 gives t<=(m-11)/5. The expected total
cycle count is therefore at most d, contradicting (B). This
proves (A). The unsimplified expression slightly improves the
finite-m threshold; no optimality of 1/5 is asserted.

Words independently checked the pointwise inequality (C) and
its conditional event bounds. The first-return and actual
stabilizer arguments above supply their required hypotheses.

## Several disjoint giant sections

The argument can use the actual support size of L in place of
q, omitting its globally fixed slots first. For subgroups L_i
with genuinely disjoint physical supports of sizes q_i and
quotients A_(m_i), m_i>=12, it follows that

    sum_i m_i(m_i-11)/5 < sum_i q_i <= q.

If all m_i>=M>=22, then q_i>m_i^2/10 and

    log product_i |A_(m_i)|
       <= sum_i m_i log m_i <= 10q log M/M.

Thus such giant quotient factors contribute exp(o(q)) when
their minimum degree diverges. This does not bound their kernels
or all of K. Support inequalities cannot simply be summed for
algebraic sections with overlapping physical supports. Nor does
the argument count arbitrary sets of spherical fourth matchings.
