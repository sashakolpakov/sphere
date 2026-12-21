# Branch determinants and the integral return index

Use the [two ternary orders](two-ternary-orders-for-the-four-returns-of-the-free-mother.md)
$A,B$, the matching $h$ and the four lists of the free mother.
Define
$$
             d=2r+2-c(Ah)-c(Bh).
$$
For this note give end $2i$ the column $e_i$ and its mate
$2\pi(i)+1$ the column $-e_i$ in $\mathbb Z^r$. Let $a_v,b_v,c_v$
be the **signed sums** on the three child subtrees in original
order. At each internal vertex put the two columns
$$
                    a_v+b_v,\qquad b_v+c_v.                      \tag{1}
$$
For $\epsilon=0,1$ let $Y_\epsilon$ concatenate the column pairs of
the vertices with that bit. For a set $I$ of $d$ letters put
$$
     m_\epsilon(I)=\sum_{\substack{J\ \text{a set of bit }\epsilon
                        \text{ vertices}\\ |J|=d/2}}
            \det Y_\epsilon[I,\text{both columns of each }v\in J].
                                                                    \tag{2}
$$
Keep the column order within each pair. Permuting whole pairs
does not change the sign. Use the empty determinant one, the
empty sum zero and the gcd of an empty family zero.

**Integral test.** The integer $d$ is nonnegative and even.
For every $I$ we have $|m_0(I)|=|m_1(I)|$. For either bit the
gcd of these absolute values is exactly the order of the
abelianization of the four-return group, writing zero for
infinite order. Thus a pass requires gcd one.

In particular if $c(Ah)+c(Bh)=r+3$, then $d=r-1$. Finiteness
requires exactly $(r-1)/2$ vertices of each bit. In that case
the answer is simply the absolute determinant of either matrix
$Y_\epsilon$ with **any single row omitted**. This gives a test
of all primes at once. If $c(Ah)+c(Bh)<r+3$ the order is infinite.

## Signed interlacement

Write $l_i$ for the signed column at end $i$. For $D=A,B$ put
$$
             K_D=\sum_{i<_D j}l_i l_j^\top+I_r,
$$
starting the order at zero. The sum of all columns is zero, so
rotating the order makes no change. Each diagonal is zero.
The matrix is skew since the ordered contributions in both
directions add to $-\sum_i l_i l_i^\top=-2I_r$. Off the diagonal
this records signed alternation. The kernel calculation below
works over $\mathbb Z$ and every field.

Choose a scalar $z$ on each $Dh$ cycle, writing $z_i$ for the
value at end $i$. Form $x$ by taking the weighted sum of signed
exponent columns of the cycles. Thus
$l_i^\top x=z_i-z_{h i}$. Equivalently,
$$
                      z_{D i}=z_i-l_i^\top x .
$$
Given $x$, integrate this rule with one starting scalar. For
an even end $i$ the test that $z_{h i}=z_i-l_i^\top x$
says the sum of the increments strictly between the two ends
vanishes, reading cyclically. The corresponding column of $K_D$
is minus the sum of the interior $l_j$, by starting at $i$.
The equation for the odd end follows by negation. Consequently
the return exponent span is exactly $\ker K_D$ and
$$
                   d_D=\operatorname{rank}K_D=r+1-c(Dh).
$$
In particular $d=d_A+d_B$ and each summand is even. Over the
integers the form induced on $L/\ker K_D$, $L=\mathbb Z^r$,
is unimodular. Indeed the kernel is primitive, and in a basis
extending a basis of the kernel the remaining square block has
full rank modulo every prime by the same calculation.

## One projection to two free lattices

Let $E_D=\ker K_D$ in $L$. Write $P$ for the $d$ by $r$ matrix of
$$
               L\longrightarrow L/E_A\oplus L/E_B
$$
in any integral bases. Its cokernel is $L/(E_A+E_B)$, the
abelianization in question. Indeed subtract two representatives
modulo the sum. Equal classes modulo the sum have a common
representative modulo the separate kernels. By Smith normal form
the gcd of the maximal $d$-row minors of $P$ gives the stated
order, including when the rank is deficient.

The two skew forms $K_A+K_B,K_A-K_B$ are pullbacks under $P$
of unimodular alternating forms on the target. On any $d$ columns
$I$, the Pfaffian of either pullback restricted to $I$ is therefore
$\pm\det P[:,I]$. To see this directly, the top exterior power
of the target form divided by $(d/2)!$ is its Pfaffian times
the volume form. The Pfaffian is a unit because its square is
the determinant. Pullback multiplies the volume form by the
indicated minor.

Changing one child order $123$ to $321$ subtracts
$$
           a_v\wedge b_v+a_v\wedge c_v+b_v\wedge c_v
                       =(a_v+b_v)\wedge (b_v+c_v)
$$
from the order matrix, with $u\wedge v=uv^\top-vu^\top$.
Reversing every vertex reverses the cyclic order, negating its
matrix. The wedge sums over bit one and bit zero therefore give
$K_A-K_B$ and $K_A+K_B$ respectively. Expanding their divided
exterior powers chooses distinct vertices since each individual
wedge squares to zero. The result is exactly (2). This proves
the formula. Every column in (1) has coordinate sum zero by
alternating signs and odd child sizes. In particular $d>r-1$
cannot give a nonzero answer. For $d=r-1$, each bit must supply
at least $d/2$ vertices to have a nonzero term. At equality
all columns of each matrix are used, and the row sum relation
makes all deleted-row determinants agree up to sign.

## An odd obstruction

Write $t$ for a ternary vertex with three leaf children, using
a dot for a leaf. Use the tree
$$
     (\cdot,(\cdot,\cdot,t),
           ((\cdot,\cdot,(\cdot,\cdot,(\cdot,\cdot,t))),\cdot,\cdot))
$$
with bits $10010011$ in preorder and
$\pi=(2,5,7,6,0,8,3,4,1)$ in zero-based **image** notation.
Here $d=8$, and deleting the last row gives absolute determinant
three for each bit. All binary tests that follow from vanishing
binary abelianization hold, but the stabilizer quotient maps onto
$C_3$.

[Checks against the Smith form of the original positive return
matrix, including signed minor sums](verify_ternary_pfaffians.py)
