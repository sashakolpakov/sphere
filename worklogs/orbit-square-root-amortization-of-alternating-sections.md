# Orbit square-root amortization of alternating sections

This is an independent audit and streamlined proof of the root agent's
amortization argument. It is a permutation-group statement. Its application
to spherical fourth-matching cosets requires the separately proved
quadratic support bound below; it does not follow merely from excluding
individual natural alternating subgroups.

## Precise input and conclusion

Let G act faithfully on a set Omega of size n. Suppose there are absolute
constants c>0 and m0 such that, for every actual subgroup J<=G and every
epimorphism J -> A_m with m>=m0,

    |support(J)| >= c m^2.                                      (1)

Then |G| <= exp(C n), where C depends only on c,m0. In fact

    log |G| <= C sum_(G-orbits Delta) (|Delta|-sqrt(|Delta|)).     (2)

The support in (1) is the support of the actual subgroup in the original
permutation action. No closure under quotient permutation actions is
assumed. In the sphere application every subgroup J gives the subcoset
D0 J, and fixed outside slots can be deleted by the first-return test.

Two established permutation-group facts are used:

* A primitive permutation group of degree m not containing A_m has
  order at most 4^m (Praeger--Saxl).
* If P<=Sym(Lambda) has an epimorphism to A_m, with
  m>max(8,2+log_2 |Lambda|), then the pointwise stabilizer of all
  unaffected points still maps onto A_m. A point is unaffected when
  its stabilizer maps onto A_m (Babai's unaffected stabilizers theorem).

References: [primitive order survey](https://link.springer.com/article/10.1007/s00013-023-01905-7),
and [Babai, Chapter 2, Section 10](https://people.cs.uchicago.edu/~laci/quasi25.pdf#page=71).
The proof below uses the second theorem on one faithful orbit action at
a time, not on the full possibly enormous ambient degree.

## Potential and a kernel step

Put F(L)=sum_Delta (|Delta|-sqrt(|Delta|)), summing over L-orbits on
the original Omega. Passing to a subgroup never increases F. If N is
normal in L and an L-orbit of size d splits into s N-orbits, those
suborbits have equal size, and its contribution to F(L)-F(N) is

    s sqrt(d/s)-sqrt(d) = (sqrt(s)-1)sqrt(d).                    (3)

Choose a largest nontrivial G-orbit Delta, of size N, and a maximal
proper block system on it. The induced action P on its m>=2 blocks is
primitive. Write H for the kernel of the epimorphism G -> P. The
H-orbits in Delta lie in blocks, so their number s is at least m.
Consequently

    F(G)-F(H) >= (sqrt(m)-1)sqrt(N) >= m-sqrt(m).                (4)

If P does not contain A_m, the primitive order bound and (4) pay for
log[G:H]. Degrees m below any fixed threshold are paid in exactly the
same way using |P|<=m!. These include all small alternating exceptions.

## The large alternating case

Assume P>=A_m and m>=M=max(m0,16). Let G0 be the preimage of A_m.
Then [G:G0]<=2, phi:G0 -> A_m is onto, and ker(phi)=H. The selected
G-orbit Delta splits into at most two G0-orbits. Every one meets all m
blocks, since A_m is transitive on those blocks. A largest one therefore
has size at least N/2 and has at least m H-suborbits.

If N>=m^2, (3) immediately gives

    F(G)-F(H) >= (sqrt(m)-1)m/sqrt(2).                         (5)

Suppose instead N<m^2. Every G0-orbit has size at most N. Since
m>=16, Babai's size threshold holds separately on every one.

Consider an unaffected G0-orbit U, and its pointwise kernel K_U in G0.
The image phi(K_U) is normal in A_m, so is either trivial or all of
A_m. In the trivial case phi factors through the faithful induced
permutation group G0/K_U on U. Every point in that action is
unaffected. Babai's theorem says that its pointwise stabilizer of U
maps onto A_m, contradicting faithfulness. Thus phi(K_U)=A_m.

Let J be the intersection of these K_U over all unaffected orbits;
if there are none, put J=G0. The intersection still maps onto A_m.
Indeed for normal subgroups K1,K2 with full image,

    [K1,K2] <= K1 intersect K2,
    phi([K1,K2]) = [A_m,A_m] = A_m,

and induction handles any finite intersection. Hence J fixes every
unaffected point and is supported on the affected set X. Input (1)
gives |X|>=c m^2.

On any affected G0-orbit U of size d, the H-orbit stabilizer in A_m
is phi((G0)_x), a proper subgroup. Thus its index s is at least m,
by the minimum proper subgroup index of A_m (m>=16). Summing (3),

    F(G0)-F(H)
      >= (sqrt(m)-1) sum_(affected U) sqrt(|U|)
      >= (sqrt(m)-1) sqrt(|X|)
      >= sqrt(c) (sqrt(m)-1)m.                               (6)

This is the exact place where the support theorem pays for alternating
factors with coupled actions on many orbits. Their projections are not
counted independently.

## Summing the charges

Equations (5)--(6) give

    F(G)-F(H) >= a m^(3/2),
    a=(1-1/sqrt(M)) min(1/sqrt(2),sqrt(c)) > 0.

Meanwhile [G:H]=|P|<=m!, so

    log[G:H] <= m log m <= (2/(e a)) (F(G)-F(H)),

using sup_(x>=1) log(x)/sqrt(x)=2/e. The possible index two has
already been included in |P|<=m!, with no unpaid extra step.

Now replace G by its actual subgroup H and repeat. Hypothesis (1)
is inherited. Each step has a nontrivial primitive quotient and
strictly decreases the group order; the process ends at the identity,
whose potential is zero. The index logarithms telescope to log|G| and
the potential drops telescope to F(G)<=n. This proves (2).

## Scope and a weaker sufficient input

The argument proves an exponential bound for an entire spherical
group coset once (1) is proved for all its subgroups. It gives no
upper bound for arbitrary sets of sphere-producing permutations.

Quadratic support is stronger than required. The same proof works
with |support(J)|>=c m(log m)^2: split the largest-orbit cases at
m(log m)^2 instead of m^2, and (3) gives a drop comparable to
m log m. For large m all small-case orbit sizes remain below
2^(m-2); finitely many smaller m are absorbed in the constant.

## Application to the audited spherical-coset support theorem

The independent [support and exposure audit](audit-of-alternating-section-support-and-cycle-exposure.md)
proves |support(J)|>m(m-11)/5 for every actual subgroup J of an
entirely spherical coset group admitting a quotient A_m, m>=12.
In particular (1) holds with c=1/10 and m0=22. Substituting these
values above gives the concrete, nonoptimized conclusion

    |K| <= exp(5 F(K)) <= exp(5q)                             (7)

for any K<=S_q whose full coset D0 K consists of spherical fourth
matchings of the fixed connected planar anchor. The same statement
holds for the mod-two-homology-spherical hypothesis used by the
return-rank test.

For completeness the constant is verified without a numerical group
census. The nongiant charge coefficient is
log(4)/(1-1/sqrt(2))<4.74. For m<22 use log(m!)<=m log m;
log(m)/(1-1/sqrt(m)) increases with m and is less than 3.90 at
m=21. For m>=22, the giant coefficient is at most

    (2/e) sqrt(10)/(1-1/sqrt(22)) < 3.

Thus every quotient step costs less than five times its potential
drop. The support proof's only small-endpoint correction is that
the immediate order contradiction q<m covers 12<=m<=15; at m=16
the main exposure proof applies directly. None of these estimates
asserts an exponential bound on arbitrary sphere families.
