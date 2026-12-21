# A fixed symmetric pencil in the involution chart

Use rightmost-first products and write $P_R f(i)=f(Ri)$. The
[involutive matching test](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
requires $B^2=Y^2=1$ and
$BYB=ZBZ^{-1}$. Write $m$ for the number of transpositions in $B$.
Choose one orientation per pair and let $L$ have corresponding
columns $e_i-e_{Bi}$, choosing the positive end $i$. Put
$Q=L/\sqrt 2$, $J=QQ^{\mathsf t}=(I-P_B)/2$ and
$$
 M(t)=I-tL^{\mathsf t}P_Z L,\qquad
 H(t)=(1+2t^2)I-2t(P_Z+P_Z^{\mathsf t})-2t^2P_Y .
$$
Here $M(1)$ is the abelian presentation matrix in one letter
per pair, and $H$ depends on the prescribed coefficients only.
For a real parameter $t$,
$$
 M(t)^{\mathsf t}M(t)=Q^{\mathsf t}H(t)Q.                       \tag{1}
$$
Indeed $L L^{\mathsf t}=I-P_B$ and
$$
 P_Z^{\mathsf t} P_B P_Z=P_{ZBZ^{-1}}=P_B P_Y P_B.
$$
Since $P_B Q=-Q$, the quadratic term in the product is
$2Q^{\mathsf t}(I-P_Y)Q$, as claimed.

In particular the compression at one of
$3I-2(P_Z+P_Z^{\mathsf t}+P_Y)$ is positive semidefinite.
On a pass it is positive definite and integrally congruent to
the identity, with determinant exactly one. This uses all the
integral information in the abelian test, since the determinant
of the compression is the square of the absolute return index
when that index is finite. At every real parameter, even away
from one, the determinant is a square polynomial. Equivalently,
at each real $t$ the signed compression of
$2t(P_Z+P_Z^{\mathsf t})+2t^2P_Y$ has largest eigenvalue
at most $1+2t^2$ when $m>0$.

For example, every real $v$ antisymmetric under $B$ satisfies
$$
 \langle v,(P_Z+P_Z^{\mathsf t})v\rangle^2
 \le 2\|v\|^2\langle v,(I-P_Y)v\rangle .
$$
This follows by taking the discriminant of
$\langle v,H(t)v\rangle$. Thus any antisymmetric vector fixed
by $Z$ must be antisymmetric for $Y$ too. If $Y,Z$ are transitive
together, this space has dimension at most one by propagation.

The same calculation works with different parameters per pair
in $M=I-L^{\mathsf t}P_Z L D$ for diagonal $D$. Namely
$$
 M^{\mathsf t} M= I-2Q^{\mathsf t}P_ZQ D
  -2D Q^{\mathsf t}P_Z^{\mathsf t}Q
  +2D Q^{\mathsf t}(I-P_Y)Q D .
$$
Orientation choices merely conjugate the $m$ by $m$ matrices
by sign diagonals.


## A sparse right hand side

Write $X=P_B$, $T=P_Z$ and $U=P_Y$. For a function $f$ on the
names put $s=(I-X)f$. Then
$$
 \big[I-(I-X)T\big]s=(I-X)(I-T)f+T X(I-U)f.                   \tag{2}
$$
This follows from $XTX=TXU$ in the pullback convention. The
left side is $L M(1) L^{\mathsf t}s/2$. In particular, the
right side involves only differences of the known generators,
at most three per coordinate. For a cut of the coefficient
Schreier graph, the right side at its indicator has at most twice
as many nonzero coordinates as there are directed $Z$ arrows
across the cut, plus the number of directed $Y$ arrows across it.

Thus a row of $M(1)^{-1}$ with $d$ nonzero entries witnesses a walk
of length at most $3d$ from the corresponding name to its mate
using only $Z,Y$ and their inverses. Indeed, restricting (2) to
the chosen ends gives the vector $M(1)L^{\mathsf t}f$. A row of
the inverse expresses the required difference as a sum of at most
$3d$ scalar multiples of elementary differences on coefficient
arrows. Its ends must be in the same component of the supporting
arrows, by testing component indicators. The proof works over
any field of invertibility by using the chosen-end version of
(2), which needs no division by two.

[Integer checks for the pencil and the differences](verify_matching_gram.py).
