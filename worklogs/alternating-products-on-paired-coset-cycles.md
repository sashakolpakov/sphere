# Alternating products on the cycles of a pair of conjugates

Use the [integer powers in the paired equations](letter-choices-in-the-square-relations.md)
in the free mother. Write $C=PRP^{-1}, L=RC$. Require
$\langle R,C\rangle$ transitive on $d$ names with
$2c(R)+c(L)=d+2$. Call the cycles of $R$ rows, and write $[i]$
for the row of $i$. Use $J$ for a cycle of $P$ and $l_J=|J|$.
Test the presentation
$$
 \begin{aligned}
      x_i x_{RPi}&=x_{Ri}x_{Pi},\\
       W_i^{k_J}\prod_{j\in J}^P x_j&=1,\qquad
       W_i=x_{Ri}x_i^{-1} .                                      \tag{1}
 \end{aligned}
$$
Take the cyclic product starting at $i\in J$. The square
$W_{Pi}=x_i^{-1}W_i x_i$ makes all starting positions equivalent.
For $0\le k_J\le l_J$ replace any $k_J$ individual factors by
$x_{Rj}$ in place of $x_j$. We give an exact elimination over
groups and a determinant formula for all the $k_J$ simultaneously.

## Two potentials on each row

Fix one name $o$. The squares alone are equivalent to
$$
 x_i=F_i^{-1} A_{[i]}=B_{[i]}F_{RPi},\qquad
                   F_{Li}=F_i,\qquad F_o=1 .                    \tag{2}
$$
There is a unique choice given all the $x$ satisfying the squares.

Indeed $W_i^{-1}$ in forward $R$ order has product one by
telescoping. Also $W_i$ in forward $C$ order has product one since
$W_{Pi}=x_i^{-1}x_{Ri}$. Apply
[plane normalization](compact-signed-turns-for-two-planar-pairs.md#plane-normalization)
to $C,R^{-1}$. Give $R$ arrows labels $W_i^{-1}$ and forward
$C$ arrows labels $W_{Ci}$. The mixed step $RC$ at $i$ has
label $W_{Ci} W_{Ci}^{-1}=1$.
The unique normalized potentials satisfy
$W_i=F_{Ri}^{-1}F_i$ and $F_{Li}=F_i$. It follows that
$F_i x_i=F_{Ri} x_{Ri}$, giving $A$. Also
$$
            x_i^{-1}x_{Ri}=W_{Pi}=F_{RPi}^{-1}F_{Pi}.
$$
Since $F_{RPRi}=F_{LPi}=F_{Pi}$ this gives the constant
$x_i F_{RPi}^{-1}=B_{[i]}$ along each row. The same identities
in reverse prove the converse.

## Odd cycles and both choices nearest to half

Suppose all $l_J=2r_J+1$ and take either $k_J=r_J$ (sign $+$)
or $k_J=r_J+1$ (sign $-$) on each cycle independently. Keep just
the two sets of row letters $A,B$, abbreviating $A_{[i]}$ by $A_i$
and likewise for $B$. Define the following words of length $l_J$,
alternating the two kinds of letter.
$$
\begin{array}{c|cc}
 & F_i & G_i\\ \hline
 + & A_i B_{Pi} A_{P^2i}\cdots A_{P^{-1}i}
   & B_i A_{Pi} B_{P^2i}\cdots B_{P^{-1}i} \\
 - & B_{P^{-1}i}^{-1} A_{P^{-2}i}^{-1}\cdots B_i^{-1}
   & A_{P^{-1}i}^{-1} B_{P^{-2}i}^{-1}\cdots A_i^{-1}
\end{array}
$$
For length one the entries are respectively $A_i,B_i$ or
$B_i^{-1},A_i^{-1}$.

**Exact test.** The entire group in (1) is
$$
       \left\langle A,B \ \middle|\ F_o=1,\quad G_i F_{Ri}=1
                              \quad\text{for all }i\right\rangle. \tag{3}
$$
In particular the number of generators is twice the number of
$R$-cycles even when each of their sizes grows.

For the proof use (2), initially with $F$ unknown. Consecutive
factors telescope by $x_{Ri}x_{Pi}=B_i A_{Pi}$. For sign $+$
use an unshifted first letter followed by $r_J$ such pairs.
This solves for $F_i$ by the indicated word. For sign $-$ use
a shifted first letter $x_{Ri}=B_i F_{Pi}$ followed by $r_J$
pairs. Solving for $F_{Pi}$ gives the negative word there.
Thus every start gives its prescribed $F$. Both word tables
satisfy
$$
        F_i B_i=A_i G_{Pi},\qquad G_i A_i=B_i F_{Pi}.             \tag{4}
$$
For negative words cancel one letter on each side.

With (2) we have $F_i=A_i F_{RPi}^{-1} B_i^{-1}$,
so by (4) $G_{Pi}=F_{RPi}^{-1}$. This gives (3).
Conversely (3) and (4) give
$$
 1=G_i F_{Ri}=B_i F_{Pi}G_{PRi}B_i^{-1},
 \qquad F_{Pi}=G_{PRi}^{-1}=F_{RPRi}.
$$
Hence $F$ is constant on $L$-cycles and (4) gives exactly
$F_i^{-1}A_i=B_i F_{RPi}$. This recovers all the squares.
The cyclic words then telescope as before. Both constructions
are unique, proving the group identification.

## An exact determinant for arbitrary lengths and integers

Let $N$ have rows indexed by the $R$-cycles, columns by the
$P$-cycles, and entries $N_{I,J}=|I\cap J|$. Put
$D_{JJ}=k_J-l_J/2$ on the diagonal, with zeros elsewhere. Then
the order of the abelianization of (1), written as zero for
infinite order, is
$$
             \left|\det\begin{pmatrix}
                    0&N\\N^t&D
                   \end{pmatrix}\right|.                         \tag{5}
$$
In particular it only uses intersection counts and chosen powers.

Write $w_J$ for the common additive $W_i$ on $J$. The square
relations now give $x_{Ri}-x_i=w_{J(i)}$. This rewriting is
integral and reversible by naming the common value. Take one
initial $x$ value per row, and eliminate every other $x$ along
that row. The closure equations are $Nw=0$. The $P$ products,
as equations on the initial values and $w$, have block form
$(N^t,M)$ for an integer matrix $M$. This gives a square integer
presentation. When $N$ lacks full row rank the initial values
already give a kernel in both determinant calculations.

For $w,z\in\ker N$ over the rationals, set the initial values
to zero and use (2) additively on the resulting $x$.
Writing $z_i'=z_{J(i)}$, we have
$$
 \sum_i z_i' x_i=-\sum_i z_i' F_i
               =\sum_i z_i' F_{RPi}
               =\sum_i z_i' F_{Ri}.
$$
Here the two descriptions of $x$ lose their row constants
because $Nz=0$, and $z'_{Pi}=z'_i$. Add the first and last
expressions for the sum and use $F_i-F_{Ri}=w_{J(i)}$. This gives
$$
               2\sum_i z_i' x_i=-\sum_J l_J z_J w_J ,
 \qquad z^t M w=z^t D w .                                       \tag{6}
$$
In a basis of the column space ending with a basis of $\ker N$,
expansion against the first block of rows and columns leaves
only the restriction of $M$ to that kernel. Therefore replacing
$M$ by $D$ preserves the determinant, proving (5).

Triviality requires $N$ onto over the integers. Otherwise reduce
modulo a prime at which it loses rank. When it is onto, take an
integral section followed by an integral kernel basis $K$ as a
unimodular change of coordinates. Then (5) reduces to
$|\det K^t D K|$ and (6) gives integrality of this smaller matrix.
For instance an even cycle can be given $k_J=l_J/2$, eliminating
its entire diagonal contribution. For odd cycles the two choices
in (3) give the two signs of $1/2$ independently.

## What happens with a common sign

If the odd cycles all take the same sign in (3), a pass forces the
columns of $N$ to form singleton or duplicate classes. Keeping
one representative per class gives a square unimodular matrix.

Indeed in this case $K^t K/2$ is integral and unimodular. Thus
the orthogonal reflection
$$
             I-K(K^t K/2)^{-1} K^t
$$
is integral, hence a signed permutation. It fixes every row of
$N$, so it fixes their strictly positive sum. All signs are
positive. As an involution it has only singletons and pairs.
Its negative eigenspace $\ker N$ is spanned by differences in
these pairs. Thus paired columns agree, the distinct representatives
are independent, and they span the integer lattice because $N$
is onto. The argument includes zero kernel with identity
reflection. Opposite signs allow an indefinite form in (6),
so this particular restriction need not follow.

## A mixed pass outside the common-sign class

On nine names take
$$
 R=(0\,1\,2\,3\,4\,5)(6\,7\,8),\qquad
 P=(0)(1\,5\,6\,3\,8)(2\,4\,7).
$$
Here $C=(0\,5\,4\,8\,7\,6)(1\,3\,2)$, the comparison is
connected and $c(RC)=7$. In the displayed order of cycles,
$$
           N=\begin{pmatrix}1&3&2\\0&2&1\end{pmatrix},
                    \qquad K=(1,1,-2)^t .
$$
Either common sign gives abelianization of order three. Take
$k=(0,2,2)$, so the signs are $+,+,-$. The restriction in (6)
now has absolute determinant one. Here is the full calculation.

The first word gives $x_0=1$. The squares give the chains
$$
 \begin{aligned}
 x_1&=x_2x_5=x_3x_4,\\
 x_3 x_6&=x_4 x_8=x_5 x_7=x_6,\\
 x_6 x_4&=x_7 x_3=x_8 x_2=x_6 x_1.
 \end{aligned}
$$
Thus $x_3=1$. Shift the first two terms of each nonsingleton
product in (1). The triple gives $1=x_3 x_5 x_7=x_6$.
Set $g=x_4$. The chains give $x_1=x_7=g$, $x_8=g^{-1}$,
$x_2=g^2$, $x_5=g^{-1}$. The five-cycle now gives
$1=x_2 x_0 x_6 x_3 x_8=g$. This proves triviality without any
commutation assumption.

[Direct checks of (3), (5) and the example](verify_alternating_paired_products.py)
