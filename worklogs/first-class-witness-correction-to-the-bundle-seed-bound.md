# First class occurrences improve the bundle-seed coefficient to 10/33

This independently audits the proposed correction to
`patch-potentials-and-external-bundles.md`, assuming its planar lift,
prescribed-root connected orders and triangle-closure decoder. The
correction is valid. It does not require a new supplied order in the
encoding or a change in the seed decoder.

Put n=U-K. There are exactly 2e local bundle classes in all split
patches. In each of the W quotient components, the first raw-component
root is a first class occurrence. Every later raw-component root is
chosen in an already seen class. Thus precisely

    M = 2e-W

first class occurrences are NONROOTS, and precisely n-M nonroots are
duplicate class occurrences. The latter number is nonnegative.

If a class is active, all its raw occurrences belong to the same
active quotient component. Consequently a duplicate occurrence can
NEVER be its component's first raw occurrence. Its witness contribution
is identically zero, not merely of smaller expected probability.

For any remaining nonroot, let r in {1,...,5} be its number of earlier
raw neighbours. The existing necessary event has probability

    q(r) = 1/((r+1)(r+2)).

The distinct-neighbour hypothesis in the planar-lift proof supplies
the r+2 distinct true vertices needed for this calculation. Its
secant majorant is

    q(r) <= (17-3r)/84,

whose minimum on the allowed range is 1/42, at r=5. The old sum
assigned at least 1/42 to EVERY duplicate nonroot. Subtracting those
impossible contributions gives the rigorous improvement

    E s <= W/2 + (17/84)n - L/28 - (n-M)/42
         = (5/28)n - L/28 + e/21 + 10W/21.

This subtraction does not assume that a duplicate has five earlier
neighbours; five is only the least credit available from its old
secant term. The order and duplicate status were fixed before the
random order of G was chosen.

## A finite bound without an intersection-range assumption

The same first-occurrence argument with q(r)<=1/6 also gives

    E s <= W/2+M/6 = e/3+W/3.

Use L>=3(e-b) in the corrected bound and combine the two estimates
with weights 5/33 and 28/33. The e terms cancel exactly, yielding

    E s <= [5(U-K)+15W+3b]/33.

Since U<=2g, K>=W and W<=2b,

    E s <= 10g/33 + 23b/33.

In particular some actual order has at most this many seeds. This
weighted combination is valid even if the formal affine intersection
lies outside the feasible range of e. Dropping lower-order terms,
the intersection is e=10g/11 and s=10g/33, as proposed.

The root probability, class counts and duplicate subtraction are all
for the SAME active-component seed quantity. There is no assumption
that independently optimized orders attain the two bounds together.

## Limit of this aggregate correction

Replacing the secant by the exact five values q(r) does not alone
improve the coefficient under these aggregate constraints. Formally
take g=11t, e=10t, n=22t, with 20t first-class nonroots of r=1 and
2t duplicate nonroots of r=5. Then L=30t=3e, and the first-class
witness bound is exactly 20t/6=10g/33. Roots and components can be
lower-order in this aggregate comparison.

This is a feasible extremum for the listed numerical constraints,
not a construction of a full meridian diagram attaining equality.
A stronger coefficient therefore needs an additional geometric or
class-incidence restriction, a stronger choice of local order, or a
witness test using neighbours visible through other occurrences of
the same class. Merely charging the duplicate nonroots more accurately
with the same r<=5 information cannot improve 10/33.

The audit covers this seed-count improvement. The conversion from
seed factorials to the native triangulation scale uses the preceding
normalization, patch metadata and reconstruction results unchanged.
