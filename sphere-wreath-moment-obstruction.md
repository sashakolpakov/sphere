# A factorial obstruction to fixed-moment sphere bounds

For an admissible actual index-$12N$ subgroup $H$ in the tetrahedral group, write $\Pi_H$ for the fundamental group of its represented closed oriented 3-manifold. Fix a finite group $Q$ of order $q\ge2$ and set
$$
                   X_H=|\operatorname{Hom}(\Pi_H,Q)|-1.
$$
Each sphere contributes $X_H=0$. Constrained wreath counts give the moments of $X$ through the targets $Q^j$. These bounds apply to the ensemble of all admissible subgroups at size $N$, before restricting the homology of their manifolds. They are uniform in $Q$, which may depend on $N$. [Wreath-product formula and moment bounds](sphere-subgroup-upper-bound.md)

## Two moments

Choose a fixed triangulation of $\#^2(S^1\times S^2)$ with $t$ tetrahedra and $3\mid t$, for instance by first barycentrically subdividing a simplicial triangulation. A succession of $t/3$ tetrahedron stellar subdivisions gives a second base of size $2t$ with the same fundamental group $F_2$. At size $N=2tk$, take all degree-$2k$ covers of the first and all degree-$k$ covers of the second. Their groups are respectively $F_{2k+1}$ and $F_{k+1}$ by Nielsen–Schreier. Thus their $X$ values are
$$
                         b=q^{2k+1}-1,\qquad a=q^{k+1}-1,\qquad b\ge2a>0.
$$
Each family supplies at least $(k-1)!/(24t)$ distinct admissible actual subgroups. Indeed, among transitive actions of $F_2$ on $d$ letters take a $d$-cycle for the first generator and any permutation for the second. There are $(d-1)!d!$ labelled choices, giving at least $(d-1)!$ unpointed cover classes. Upon forgetting the map a triangulation has at most $12t_0$ projections to a fixed oriented $t_0$-tetrahedron base, since the image of one oriented flag determines the map. Each unmarked triangulation supplies at least one actual subgroup of the tetrahedral group. The two families have different free ranks.

Write $A$ for the number of admissible subgroups and $M_j=\sum_H X_H^j$. The Cauchy–Schwarz upper estimate for the number of spheres has value
$$
                    A-M_1^2/M_2=\min_{\lambda\in\mathbb R}\sum_H(1-\lambda X_H)^2.
$$
For any $\lambda$, the larger of $|1-\lambda a|$ and $|1-\lambda b|$ is at least $(b-a)/(a+b)\ge1/3$. Therefore
$$
                 A-M_1^2/M_2\ \ge\ \frac{(k-1)!}{216t}.
$$
In particular an exponential upper bound for this expression is impossible, even with $Q$ chosen separately at each size. All inputs used for this lower bound on the expression represent nonspherical manifolds.

## Every fixed-degree polynomial majorant

Fix $s\ge1$. Let $P=P_{N,Q}$ be any real polynomial of degree at most $s$ satisfying $P(0)\ge1$ and $P(X_H)\ge0$ for every admissible $H$. Its moment estimate $\sum_H P(X_H)$ is an upper bound for the sphere count. All such estimates grow at least factorially along one arithmetic progression, uniformly in the polynomial and in the nontrivial finite target.

Take triangulations of the same closed manifold with $jt$ tetrahedra for $j=1,\ldots,s+1$, using stellar subdivisions. Choose $N$ divisible by $t\,\operatorname{lcm}(1,\ldots,s+1)$ and put $d_j=N/(jt)$. Their respective covering families supply at least $(d_j-1)!/(12jt)$ admissible subgroups with $X_H=x_j=q^{d_j+1}-1$. Arrange the distinct positive $x_j$ in increasing order. Consecutive values differ by a factor of at least two because the $d_j$ are distinct integers. For each node the absolute value of its Lagrange coefficient at zero satisfies
$$
          \left|\prod_{\ell\ne j}\frac{-x_\ell}{x_j-x_\ell}\right|\le 2^s .
$$
Each node below $x_j$ contributes a factor at most one, and each above it contributes a factor at most two. Interpolating $P(0)$ forces at least one $P(x_j)\ge1/((s+1)2^s)$. Writing $d_* = N/((s+1)t)$ gives
$$
         \sum_H P(X_H)\ \ge\
         \frac{(d_*-1)!}{12(s+1)^2t\,2^s}.
$$
Thus adapting the polynomial to the observed moments or changing $Q$ cannot make a fixed-degree nonnegative polynomial majorant yield an exponential estimate on the unconditioned ensemble. Restricting first to integral homology spheres removes these free-group families. A sharper obstruction on a different family permits growing moment degree. [Rank-varying branch-cover family and sharper moment bound](sphere-subgroup-upper-bound.md)

## Joint polynomial tests with many finite targets

Take any finite list of finite targets $Q_i$ and a real polynomial $P$ in the raw homomorphism counts, with $P(1,\ldots,1)\ge1$ and $P\ge0$ at every candidate's count vector. The targets and polynomial may vary with $N$. On the group $F_r$ the polynomial evaluates to an exponential sum
$$
 f(r)=P(|Q_1|^r,\ldots,|Q_m|^r)=\sum_{u=1}^{K}a_u\lambda_u^r .
$$
Here the $\lambda_u$ are the distinct products $\prod_i|Q_i|^{e_i}$ appearing with nonzero combined coefficients after expanding into monomials. All $\lambda_u$ are at least one. Polynomials in shifted counts can first be expressed in these raw variables. The number $K$ of distinct product orders can be smaller than the number of monomials.

Use the three-tetrahedron branched-cover family at $N=3d$. Its rank strata supply at least $d!/[72d^2j!]$ unmarked oriented realizations with group $F_{d-1-j}$ for $0\le j\le d-2$. Each supplies an admissible actual subgroup. [Construction and rank-stratum count](sphere-subgroup-upper-bound.md)

Suppose $1\le K\le d-1$. Set $D=d-1$, $\beta_u=1/\lambda_u\in(0,1]$ and $b_u=a_u\lambda_u^D$. Then $f(D-j)=\sum_u b_u\beta_u^j$. Let $R(x)$ be the polynomial of degree less than $K$ interpolating $x^D$ at the distinct nodes $\beta_u$. Its coefficient $\ell^1$ norm has the uniform bound
$$
                   \|R\|_1\ \le\ \sum_{\ell=0}^{K-1}2^\ell {D\choose\ell}\ \le\ 3^D .
$$
In the Newton interpolation formula the divided difference of order $\ell$ is a derivative of $x^D$ at a point of $[0,1]$ divided by $\ell!$, hence has magnitude at most $\binom{D}{\ell}$. The $\ell$-fold product of linear factors $x-\beta_i$ has coefficient norm at most $2^\ell$. This bound is independent of the spacings of the product orders.

Write $R(x)=\sum_{j=0}^{K-1}c_jx^j$. Evaluation at the nodes gives
$$
 1\le f(0)=\sum_u b_u\beta_u^D
         =\sum_{j=0}^{K-1}c_j f(D-j).
$$
All $f(D-j)$ are nonnegative by the candidate condition. At least one is at least $3^{-D}$. Multiplying by the minimum stratum size proves that the raw joint-moment upper estimate itself satisfies
$$
 \sum_H P\bigl((|\operatorname{Hom}(\Pi_H,Q_i)|)_i\bigr)
       \ \ge\ \frac{d!}{72d^2(K-1)!\,3^{d-1}} .
$$
In particular $K=o(d)$ leaves a lower bound with full logarithmic leading coefficient $1/3$ on the $N=3d$ scale. Any exponential estimate requires $K\ge d-O(d/\log d)$ along these sizes. Indeed if $K<d/2$ then already the top $\lfloor d/2\rfloor$ factors of $d!/(K-1)!$ contribute $\exp(\Omega(d\log d))$, and otherwise each of its $d-K+1$ factors is at least $d/2$. This lower bound concerns a polynomial estimate on the entire ensemble. The large contributions come from groups with nonzero abelianization and are excluded by a prior integral homology sphere restriction.
