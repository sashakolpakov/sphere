# Optimal order of a common simple target for the sphere condition

For every \(N\ge1\) there is a single nonabelian finite simple group \(Q_N\) over a prime field such that every actual free index-\(12n\) subgroup \(H\le A_4*_{C_3}S_3\), \(1\le n\le N\), satisfies
\[
 |\operatorname{Hom}(\Pi_H,Q_N)|=1 \quad\Longleftrightarrow\quad \Pi_H=1,
 \qquad \log |Q_N|\le e^{CN}.
\]
Here \(\Pi_H\) is the fundamental group of the vertex-truncated space, obtained by imposing the edge-meridian relations. Its triviality is precisely the sphere condition. Even on integral homology spheres with exactly \(N\) tetrahedra, every common detecting finite target satisfies \(\log |Q_N|\ge e^{cN}\) for all large \(N\). The upper and lower bounds therefore determine the order scale for a single target, allowing arbitrary rank. They also determine the optimal total \(\sum_i\log |Q_i|\) for a list, by taking a direct product. [Lower bound and its exact scope](common-finite-targets.md) · [Actual subgroups and normal generation](sphere-subgroup-upper-bound.md)

Our construction gives \(Q_N=\mathrm{PSL}_{2D+1}(\mathbb F_p)\), with \(D\le e^{CN}\). One can take the first prime above \(\exp(\exp(C_0(N+1)))\) for a sufficiently large absolute \(C_0\). Every nonsphere has at least \(p\) distinct homomorphisms to this target. Writing \(\mathcal H_N\) for the whole actual free-subgroup pool at index \(12N\), and \(S_N\) for its sphere count, this gives the positive formula
\[
 0\le \sum_{H\in\mathcal H_N}\frac1{|\operatorname{Hom}(\Pi_H,Q_N)|}
       -S_N\le \frac{|\mathcal H_N|}{p}<1 .
\]
In particular the floor is exactly \(S_N\). The same pointwise estimate holds after restricting to integral homology spheres. It does not furnish an exponential bound on the reciprocal sum. The proof below uses no hypothesis on zeta zeros.

## A uniformly bounded finite slice

Collapsing a dual spanning tree presents \(\Pi_H\) on \(n+1\) generators with total relator length \(O(n)\). Each original tetrahedron contributes six local primal-edge visits. Keeping both peripheral endpoint cycles only doubles this bound. If \((\Pi_H)_{\rm ab}\ne1\), a nontrivial complex character of this finitely generated abelian group gives a nonidentity diagonal \(\mathrm{SL}_2(\mathbb C)\) representation. Otherwise all vertex links are spheres by mod-two duality, and capping gives an integral homology sphere with this fundamental group. Zentner's Theorem 9.4 gives an irreducible \(\mathrm{SL}_2(\mathbb C)\) representation whenever that manifold is not \(S^3\). Thus every nontrivial \(\Pi_H\) in this pool has a nonidentity representation. [Zentner, Theorem 9.4](https://doi.org/10.1215/00127094-2018-0004)

Choose a generator and an entry where this representation differs from the identity. Write determinant-one equations for the generating matrices and use their adjugates for inverse letters. Introduce intermediate two-by-two matrices for successive word products. Specify the final product for every relator as the identity. Add \(y(X_{ij}-\delta_{ij})=1\) for the chosen entry. The resulting system has \(v=O(N)\) variables, \(u=O(N)\) equations, degree at most two, bounded integer coefficients and a nonempty complex zero set. All of its solutions in every field give nonidentity representations.

We can append at most \(v\) integral affine-linear equations so that its complex zero set is a nonempty finite set of \(T\le2^u\) distinct points. The added coefficients have logarithmic height \(O(u+1)\). Here are details of the uniform height bound. The sum of degrees of the irreducible components of the initial affine variety is at most \(D_0=2^u\) by successive Bézout inequalities. Linear sections do not increase this sum. Take the projective closures of the current components. Their total degree is still at most \(D_0\), and their intersections with the hyperplane at infinity have total component degree at most \(D_0\). Choose one point of each component of the current closures and one of each irreducible component of these infinity sections. There are at most \(2D_0\) chosen points. A projective hyperplane avoiding every one exists with its coefficients in \(\{0,\ldots,2D_0\}\), since the product of the associated nonzero linear forms in its coefficients has degree at most \(2D_0\) and cannot vanish on that whole grid. Each positive-dimensional component is cut in one lower dimension and has affine points in the section. Indeed its infinity section is cut in a further lower dimension, or avoided if zero-dimensional. Point components are avoided. Whenever the current maximum dimension is positive this operation is nonempty and lowers that dimension by one. This proves the slicing assertion including non-equidimensional starting sets. [Geometric Bézout inequality in Krick–Pardo–Sombra, §1.2](https://www.maia.ub.edu/~sombra/publications/arith-nss/maino.pdf)

Apply D'Andrea–Ostafe–Shparlinski–Sombra's Theorem 2.1 to this finite system. It supplies a positive integer \(A_H\) such that reduction modulo every prime \(p\nmid A_H\) has exactly \(T\) distinct geometric points in \(\overline{\mathbb F}_p^v\). Writing \(d\) for the maximum degree, \(h\) for the maximum logarithmic coefficient height and \(w\) for the number of equations, its bound is
\[
 \log A_H\le(11v+4)d^{3v+1}h+
                  (55v+99)\log((2v+5)w)\,d^{3v+2}.
\]
Here \(d\le2,\ h=O(N),\ v,w=O(N)\), hence \(\log A_H\le e^{C_1(N+1)}\). The constants are uniform over the input and the choice of a nonidentity entry. Frobenius permutes the \(T\) geometric points. Each orbit of size \(j\) gives a point defined over \(\mathbb F_{p^j}\), with \(1\le j\le T\le e^{C_1(N+1)}\) after enlarging \(C_1\). Neither irreducibility of the reduction nor a rational point over the prime field is required. [D'Andrea, Ostafe, Shparlinski and Sombra, Theorem 2.1](https://arxiv.org/pdf/1505.05814#page=4)

## One prime-field simple group

Take \(D=\lceil e^{C_1(N+1)}\rceil\) and let \(p\) be the least prime above \(P=\exp(\exp(C_0(N+1)))\), where \(C_0>C_1\) also absorbs the small sizes. Then \(p\nmid A_H\) for every nonsphere under consideration, and Bertrand's postulate gives \(p\le2P+2\). Restriction of scalars embeds \(\mathrm{SL}_2(\mathbb F_{p^j})\) in \(\mathrm{SL}_{2j}(\mathbb F_p)\), since the determinant after restriction is the field norm of the original determinant. Embed these matrices into \(\mathrm{SL}_{2D+1}(\mathbb F_p)\) by padding with an identity block and project to \(\mathrm{PSL}_{2D+1}(\mathbb F_p)\). The identity block has positive size, so the padded subgroup intersects the scalar centre trivially. This also handles order-two characters with image \(\{\pm I_2\}\). The target is simple and
\[
                 \log |Q_N|\le (2D+1)^2\log p\le e^{CN}.
\]

Given any of the nonidentity representations constructed in this way, write one nonidentity generator image as \(\operatorname{diag}(M,1)\) with \(M\in\mathrm{SL}_{2D}(\mathbb F_p)\). Conjugation by the matrices with identity diagonal blocks and a top-right column \(v\in\mathbb F_p^{2D}\) changes that column in the conjugate to \((I-M)v\). At least \(p\) different columns occur. The bottom-right entry stays one, so all are different in the projective group too. This proves the asserted nontrivial-homomorphism gap (counting also the trivial homomorphism would increase the lower bound).

The total number of actual subgroups at indices \(12n\), \(n\le N\), is bounded by \(\exp(O(N\log(N+1)))\), even using all unconstrained permutation tuples for a fixed generating list of the mother group. Choose \(C_0\) so this total is smaller than \(p\). Each sphere contributes exactly one to the reciprocal sum and all nonspheres together contribute less than one. The same inequalities hold for any subset of the pool and therefore apply to the integral-homology-conditioned ensemble without any choice of markings or projections.

There is also a smaller, non-prescribed common characteristic with \(\log p=O(N\log(N+1))\). Fix one slice for each nonsphere at these indices. The product of all \(A_H\) has logarithm at most \(\exp(C_2N\log(N+1))\). Put \(X=\exp(KN\log(N+1))\), with \(K>C_2+2\) also exceeding the subgroup-count constant. By the prime number theorem \([X,2X]\) contains \(\gg X/\log X\) primes, whereas at most \(\exp(C_2N\log(N+1))/\log X\) of them divide that product. Thus almost every prime in the interval works simultaneously. This existence argument does not give a predetermined small good prime. The first construction needs no examination of the inputs.

## What positive lift sampling costs

For fixed \(H\), let \(r=n+1\). Uniform independent generator assignments give \(|Q|^r\) equally likely based lifts, and the proportion killing every edge meridian is \(|\operatorname{Hom}(\Pi_H,Q)|/|Q|^r\). The gauge multiplicity cancels in this ratio. If the trivial assignment is excluded, then \(j\) independent trials all fail with probability
\[
 P_j(H)=\left(1-\frac{|\operatorname{Hom}(\Pi_H,Q)|-1}{|Q|^r-1}\right)^j .
\]
This is a pointwise positive polynomial majorant of the sphere indicator. Its sum can be expressed by expanding in the ordinary constrained moments with targets \(Q^i\), \(i\le j\). For the single target constructed above, taking \(j\ge (|Q|^r-1)\log(2|\mathcal H_n|)/(p-1)\) bounds the total nonsphere contribution by \(1/2\).

Even after conditioning on integral homology this direct sampling procedure has a severe normalization cost. Take any triangulation of the Poincaré homology sphere, whose binary icosahedral fundamental group has a two-generator presentation, and refine it to arbitrarily large \(n\). Then \(|\operatorname{Hom}(\Pi_H,Q)|\le |Q|^2\) for every finite target. The union bound on successful trials yields
\[
     P_j(H)\ge 1-j\,\frac{|Q|^2-1}{|Q|^r-1}.
\]
Reducing even this particular false positive to weight \(1/2\) requires \(j\ge (|Q|^r-1)/(2(|Q|^2-1))\). A universal detector can have nearly maximal discrimination between the *unnormalized* component weights and still require this many independent random lifts. This statement concerns the specified positive sampling polynomial. It gives no lower bound against arbitrary correlated lift distributions or other majorants. The positive reciprocal expression itself is not an ordinary Müller moment. Estimating its sum by \(e^{O(N)}\) remains open. [Müller normalization](sphere-subgroup-upper-bound.md) · [Binary icosahedral presentation and Poincaré sphere](https://web.math.ucsb.edu/~mgscharl/papers/Poincare.pdf#page=4)

## Comparison with individual prime-field witnesses

Zentner and Kuperberg obtain small individual prime-field witnesses under GRH. Baldwin and Sivek's November 2026 preprint states its Theorems 2.2 and 2.3 under their weaker Hypothesis 1.2 on Dedekind zeta functions. Its introduction reports a Lean-formalized proof of that hypothesis and explains why the authors retain the conditional formulation in their theorem statements. Those witnesses may depend on the manifold. Our result controls the optimal order of one common target and uses only reduction at primes of good reduction and bounded Frobenius orbit degree. It gives no polynomial-size certificate claim. [Baldwin–Sivek, Theorems 2.2–2.3 and discussion following Theorem 1.3](https://arxiv.org/pdf/2611.06705#page=4)
