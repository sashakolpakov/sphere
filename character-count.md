# A symmetric-group formula for triangulations with prescribed vertex links

Let \(d=12N\) and \(S=S_d\). Fix the permutations \(b,t\) of the labelled darts of the prescribed oriented links. The rotation \(b\) has type \(3^{4N}\) and \(t\) is a perfect matching. Write \(F(b,t)\) for the number of permutations \(a\) for which \((a,b)\) acts as \(N\) regular copies of \(A_4\) and \((a,t)\) as \(2N\) regular copies of \(S_3\). Each such \(a\) gives the involution \(u=ab\) matching the two ends of each primal edge.

For one connected vertex link these actions are transitive. For several links the definition includes disconnected triangulations. The ratio \(F(b,t)/|C_S(b,t)|\) counts oriented isomorphism classes with weight \(1/|\operatorname{Aut}|\); the ordinary unweighted count is the number of \(C_S(b,t)\)-orbits of admissible \(a\). A connected count requires transitivity or extraction of connected components. [Flag action and manifold criterion](filtered-subgroups.md#the-marked-coset-statistic)

## Two subgroup averages on perfect matchings

Write \(\Omega\) for all perfect matchings on \(d\) darts. The permutation representation \(\mathbb C[\Omega]\) uses the orthonormal point basis \(\delta_t\). For a permutation \(x\), let \(P_x\) be the orthogonal projection given by averaging the conjugation action of the centralizer \(C_S(x)\).

Choose a reference \(a_*\) such that \((a_*,b)\) gives \(N\) regular copies of \(A_4\). Choose \(t_*\) which pairs distinct cycles of \(a_*\) in cyclic-order-reversing pairs. Then

\[
 F(b,t)=A_N T_N\,\langle\delta_t,P_bP_{a_*}\delta_{t_*}\rangle,\qquad
 A_N=\frac{3^{4N}(4N)!}{12^N N!},\qquad
 T_N=(4N-1)!!\,3^{2N}.
\]

The allowable \(a\) at fixed \(b\) form one \(C_S(b)\)-orbit. Its stabilizer has size \(12^NN!\), giving \(A_N\) choices. For fixed \(a_*\), every perfect matching conjugating it to its inverse pairs distinct 3-cycles, since an involution preserving one odd cycle has a fixed point. There are three reversing offsets on each pair, giving \(T_N\) choices in one \(C_S(a_*)\)-orbit. Averaging that orbit's indicator over \(C_S(b)\) proves the formula. It counts on fixed labelled darts without enumerating matchings between cusp cycles.

For \(\mathcal O=C_S(b)\cdot t\) and \(\mathcal T=C_S(a_*)\cdot t_*\), the equivalent orbit-intersection formula is

\[
   F(b,t)=A_N\,\frac{|\mathcal O\cap\mathcal T|}{|\mathcal O|}
         =\frac{|C_S(b,t)|}{12^N N!}\,|\mathcal O\cap\mathcal T|.
\]

The point stabilizer in \(S\) of a perfect matching is \(C_2\wr S_{d/2}\). The corresponding representation is multiplicity-free, with one irreducible summand \([2\lambda]\) for each partition \(\lambda\) of \(d/2\); the notation doubles each row length. If \(E_\nu\) is the central projection onto \([\nu]\), it commutes with the two averages. Thus the formula is a sum of matrix coefficients over the even-row partitions of \(d\). Explicitly \(E_\nu=(f^\nu/d!)\sum_{g\in S}\chi^\nu(g^{-1})\rho(g)\), with \(f^\nu=\chi^\nu(1)\). The projections \(P_b,P_{a_*}\) need not be scalar on an individual summand, so the number of partitions does not give a running-time bound for the formula. [Srinivasan, *The perfect matching association scheme*](https://alco.centre-mersenne.org/articles/10.5802/alco.104/)

## The first two summands

The trivial summand gives \(\overline F=A_NT_N/|\Omega|\), the mean over uniform unrestricted \(t\). Stirling's formula gives \(\log\overline F=-N\log N+O(N)\). The mean permits exceptional values at particular planar dessins.

For \(x=a_*,b\), let \(Z_x(t)\) count matched pairs in one 3-cycle of \(x\). Put \(\mu=d/(d-1)\). For uniform \(t\),

\[
 \mathbb E Z_x=\mu,\quad
 \operatorname{Var}(Z_x)=\frac{d(d-2)}{(d-1)^2},\qquad
 \operatorname{Corr}(Z_{a_*},Z_b)=-\frac{2}{d-3}.
\]

The candidate pairs in the 3-cycles of either \(x\) form a two-regular graph of \(d\) edges. The two graphs have no common edge. Indeed \(\langle a_*\rangle\) and \(\langle b\rangle\) are distinct order-three subgroups acting by translation in a regular \(A_4\)-orbit. Two different candidate pairs have joint probability zero if they meet and \(1/((d-1)(d-3))\) if disjoint. Within one graph there are \(d\) identical ordered choices and \(2d\) ordered distinct intersecting choices. Across the two graphs there are \(4d\) ordered intersecting choices. These counts give the displayed moments.

The matching-pair indicators span the constants and the summand \([d-2,2]\). Indeed the representation on unordered pairs decomposes as \([d]\oplus[d-1,1]\oplus[d-2,2]\); the middle summand maps to zero because a perfect matching uses every vertex once. There are exactly two \(C_S(x)\)-orbits on unordered pairs, inside and between \(x\)-cycles. Thus the \(C_S(x)\)-invariant line in \([d-2,2]\) is spanned by \(Z_x-\mu\). The absolute inner product of the two unit vectors is \(2/(d-3)\), giving a lower bound of that size for the norm of \(P_bP_{a_*}\) on the complement of the constants.

Write \(k_1\) for the number of fixed points of \(b^{-1}t\). Each matching pair inside a \(b\)-triangle creates exactly one such fixed point, so \(Z_b(t)=k_1\). Since \(Z_{a_*}(t_*)=0\), the sum of the trivial and \([d-2,2]\) contributions is

\[
       \overline F
       \left[1+\frac{2(d-1)}{(d-3)(d-2)}(k_1-\mu)\right].
\]

In particular the first nonconstant term and the mean together give \(O(\overline F)\) uniformly over all \(t\).

## Contributions from partitions with a large first row

For any \(\nu=2\lambda\), the diagonal entry \(E_\nu(t,t)\) is constant in \(t\), hence equals \(f^\nu/|\Omega|\) by the trace. Cauchy–Schwarz for the orthogonal projection bounds every entry in absolute value by this number. Averaging its rows and columns by the two subgroups preserves the bound. The contribution to \(F(b,t)\) is therefore at most \(\overline F f^\nu\) in absolute value.

Put \(j=d-\nu_1\). Then \(f^\nu\le\binom dj\sqrt{j!}\). Given a standard tableau, record the \(j\) entries below its first row and the tableau there; these data determine the sorted first row. The dimension of any irreducible of \(S_j\) is bounded by \(\sqrt{j!}\). There are \(\exp(O(\sqrt d))\) partitions of \(d\). For fixed \(0\le \alpha\le12\), it follows that

\[
 \sum_{\nu:\ d-\nu_1\le\alpha N}
 \left|A_NT_N\langle\delta_t,P_bE_\nu P_{a_*}\delta_{t_*}\rangle\right|
 \le \exp(O(N))\,N^{(\alpha/2-1)N}.
\]

For every fixed \(\epsilon>0\), the sum through \(j=(2-\epsilon)N\) tends to zero even when the link has a realization. Along the [explicit sequence with factorially many realizations](link-arch-family.md), the sum through \(j=(8/3-\epsilon)N\) is negligible relative to the count. The signed sum over the remaining partitions supplies the difference. To improve the \(49/100\) coefficient for the oriented one-vertex problem, the terms through \(j=(2.98-\epsilon)N\) already satisfy a smaller bound. The larger-\(j\) terms remain uncontrolled.

For several components divide the contributions by \(|C_S(b,t)|\) to obtain their weighted count. There are \(\exp(O(N))\) multisets of planar links of total size \(12N\): order them, choose a composition of their total size, and apply the exponential planar-map bound to each entry. Hence division by these centralizers and summation over the link multisets preserve the displayed estimate on the sum of absolute contributions. The weighted count including disconnected gluings bounds the weighted connected count, and a connected class has at most \(d\) orientation-preserving automorphisms. This permits an upper bound via the whole weighted sum. The argument presently gives no improvement to the unconditional coefficient and the matching representation here concerns orientation-preserving gluings.

Schlage-Puchta's orbit-multiplicity optimization concerns all subgroups of a virtually free group. Liebeck–Shalev's results for homomorphisms from Fuchsian groups to symmetric groups concern products of conjugacy classes with variables summed over them. The present matrix coefficient retains the joint position of the prescribed \(b,t\). Already at \(N=2\) the same cusp widths \((1,1,2,2,9,9)\) occur with respective labelled counts zero and one. [Schlage-Puchta](https://arxiv.org/abs/1105.1297) · [Liebeck–Shalev](https://www.sciencedirect.com/science/article/pii/S0021869303005155)

## A second moment with the genus-zero restriction

Let \(\Omega_0(b)\) be the matchings \(t\) for which \(\langle b,t\rangle\) is transitive and the compact vertex link is a sphere. The count of its \(C_S(b)\)-orbits is at most exponential. The number \(|\Omega_0(b)|\) is \(\exp(O(N))N^{4N}\) on the factorial scale: the centralizer order has that size, and a connected dessin has at most \(d\) automorphisms. There is at least one such planar dessin at each \(N\), for example the suspension of a cycle for \(N\ge 2\).

Across all unrestricted matchings, \(\sum_{\Omega} F^2\ge\sum_\Omega F=A_N T_N=\exp(O(N))N^{5N}\). Hence the usual Cauchy–Schwarz upper bound \(\sqrt{|\Omega_0(b)|\sum_\Omega F^2}/|C_S(b)|\) cannot have coefficient below \(1/2\). Subtracting \(\overline F\) from \(F\) in the unrestricted second moment removes only \((A_NT_N)\overline F\).

Retain the prescribed genus and count distinct choices of the tetrahedral permutation in the moment

\[
 Q_N=\frac{1}{|C_S(b)|}\sum_{t\in\Omega_0(b)} F(b,t)(F(b,t)-1)
 =\frac{1}{12^NN!}\sum_{a'\in C_S(b)\cdot a_*,\ a'\ne a_*}
 |\mathcal T_{a_*}\cap\mathcal T_{a'}\cap\Omega_0(b)| ,
\]

where \(\mathcal T_x\) is the set of perfect matchings conjugating \(x\) to \(x^{-1}\). The equality follows by fixing the first tetrahedral permutation in each ordered pair via \(C_S(b)\). Splitting \(F\le1\) from \(F\ge2\) and applying Cauchy–Schwarz with \(F^2\le2F(F-1)\) in the latter range bounds the ordinary oriented one-vertex count by
\(\exp(O(N))(1+\sqrt{Q_N})\). Here passing from the weighted connected count to the ordinary count costs at most \(d\). An estimate \(Q_N\le\exp(O(N))N^{(0.98-\epsilon)N}\) would improve the \(49/100\) coefficient on this class. The factorial family forces \(Q_N\ge\exp(-O(N))N^{2N/3}\) on its subsequence, since the automorphism group of a connected planar link has order at most \(d\). This moment concerns a single connected planar link. For a profile containing repeated isomorphic vertex links, the order of the centralizer can grow factorially. A sum of squares of the isomorphism-class masses would use the square of that centralizer order in the denominator. The one-vertex second-moment implication does not give the same exponent for all vertex counts.

## Finite checks

Running \(\mathtt{python3\ -B\ verify\_character\_count.py}\) at \(N=1\) enumerates the subgroup averages directly and compares them with the separate search over cusp partners at all 9,720 connected matchings among all 10,395 matchings. The covariance check uses all 10,395. The orbit-intersection formula agrees with that search on all 6 oriented planar links at \(N=1\) and all 191 at \(N=2\). Among the latter, 179 have no realization, 6 have one, 5 have two and 1 has four, counting up to orientation-preserving isomorphism. [Verification program](verify_character_count.py)
