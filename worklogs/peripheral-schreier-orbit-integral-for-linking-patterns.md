# A peripheral Schreier-orbit integral for linking-pattern entropy

Fix a compact core \(M\) of a finite-volume hyperbolic three-manifold, with
\(\Gamma=\pi_1(M)\) and \(k\) peripheral subgroups \(P_1,\ldots,P_k\).
For an index-\(d\) subgroup \(H\), let \(X_H\to M\) be its connected cover
and let \(b(H)\) be its number of boundary tori. The group identity below
also makes sense for any finite-index subgroup and any fixed subgroup
list; the manifold hypotheses identify its orbit count with cusp count.

## Exact orbit integral

Give \(H\backslash\Gamma\) its right \(\Gamma\)-action and choose a uniform
coset \(x\). Set
\[
 L_j(x)=|xP_j|,\qquad
 L_j(Hg)=[P_j:P_j\cap g^{-1}Hg].
\]
Each \(P_j\)-orbit is one component of the preimage of the \(j\)-th
boundary torus, with covering degree \(L_j\). An orbit of size \(\ell\)
contributes \(\ell\cdot(1/\ell)=1\) to the sum over sheets. Therefore
\[
 \boxed{\quad
 \frac{b(H)}d
   =\sum_{j=1}^k\mathbb E\frac1{L_j}
   =\frac{k}{d+1}
      +\sum_{s=1}^d
         \frac{\sum_{j=1}^k\Pr(L_j\le s)}{s(s+1)} .
 \quad}                                                    \tag{1}
\]
The second equality is just
\[
 \frac1\ell=\frac1{d+1}
                  +\sum_{s=\ell}^d\frac1{s(s+1)}.
\]
Thus cusp density is a weighted integral of the **small-orbit
distribution**, not the mean orbit length. The formula is invariant under
conjugating \(H\), as required for counting subgroup-conjugacy classes.

## The entropy threshold at linear ambient cost

Assume the cover \(X_H\) is the central hyperbolic piece in a realization
of a ladder-guarded linking graph on \(m\) components. The
[ladder theorem](ladder-guards-concentrate-sphere-linking-patterns-in-one-hyperbolic-piece.md)
forces all \(m\) components into different boundary directions, hence
\[
                              m\le b(H).                    \tag{2}
\]
This hypothesis about the central piece matters: (2) is not asserted
for an arbitrary link obtained by an unspecified filling of \(X_H\).

Suppose all actual sphere constructions under consideration have total
budget \(N=\Theta(d)\), including their fillings and exterior pieces.
Across **all** subgroup classes with \(b(H)\le B\), there are at most
\[
                    \sum_{m\le B}m!
                   =\exp(O(B\log(B+1)))                    \tag{3}
\]
unlabelled permutation-graph outputs. Every such graph has two ordered
line representations; naming vertices by the first order leaves one
permutation. No factor for the number of subgroup classes is inserted
in (3): all their outputs belong to this same finite graph set.
Consequently \(B=O(d/\log d)\) supplies only \(\exp(O(d))\) graph types.
Circle graphs give the same order of bound using at most \((2m)!\)
chord-word records. Always \(b(H)\le kd\), and \(k\) is fixed here, so
\(\log(b(H)+1)=O(\log d)\).

More quantitatively, suppose the desired number of distinct outputs is
at least \(\exp(c\,d\,h(d))\), with \(h(d)\to\infty\). For a sufficiently
small constant \(c'>0\), (3) shows that graphs arising with
\[
                   b(H)<c'\frac{d\,h(d)}{\log d}
\]
account for at most \(\exp((c/2)d\,h(d))\) outputs. Almost all the desired
outputs must therefore have realizations above that boundary threshold.
In particular, along the contributing covers it is necessary that
\[
 \log d\sum_j\mathbb E(1/L_j)
                    =\frac{b(H)\log d}{d}
\]
be unbounded, and of order at least \(h(d)\). This is necessary, not
sufficient: many such subgroups, distinct output graphs, and actual
sphere constructions still have to be supplied.

## Positive density versus thin gains

Write \(R(H)=b(H)/d\) and
\(F_H(A)=\sum_j\Pr(L_j\le A)\). For every positive integer \(A\),
\[
             \frac{F_H(A)}A\le R(H)
                         \le F_H(A)+\frac{k}{A+1}.          \tag{4}
\]
If \(R(H)\ge\varepsilon>0\), choose
\(A=\lceil2k/\varepsilon\rceil\). Then \(F_H(A)\ge\varepsilon/2\),
so at least one cusp subgroup has orbits of size at most \(A\) on
at least \(\varepsilon/(2k)\) of the sheets. Equivalently,
\(P_j\cap g^{-1}Hg\) has uniformly bounded index in \(P_j\) on a
positive sheet fraction. The converse follows from the left side of
(4).

A thin gain only requires \(R(H)\) above order \(h(d)/\log d\), which
may tend to zero. Substituting that threshold in (4) forces, for some
cusp, a sheet fraction \(\Omega(h(d)/\log d)\) with peripheral
stabilizer index \(O(\log d/h(d))\); it does not force positive limiting
density. Equation (1), or equivalently its weighted lower-tail
threshold, is the appropriate test.

For a nested residual normal tower \(H_r\triangleleft\Gamma\), with
\(\bigcap_rH_r=1\), every orbit at cusp \(j\) has the same size
\[
                 \ell_j(r)=[P_j:P_j\cap H_r].
\]
Since \(P_j\) is infinite, these nondecreasing indices tend to infinity:
a bounded nested sequence would stabilize at a nontrivial finite-index
subgroup. Hence
\[
                 \frac{b(H_r)}{[\Gamma:H_r]}
                         =\sum_j\frac1{\ell_j(r)}\longrightarrow0 .
\]
Such towers fail positive linear cusp density. Residuality alone gives
no rate relative to \(\log[\Gamma:H_r]\), so it does **not** exclude
thin gains. The necessary test remains
\(\log d_r\sum_j1/\ell_j(r)\), rather than merely whether the density
tends to zero.

## What homology and slope data add

From a lifted finite chain complex one can compute the boundary
inclusion
\[
                   H_1(\partial X_H;\mathbb Z)
                         \longrightarrow H_1(X_H;\mathbb Z)
\]
and its kernel, using the inclusion matrices and Smith normal form.
The finite Schreier action separately computes all the orbits in (1).
These are concrete, complementary inputs: peripheral orbit sizes count
available boundary tori, while the homology map constrains attaching
slopes and their relations. One should not presume a rank-one kernel
on each individual torus; even a Hopf-link exterior has injective
inclusion on each boundary torus.

Primitive slopes and vanishing filled first homology do not certify
\(S^3\). A homology-sphere filling may have nontrivial fundamental
group. The missing certificate is still geometric spherehood, or
triviality of the closed filling's full fundamental group together
with the manifold hypotheses. The orbit integral does not supply that
certificate or the cost of the fillings.

## Factorially many covers above the threshold with no sphere filling

Take the fixed hyperbolic Borromean rings exterior E and d=4s. Kill its
third meridian and impose fourth powers on the other two, obtaining
Q=C_4*C_4. Actions given by two permutations x,y of type 4^s have cusp
data

    first:  (meridian,longitude)=(x,1),
    second: (meridian,longitude)=(y,1),
    third:  (meridian,longitude)=(1,[x,y]),

up to inverses and conjugacy. Thus if c is the commutator's cycle count,
the exterior cover has b=d/2+c boundary tori, including d/2 of degree
four. In particular b/d>=1/2: this family meets even the positive-density
version of the orbit threshold.

### An abelian quotient survives every filling

Let H<=Q be its sheet stabilizer. Every lifted peripheral element maps
to zero in Q_ab=(C_4)^2: the first two lifted meridians are conjugates
of x^4,y^4, their longitudes are trivial in Q, and the third longitude
is a power of a conjugate of [x,y]. Consequently the image of H in Q_ab
survives EVERY Dehn filling, independently of its chosen slopes. More
strongly it survives killing the full peripheral subgroups.

If the sheet action is primitive and d>16, H is maximal, and Q' cannot
be contained in H because [Q:Q']=16. Hence HQ'=Q. The surviving quotient
is therefore all of (C_4)^2, so no filling can be S^3 or even an integral
homology sphere. Natural alternating/symmetric actions already give
exp((1/2)d log d+O(d)) such subgroup classes in this family; see the
[prescribed-inertia count](../borromean-congruence-covers.md#natural-alternating-and-symmetric-actions-with-prescribed-inertia).
This quotient argument was independently checked by words; it needs
neither a probabilistic cycle estimate nor a canonical choice of filling.

### An elementary factorial subfamily has a linear Betti obstruction

The following also avoids the primitive-monodromy theorem. Choose x,y
independently uniformly of type 4^s. For fixed k, expose their entire
four-cycles along the walk [x,y]^k. Until a fresh cycle hits another
previously exposed vertex, the union is a tree of four-cycles and this
nontrivial reduced Q-word cannot close. At most 4k cycles are requested;
each new cycle samples three vertices uniformly without replacement
from those unassigned to its colour. The collision probability is
O_k(1/d). Thus E(fix([x,y]^k))=O_k(1), and for every fixed K,

    E(c) <= d/(K+1) + sum_(k=1)^K E(fix([x,y]^k))
         <= d/(K+1)+O_K(1).

Taking d to infinity and then K to infinity gives c/d -> 0 in
probability. Transitivity also has probability 1-o(1): the union bound
for a common invariant subset is

    sum_(4<=r<=d-4, 4|r) binom(d/4,r/4)^2/binom(d,r) = O(1/d).

Indeed binom(d/4,r/4)^4<=binom(d,r), by choosing r/4 elements from each
of four fixed quarters, and binom(d,r)>=binom(d,4) in the indicated
range. Dividing the number of good labelled pairs by at most d! per
simultaneous conjugacy class gives at least

    (1-o(1)) (d!/(4^s s!))^2/d!
      = exp((1/2)d log d+O(d))

unbased connected covers with c<d/4.

Their canonical branched completion Y is #^(1+d/2)(S^2 x S^1), by the
C_4*C_4 Bass--Serre calculation in the cited note. Drilling b components
does NOT always add b to first Betti number. The exact formula over any
field is

    b_1(Y minus L)=b_1(Y)+b-r,

where r is the rank of the drilled core classes in H_1(Y). This follows
from the relative homology sequence and Poincare duality. Here the
first two core families are nullhomotopic in Y because their longitudes
die in Q, so only the c third-family cores can contribute. Consequently

    u=b_1(E_H)-b=1+d/2-r >= 1+d/2-c > d/4.

Each solid-torus filling kills at most one first-homology dimension.
Every filling of these covers therefore retains Betti number greater
than d/4, over F_2 as well as over Q.

There are only exponentially many complete peripheral action profiles
in this family: the first two are fixed, and the third is determined by
the integer partition of d given by the commutator cycles. The crude
bound of 2^(d-1) compositions suffices. Thus factorially many of these
obstructed covers even share ONE complete multiset of cusp covering
lattices. This does not assert that their global peripheral homology
kernels coincide. It proves that plentiful short cusp orbits and
subgroup multiplicity do not supply a sphere-filling certificate.

A separate information limitation is immediate: a signature retaining
only one mod-two line per individual cusp has at most 3^b values in
fixed local bases, and only three for a one-cusp cover. A putative
superexponential peripheral-kernel decoder must use coupled cross-cusp
relations, beyond such split local signatures.

The surviving quotient also excludes an embedding of one of these primitive covers as a compact submanifold of \(S^3\), even when complementary directions are permitted to be more general than solid tori. In such an embedding every boundary torus separates, and each complementary region attaches along its own torus. A quotient killing all the boundary groups would extend by the trivial homomorphisms on those regions to a nontrivial quotient of \(\pi_1(S^3)\), by van Kampen.

For the stated \(4,4,1\) profiles a necessary condition for any such embedding is \(H\le Q'\), with \(Q=C_4*C_4\). This filter alone retains factorial order: \(Q'\) has index 16 and is torsion-free of rank nine by the free-product Euler characteristic. Its index-\(s\) subgroups give \(\exp(8s\log s+O(s))\) subgroup classes at \(d=16s\) even up to conjugacy in \(Q\). Indeed nine independent permutations on \(s\) points are transitive with probability tending to one, and passing to unbased actions and then the sixteen cosets costs the usual simultaneous relabelling and at most a factor 16. This supplies remaining candidates, not a sphere embedding.
