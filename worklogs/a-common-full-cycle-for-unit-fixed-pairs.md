# A common full cycle when the fixed pair has unit determinant

Use a connected plane pair $A,B$ on $n$ named sites in the
[third-permutation count](positive-third-permutation-sum.md).
Write $D=A^{-1}B$ and $a=c(A),b=c(B),d=c(D)$, so
$a+b+d=n+2$. Suppose the combined cycle indicators of $A,B,D$
modulo constants form an integral basis, omitting one cycle in
each list. This is $|\det U|=1$ for the **fixed pair** in the
[alternating matrix test](third-permutation-alternating.md).
It is independent of the choice of a third permutation.

There are at most $n\,4^{3n}$ permutations $C$ of positive
weight at the joint maximum
$$
            c(C)=d,\qquad c(A^{-1}C)=b,\qquad c(B^{-1}C)=a.
$$
Each has weight one and hence unit pinned incidence determinant.
The proof gives a common full cycle encoding all of them. It
does not need the nonabelian test.

## The fixed permutation

Set $(P_0,P_1,P_2)=(1,A,B)$. In the split lattice $H$ of the
alternating matrix test write $L_i$ for the graph of $P_i$ and
$M_i$ for the intersection of the other two graphs. Write
$M=M_0\oplus M_1\oplus M_2$. Each pair of these summands lies
in one graph, so $M$ is isotropic. The two projections of its
chosen basis are $U,U'$. Since $U$ is unimodular, $M$ is the
graph of a permutation $R$. Indeed for each integral $u$ lift
its class modulo constants to $M$ and take the representative
with actual first coordinate $u$. The second coordinate is an
integral linear function of $u$, preserving the dot product by
isotropy and fixing $\mathbf 1$. Such a map permutes the sites.

For $\{i,j,k\}=\{0,1,2\}$ we have
$L_i\cap M=M_j\oplus M_k$ by the direct splitting in the
[construction of $U$](third-permutation-alternating.md#two-projections-and-six-cycle-spaces).
Thus the three known permutations
$$
                            Q_i=R^{-1}P_i
$$
have transposition lengths $d-1,b-1,a-1$ respectively. Indeed
their fixed spaces modulo constants have dimensions equal to
the ranks of these intersections. They generate a transitive
group since $Q_0^{-1}Q_1=A,\ Q_0^{-1}Q_2=B$.

## The moving full cycle

By the [positive weight formula](positive-third-permutation-sum.md#positivity-for-arbitrary-third-permutations)
the weight of any $C$ equals
$$
                      \frac1n\det(I-\overline{R^{-1}C}),
$$
where the bar means induced action modulo constants. It is
zero unless $T=R^{-1}C$ has one cycle. In that case the
characteristic polynomial on the quotient is
$1+x+\cdots+x^{n-1}$ and the weight is one.

For full $T$ the joint maximum is precisely
$$
                      |Q_i|+|Q_i^{-1}T|=n-1
                             \qquad (i=0,1,2)
$$
in transposition length. Thus all three permutations are
prefixes of the same full cycle. Conversely every such full
cycle gives $C=RT$ with the required three counts and weight.

Rename $T$ by the standard numerical cycle. Each renamed
$Q_i$ is determined by a noncrossing partition in that order
and has at most $4^n$ possibilities. Since the triple is
transitive, identifying it with the original named triple
requires only one site image, with at most $n$ choices. This
recovers $T$ and then $C$, proving the bound.

[Checks of $R$, all weights and the common-prefix condition](verify_unit_fixed_pair.py)
cover 432 fixed pairs through five sites and 44,065 choices of
third permutation, including 3,660 at the positive joint maximum.
