# Two coupled square roots for products in the involution chart

Use rightmost-first permutations on a fixed set of $n$ names. Fix an
involution $Y$ and a permutation $Z$. The numerical roots in the
[involution chart](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
are involutions $B$ with $BYB=ZBZ^{-1}$. Write
$$
 A=ZYZ^{-1},\qquad \Phi(X)=X^{-1}ZXZ^{-1}X^{-1}.
$$

## The two coordinates

There is a bijection from ordered pairs $B,C$ of numerical roots to
pairs of arbitrary permutations $R,L$ satisfying
$$
        (LR)^2=1,\qquad L^2=\Phi(R),\qquad (RA)^2=\Phi(L) A.       \tag{1}
$$
The second involution $(RL)^2=1$ follows by conjugation. The maps are
$$
 R=CB,\quad L=BYC,\qquad B=Z^{-1}LRZ,\quad C=Z^{-1}RLZ.          \tag{2}
$$
Indeed $LR=BYB$, $RL=CYC$. Conjugating $R,L$ by $Z$ gives
$$
 ZRZ^{-1}=(RL)(LR)=RL^2R,\qquad
 ZLZ^{-1}=(LR)A(RL)=LRARL.
$$
These are exactly the two square equations. Conversely define $B,C$
by (2). They are involutions, and the two displays give respectively
$CB=R$ and $BYC=L$. This recovers $BYB=LR$ and $CYC=RL$, as required.

For example, given $R$ alone one may use the ordinary permutation
square roots of $\Phi(R)$, testing the involution and the other square
equation. Given $L$ alone take square roots $H$ of $\Phi(L)A$ and set
$R=HA$. This parametrization permits fixed points and does not
require transitivity or bounds on coefficient cycles.

## The return conditions

Put $T=LR$ for the first root and $T=RL$ for the second. The exact
remaining tests in the universal chart can be applied directly to
$T$. The lengths to check are those of $TZ$, since $Z$ conjugates
$BZ$ to $(LR)Z$ and $CZ$ to $(RL)Z$. The [return words](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
for the corresponding root become, after the same change of names,
$$
 a_{Ti}=a_i^{-1},\qquad a_i=1\quad(Ti=i),\qquad
 a_i a_{ZTi}=a_{Zi}.
$$
The last family alone implies the first two by using it at $i,Ti$.
For the rank test, let permutation matrices act on columns by
$P_X e_i=e_{Xi}$. The abelian rows of the last family give
$I+(P_T-I)P_Z^{-1}$. Multiplying on the right by $P_Z$ gives
$$
                            P_Z-I+P_T.                          \tag{3}
$$
Hence trivial abelianization is equivalent to absolute
determinant one in (3), separately for the two values of $T$.
For a field use the rank of the same matrices. The group test
requires triviality of the full word presentations.

## Either projection retains the entropy

Let $B,C$ be independent choices of roots with any two laws. In
the entropy estimate (1) of
[two relative permutations](entropy-of-two-relative-permutations-in-the-universal-mother.md),
use the two involutions $B,DCD^{-1}$ for any fixed permutation $D$.
Their product determines $BDC$ and conversely. Hence
$$
                   H(B,C\mid BDC)=O(n) .                       \tag{4}
$$
Taking $D=Y$ gives the estimate for $L$, and taking $D=1$ gives it
for $R$ by inversion. In particular if $\mathcal B$ is any
nonempty subfamily of roots and $\mathcal R,\mathcal L$ are the
two projections of (1) with the two reconstructions in
$\mathcal B$, then
$$
     \log |\mathcal R|=2\log|\mathcal B|+O(n),\qquad
     \log |\mathcal L|=2\log|\mathcal B|+O(n).
$$
Use uniform independent choices for the lower estimates and the
ordered-pair count for the upper estimates. This controls the
average entropy of the square-root choice, even though individual
fibres can be large.

## Few failures of inversion

Here is a direct exponential regime from the mixed coordinate.
Assume $\langle Y,Z\rangle$ transitive and $Z^d=1$ for fixed $d$
(one can take $d=6$ in the universal chart). Let
$s=|\operatorname{supp}(L^2)|$. From (1) and (2) we have
$$
       ZRZ^{-1}=R L^2 R,\qquad
       B L^2 B = Y R Y R .
$$
Thus $ZRZ^{-1}$ differs from $R^2$ at exactly $s$ names, and
$YRY$ differs from $R^{-1}$ at exactly $s$ names. For a fixed
bound $s\le s_0$ the number of possible $R$ is at most
$$
                       2^{O_d(n)} n^{O_d(s_0+1)}.              \tag{5}
$$
In fact, if $s=0$ there are at most $n^{2^d-1}$ choices.

To prove the count, use unnormalized Hamming distance. Conjugation
is an isometry, and squaring is 2-Lipschitz. Hence
$Z^j R Z^{-j}$ differs from $R^{2^j}$ on at most $(2^j-1)s$ names
by induction on $j$. Taking $j=d$ gives $R^{2^d-1}=1$ outside
a union of entire cycles of total size at most $(2^d-1)s$.

Mark all those exceptional cycles. Also mark every other $R$-cycle
meeting a failure of either $YR=R^{-1}Y$ or $ZR=R^2 Z$.
At most $3(2^d-1)s$ names are marked. Give a bitmap of them and
the $R$-images of all marked names. On any known unmarked cycle
$O$ the equations determine $R$ on $YO$ and $ZO$ whenever these
sets avoid the marks. Indeed $YO$ is a cycle in reverse order.
On $ZO$ the action of $R^2$ is given, so for any unmarked image
this determines its full $R$-cycle since its order is odd.
In both cases the image is either an entire unmarked cycle or is
contained in the marked set.

If there are marks, provide the $R$-cycle at each unmarked image
of a marked name under $Y$ or $Z$, at most $2(2^d-1)$ names per
mark. These data suffice by propagation, since the positive moves
$Y,Z$ reach every name from any start. If there are no marks, use
just the $R$-cycle at name one, supplied for $2^d-1$ steps. This
proves the two counts.

For independent uniform roots from $\mathcal B$, (4) and (5) imply
$$
               \log|\mathcal B|=O_d(n+\mathbb E[s]\log(2n)).
$$
Condition first on the value of $s$, costing at most
$\log(n+1)$ bits. In particular the count is exponential when
the mean number of points on mixed cycles of length greater
than two is $O(n/\log(2n))$. The same conclusion holds if a
constant positive fraction of pairs have that small an $s$.
Indeed, after restricting to those pairs, the conditional entropy given $R$
is still $O(n)$ since conditioning on the event indicator
can only decrease that entropy on average.

### Coefficients with both lengths two and three

If $Z$ has only 2- and 3-cycles, both present, then $s=0$ forces
$R=1$. Indeed, in that case $Y$ and $Z$ permute whole $R$-cycles
and preserve their sizes. All sizes therefore equal some odd $m$
by transitivity. No $R$-cycle is mapped to itself by $Z$. Such
a restriction in cyclic coordinates would be $i\mapsto 2i+b$,
which fixes $-b$, whereas $Z$ is fixed-point-free. Thus on an
orbit of $R$-cycles of size $a$ under $Z$, one has $a=2$ or $3$,
and every point there has $Z$-period $a$. Since $Z^a$ conjugates
$R$ to $R^{2^a}$, $m$ divides $2^a-1$. The two lengths force $m$
to divide both $3$ and $7$. Consequently $B=C$ and $L=BYB$.

The same proof is local. If every point can reach both lengths
within $h$ positive moves using $Y,Z$, then
$|\operatorname{supp}(R)|=O_h(s)$. Take a point whose radius
$h+6$ forward ball avoids the marked names. Each $R$-cycle reached
in the first $h$ steps is unmarked with the starting size, and
the next six $Z$ moves carry it through unmarked cycles. Thus the
argument with $a=2,3$ still forces that starting size to be one.
There are only $O_h(s)$ points whose ball meets a mark, by taking
inverse images under the bounded number of words in that ball.

## A third factor

For three involutive roots $B,C,E$ write $W=BCE$, $R=BC$, $S=EC$.
Then
$$
                     W^2=RSR^{-1}S^{-1}.                       \tag{6}
$$
The two pairs sharing $C$ also have mixed products $L=C Y B$ and
$J=C Y E$. They satisfy (1) for $(R,L)$ and $(S,J)$ with the
additional equality $LR=JS$. Conversely those conditions are
exact for a shared middle root, since (2) reconstructs $C$ from
that common permutation. In these coordinates $W=RCS^{-1}$
and $L^{-1}J=RS^{-1}$. Equation (6) follows by cancellation
using involutivity alone.

For independent $B,C,E$ one has $H(B,C,E\mid R,S)=O(n)$ from
the pair $R$, followed by $E=SC$. Also
$$
 H(B,C,E\mid W)=H(C\mid W)+O(n)
$$
by conditioning first on $C$ and applying (4) to the other two.
These facts leave open a linear bound on $H(C\mid W)$.
Neither (1) nor (6) alone proves that the inventory of products
has exponential size.

[Direct checks](verify_mixed_products.py)
