# Three-step incidences in the involutive square

Take the [involutive matching test](an-involution-and-short-cycles-in-the-universal-twisted-square.md).
All functions act rightmost first. Use involutions $Y,B$, put
$C=YZ$, and suppose
$$
   (BY)^3=1,\qquad BC=CB,\qquad
   \langle Y,C\rangle\text{ transitive},\qquad
   c(Y)+c(C)+c(YC)=n+2.
$$
Here $c$ counts cycles including fixed points. Given the order test,
the commutation is equivalent to the numerical square condition
$ZBZ^{-1}=BYB$. Write $W$ for the matching presentation
$$
    a_{Bi}=a_i^{-1},\qquad a_i=1\text{ if }Bi=i,\qquad
    a_i=a_{Zi}a_{ZBi}^{-1}.
$$
The result below gives a smaller exact test of trivial **abelianization**.
The last section gives a separate nonabelian presentation.

## Signed incidence test

Use one coordinate per transposition of $B$, extending to the two
ends with opposite signs and to fixed points by zero. In these
coordinates
$$
                   (R x)_i=x_{C^{-1}i}
$$
is a signed permutation. Let $r,s$ count its cycles with positive and
negative sign product respectively. Let $U$ have one column per
positive cycle, with entries $\pm1$ there giving an invariant vector,
zero elsewhere. These form an integral basis of the invariants.
Positive cycles correspond to pairs of $C$ cycles exchanged by $B$,
negative ones to $C$ cycles on which $B$ acts by half a turn.

The two matchings $Y,B$ form isolated sites, paths on three sites,
double edges and alternating hexagons. For $\sigma=YB$ define a
matrix $E$ with one column per hexagon and one per double edge.

* At a hexagon select one $\sigma$ cycle. Use the signed column
  taking value $+1$ there and $-1$ on its $B$ mates.
* At a double edge use a unit column on its pair.

All entries outside the indicated component are zero. Call the
column count $h$, put $L$ diagonal with weights one and three
respectively, and set $N=E^t U$.

**Exact criterion.** The order of the abelianization, interpreted
as zero if infinite, is
$$
                     2^{r+s-h}\det(N^t L N).                    \tag{1}
$$
It is one precisely under the following conditions.

1. There are exactly $s$ zero rows of $N$, including every double
   edge row.
2. The remaining rows form $r$ classes up to sign, each of size
   one or two. One representative per class gives a unimodular
   square matrix.

In particular one can work with signed sums of at most three
entries per row on the paired $C$ cycles. The condition does not
by itself settle the group test.

## Planarity and the determinant

Substitution at $C^{-1}i$ gives
$$
             a_{C^{-1}i}=a_{\sigma^{-1}i}^{-1}a_{\sigma i}^{-1}.
                                                               \tag{2}
$$
The additive equations on the three-site paths are $R x=x$.
On a double edge the right side of (2) is $-2x_i$ additively,
and on a hexagon it is $x_i$ minus the sum on its $\sigma$
cycle. Hence a square integral matrix of the abelianization is
$$
         M=A-ELE^t,\qquad A=1-R.
$$
Here and below $1$ denotes the identity of the indicated size.

Use real inner products on the pair coordinates. Put
$D=E L^{1/2}$, so $D^t D=3\cdot1$, and $K=\ker(U^t D)$.
Let $A^+$ invert $A$ on the orthogonal complement of its kernel
and vanish on the kernel. Denote orthogonal projection to $K$ by
$P_K$. We claim
$$
                  P_K D^t A^+ D|_K=\tfrac32\cdot1_K .        \tag{3}
$$
For $u\in K$, extend $D u$ to sites. It is antisymmetric for
$Y$ as well as $B$ and has sum zero on each $C$ cycle. Indeed
$U^t D u=0$ gives this on the paired cycles, and antisymmetry
gives it on all others.

The space of $Y$-antisymmetric functions with zero $C$ sums is
exactly the space of $f_i-f_{Yi}=f_i-f_{C^{-1}i}$ for $f$
constant on $Z=YC$ cycles. For the dimension count, the $C$ sums
are the incidence rows of the connected graph of $C$ cycles linked
by $Y$ pairs. Their rank is $c(C)-1$. Thus the dimension left is
$n-c(Y)-c(C)+1=c(Z)-1$. The displayed differences belong to the
space and have only the constants as kernel by transitivity.

Represent $D u,D v$ for $u,v\in K$ by such $f,g$. The extension
of $A^+ D u$ differs from $f$ by a $C$-constant function. Therefore
$$
             \langle A^+ D u,D v\rangle
                    =\tfrac12\sum_i f_i(g_i-g_{Yi}).
$$
This is symmetric since $Y$ is an involution. The sum
$A^++(A^+)^t$ is the projection off $\ker A$, by
$A+A^t=A^t A$. The symmetric part on the left thus proves (3).

To compute the determinant use
$\left(\begin{smallmatrix}A&D\\D^t&1\end{smallmatrix}\right)$,
whose determinant is $\det M$. With $G=U^t U$, split off the
orthonormal invariant columns $U G^{-1/2}$. The determinant of
$A$ on their orthogonal complement is $2^s\det G$, since a
positive cycle contributes its length and a negative one contributes
two. Eliminating that complement leaves
$$
     \begin{pmatrix}0&J\\J^t&1-D^t A^+D\end{pmatrix},
                 \qquad J=G^{-1/2} U^t D.
$$
If $J$ lacks full row rank both sides of (1) vanish. Otherwise
split the last coordinates along the row space of $J$ and its
kernel $K$. Expanding along the first $r$ rows and columns gives
absolute determinant $\det(JJ^t)2^{-(h-r)}$ by (3).
Multiplication proves (1), including the empty cases.

## Why only singletons and pairs occur

Assume $M$ unimodular. For $y=M^{-1}D x$ let
$u=x+D^t y$. Then $A y=D u$, so $u\in K$. Projecting onto $K$
and using (3) kills the invariant ambiguity in $y$ and gives
$u=P_K x+\frac32u$. Consequently
$$
             2\cdot1+D^t M^{-1}D=1-2P_K .
$$
It follows that
$$
             O=2\cdot1+E^t M^{-1} E L
$$
is an integral involution preserving the form $L$. It is a signed
permutation. Indeed it permutes the shortest vectors in the
weight-one part, then preserves the orthogonal complement where
all weights are three. Every double edge coordinate must be fixed
with minus sign since its diagonal entry is $2$ modulo three.

Over the integers and also modulo two the fixed module of $O$ is
exactly $E^t\ker A$, with $E^t$ injective there. In fact for
$y=M^{-1} E L x$, being fixed means $x=-E^t y$ and implies
$A y=0$. Conversely given $y\in\ker A$, that $x$ gives
$M y=E L x$ and is fixed, proving both claims.

Over the integers this module has basis the columns of $N$.
On a positive fixed coordinate of $O$ or a signed transposition
there is one free coordinate, and on each negative fixed point
there is zero. Thus there are $r$ independent row classes as in
the criterion, with a unimodular matrix of representatives because
the columns give the full fixed lattice. Modulo two the dimension
is $r+s$ by the cycle count of $R$. The increase equals the number
of negative fixed points of $O$, giving precisely $s$ zero rows.

Conversely, under conditions 1 and 2, the nonzero rows all have
weight one and $h-s-r$ classes are doubled. Hence
$\det(N^t L N)=2^{h-s-r}$ and (1) gives the claim.

## A group test on the cycles of C

Use one variable $u_i$ constant on each $C$ cycle, pin one of those
variables to one and form
$$
         a_{\sigma i}=u_i^{-1}u_{Yi},\qquad z_i=a_i u_i^{-1}.
$$
Impose only that $z$ be constant on $Z$ cycles. This presents $W$.
Indeed the displayed $a$ are inverse on $B$ pairs and trivial on
fixed points since $\sigma^{-1} B \sigma=Y$. If $z$ is constant
on $Z$ cycles then
$$
 a_{Yi}a_{\sigma i}^{-1}
     = z_{Yi}u_{Yi} u_{Yi}^{-1}u_i=a_{C^{-1}i},
$$
which is (2).

For the inverse, put $p_i=a_i a_{C^{-1}i}^{-1}$. By (2) this is
$a_i a_{\sigma i}a_{\sigma^2 i}$. Thus
$p_{\sigma i}=a_i^{-1}p_i a_i$ and
$p_{Bi}=a_i^{-1}p_i^{-1}a_i$, giving $p_{Yi}=p_i^{-1}$.
If $Yi=i$, (2) gives $p_i=1$ since $\sigma i$ is $B$-fixed and
$\sigma^{-1}i=Bi$.

There are values $z$ on $Z$ cycles with
$p_i=z_i z_{Yi}^{-1}$, unique up to a common right factor.
To see this, solve along a tree joining the $Z$ cycles by $Y$
pairs. The unused pairs form a tree on $C$ cycles. Their number
is $c(C)-1$ by plane equality. A cut of the $C$ graph supported on
the first tree would give a nonempty even subgraph of that tree,
since the cut indicator at $i$ is $f_i+f_{Yi}$ modulo two for a
$C$-constant $f$ and sums to zero on each $Z$ cycle.
The reversed $C$ products of the $p_i$ telescope, and so do those
of $z_i z_{Yi}^{-1}$ since $z_{Yi}=z_{C^{-1}i}$. Solving at
leaves of the unused tree therefore gives equality on all pairs.

Now $u_i=z_i^{-1}a_i$ is $C$-constant. The common right factor
normalizes the chosen $u$ to one. Equation (2) forces
$a_{\sigma i}=u_i^{-1}u_{Yi}$, as desired. All substitutions
use free words, including the tree solution.

[Exact checks of the determinant, incidence criterion and group substitutions](verify_three_step_incidences.py)
