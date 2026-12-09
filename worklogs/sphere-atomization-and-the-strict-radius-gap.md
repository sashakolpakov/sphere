# Sphere atomization and the strict radius gap

Count rooted bipartite sphere tables with the four colours named, by their number n of black/white pairs. Let S include the empty two-terminal object. Let B count the nonempty three-edge-connected sphere atoms. Use the rooted edge-substitution decomposition

```
S(x)=1+B(x S(x)^4).                        (1)
```

The four-colour convention is essential: an atom on n pairs has 4n edge slots. Rooting turns series arrangements of two-edge cuts into ordered substitutions. The conclusions in this section use this exact decomposition; a merely exponential-cost class reduction would not give the radius inequalities below.

## The analytic amplification criterion

Suppose S has finite positive radius rho. For 0<x<rho, its one-pair atom gives `S(x)>=1+x S(x)^4`. Thus S stays bounded as x increases to rho; for example `x S(x)^3<1`. Write `s=S(rho)`, so `1<s<infinity`. Nonnegative coefficients and (1) give

```
rho_B >= rho s^4 > rho.                   (2)
```

Indeed B converges at every `xS(x)^4` for x<rho, and these arguments increase to `rho s^4`. Boundary convergence is not needed for the radius inequality, although monotonicity also gives a finite boundary value here.

Let `h_S=log(1/rho)` and `h_B=log(1/rho_B)` denote upper exponential rates. Then

```
h_S-h_B >= delta := 4 log s > 0.          (3)
```

Both classes have at least one object at every positive size, so h_B>=0. Consequently a recoding of every size-n sphere table into atoms of size at most `n+o(n)`, with fibres `exp(o(n))`, contradicts (3). If rho is zero instead, the desired superexponential conclusion already holds.

More generally, a uniform recoding with output size at most `lambda n+o(n)` and fibres at most `exp(kappa n+o(n))` implies

```
h_S <= kappa + lambda h_B.
```

It suffices that `kappa+(lambda-1)h_B<delta`. Fixed positive overhead and fibre constants do not automatically satisfy this: a finite but unknown growth rate supplies no uniform lower bound for delta.

## A useful threshold when a move saves size

There is a weaker target than subexponential fibres if recoding saves size. Suppose each input is assigned an integer ell=O(n), the output size is at most `n-eta ell+o(n)`, and its fibre among inputs with that n and ell is at most

```
exp(kappa ell+o(n)),                       (4)
```

uniformly in ell. If `kappa<eta h_S`, such a recoding again contradicts finite radius. To prove this, choose a subsequence attaining the upper rate of S and, among O(n) possible ell values, a largest contributing class. Pass to `ell/n -> a`. The counting inequality gives

```
h_S <= kappa a+(1-eta a)h_B.
```

Substitution of (3) would require

```
a(eta h_S-kappa)+(1-eta a)delta <= 0,
```

which is impossible for `0<=eta a<=1`. This includes a=0.

A concrete rate benchmark makes this test numerical. Besides the one-pair atom, there are three named-colour two-pair atoms: on two black and two white vertices, divide the colours into two pairs and let the pairs follow the two different perfect matchings. Their underlying graph is a doubled four-cycle. They are three-edge-connected sphere tables. A planar jacket gives a genus-zero Heegaard diagram; the literal tables were also checked in Regina and all had uncoloured isosig `eLMkbcdddaaaaa`.

Therefore S dominates the series F satisfying

```
F=1+xF^4+3x^2F^8.
```

Set `y0=(sqrt(93)-3)/42`, the positive solution of `1-3y-21y^2=0`. Its growth constant is

```
mu0=(1+y0+3y0^2)^4/y0 = 14.623209256400335...,
log(mu0)=2.682609941614226....
```

Thus the uniform target (4) with `kappa<2.6826099416 eta` would suffice. This is a sufficient threshold, not a claim that the following move meets it.

The [independently proved Hamiltonian-pair atom counts](hamiltonian-pair-atom-counts-and-interval-criterion.md) strengthen the benchmark. Use the polynomial with coefficients

```
(b_1,...,b_9)=(1,3,21,147,1143,9789,89757,864099,8627367).
```

Its positive characteristic root satisfies `4y B'(y)=1+B(y)`. It gives

```
y = 0.08361999626510921...,
mu0 = (1+B(y))^4/y = 20.087590229098314...,
log(mu0) = 3.0001022228568193....
```

The inequality mu0>20 has an exact rational check: put `l=8361999626510/10^14`, `u=8361999626512/10^14` and `Q(y)=sum_i(4i-1)b_i y^i-1`. Fraction arithmetic gives `Q(l)<0<Q(u)` and `(1+B(l))^4/u>20`. Since Q is strictly increasing for positive y, this brackets its unique root and proves the growth inequality without relying on floating-point estimates.

Consequently a uniform recoding saving one pair per recorded cut and having fibres at most `20^ell exp(o(n))` would already force superexponential sphere growth. More generally the benchmark in (4) becomes `kappa<3.0001022228 eta`. This numerical threshold still requires the actual recoding and its inverse; the local fusion below fails it.

## An actual atomization move

Every two-edge cut in a connected properly four-coloured bipartite table has both edges in one colour c. If a cut shore has black-minus-white imbalance d, then for each colour its outgoing black-minus-white edge count is d. A cut with only two edges forces d=0, and its two edges therefore have the same colour and opposite shore directions.

Either crossing c-edge is a proper one-dipole: after all c-edges are erased its endpoints lie in different complementary three-colour residues, because the two-edge cut has no other colour across it. Cancelling that dipole preserves the PL manifold and deletes one black/white pair. In terms of the two closed cut pieces, it replaces their triangle slit (edge sum) by their vertex connected sum. The other crossing c-edge supplies the fourth edge of the vertex sum; cancellation reconnects the other three colours. This is a literal face-table operation.

Repeatedly cancel at any remaining two-edge cut. Size decreases at every step, so the process stops at a three-edge-connected sphere atom. This proves size-nonincreasing atomization, without a useful inverse bound.

For completeness, the vertex sum of two atoms is again an atom. In either original four-regular graph, delete the chosen vertex. For a nonempty proper subset of the remainder let a be the number of its incident deleted-vertex ports and d its internal cut size. Applying the original minimum-cut bound to this subset and to its nonempty complement in the remainder gives `d>=max(a,4-a)>=2`. For a cut meeting both summed pieces properly, these two internal cuts already contribute at least four. If it contains all or none of one piece, the other original four-edge cut bound gives the same conclusion. The empty/whole cases leave the four joining edges. Thus no two-cut is created when both closed pieces are atoms.

## Why plain fusion loses too much information

Let C_N be the atomic sphere table whose underlying graph is a doubled 2N-cycle, with colour pairs `{0,1}` and `{2,3}` alternating. For N=1 this is the one-pair sphere. For larger N it is obtained by vertex sums of the two-pair atom, so it is a sphere; every nontrivial edge cut has at least four edges.

Choose ell of its N colour-0 edges and insert one melon on each. The inputs are spheres on `n=N+ell` pairs. The three-parallel-edge melon motifs are intrinsic when N>=2; removing them recovers C_N and the chosen subset. Its colour-preserving automorphism group has size at most 4N. Hence there are at least

```
binom(N,ell)/(4N)                          (5)
```

distinct inputs of this form. Every dipole fusion at one of their two-edge cuts simply replaces one old endpoint by the surviving melon endpoint. It restores the same core C_N; no new atomic structure records which edge carried that melon. All these inputs consequently have the same unmarked fused atom.

For `ell/N -> t` in (0,1), the logarithmic loss per removed pair in (5) tends to `H(t)/t`, which diverges as t decreases to zero. Thus this plain fusion map cannot satisfy (4) for any fixed kappa with a uniform o(n) remainder. The issue is not only the exponential family of wholly melonic inputs, whose fusion ends at the one-pair atom: positions of sparse decorations on a large atom already require additional registration.

There is nevertheless a scoped sparse-cut fact. An inverse fusion is specified by at most four current edges, a partition of the finitely many components they cut off, and constant colour/shore choices. With ell inverse steps and total input size n this gives at most `(C n^4)^ell` histories. Thus atomization on inputs requiring `ell=o(n/log n)` has subexponential inverse loss. This does not solve the global problem: no full-growth statement for that restricted class has been supplied. It must not be promoted from a class reduction to an amplification theorem for all spheres.

A successful amplification must therefore preserve enough of the slit positions while retaining the atom's connectivity, or establish a genuinely smaller inverse loss than the unmarked fusion examples permit. The strict radius gap gives a quantitative target; the local PL move alone does not meet it.

## Independent words audit

The statements pass under the stipulated exact decomposition (1). The dipole endpoints lie in different complementary three-colour components because no remaining colour crosses the selected two-edge cut. The vertex-sum connectivity estimate correctly covers cuts meeting both remainders properly and the whole/empty-piece cases. The doubled-cycle core can also be written explicitly as I=A=id and B=C=(1,...,N); its B,C map is a planar dipole, which independently certifies spherehood.

The fibre obstruction uses a fixed small positive density t for each proposed finite kappa. Choose it so that H(t)>kappa t and then let N tend to infinity. This defeats a uniform o(n) remainder; it is not an inference from a single decoration or a growing automorphism loss. All marked melon positions are erased by either eligible local fusion. Finally the size-saving inequality is valid throughout 0<=eta a<=1, including eta a=1 where the output has sublinear size. The inverse-history bound is polynomial per move and gives only the explicitly stated sparse-cut conclusion.
