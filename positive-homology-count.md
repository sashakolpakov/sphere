# A positive wreath-product count of homology spheres over a finite field

Let \(\mathcal H_N\) be the actual free subgroups of index \(n=12N\) in \(\Gamma=A_4*_{C_3}S_3\). For a prime \(\ell\) put \(r=N+1\), \(A=\mathbb F_\ell^r\), and \(q=|A|\). Fix the coordinate basis \(e_1,\ldots,e_r\). After contracting a dual spanning tree, the primal edge-meridian words give an \(r\)-row integer abelianization matrix \(D_H\). Let \(B_\ell(H)\) be the number of its maximal column minors nonzero modulo \(\ell\). The weight vanishes unless the truncated manifold \(X_H\) has \(H_1(X_H;\mathbb F_\ell)=0\). In that case all links are spheres and \(B_\ell(H)=\tau(G_H)\), the number of spanning trees in the primal multigraph. Also \(0\le B_\ell(H)\le\det(D_HD_H^{\mathsf T})\le9^r\), and a full-rank matrix contributes at least one. Thus an exponential upper bound on \(\sum_HB_\ell(H)\) would imply an exponential sphere upper bound. [Finite-field and integral minor formulas](homology-projector-estimates.md)

## Counting basis vectors among peripheral returns

For \(g\in W=A\wr S_n\) let \(c_v(g)\) count projected cycles with return sum \(v\in A\). Define
\[
 f(\mathbf t;g)=\prod_{i=1}^r(1+t_i)^{c_{e_i}(g)},\qquad
 Y(g)=[t_1\cdots t_r]f(\mathbf t;g)=\prod_{i=1}^r c_{e_i}(g).
\]
For any transitive flag action \(\sigma\) with based stabilizer \(H\), put \(g_{\widehat\sigma}=\widehat\sigma(b^{-1}t)\) for its peripheral word in a wreath lift. Then
\[
 \frac{1}{2^r r!\,q^{n-1}}\sum_{\widehat\sigma\mapsto\sigma}Y(g_{\widehat\sigma})
     =B_\ell(H).
\]
Indeed \(H\) is free of rank \(r\). Every homomorphism \(H\to A\) has \(q^{n-1}\) lifts by path trivializations, which preserve return sums since \(A\) is abelian. The two peripheral cycles over a primal edge read the abelianized meridian up to sign. Choosing one cycle of return \(e_i\) for every \(i\) chooses distinct edges, since two different basis vectors are never equal up to sign. Fix an unordered \(r\)-set of edges, a bijection to the basis and one of the two cycles at each edge. This assignment extends to precisely one linear map \(H_{\rm ab}\otimes\mathbb F_\ell\to A\) if the columns are independent, and to none otherwise. There are \(2^r r!\) choices of ends and assignment. For \(\ell=2\) the two ends have the same return sum but are still distinct cycles. [Meridian words and lift disintegration](sphere-subgroup-upper-bound.md)

In the finite-amalgam trace at intermediate size \(k\), use \(W_k=A\wr S_{12k}\) with the same target and variables throughout. Let \(D_k(\mathbf t)\) be the disconnected mass weighted by \(f\). In the trace formula replace the coefficient of each multipartition \(\lambda=(\lambda_\chi)_{\chi\in\widehat A}\) by
\[
 \prod_{\chi\in\widehat A}s_{\lambda_\chi}(1^{u_\chi}),\qquad
 u_\chi=\mathbf1_{\chi=1}+q^{-1}\sum_i\overline{\chi(e_i)}\,t_i .
\]
Here \(u_\chi\) is the single-cycle Fourier coefficient of \(1+\sum_i t_i\mathbf1_{v=e_i}\). The common-\(C_3\) centralizer average and factorials of the trace stay as given in the linked formula. Multiplicativity on disjoint unions gives
\[
 \sum_H B_\ell(H)=\frac{qn}{2^r r!}
 [x^N t_1\cdots t_r]\log\left(1+\sum_{k\ge1}D_k(\mathbf t)x^k\right).
\]
The selected coefficient of each lift weight is nonnegative. The irreducible character expansion and connected-component logarithm may involve cancellation. [Trace and its normalization](wreath-peripheral-character.md#the-finite-amalgam-trace-and-its-normalization) · [Macdonald, Appendix B](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf#page=187)

The hook-content formula imposes a degree restriction in the trace. Let \(d_j(\alpha)\) count boxes \((u,v)\) of a partition \(\alpha\) with \(u-v=j\). In the coefficient of degree \(r\), the only multipartitions that can contribute satisfy
\[
                   d_1(\lambda_1)+\sum_{\chi\ne1}d_0(\lambda_\chi)\le r.
\]
Indeed each indicated box is a factor with zero constant term at \(u_\chi=\mathbf1_{\chi=1}\). In particular at most \(r\) nontrivial character labels occur. If exactly \(r\) occur, each occupied nontrivial partition is a hook and the trivial partition is empty or a row. The restriction alone gives no estimate of the sum after the common-factor centralizer average.

## Probability of observing the whole basis

Let \(\nu_N\) be the distribution of the peripheral word obtained from a uniform labelled transitive action free on the factors followed by a uniform unrestricted wreath lift. Let \(\mathcal E\) be the event that all \(e_i\) occur among its cycle returns. Each actual subgroup accounts for \((n-1)!\) labelled actions, and each action has \(q^{n-1+r}\) lifts. Hence
\[
 \mathbb E_{\nu_N}Y=\frac{2^r r!}{q^r|\mathcal H_N|}\sum_H B_\ell(H),\qquad
 \mathbf1_{\mathcal E}\le Y\le(n/r)^r\mathbf1_{\mathcal E}
                        \le12^r\mathbf1_{\mathcal E}.
\]
The inequalities follow from \(\sum_i c_{e_i}\le n\) and the arithmetic–geometric mean inequality. Müller's count gives \(\log(|\mathcal H_N|/r!)=O(N)\). Thus the weighted count has an exponential upper bound if and only if \(\nu_N(\mathcal E)\le q^{-r}\exp(O(N))\). This applies uniformly to any specified sequence of primes with uniform implied constants. [Free-subgroup asymptotic](free-subgroups.md)

Under uniform probability \(U_N\) on \(W\), conditional on \(\pi\in S_n\) the return sums are independent and uniform in \(A\). Thus
\[
 \mathbb E_{U_N}Y=q^{-r}\mathbb E_\pi (c(\pi))_r,\qquad
 \frac1{n-r}\le\mathbb E_\pi(c(\pi))_r\le{n+r\choose n},
\]
with the falling factorial convention. For the lower bound the type \(1^r(n-r)^1\) has probability \(1/(r!(n-r))\) and at least \(r!\) ordered cycle choices. For the upper bound \(\mathbb E(1+z)^{c(\pi)}=\prod_{j=1}^n(1+z/j)\). Its \(z^r\) coefficient is \(\mathbb E(c)_r/r!\). Evaluate at \(z=r\) and use \(r!/r^r\le1\). The same bounds within a factor \(12^r\) apply to the event. Therefore an exponential upper bound for homology spheres over the chosen field is equivalent to the one-sided comparison
\[
                       \nu_N(\mathcal E)\le \exp(O(N)) U_N(\mathcal E).
\]
A uniform estimate of this form under the actual amalgam law is open. The argument requires a comparison only on this particular event, even though the full peripheral density has large norm. [Full-law density lower bound](wreath-peripheral-character.md#a-sphere-with-highly-atypical-peripheral-cycle-type)

Conditioning on prescribed face pairs needs additional care: exposed cycles can increase this event probability by a factorial-scale factor, even on a sector containing genuine spheres. The exact partial-pairing normalization and the separate formula after revealing cycle transports are in the [conditional count](conditional-peripheral-basis.md). Its nonextendibility estimate does not improve the marginal count above.

For the rational homology count choose at each \(N\) a prime \(\ell>3^r\). Hadamard's bound gives \(|\det (D_H)_S|\le3^r\) on every maximal minor, so \(B_\ell(H)\) now counts exactly the nonzero integral maximal minors. Cauchy–Binet gives \(B_\ell(H)\le\Delta_H\le9^r B_\ell(H)\) for every \(H\). Thus the same positive event estimates the unrestricted determinant sum to exponential factors. One can also use smaller primes and average. For a set of \(k\ge2r\log_2 3\) distinct primes, any nonzero maximal minor is nonzero modulo at least half of them, since it has at most \(r\log_2 3\) distinct prime divisors. Consequently the average of their \(B_\ell(H)\) lies between half and all of the number of nonzero integral maximal minors, for each individual \(H\).

For a sufficient upper estimate one can use the full common-\(C_3\) centralizer orbit without a connected-component subtraction. A projected action with \(c\) connected components has \(q^{n-c}\) gauge choices and \(q^{N+c}\) choices of based homomorphisms over all components. Its number of lifts is thus \(q^{n+N}\), independently of \(c\). The unconditioned projected distribution is uniform on all free labelled actions. Its probability of transitivity tends to one by Müller's asymptotic. The connected probability \(\nu_N(\mathcal E)\) is therefore at most \(1+o(1)\) times the unconditioned event probability. Only the comparison for the connected law has been proved equivalent to the homology count. [Transitivity probability](free-subgroups.md#direct-derivation-differential-equation-and-determinant)

## The proved bound for the actual subgroup ensemble

Let \(R_N^{\rm sub}\) count the actual \(H\in\mathcal H_N\) yielding rational homology spheres and write \(\alpha=6/19\). The combined low-Betti estimate at \(\theta=0\) gives
\[
 R_N^{\rm sub}\ \le\ \sum_{H\in\mathcal H_N}\Delta_H
               \ \le\ C_0^N N^{\alpha N}.
\]
Indeed each oriented triangulation gives at most \(12N\) actual subgroups, and its positive determinant weight lies between \(1\) and \(9^{N+1}\). These factors are absorbed in \(C_0^N\). [Improved estimate and its constants](three-entry-tree-pivots.md) · [Earlier coefficient 8/25](three-strand-link-clusters.md#combining-the-two-counts)

Writing \(f_N=|\mathcal H_N|\), Müller's asymptotic and Stirling's formula give \(f_N/r!\sim 12\cdot12^N/(\pi\sqrt2\,(N+1))\). In particular \(2^r r!/f_N=\exp(O(N))\). Since \(Y\ge\mathbf1_{\mathcal E}\) and \(B_\ell(H)\le\Delta_H\), the exact expectation yields, with an absolute \(C\) independent of the prime,
\[
 \nu_N(\mathcal E)
 \ \le\ \frac{2^r r!}{q^r f_N}\sum_H B_\ell(H)
 \ \le\ q^{-r}\, C^N N^{\alpha N}.
\]
The stronger comparison \(\nu_N(\mathcal E)\le e^{O(N)}U_N(\mathcal E)\) remains open. It would remove \(N^{\alpha N}\) from this upper bound and imply exponential growth bounds for the selected homology spheres. [Free-subgroup asymptotic](free-subgroups.md#direct-derivation-differential-equation-and-determinant)

## Why a smaller target does not give the same positive estimate

The [dimension obstruction](compressed-peripheral-returns.md) applies to every nonnegative right-$\mathrm{GL}_r$-invariant statistic on $k\times r$ return arrays, normalized to give weight one to a nonsingular meridian minor. If $k<r$, every minor of rank at least $k$ has weight bounded below by an absolute positive constant. At $N=3d$, the positive-Betti branched-cover family contributes at least $N^b\exp[-O(b+\log N)]$, where $b=\min\{r-k,d-1\}$. Thus an exponential estimate requires $r-k=O(N/\log N)$ in this class of tests. Averaging over all surjective projections of the named basis is included. The exact named-return selector also needs at least $2^r$ elements in its abelian target, as witnessed by singular minors on one explicit sphere. This does not rule out approximate non-invariant tests, and it does not address the open full-dimensional event bound above.

There is a constructive way to reduce the target dimension if the projected face–edge incidences are retained. The [zero-return subset construction](anchored-half-rank.md) uses $\mathbb F_\ell^{\lfloor(N+1)/2\rfloor}$ for every prime and still has support exactly on the field-homology-sphere class. Local one- or two-column pivots certify independence of the selected zero-return meridians; the other returns form a named basis. Its exact normalization and remaining expectation estimate are stated in that note. It is not a right-invariant test of return rank alone, and no stronger asymptotic estimate follows merely from the dimension reduction.

## What basis averaging cancels

Both laws are invariant under the linear automorphisms of \(A\). For any ordered selection of \(r\) distinct projected cycles, arrange their return vectors as a matrix \(X\) with those vectors as columns. Averaging the condition that they equal the named basis over all ordered bases gives \(\mathbf1_{X\in\mathrm{GL}_r(\mathbb F_\ell)}/|\mathrm{GL}_r(\mathbb F_\ell)|\). For additive matrix frequencies \(B\) of rank \(d\) the Fourier coefficient of this function, divided by its zero-frequency coefficient, is
\[
            \frac{(-1)^d}{\prod_{j=r-d+1}^{r}(\ell^j-1)}.
\]
This is the matrix Gauss sum for the trivial multiplicative character divided by \(|\mathrm{GL}_r(\mathbb F_\ell)|\). There are \({r\brack d}_\ell\prod_{i=0}^{d-1}(\ell^r-\ell^i)\) matrices of rank \(d\), by choosing the image and a surjection onto it. Thus the exact sum of the absolute ratios is
\[
 \sum_{d=0}^r{r\brack d}_\ell\,\ell^{\binom d2}
   =\prod_{i=0}^{r-1}(1+\ell^i).
\]
The last identity is the finite Gaussian binomial theorem. For fixed \(\ell\) this grows as \(\ell^{r(r-1)/2}\) within a constant factor. Even after averaging over bases, bounding each matrix-frequency contribution separately by the same amount can therefore lose a quadratic exponential factor relative to its constant coefficient. This concerns the local Fourier expansion for an ordered set of cycles. It does not measure the condition number of the entire wreath trace. Joint information on the cycles and finite-factor embeddings could still bound the positive event. [Li–Hu, Theorem 2.1](https://arxiv.org/pdf/1105.4513#page=5)
