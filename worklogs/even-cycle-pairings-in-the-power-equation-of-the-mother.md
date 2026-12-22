# Even-cycle pairings in the power equation of the mother

Take the [shortest permutation tour](one-repeated-unknown-on-a-shortest-permutation-tour.md#a-power-against-one-letter)
with constant intermediate coefficient. For $d\ge2$ and $t=d+2$
take permutations on $m$ names satisfying
$$
             u^{d+1}=H u b,\qquad u^t=1.
$$
Use rightmost-first composition. Write $Q$ for the order of the
abelianization of the return group
$$
                   p_i p_{ui}\cdots p_{u^d i}=p_{bi}.
$$
Assume $Q$ finite. Set $D=bu$, so $D^2=bH^{-1}$. Let $o,e$ count
the odd and even cycles of $D$ respectively and $k=c(u)$.

**Bound.** Without any restriction on the coefficients,
$$
     e<k,\qquad
     Q\ \ge\ 2^o(e+1)(d/2)^{k-e}.                          \tag{1}
$$
There are at most $(Q+1)m^{2Q}$ such $u$ for fixed $H,b$ and
abelianization order at most $Q$. Indeed squaring a cycle of even
length splits it into two equal cycles. Choose the at most $Q$
pairs of cycles of $bH^{-1}$ to interleave by specifying one
site on each, with the second following the first in the root.
The rest follows by the square. Each remaining odd cycle has a
unique square root on its support. This recovers $D$ and $u$.

Thus even allowing a varying order $q$ of the full finite group
gives at most exponential growth in the output degree $4(d+2)mq$
of this construction. We have $Q\le q$ and the transitive plane
coefficient pairs themselves have at most exponential inventory
up to naming. In fact the variation of $u$ at fixed coefficients
costs $O(q\log(2m))$ bits. The hypothesis $u^t=1$ is used throughout.

## A weighted orthogonal matrix

Let $F$ have the $u$-cycle indicators as columns, and $L$ be diagonal
with entries $l_C=t/|C|$. Put $(P_D x)_i=x_{Di}$. Read the row at
$ui$ and change its overall sign. The resulting exponent matrix is
$$
               M=J-F L F^\top,\qquad J=I+P_D .
$$
Indeed the omitted letter in the list of $t$ consecutive occurrences
is the one at $i$, and the right side is at $Di$. We have
$|\det M|=Q$ and $F^\top F=tL^{-1}$. Define
$$
       Y=I+F^\top M^{-1} F L,\qquad R=I+dY .
$$
As in the [order-three case](order-three-solutions-of-the-universal-twisted-square.md)
one has $R^\top L R=L$. For $x$ on the $k$ cycles, put
$y=M^{-1} F L x$ and $z=Yx$. Then $Jy=F L z$.
Since $J^\top J=J+J^\top$ this gives
$$
       t\|z\|_L^2=2\langle z-x,z\rangle_L,
       \qquad \|x+dz\|_L^2=\|x\|_L^2.
$$
Thus $Y$ is similar by diagonal scaling to a normal matrix with
all eigenvalues of modulus at most $2/d$. Also
$M\mathbf1=-d\mathbf1$ and $F L F^\top\mathbf1=t\mathbf1$,
so $Y F^\top\mathbf1=-(2/d) F^\top\mathbf1$ and $Y$ has positive
rank. The map $x\mapsto y$ above identifies $\ker Y$ with $\ker J$.
For the inverse take $x=-F^\top y$ when $Jy=0$.
The kernel of $J$ has one alternating vector per even cycle of $D$.
Consequently $\operatorname{rank}Y=k-e=:r>0$.

## The maximal minors

Let $A$ have those alternating vectors as columns, with entries
$1,-1$ on their cycles. Write $T=A^\top F$ and let $I$ be any
$r$ of the $k$ coordinates with complement $K$. Subscripts on
$F,T$ select columns and $L_K$ is the principal diagonal block.
By the matrix determinant lemma,
$$
       \det M\det Y_{I,I}
       =\det(J-F_K L_K F_K^\top)
       =(-1)^e 2^o\det(T_K)^2\prod_{i\in K} l_i .              \tag{2}
$$
For the second equality use the orthogonal splitting by $\ker J$
and its orthogonal complement. Only the last $e$ rows and columns
in a basis ending with the kernel need be supplied by the update.
Indeed in the determinant expansion fewer than $e$ update columns
give zero by the nullity, and more than $e$ give zero by the rank
of the update. The surviving term is the determinant off the
kernel times that of the update compressed to the kernel.
On an odd cycle the determinant of $I+P_D$ is two. On an even
cycle of length $s$ the product off the kernel is $s$, by
differentiating $x^s-1$ at $x=1$ for the nontrivial roots after
negating the eigenvalues. The factors $s$ cancel the squared
normalizations of the alternating columns of $A$. This gives (2).

The sum of the principal minors of order $r$ is the product of
the nonzero eigenvalues of $Y$, since $Y$ is diagonalizable.
Taking absolute values in (2) therefore gives
$$
     2^o\det(TLT^\top)
         \ =\ Q\bigg|\prod_{\lambda\ne0}\lambda(Y)\bigg|
         \ \le\ Q(2/d)^r ,
$$
using Cauchy–Binet and the common sign in (2).

In particular $T$ has rank $e$. Its columns sum to zero since
$F\mathbf1=\mathbf1$ and the alternating vectors have zero sum.
Choose any column basis. For each basis vector there is an outside
column with a nonzero coordinate in its direction, since the sum of
outside columns has all coordinates $-1$. Exchanging these gives
$e$ more distinct bases. Each contributes at least one in Cauchy–Binet,
so $\det(TLT^\top)\ge e+1$, also when $e=0$. This proves (1).

## Minimum abelianization

All letters map to $1$ in $\mathbb Z/d$. When $Q=d$, the bound
forces $2^o(e+1)\le2$, as $r\ge1$. Thus $D$ has just one cycle.
If it is even, then $o=0,e=1$ and $\det(TLT^\top)=2$. There must
be exactly two nonzero alternating sums, each of modulus one and
each on a $u$ cycle of length $t$. On a single even $D$ cycle
such a sum has the parity of the length of the $u$ cycle. Thus
$d$ must be odd in the even case.

In particular for $d=2$ the root $D$ is a single odd cycle and
is determined uniquely by $bH^{-1}$. For $d>2$, equality also
requires $r=1$. Either $u$ is one cycle of odd length dividing
$t$, or $u$ has two cycles of length $t$ and $D$ is one even
cycle. Thus $m\le2(d+2)$ at minimum abelianization for $d>2$.

[Exact checks of the determinants, even-cycle rows and minimum cases](verify_even_power_pairings.py).
