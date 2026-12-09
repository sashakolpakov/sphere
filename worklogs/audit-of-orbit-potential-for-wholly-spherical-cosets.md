# Audit of the orbit potential for a wholly spherical group coset

Root's proposed argument checks. With natural logarithms, the estimates
below even allow the non-optimized statement

    log |G| <= 16 F(G) <= 16 q,
    F(G) = sum_(G-orbits O) (|O|-sqrt(|O|)),

whenever G<=S_q and the entire literal coset D0 G consists of sphere
fourth matchings for one fixed planar anchor. The proof only uses the
mod-two return-rank necessary condition at those endpoints, in addition
to finite permutation-group theorems. It does not bound an arbitrary
set of spherical fourth matchings by placing it inside a subgroup.

## External input and the weak small-index consequence

The required group-order input is the Praeger--Saxl bound |P|<4^m for
a primitive degree-m group not containing A_m. [Maroti's introduction
and Corollary 1.2](https://www.renyi.hu/~maroti/primitive.pdf) record this
and a stronger bound. The other input is [Babai's Unaffected Stabilizers
Lemma, Theorem 6.2(a)](https://people.cs.uchicago.edu/~laci/papers/icm18-babai.pdf):
for a faithful action of degree n with a quotient onto A_m, if
m>max(8,2+log2(n)), the pointwise stabilizer of all unaffected points
still maps onto A_m. The original PDF's statement was checked directly.

No full classification of small-index subgroups is necessary. For
m>=16, a proper U<A_m of index less than m(m-2)/54 must be a natural
point stabilizer. Here are the cases.

* If U is intransitive without a fixed point, an orbit of size between
  2 and m/2 gives index at least binom(m,2). If it fixes a point but is
  smaller than A_(m-1), its index is at least m(m-1), by the minimal
  index m-1 of a proper subgroup of A_(m-1).
* If U is transitive imprimitive, with a blocks of size b, its index
  is at least the number of those equal-block partitions. The full
  wreath product contains odd permutations, so there is no extra
  factor two in this alternating-group index. For b>=3 the partition
  count is at least binom(m,b)/a=binom(m-1,b-1), hence at least
  binom(m-1,2). For b=2 it is (m-1)!!.
* If U is primitive, |U|<4^m. Thus its index is greater than
  m!/(2*4^m), which exceeds m(m-2)/54 for m>=16. Check m=16; the
  ratio of the two sides increases thereafter by m(m-2)/(4(m-1)).

The minimal-index fact used here is elementary: a subgroup of A_k of
index less than k would give a nontrivial homomorphism A_k->S_j with
j<k. Simplicity makes it injective, contradicting the orders (k>=5).
The two imprimitive lower bounds above also exceed the required weak
threshold. Exceptional small alternating degrees are not used.

## Freezing every unaffected orbit despite a large total degree

Let phi:G+->A_m be the even restriction of the giant quotient. Assume
every G+ orbit has size less than 2^(m-2), with m>=16. Let U be the
set of points x with phi(G+_x)=A_m, and I its complement.

For an unaffected G+ orbit O, its pointwise kernel K_O is normal in
G+, so phi(K_O) is either 1 or A_m. In the first case phi factors
through the faithful action G+/K_O on O. Every point of that action
is still unaffected. Babai's theorem applies at degree |O| and would
make the trivial pointwise kernel surject onto A_m, a contradiction.
Thus every K_O surjects onto A_m.

Their intersection J also surjects. For two normal surjective
subgroups N1,N2, the subgroup [N1,N2] lies in N1 intersect N2 and its
image is [A_m,A_m]=A_m. Induct over the finitely many unaffected
orbits. Hence J fixes U pointwise and maps onto A_m. Every point of I
is moved by J: if J fixed it, its G+ stabilizer image would contain
phi(J)=A_m. Thus I is precisely J's support. This is why the theorem
can be applied one orbit at a time rather than at the possibly much
larger original degree q.

## Small affected support gives actual short-tuple uniformity

Write d=|I|. Suppose for contradiction that d<m(m-2)/54. For every
x in I, phi(J_x) is proper in A_m and has index at most |Jx|<=d.
The weak small-index lemma makes it a natural point stabilizer.
Its unique fixed natural point defines an equivariant map

    f:I -> [m],       f(jx)=phi(j)f(x).

All its fibers have the same size t=d/m, and t<(m-2)/54<m-3.

The following stabilizer statement is the important extra step over
an arbitrary choice of one lift per block permutation. If x1,...,xr
have distinct f-values and r<=3, then

    phi(J_(x1,...,xr)) = A_m,(f(x1),...,f(xr)).

Prove this inductively. Suppose the image before imposing xr is the
alternating pointwise stabilizer of the previous r-1 base points.
Inside that actual subgroup, take L to be the preimage of the further
base-point stabilizer. Its image is A_(m-r), and its orbit on xr is
contained in one f-fiber. Consequently

    [phi(L):phi(L_xr)] <= [L:L_xr] <= t < m-r.

The elementary minimal-index fact forces phi(L_xr)=A_(m-r). This is
a per-step bound by t; no t^r loss is incurred. It also verifies the
base r=1 directly once f is known.

For a uniform tau in J, conditioning on r<=2 actual values
tau(xj)=yj leaves a uniform coset of the actual tuple stabilizer.
Its projected block permutation is therefore uniform over the
alternating coset with these prescribed base-point images. The next
new source block has a uniform image among the m-r unused image
blocks. This remains valid when the next source point is chosen
adaptively from the already exposed images.

## The short-return calculation

For any fixed permutation sigma of I, start at x and expose a path
under sigma tau, stopping as soon as a source f-block repeats. Before
the jth step (j<=3), there are j distinct visited source blocks. Their
union contains jt points, so its sigma-preimage meets at most jt
possible image blocks. Conditional on the previously exposed actual
images, the probability that this step repeats a source block is at
most jt/(m-j+1). Consequently

    Pr[x has (sigma tau)-cycle length <=3] <= 6t/(m-2).

Returning to x requires such a source-block repetition. No assumption
on the within-block bijections, copy labels, or sigma preserving
blocks was made.

J fixes the complement of I. Therefore the three first returns of
the fixed anchor permutations to I are fixed permutations sigma_c,
and the endpoints D0 tau have first returns sigma_c tau. The
[restricted return-rank test](small-cycle-cosets-of-spherical-fourth-matchings.md)
requires a total of at least d+2 cycles for every tau in J.

If a permutation has s points on cycles of length at most three,
its total cycle count is at most d/4+3s/4. Summing the three colors,
every endpoint must thus have at least d/3+8/3 short-point occurrences.
But the expectation is at most 18dt/(m-2)<d/3, a contradiction.
It follows that

    d >= m(m-2)/54.                         (1)

Only the literal whole-coset hypothesis makes every member of this
uniform distribution an admissible endpoint.

## Paying the primitive quotient by the potential drop

For nontrivial G, choose a largest G orbit Delta, of size N, and a
maximal proper block system on it. Its block action P is primitive
of degree m>=2. Let H be the kernel of this action, on the WHOLE
original domain. Then |G|=|P||H|, and D0 H is still wholly spherical.

Every G orbit of size st splits into s equal-sized H orbits, since
H is normal. Its contribution to F(G)-F(H) is

    (s-sqrt(s))*sqrt(t) = sqrt(st)*(sqrt(s)-1).

On the chosen orbit s>=m, hence the total drop is at least
sqrt(N)*(sqrt(m)-1), and in particular at least m-sqrt(m).

For m<16 this pays log|P|<=m log(15) with coefficient below 16.
For nongiant P, the bound log|P|<=m log(4) is paid with coefficient
below 5, for all m>=2.

For a giant P and m>=16, first suppose N>=m(log m)^2. The chosen
orbit alone pays at least (3/4)m log m, whereas log|P|<=m log m.
There is no need to halve this orbit by restricting to the even
subgroup for this estimate.

Otherwise N<m(log m)^2<2^(m-2). This bounds every G+ orbit, so the
preceding freezing and support argument applies. Each affected G+
orbit splits into s>=m H orbits: its H-orbit number is the index of
the proper image of a point stabilizer in A_m. If their total size
is d, then

    F(G)-F(H) >= F(G+)-F(H)
      >= (1-1/sqrt(m))*sum_affected sqrt(m*|O|)
      >= (3/4)*sqrt(m*d)
      >= (3/4)*m*sqrt((m-2)/54).

For m>=16, m-2>=7m/8 and log m<=sqrt(m). Multiplying this last drop
by 16 therefore exceeds m log m, and pays log|P|. The possible sign
index two is already included in |P|; it is not charged separately
against a potentially zero drop from G to G+.

Thus every nontrivial induction step satisfies

    log |P| <= 16 (F(G)-F(H)).

Induct on group order, applying the same argument to H. The kernels
are proper, the coset hypothesis is inherited, and F(1)=0, so the
potential telescopes to log|G|<=16F(G). All actions, supports and
stabilizers remain the actual actions on the original q slots.

This audit found no unpriced lift choices or exceptional-orbit step.
It establishes the proposed whole-coset order bound using the stated
group-theoretic inputs. Passing from arbitrary spherical alignment
sets to a controlled collection of such cosets is a separate problem.
