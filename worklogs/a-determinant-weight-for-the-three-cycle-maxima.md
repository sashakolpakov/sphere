# Orthogonal determinant weighting and three cycle maxima

Let $U$ be real orthogonal on $r$ slots and $U\mathbf1=\mathbf1$.
Write $P_g f(i)=f(gi)$ for permutation pullbacks. Put
$$
    s(g)=\det\left((I-P_g U)|_{\mathbf1^\perp}\right)\ge0 .
$$
The determinant on zero slots of the orthogonal complement at $r=1$
is one. Eigenvalues come in conjugate pairs or equal $\pm1$.
Use the probability law $\Pr(g)=s(g)/r!$.

## One exact marginal

For a bijection $R$ from the domain to the heads, let
$T=P_R U$ and $d=\operatorname{rank}(I-T)$. Write $W$ for the image
of $I-T$ and $F=W^\perp$ for its fixed subspace in the sense
$F=\ker(I-T)$. Put $D(T)=\det((I-T)|_W)>0$.
Every positive-mass completion has
$$
               c(R^{-1}g)\le d+1
$$
by the rank inequality for the product $P_g U=P_{R^{-1}g}T$.
The probability of equality is exactly
$$
                        p_R=\frac{D(T)}{(d+1)!}.                \tag{1}
$$

First the mean of $s$ under uniform permutations is 1. Expand
the determinant on $\mathbf1^\perp$ in traces of exterior powers.
Averaging a permutation on any positive exterior power gives
the projection onto its invariant vectors, which is zero. For
degree one this uses the sum-zero space. In higher degrees swapping
two indices of any coordinate wedge negates its coefficient.

For (1) put $k=R^{-1}g$ and suppose $c(k)=d+1$. On
$\mathbf1^\perp$ let $E$ be the image of $I-P_k$, with orthogonal
complement $L$ there of dimension $d$. Then
$$
       s(g)=D(T)\prod_{B\text{ cycle of }k}|B|
                \cdot |\det(\Pi_L|_W)|^2 .                      \tag{2}
$$
Indeed write $I-P_k T=(I-P_k)+P_k(I-T)$. Factor it through
$E\oplus W$ by orthogonal projections to those two spaces,
the two operators on them, then by addition of the first output
to $P_k$ times the second output. The outside maps each have
absolute determinant $|\det(\Pi_L|_W)|$ since $P_k$ fixes $L$.
The first internal determinant is the product of the cycle sizes
by the nontrivial roots of unity on each cycle.

For a uniform conjugate of $k$ the mean squared projection
determinant in (2) is $1/\binom{r-1}d$. To see this, average the
rank-one orthogonal projector of $\bigwedge^d L$ under permutations.
On $\bigwedge^d\mathbf1^\perp$ the average is scalar. Here is
a direct proof. Its matrix on the full coordinate wedges has
constant diagonal. Entries for index sets differing at two or
more indices vanish by a transposition inside only the first.
Entries differing by one are prescribed by a single coefficient
and the orientation signs. Consequently the average is a linear
combination of the identity and exterior multiplication by
$\mathbf1$ after contraction by $\mathbf1$. The latter vanishes
on the sum-zero exterior power. The trace on that power is 1.
Degree zero is immediate.

Summing the cycle-size products over permutations with $d+1$
cycles gives $r!\binom{r-1}d/(d+1)!$ by ordering the cycles,
marking a start in each and using compositions of $r$.
This proves (1).

## Conditioning on one image

Let $r>1$, choose a tail $i$ and consider the event $g(i)=h$.
Put $\alpha=1-U_{hi}$. If $\alpha=0$, orthogonality forces
every such $P_g U$ to fix $e_i$, giving zero mass. Otherwise
on the remaining rows and columns define
$$
            U'_{ab}=U_{ab}+U_{ai} U_{hb}/\alpha
                          \qquad(a\ne h,\ b\ne i).              \tag{3}
$$
It is orthogonal and fixes the constants. Indeed extend an input by
the coordinate $x_i$ chosen so that $x_i=(Ux)_h$. These two equal
coordinates cancel in the equality of squared norms. Constants
extend to constants. Eliminating $i$ in $I-P_g U$ gives exactly
$I-P_{g'}U'$ where $g'$ is the remaining bijection. Each principal
cofactor of either matrix equals its orthogonal-complement
determinant divided by its size, even in the singular case.
Using a cofactor at a retained slot gives
$$
       s(g)=\frac r{r-1}\alpha s'(g'),\qquad
       \Pr(g(i)=h)=\frac{\alpha}{r-1}.                          \tag{4}
$$
Conditionally the residual law is precisely the same tilted law
at $U'$.

For each offset $R$, put $k=R^{-1}h$. If $k=i$, restrict $R$
to the remaining sets. Otherwise set $R'(k)=Ri$ and keep all
other remaining values. The residual relative permutation is
the first return of $R^{-1}g$ after deleting $i$. Thus a cycle
has been completed exactly when $k=i$.

## Ratios for a prescribed maximum

Let $p_R(h)$ denote the conditional probability of the original
maximum in (1) after $g(i)=h$, for $\alpha>0$.
Writing $\ell=\|\Pi_W e_i\|^2$, one has
$$
    \frac{p_R(h)}{p_R}
      = (d+1)\frac{\ell}{\alpha}\quad(k=i),
    \qquad
    \frac{p_R(h)}{p_R}\le2\quad(k\ne i).                        \tag{5}
$$
Moreover either the original maximum has become impossible
or it is exactly the new maximum, accounting for a completed cycle.

When $k=i$, the matrix $I-P_{R'}U'$ is the Schur complement at
$i$ of $I-T$. Its rank is $d-1$. Its determinant on its image
is $D(T)\ell/\alpha$. To verify the latter identity, sum all
order-$d$ principal minors of $I-T$ containing $i$. The sum is
$\alpha$ times the sum of the maximal principal minors of the
Schur complement. On writing $I-T=V H V^{\mathsf t}$ for
orthonormal columns $V$ spanning $W$, each initial minor is
$\det H=D(T)$ times the square of the corresponding row minor
of $V$. The sum of those squares containing $i$ is $\ell$,
by Cauchy-Binet after weighting row $i$ or by completing its
direction to an orthonormal basis. Now apply (1).

When $k\ne i$, first swap the two rows $i,k$ of $T$, obtaining
$\widetilde T$. Then eliminate the diagonal pivot $\alpha$ at $i$
as before. Put $v=e_i-e_k$. The swap gives
$$
           I-\widetilde T=I-T+vv^{\mathsf t}T .
$$
If $v\in W$, this matrix has rank at most $d$, and the Schur
complement rank at most $d-1$. Thus the $d+1$ cycles needed
after the nonclosing choice are impossible. Otherwise the rank
is $d+1$ and
$$
          D(\widetilde T)=D(T)\|\Pi_F v\|^2 .
$$
Indeed the operator vanishes on $F\cap v^\perp$. In an orthonormal
basis of $W$ followed by the direction of $\Pi_Fv$, the determinant
on their combined space is that of a block $\operatorname{diag}(H,0)$
after a rank-one update. Only the last diagonal cofactor contributes
and $T$ fixes $\Pi_Fv$. The Schur complement rank is now $d$ as
needed. With $\widetilde W$ the image for the swapped matrix,
(1) and the preceding pivot computation give
$$
    \frac{p_R(h)}{p_R}
       =\frac{\|\Pi_Fv\|^2\,\|\Pi_{\widetilde W}e_i\|^2}{\alpha}
       \le2,
$$
since $\Pi_Fv=\Pi_F(e_i-T^{\mathsf t}e_k)$ and the latter
unprojected vector has squared norm $2(1-T_{ki})=2\alpha$.

## The product at a slot of three distinct images

For three offsets $R_0,R_1,R_2$ put $p=\prod_j p_{R_j}$.
If their images at $i$ are pairwise distinct, (4) and (5) give
$$
    \sum_{\alpha>0}\Pr(g(i)=h)\prod_j p_{R_j}(h)
       \ \le\ \left(8+\frac{4\sum_j(d_j+1)}{r-1}\right)p
       \ \le\ 32p.                                              \tag{6}
$$
The nonclosing terms use three bounds of 2. In each remaining
term at most one maximum closes a cycle, and its factor
$1/\alpha$ cancels in (4). One may also omit all choices
closing more than one cycle and use the same inequality for
the retained terms at any slot.

Iterating from $r=n$ multiplies this upper estimate by at most
$32^n$ until every remaining slot has at least two coincident
offset images. Paths on which one of the maxima has become
impossible may be dropped. The resulting estimate is on the
expected **product of marginal probabilities** at the stopping
time. To bound the joint probability by this estimate requires
a further argument at the stopping configurations.

[Exact rational checks](verify_orthogonal_tilt.py) and [the joint event for the free mother](the-joint-cycle-event-for-a-fixed-schreier-pair.md).
