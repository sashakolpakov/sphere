# A weighted Gram form for mixed dihedral orbits

Use the [three-bank returns with arbitrary involutions](two-plane-charts-for-unrestricted-dihedral-returns.md) in the cubic mother. No bound on the order of $T=LP$ is assumed. Put
$$
 R=PLP,\qquad C=RLR=P T^3,\qquad F'=FL C=F T^4 .
$$
We assume the connected Euler equalities used in the cycle presentation. In particular $(F,P)$ and $(F,L)$ are connected at equality and $c(F')=c(F)=t+1$. Write $f,f'$ for their respective cycle labels, with the root cycles containing a common marked site. The two partitions into cycles need not be the same.

**Result.** If the two cycle partitions coincide, every pass restricts to exactly $t$ active eight-site orbits of $\langle P,L\rangle$, with unimodular signed incidence. This remains true if the permutations $F,F'$ have different cyclic orders on the common parts. All other sites together cost at most exponentially many choices given those active charts. This includes the entire range $(PL)^4=1$ with arbitrary mixtures of regular orbits, smaller polygons and paths with fixed sites.

## The rectangular description before taking common cycles

For each site $i$ use the generator $u_i$ of its $F$-cycle, setting the root generator to one. The increments in the return presentation are $H_{Ci}H_i^{-1}$ where
$$
                       H_i=u_i^{-1}u_{Pi}u_{LPi}^{-1}u_{Ri}.
$$
In additive notation put $w_i=u_i-u_{Pi}$. Then $H_i=-w_i-w_{Ti}$ since $R=P T$. As $C=P T^3$ and $T C=P T^2$, the additive increment is
$$
                  (K u)_i=\sum_{j=0}^3 w_{T^j i}.                     \tag{1}
$$
Sum (1) over each nonroot $F'$-cycle to obtain the $t$ rows on the $t$ nonroot $F$-cycle variables. Equivalently the matrix is $Q_{F'}^T K Q_F$ with $Q$ the site-by-nonroot-cycle indicator matrices, taking (1) as the definition of $K$ on arbitrary site vectors.


## Restriction to joint orbits

Take the $a+1$ orbits of $\langle F,F'\rangle$. Let $Q$ denote their indicator matrix with the root orbit omitted. Restrict both sides of the bilinear form to the joint variables, giving $Q^T K Q$. Since $T^4=F^{-1}F'$, any such site function $u$ is invariant under $T^4$. The function $u\circ P$ has this same invariance since $P T^4 P=T^{-4}$. Thus (1) is four times the mean of $w$ over the $T$-cycle of $i$.

On a path of the two involutions $P,L$, the permutation $T$ is a full cycle and this mean is zero. On an alternating polygon $B$ with $2s$ sites, the two $T$-cycles are exchanged by $P$. Choose signs $\epsilon_i=+1,-1$ distinguishing the two cycles. Then $(K u)_i=(4/s)\epsilon_i\sum_{j\in B}\epsilon_j u_j$. Put $g_B=\gcd(s,4)$ and $q_B=s/g_B$. In each of the two $T$-cycles, any $g_B$ consecutive sites in $T$ order sample the joint names for a whole period. Define $m_B$ by taking their signed occurrence counts in the nonroot joint orbits, using one period from each of the two cycles. The full signed counts are $q_B m_B$. Hence
$$
                    Q^T K Q=\sum_B \frac{4q_B}{g_B} m_B m_B^T .        \tag{2}
$$
All weights are positive integers. The weight is one precisely when $s=4$.

On any pass this form is positive definite even when the original partitions differ. Indeed a vector in its rational kernel has zero scalar product with each $m_B$. The mean calculation then gives $K Q x=0$ at **every** site. Since $Q x$ lies in the column space of $Q_F$, this would give a kernel vector in the full exponent matrix unless $x=0$. This rank assertion is all we infer in the case of distinct partitions.


More precisely, on each polygon $(KQx)_i=(4/g_B)\epsilon_i m_B^T x$ holds integrally. Reducing this **before** taking the left projection shows that the columns $m_B$ for $4\mid s$ must span $\mathbb F_2^a$. Otherwise a nonzero binary vector gives $KQx=0$ and contradicts invertibility of the full binary exponent matrix. In particular, there must be at least $a$ distinct alternating polygons of lengths divisible by eight.

## Equal cycle partitions

Now $Q=Q_F=Q_{F'}$ after consistent naming. For a pass the determinant in (2) is one. Its Cauchy–Binet expansion over sets of $t$ polygons sums the squared maximal minors of the period counts times the products of the corresponding weights. Thus exactly one term survives. Its $t$ polygons have weight one and form a unimodular basis. All other $m_B$ vanish by basis exchange.

The counting inverse is the [connected restriction argument](the-cycle-presentation-and-gram-determinant-in-the-dihedral-action.md#the-determinant-and-deletion-of-surplus-packets). For $t>0$ the active columns span the reduced incidence space on the $F$ vertices, both using the $P$ edges and using the $L$ edges. Thus each restricted chart is connected and retains every vertex. On $m$ original sites, record all gap lengths and the fixed sites separately for each involution at cost $C^m$. A fixed site inside a vertex with retained sites can be erased by bypassing it, shortening one product cycle. All other deleted pairs are restored by noncrossing matchings on the restricted product cycles in each chart, also at cost $C^m$. Both restored charts have the same named sites, so all $P,L$ orbits and $F'$ are recovered. For $t=0$ both partial matchings are already noncrossing in the single $F$-order. This proves the stated reduction for the abelian test. Triviality of the nonabelian group of the restricted charts is unnecessary for the upper bound.

[Exact checks against the three-bank relation matrix](verify_weighted_dihedral_form.py)
