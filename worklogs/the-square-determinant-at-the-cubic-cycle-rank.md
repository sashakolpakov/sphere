# The square determinant at the cubic cycle rank

Use the [two-prefix action](two-prefixes-one-cubic-pin.md),
with $u^3=w^3=1$, $w^{-1}u=T$ a full cycle on $k$ sites, $u o=o$,
$P\le T$ and $u^{-1}Pu\le T^{-1}$. Write $p=k-c(P)$.
The incidence graph of $u,w$ is connected. Put
$$
   b=k+1-c(u)-c(w),\quad f_u=|\operatorname{Fix}(u)|,\quad
   f_w=|\operatorname{Fix}(w)|,\quad f=f_u+f_w .
$$
Thus $b$ is its cycle rank. Since $u$ fixes a site and both
fixed counts equal $k$ modulo three, $f\ge2$.

Every group pass satisfies
$$
               b+f-2=\frac{k+f-3}{3}\ \le\ p\ \le\frac{k-1}{2}.
                                                                    \tag{1}
$$
Thus $k-1-2p\le(k+3-2f)/3=b$ in the
[conjugator estimate](the-three-permutations-determining-the-cubic-conjugator.md#two-restrictions-on-a-cubic-lower-bound).
At $p=b$, let $\Delta$ be the absolute determinant of the original
abelianized presentation, including the pin. Then
$$
                  \boxed{\Delta=3^{f-2}|\det D|^2}.                \tag{2}
$$
Here $D$ has order $b$. On the integral cycle lattice of the bipartite
graph, with every edge directed left to right, take the map
$$
                        y\longmapsto (y_{Pi}-y_i)_i
$$
omitting one coordinate from each $P$ cycle. Use any integral
basis of flows. The exponent matrix has unit determinant exactly
when $f_u=f_w=1$ and this map is an isomorphism of lattices.
The group test still requires the noncommuting relations.

## Rank in characteristic three

Use matrices acting on columns of letter values by
$(\mathsf U y)_i=y_{u i}$ and similarly for $\mathsf W,\mathsf P$.
Set $F=I+\mathsf U+\mathsf U^2$ and $G=I+\mathsf W+\mathsf W^2$.
Before pinning, the rows of the exponent matrix are those of
$$
            J=F-I-\mathsf P(G-I)
              =F-G+(\mathsf P-I)(I-G).                           \tag{3}
$$
The row and column sums vanish. The pin replaces row $o$ by the
unit row at $o$. Thus $\Delta$ is the absolute principal cofactor.

Modulo three, $F$ has rank exactly the number of nontrivial $u$
cycles. The singleton blocks vanish and each triple has a block
of ones. The same holds for $G$. The last term of (3) has rank
at most $p$. Consequently $k-1\le (2k-f)/3+p$ for any group pass,
which proves the lower inequality in (1). The upper one is the
[full-cycle inequality](one-full-cycle-in-place-of-the-cubic-group-test.md#the-two-incidence-graphs).

## Factoring the cofactor

Let $H$ consist of the indicators of all but one cycle of each
of $u,w$. The columns $[\mathbf1,H]$ give an integral basis
of the sum of the two cycle lattices. They amount to a reduced
vertex incidence matrix up to signs and an integral change of basis.
A spanning tree minor is a unit, so the sum is primitive. Its
integral annihilator is exactly the flow lattice.

Work first on the real mean-zero space $V$, with $\Pi$ orthogonal
projection to it. Then
$$
         (F-G)|_V=(\Pi H)\,C\,(\Pi H)^t,\qquad
             C=\operatorname{diag}(C_u,-C_w).
$$
Indeed $F$ is the sum of the outer squares of the cycle indicators
with weight $d_j=3$ on a singleton and $d_j=1$ on a triple.
After projection the omitted indicator is minus the sum of
the others. Thus $C_u$ is diagonal with retained weights plus
the omitted weight times the all-ones matrix. The determinant
lemma gives
$$
           \det C_u=\left(\prod d_j\right)\sum_j d_j^{-1}
                      =3^{f_u} k/3 ,
$$
also when the retained list is empty. The same holds for $C_w$.

Let $E$ consist of the $p$ columns $e_{Pi}-e_i$ for the retained
indices in (2). They form an integral basis of vectors with
zero sum on every $P$ cycle, by successive differences along
the remaining paths. The map $\mathsf P-I$ has that same image
and its transpose has the same image too. Hence
$$
                     \mathsf P-I=E K E^t,\qquad |\det K|=1 .
$$
Indeed $E$ is primitive, so $E^t$ is onto the integer coordinate
lattice, and its kernel is the kernel of $\mathsf P-I$.

At $p=b$ the columns $[\Pi H,E]$ are a square list in $V$.
In (3) they give a factorization
$$
     J|_V=[\Pi H,E]\operatorname{diag}(C,K)[\Pi H,(I-G)E]^t.
$$
The two outer determinants in an orthonormal basis have identical
absolute value since the columns of $GE$ are in the span of
$\Pi H$. This value is
$$
      |\det[\mathbf1,H,E]|/\sqrt k=|\det D|/\sqrt k .
$$
For the last equality extend $[\mathbf1,H]$ to an integral
basis. Its remaining dual vectors form a basis of integral flows.
Projecting $E$ to the remaining coordinates gives the transpose
of (2)'s map. Finally, the absolute cofactor is $|\det(J|_V)|/k$
by the zero row and column sums, including the singular case.
The factors of $k$ cancel, giving (2).

[Checks by separate integral flow bases and word matrices](verify_cubic_flow_square.py)
