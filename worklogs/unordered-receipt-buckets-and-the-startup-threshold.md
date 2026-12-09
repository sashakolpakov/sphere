# Unordered receipt buckets and the startup threshold

This is a counting reduction for the constructive lower-bound search. It
does not construct a reusable geometric selector. It makes precise how
little order such a selector would have to retain, and which startup
costs can actually be amortized after all bucket names are forgotten.

There are p clock values and R anonymous buckets. Each bucket retains
exactly k actual incidences to the values. No order on the buckets or on
the incidences inside a bucket is required. The incidences may be
repeated; forbidding repetition gives the same asymptotic statements
below. There must be a material decoder for bucket membership and for
the value at each incidence. Externally assigned names are not such a
decoder.

## A fixed arity beats any polynomial startup

For fixed k there are

    T = binomial(p+k-1,k)

possible bucket types. The number of unordered R-bucket records is
exactly binomial(T+R-1,R). One can instead take distinct k-element
subsets and distinct buckets, giving binomial(binomial(p,k),R).

Fix real a with 1<a<k and put R=floor(p^a). In either model,

    log(number of records) = (k-a+o(1)) R log p.                 (1)

For example, log T=k log p-log(k!)+o(1) and R/T tends to zero.
The standard binomial coefficient estimates give
log binomial(T,R)=R log(T/R)+O(R+R^2/T), proving (1).
Allowing repeated buckets changes only the lower-order term. If the
clock values are also anonymous, quotienting by their permutations
loses at most p!, whose logarithm is negligible in (1), since a>1.

Consequently the following geometric lemma would suffice for a genuine
superexponential sphere lower bound:

* for some fixed k and A<k, initialize p values at cost O(p^A);
* realize every unordered family of R buckets of arity k, at total cost
  O(p^A+C_k R), where C_k is independent of p and R;
* decode the incidence hypergraph with at most exp(O(N)) total
  ambiguity from an uncoloured N-tetrahedron sphere.

Choose max(A,1)<a<k. Then N=O(R) and (1), after the decoder allowance
and size pigeonholing, gives logarithmic count Omega(R log p).
The quotient of logarithmic count by size therefore diverges.
The constant C_k may depend on this one fixed k: it need not be uniform
over every arity.

More generally replace C_k by a proved per-bucket cost c(p)=o(log p),
with the reconstruction allowance exp(O(N)). The same choice of a
gives N=O(c(p)R), after taking c(p)>=1, and the resulting logarithmic
count per tetrahedron grows at least on the scale log p/c(p). Thus a
log-logarithmic bucket cost would already suffice.

In particular, a quadratic startup together with constant-cost
three-incidence buckets is sufficient. One concrete scale is
R=floor(p^(5/2)): the logarithmic source count is
(1/2+o(1)) R log p. Neither source ordinals, chronological order, nor
an order inside a bucket is needed. The remaining geometric demand is
the actual three-way membership, which is absent from the anonymous
single-receipt construction.

A role-marked variant is an unordered set of occupied cells in a
p-by-p-by-p array. The first two coordinates give p^2 pair classes;
each receipt retains one such class and one third-coordinate value.
With R=floor(p^(5/2)) distinct cells the logarithmic count is again
(1/2+o(1))R log p. Only three fixed coordinate roles are needed, and
forgetting the names in all three value sets costs at most (p!)^3.
Taking the pair classes as rows and the third values as columns makes
this an explicit sparse-incidence routing target.

The existing [Heegaard-torus collar construction](sparse-bipartite-receipts-in-a-heegaard-torus-collar.md)
has budget O(p^(11/4)) on this target: its square-root term is
sqrt(R*p^2*p). The [adaptive disk-port bound](adaptive-routing-of-sparse-catalogue-supports.md)
instead gives O(R log p). These are available upper budgets, not
lower bounds on possible geometry. The former exceeds the source
entropy scale and the latter is of its order, so neither theorem
supplies the requested gain.

## Why a full prebuilt catalogue cannot be amortized

For fixed k the divergent regime requires R=p^a with a<k. At R of
order p^k, the logarithm of the multiset count is only O(R); for
R/p^k tending to infinity it is o(R). More generally, if the cost
includes one physical object for every bucket type, it is at least
of order T, while

    log binomial(T+R-1,R) <= O(T+R).

Thus a complete catalogue of p^k bucket types, followed only by
multiplicity choices, cannot give a divergent entropy-to-size ratio.
Unlike the ordered-selector reduction, an arbitrary finite startup
F(p) is not automatically harmless: taking R arbitrarily large
eventually exhausts the entropy of the fixed catalogue.

The same warning applies when distinct labelled slots exist only in an
external description. Once those slot names are forgotten, one must
count multisets of physical bucket types, not T^R labelled lists.

## The total-incidence threshold when arity may vary

Let A_p(m) count all unordered families of nonempty unordered buckets
on p distinguished values, with m incidences in total. Repetitions are
allowed both within and between buckets. Its ordinary generating
function is

    sum_m A_p(m) z^m
      = product_(j>=1) (1-z^j)^(-binomial(p+j-1,j)).             (2)

Uniformly for 1<=p<=m and m>=3,

    log A_p(m)
      <= m log(1+p/log(m+1)) + O(m).                           (3)

All logarithms here are natural and the implied constant is absolute.
To prove (3), put

    z = min(1/4, log(m+1)/(4p)).

Taking logarithms of (2) and summing the bucket sizes first gives

    log F_p(z)
      = sum_(ell>=1) ((1-z^ell)^(-p)-1)/ell.

Since z<=1/4 and pz<=log(m+1)/4,

    (1-z^ell)^(-p)-1
      <= (4p/3) z^ell exp((4p/3)z^ell).

The displayed series is therefore
O(log(m+1)(m+1)^(1/3))=O(m). The coefficient bound
A_p(m)<=z^(-m)F_p(z) proves (3), because
log(1/z)<=log(1+p/log(m+1))+log 4.

Conversely, if p/log m tends to infinity while p<=m, then

    log A_p(m) >= m log(p/log m)-O(m).                         (4)

Choose j=floor(log m) and r=floor(m/j), and take r distinct
j-element subsets of the p values as the large buckets. Use
m-rj singleton buckets at one fixed value for padding. For sufficiently
large m, binomial(p,j)>=r, and

    log binomial(binomial(p,j),r)
      >= rj log(p/j)-r log r.

Here r log r=O(m), and replacing rj by m loses only
O((log m)^2)=O(m), using p<=m. This proves (4).

Thus, for this bare incidence readout with distinguished clock values,
the entropy per incidence diverges precisely when p/log m tends to
infinity. A slowly growing alphabet alone is insufficient when the
buckets are completely anonymous. The statement does not count a
separately retained partial order, tree, or other structure on the
buckets. Such extra data can change the threshold and needs its own
geometric and inverse cost.

If clock names are not intrinsic, subtract at most log(p!) from any
of these lower counts. This loss is negligible in the fixed-arity
polynomial regime of (1). It need not be negligible when p is of
order m, so (4) is not asserted unchanged for completely unlabelled
clock values.

## Relation to the current geometric constructions

The [eight-tetrahedron write](opposite-edge-subset-registers.md)
retains one destination and an anonymous detached source circle per
request. It supplies only one-incidence buckets. The higher-arity
membership required above is a new geometric obligation, not a
reinterpretation of those circles.

The [coarse-bin selector reduction](coarse-clock-bins-and-anonymous-proxy-groups.md)
permits arbitrary finite startup because it retains an indexed proxy
family. The present reduction permits much weaker readout, but its
startup must fit below the bucket-type entropy scale.

The [parallel-meridian example](cut-lattice-test-for-amalgamating-sphere-presentations.md)
shows why externally named copies are insufficient: after the copy
names are forgotten, it retains only multiplicities. Grouping copies
into the actual unordered buckets of this note remains a physical
incidence problem. None of these counting estimates proves that the
required sphere construction exists.

## Independent arithmetic audit

The words agent independently checked both generating-function
branches, the distinct-subset lower bound with exact-total padding,
the fixed-arity polynomial regime, and the p! loss when clock names
are forgotten. The audit confirms only the incidence counts and the
conditional size deduction; it supplies no geometric realization.
