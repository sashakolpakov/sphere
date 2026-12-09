# Simple quotient targets for integral homology spheres

For each tetrahedron bound $N$, two finite nonabelian simple groups suffice to detect every nonspherical integral homology sphere (IHS) through size $N$ **by epimorphisms**. One can take $A_5$ and $L=\operatorname{PSL}_2(\mathbb F_p)$ for a common prime $p>5$. For all sufficiently large exact sizes $N$, two is the minimum possible number of simple target types. Separately, a list of at most $e^{CN}$ rank-one simple groups attains the earlier optimal $e^{\Theta(N)}$ scale for total logarithmic order. The two-target assertion uses a splitting prime without an order estimate. The vanishing test is a linear combination of two ordinary homomorphism counts, so its moments are mixed peripheral wreath counts. At all large sizes, $A_5$ embeds in every such detecting $L$, so $L$ alone detects by ordinary nontrivial homomorphisms. Two targets are necessary specifically for detection by epimorphisms. For the two-target selector, a fixed nonspherical manifold padded to size $N$ contributes at least $8|L|-119$ at every positive even Bonferroni depth below $8|L|-118$, already doubly exponential in $N$. For an arbitrary detecting simple-target list, growing subexponential depths also give superexponential total weight after integral-homology conditioning. [Subgroup and lift normalization](sphere-subgroup-upper-bound.md)

## Two targets, or a list of bounded total order

The fundamental group $\Pi$ of an IHS is perfect, as are its images. By Zentner, if the IHS is not a sphere then $\Pi$ has a nonidentity $\operatorname{SL}_2(\mathbb C)$ representation. Invert the difference of a nonidentity generator entry from its identity entry in the representation equations. The resulting nonempty affine scheme over $\mathbb Q$ has a point over $\overline{\mathbb Q}$. Take the Galois closure of the compositum of one solution field for each nonsphere through size $N$ without an $A_5$ quotient. There are finitely many inputs. Every prime splitting completely in this field and avoiding the finitely many denominators and nonzero entry-difference norms gives nonidentity reductions for all chosen inputs over $\mathbb F_p$. Such primes have positive density by Chebotarev. Discard $p\le5$. A nontrivial perfect image cannot lie in the scalar centre, so its projective image is nontrivial and perfect. Dickson's classification over the prime field leaves precisely $A_5$ and $L$. The chosen inputs exclude the former, proving surjectivity to $L$. [Zentner, Theorem 9.4](https://doi.org/10.1215/00127094-2018-0004) · [Dickson's classification, Guralnick–Zieve, Theorem A.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p11-p.pdf#page=41) · [Earlier common splitting prime for homomorphisms](sphere-subgroup-upper-bound.md#the-wreath-product-specialization)

For the order bound take the explicit common prime $p>5$ and extension-degree bound $D$ in the finite-slice construction. A nontrivial reduction exists in $\operatorname{SL}_2(\mathbb F_{p^e})$ for $e\le D$, with $D,\log p\le e^{C_0N}$. Its projective image is again nontrivial and perfect. The additional possibilities over extension fields in Dickson's theorem are $\operatorname{PSL}_2(p^i)$ and $\operatorname{PGL}_2(p^i)$ for $i\mid e$. The latter has a quotient of order two since $p$ is odd. Thus the image is one of the nonabelian simple groups in
$$
 \mathscr S_N=\{A_5\}\cup\{\operatorname{PSL}_2(\mathbb F_{p^i}):1\le i\le D\}.
$$
The sum of their log orders is $O(1+D^2\log p)\le e^{CN}$. Any list detecting via epimorphisms also detects via nontrivial homomorphisms on these inputs and hence satisfies the prior $e^{cN}$ lower bound on total logarithmic order. [Finite-slice theorem and order lower bound](universal-simple-sphere-detector.md)

For the cardinality lower bound the Poincaré homology sphere $P$ has binary icosahedral group $2I$ with centre $C_2$ and quotient $A_5$. Any epimorphism to a nonabelian simple group kills the centre and hence has quotient $A_5$. The Brieskorn homology sphere $\Sigma(2,3,7)$ maps onto the infinite triangle group $\Delta(2,3,7)$, and under any epimorphism to $A_5$ its central Seifert fibre must vanish. No such epimorphism from the triangle group exists. The order-seven generator would vanish and the remaining generators have mutually inverse images of orders dividing two and three. Both manifolds occur at every sufficiently large exact size by the padding below. [Seifert presentation](sphere-finite-quotients.md) · [Binary icosahedral group and Poincaré sphere](https://web.math.ucsb.edu/~mgscharl/papers/Poincare.pdf#page=4)

## Mixed moments and positive truncations

Let $h_J=|\operatorname{Hom}(\Pi,J)|$ and let $u_S$ count distinct normal kernels with quotient $S$. For the two-target list above, let $a_p$ denote the number of actual $A_5$ subgroups of $L$. Image-subgroup decomposition, perfection, and Dickson's classification give
$$
 h_{A_5}=1+120u_{A_5},\qquad h_L=1+120a_pu_{A_5}+|\operatorname{Aut}L|u_L .
$$
Thus $U=u_{A_5}+u_L$ is the explicit linear statistic
$$
 U=\frac{h_L-1}{|\operatorname{Aut} L|}
       +\left(1-\frac{120a_p}{|\operatorname{Aut}L|}\right)\frac{h_{A_5}-1}{120}.
$$
Its zero set is exactly the sphere class in the IHS ensemble. Every degree-$j$ polynomial in $U$ is a linear combination of homomorphism counts to $L^i\times A_5^k$ with $i+k\le j$. The conditioned wreath identity computes their sums over all actual free subgroups of index $12N$ with IHS completion. In particular, for any integer $t\ge1$ the positive statistic $(1+U)^{-t}$ gives an exact additive approximation, with error at most $2^{-t}$ times the number of IHS inputs; $t=O(N\log(N+1))$ gives the exact sphere count by taking the floor. Ordinary wreath moments alone supply no estimate for this reciprocal. [Conditioned normalization](homology-conditioned-wreath-counts.md)

More generally, for pairwise nonisomorphic nonabelian simple targets $S$ and nonnegative integers $d_S$,
$$
 \prod_S {u_S\choose d_S}
 =\frac{|\operatorname{Epi}(\Pi,\prod_S S^{d_S})|}
        {\prod_S d_S!\,|\operatorname{Aut}S|^{d_S}}.
$$
An ordered collection of epimorphisms with distinct kernels is jointly onto. Indeed, suppose induction gives surjectivity on the preceding product and append one more simple factor. For a proper subdirect image the projection kernel onto the preceding product is trivial in the new factor, by simplicity. The image is the graph of a surjection from the preceding product to that factor. The coordinate images there are normal and commute across coordinates, so exactly one maps isomorphically. This repeats a kernel. The displayed denominator now counts all orderings and quotient isomorphisms. Summing over $\sum d_S=i$ gives $\binom Ui$ for $U=\sum_Su_S$. Each epimorphism count is a signed linear combination of homomorphism counts into subgroups of its target by finite subgroup lattice inversion.

## Obstructions to the even Bonferroni upper sums

For even $j$, classical inclusion–exclusion gives the nonnegative majorant
$$
 B_j(U)=\sum_{i=0}^{j}(-1)^i{U\choose i}
 =\begin{cases}1&U=0,\\0&1\le U\le j,\\{U-1\choose j}&U>j.\end{cases}
$$
Any detecting simple-target list must contain $A_5$ as soon as $P$ is in the pool. The group $2I$ has exactly one $A_5$ quotient kernel, and every proper subgroup of $A_5$ is solvable. Hence $h_{A_5}(2I)=121$. For $P_k=\#^kP$, its fundamental group is a free product of $k$ copies of $2I$ and is perfect. Consequently
$$
 U(\pi_1P_k)\ \ge\ u_{A_5}(\pi_1P_k)=(121^k-1)/120.
$$
Choose a fixed simplicial triangulation of $P$ with $t$ tetrahedra. Connected sum along tetrahedron interiors gives $k(t-2)+2$ tetrahedra. To reach any sufficiently large exact $N$, use $k=\lfloor N/(2t)\rfloor$ and fill the remaining size with connected sums with spheres. The boundary 4-simplex has five tetrahedra and the join of two simplicial three-edge circles has nine. The increments three and seven generate every integer at least twelve. Thus $U\ge e^{cN}$ on a single exact-size nonsphere, uniformly in the detecting list. The same padding applies to fixed inputs above or to a simplicial triangulation of size at most $N-12$.

For even $j\ge2$ with $\log j=o(N)$, the inequality $\binom{U-1}{j}\ge((U-1)/j)^j$ gives $B_j(U)\ge e^{c'Nj}$ on this input. All other contributions are nonnegative, and any rooted triangulation contributes at least once to the actual-subgroup sum. Thus the total upper sum grows superexponentially whenever $j$ tends to infinity subexponentially, even after integral homology conditioning.

**For every detecting pair of the displayed prime-field form, even constant positive truncation depth fails.** At all sufficiently large exact sizes the fixed homology sphere $\Sigma(2,5,7)$ occurs by padding. It has no $A_5$ quotient, since killing the order-seven generator in its triangle quotient leaves mutually inverse elements of orders dividing two and five. In every nonabelian simple quotient the central fibre dies and the order-five generator must survive, by the same argument with two and seven. Detection forces $5\mid |L|$, so $p\equiv\pm1\pmod5$. In this case there are two self-normalizing classes of $A_5$ subgroups in $L$, whence $a_p=|L|/30$. Since $|\operatorname{Aut} L|=2|L|$ for prime $p>5$, the two-coordinate formula becomes
$$
 U=(h_L-1)/(2|L|)-(h_{A_5}-1)/120.
$$
[Seifert presentation](sphere-finite-quotients.md) · [Jones, Lemmas 2.1–2.3](https://arxiv.org/pdf/2411.02219#page=3) · [Projective semilinear automorphisms](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p11-p.pdf#page=43)

In particular $h_L=1+2|L|(u_L+2u_{A_5})$. Write $I_N$ for the pool of actual subgroups with IHS completion and $s_N$ for its sphere count. On nonspheres $h_L\ge1+2|L|$. The size lower bound for common detecting targets and the ambient count $f_N=\exp(O(N\log(N+1)))$ give, for every detecting prime-field pair at sufficiently large $N$,
$$
 0\le \sum_{H\in I_N}h_L(\Pi_H)^{-1}-s_N
 \le f_N/(1+2|L|)\le \exp(O(N\log(N+1))-e^{cN}).
$$
This evaluates the total error and yields $s_N$ by taking the floor of the positive sum with a single prime-field rank-one group. It still requires an estimate of the total reciprocal sum to upper-bound $s_N$.

For $P$ we have $h_L=1+120a_p=1+4|L|$, since its only possible nontrivial image in $L$ is $A_5$ (the projective image is perfect and $|2I|<|L|$). For $P\#P$ both homomorphism counts square. The last formula gives exactly
$$
 U(\pi_1(P\#P))=8|L|-118.
$$
This is even. The product target $A_5\times L$ detects all exact-size IHS by ordinary homomorphisms, so $\log |L|\ge e^{cN}$ by the common-target order obstruction after adjusting $c$. Pad $P\#P$ to exact size $N$. Every positive even $j<U$ then satisfies $j\le U-2$ and gives $B_j(U)\ge U-1$, already doubly exponential in $N$. Thus every even depth between two and $8|L|-120$ fails to give even an exponential upper sum on this ensemble. A depth reaching $U$ removes this particular contribution. This argument concerns the stated inclusion–exclusion upper sums. It does not lower-bound the original reciprocal sum or exclude positive weights which tolerate large representation counts without growing at infinity. [Common-target lower bound](common-finite-targets.md)

The obstruction for the same full-IHS detecting pair also survives restricting the upper sum to irreducible inputs. Kawauchi’s imitation theorem gives a fixed closed hyperbolic IHS $Y$ with a degree-one map $Y\to P\#P$ inducing an integral homology isomorphism. Degree one makes its map on fundamental groups surjective, so pullback injects the counted simple quotient kernels and $U(\pi_1Y)\ge8|L|-118$. Since $B_j(U)=\binom{U-1}{j}$ increases with $U>j$, padding this single hyperbolic input gives the same lower bound $8|L|-119$ for each even $2\le j\le8|L|-120$. The detecting pair is still required to work on all IHS of the size in question. [Kawauchi’s theorem in Cochran–Masters, Proposition 1.3](https://arxiv.org/pdf/math/0508294#page=3)

## Pointwise polynomial tests with a fixed simple target

Fix a finite nonabelian simple group $S$. There are constants $c,\eta>0$ depending on $S$ such that for every sufficiently large exact $N$ and every integer $0\le u\le K_N=\lfloor\exp(cN^\eta)\rfloor$, an IHS triangulation of size $N$ has exactly $u$ quotient kernels of type $S$ and no nontrivial quotient isomorphic to a proper subgroup of $S$. Indeed, the function which returns the integer represented by a binary word $w$ is in #P: guess a word of the same length and accept if its value is smaller. Kuperberg–Samperton's parsimonious reduction for fixed $S$ sends $w$ to a triangulated IHS with precisely that many quotient kernels and the stated proper-subgroup promise. Its output has at most $C(|w|+1)^d$ tetrahedra for fixed $C,d$. If a subdivision is needed to perform simplicial connected sums, two barycentric subdivisions increase this bound by only a constant factor. For $|w|\le c_0 N^{1/d}$ choose $c_0$ small enough to leave twelve tetrahedra for the padding above. At $u=0$ one may instead choose the actual sphere at size $N$. This argument uses the theorem's parsimonious conclusion, independently of complexity separation assumptions. [Kuperberg–Samperton, Theorem 1.1](https://arxiv.org/pdf/1707.03811#page=1)

On these inputs *every* homomorphism count to a subgroup $J\le S^b$ is a polynomial in $u$ of degree at most $b$. To see this, view a homomorphism into $J$ as an ordered tuple into $S$. Each active coordinate is onto. Partition its active coordinates by equality of kernels and order the blocks by least coordinate. For a partition with $k$ blocks there are $(u)_k$ assignments of distinct kernels. Fix a representative epimorphism for each chosen kernel; their product is onto $S^k$ by the argument above. Within each block the coordinate maps are obtained from its representative by independent target automorphisms. Whether the tuple has image in $J$ now depends only on these automorphisms and the partition, since it is the image of $S^k$ under a specified product of diagonals, coordinate automorphisms and trivial coordinates. The coefficient multiplying $(u)_k$ is therefore independent of the chosen kernels and of the input. This applies also to finite linear combinations of these counts and, by subgroup inversion, epimorphism counts with targets in the same class.

Suppose such a linear combination using $J\le S^b$, $b\le j$, gives weight at least one on the sphere and absolute weight at most $1/2$ on every IHS having an $S$ quotient, all at size $N$. Its restriction is a real polynomial $f(u)$ of degree at most $j$. Dividing by its value at zero sets $f(0)=1$ while preserving $|f(i)|\le1/2$ at $1\le i\le K_N$. Write $K=K_N$ and $M=\max_{[0,K]}|f|$. Markov's polynomial inequality on this interval gives $\max|f'|\le 2j^2M/K$. Comparing a maximizing point to its nearest grid integer yields $M\le1+j^2M/K$. If $j^2\le K/2$, then $M\le2$, and the change from $0$ to $1$ implies $1/2\le4j^2/K$. In either case $j\ge\sqrt{K/8}$. Exact vanishing at every positive grid integer forces $j\ge K$ by the root count. Thus even arbitrary signed coefficients with target subgroups of a bounded power need stretched-exponential power degree for uniform pointwise suppression on these conditioned inputs. A small aggregate can tolerate some individual exceptions; this last conclusion is pointwise and uses fixed $S$.

For comparison, if $0\le U\le V$ is a known integer range, $V>1$, one can keep an upper polynomial nonnegative and bounded on the full grid. With $T_j$ the Chebyshev polynomial use
$$
 C_j(U)=\left(\frac{T_j((V+1-2U)/(V-1))}{T_j((V+1)/(V-1))}\right)^2 .
$$
At zero it equals one. At $1\le U\le V$ it is at most $4\exp(-4j/\sqrt V)$ because $\operatorname{arcosh}((V+1)/(V-1))=\log((\sqrt V+1)/(\sqrt V-1))\ge2/\sqrt V$. Thus $j=O(\sqrt V\,N\log(N+1))$ ensures aggregate error below one on the entire size-$N$ pool. For $S=A_5$ alone one can take $V=\lceil60^{N+1}/120\rceil$ since the truncated manifold group has $N+1$ generators. This gives a concrete positive approximation to the number of IHS without an $A_5$ quotient using degree $2j$ raw moments. For the detecting pair the same formula concerns the actual sphere count, but its required range already includes $8|L|-118$. Bounding the sphere upper sum exponentially, or evaluating the reciprocal weight without this range cost, remains open.
