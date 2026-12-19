# Paired fifth-order incidences and their skew form

Use [the signed permutation calculation](a-signed-permutation-on-the-fifth-order-orbits.md) in the flag mother. Consider the extremal case with $m=10e$ letters, all $2e$ orbits of $A$ of length five, and $e$ cycles of $p$, all even. No specific lengths on $p$ are assumed. This is the case of equality $c(z^{-1}y)=c(t)$ with no unpaired cycles or fixed points. We derive an exact test for **trivial abelianization**, retaining one row per pairing. We also identify a symmetry that makes the second determinant one automatically.

For trivial abelianization the rows of the signed incidence $D$ necessarily come in opposite pairs. Suppose such a pairing has been chosen, whether or not the group passes. Order rows with one member of each pair first and their partners last. Write
$$
             D=\binom{d}{-d},\qquad U=\binom{I_e}{I_e}.
$$
Recall that $E$ is the site-by-orbit matrix of $A$ and $(R b)_i=b_i+b_{p^{-1}i}$. Solve
$$
                   R B=E U,\qquad Q=U^t E^t B-5 I_e.              \tag{1}
$$
The right hand side for $R$ has zero alternating sum on every $p$-cycle. Thus one may set one row of $B$ to zero on each such cycle, then propagate by subtraction. Different solutions differ by alternating constants, killed by $U^t E^t$.

**Determinant formula.** The matrix $Q$ is integral skew-symmetric. For the integral relation matrix $N$,
$$
                 |\det N|=(\det d)^2\,\det(I_e+Q).             \tag{2}
$$
Thus abelianization is trivial exactly when $d$ is unimodular and $Q=0$. Indeed $R+R^t=R^t R$, giving
$$
    (EU)^t B+B^t(EU)=B^t R^t R B=10I_e .
$$
The eigenvalues of $Q$ occur in imaginary conjugate pairs or are zero, so $\det(I+Q)\ge1$ with equality precisely at zero skew form.

For (2) write the two halves of the orbit variables as $u_+=w+v,\ u_-=w$. Propagate $Rb=Eu$ around each $p$-cycle leaving one initial variable $x_j$ per cycle. The unused equations are the alternating sums $d^t v=0$ up to signs. Propagation uses only unit pivots. Take first the sums of the paired rows of $2u-E^t b=0$, then the positive rows alone. In the variables $(v,w,x)$ the remaining square matrix is block triangular with diagonal blocks
$$
                d^t,\qquad 4I-U^t E^t B,\qquad -d
$$
up to signs on the cycle variables or rows. To see the middle block set $v=0$ when reading its coefficient. Then $b=Bw$ plus the alternating constants $x_j$ with a choice of origins. Those constants vanish from the sums and contribute $-d$ on the positive rows. The middle block is $-I-Q$, proving (2) even if $d$ is singular.

## Reversal on the chosen pairs

Suppose an involution $J$ preserves each $p$-cycle, reverses its cyclic order and interchanges the two alternating classes in it. Suppose also that $J$ interchanges the two orbits in each chosen pair of $A$-orbits as sets. It need not preserve their internal orders. This already gives the opposite rows of $D$. Moreover **$Q=0$**. Write $J$ also for the permutation matrix. Then $JRJ=R^t$ and $JEU=EU$. The matrix $B'=JB$ solves $R^t B'=EU$ and $(EU)^t B'=(EU)^t B$. Now
$$
              (EU)^t B'=B^t R^t B'=B^t EU
$$
makes $(EU)^t B$ symmetric. Hence with this symmetry one can check all the integral relations using only the determinant of $d$.

One source of this reversal uses three involutions $K,L,J$ with $p=KJ$ and $A=LJ$. Take each component of $K,J$ to be a path with both endpoint edges of colour $J$. Take each component of $L,J$ to be an alternating ten-cycle. Then the two $A$-orbits per ten-cycle are paired as above, and each path gives one even $p$-cycle. When the numbers of paths and ten-cycles agree we obtain exactly the indicated size relation. The original coefficient permutations are simply $z=LK$ and $y=L(JKJ)$, so one still has to ensure that they are prefixes of a common full cycle.

[Exact integer checks of both factors](verify_paired_fifth_order.py)
