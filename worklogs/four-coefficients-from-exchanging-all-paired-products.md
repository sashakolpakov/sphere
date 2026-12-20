# Four coefficients from exchanging all paired products

The [two-bank period-six wiring](paired-products-in-the-period-six-wiring.md)
gives the following free mother by sending **every** product
from the second bank to the first type of input in the first
bank. On $r>0$ indices take arbitrary permutations $X,Y,Z,L$
and form the four coefficients
$$
      A=Z X Z^{-1},\qquad B=L Y L^{-1},\qquad
      E=L^2 X L^{-1},\qquad C=Y Z Y^{-1}.                         \tag{1}
$$
Permutations act rightmost first. Require the coefficients to be
jointly transitive and impose
$$
     c(A)+c(B)+c(E)+c(C)+c(A B^{-1}E C^{-1})=3r+2,               \tag{2}
$$
where $c$ counts cycles. With $x_i,y_i$ group letters impose
$$
       x_{L X i}=y_{Xi}^{-1}y_i,\qquad
       y_i=x_{Zi} x_{Y Z i}^{-1} x_{Yi}.                         \tag{3}
$$
One can eliminate either set of letters. The number of simultaneous
conjugacy classes satisfying these requirements with group order
$d<\infty$ is at most
$$
                       K^r(144rd)^d S_{288rd}                    \tag{4}
$$
for an absolute $K$. In particular the numerical and group tests
involve only permutations and products of bounded length.

## The group of an extension

Use the free group on $X,Y,Z,L$ and its subgroup on the four
displayed coefficient words. If $U$ is the point stabilizer and
$V$ the coefficient subgroup, the group in (3) is
$U/\langle\!\langle U\cap V\rangle\!\rangle_U$. Indeed use
Schreier labels on $X,Y,Z,L$ in traversal order, respectively
$u_i,v_i,w_i,t_i$. One can set every coefficient label to one.
To justify this, adjoin the four coefficients with their
defining relations. Pin a spanning tree of coefficient arrows,
which exists by transitivity. Killing all coefficient loops
based at the root is then equivalent to killing each coefficient
arrow, since all its paths to and from the root in that tree
have identity labels.

Reading $Z X=A Z$, $L Y=B L$, $Y Z=C Y$ and $L^2 X=E L$ gives
$$
  u_i w_{Xi}=w_i,\qquad v_i t_{Yi}=t_i,\qquad
  w_i v_{Zi}=v_i,\qquad u_i t_{Xi} t_{L X i}=t_i .
$$
Put $t_i=x_i$. Hence $v_i=x_i x_{Yi}^{-1}$ and
$w_i=v_i v_{Zi}^{-1}=x_i y_i^{-1}$ with $y_i$ as in (3).
Now $u_i=w_i w_{Xi}^{-1}$ and the last relation gives the first
one of (3). All eliminations are reversible.

## Exact reading in the two banks

Write $p=L^{-1}$. In the two-bank notation take indices $+i,-i$
and let $H$ interchange the signs. The matching $I$ pairs $+i$
with $-p i$. Use the following names on the $R$ bank.
$$
\begin{array}{c|ccc}
    & f & \alpha & \beta\\ \hline
    +i & a_i& c_i& e_i\\
    -i & b_i& d_i& f_i
\end{array}
$$
Choose the permutation used in the fixed-site wiring by
$$
          \pi(+i)=+Y Z i,\qquad \pi(-i)=-p Y p Z i.
$$
Use $s$ from that note and take the other bijection to be
$$
\begin{array}{c|ccc}
     &t n&t l&t m\\ \hline
   +i &a_{Zi}&c_{Yi}& f_{X i}\\
   -i &e_{Zi}&b_{Xi}& d_{pY i}.
\end{array}
$$
This is a bijection intertwining the required matchings.
In particular $n_{+i}$, the product role, now feeds $a_{Zi}$.

Write $B_0=ts$, $C_0=Q_R t Q_S s$. Direct substitution gives
$$
\begin{array}{c|cc}
 \text{start}&B_0&C_0\\\hline
 a_i&c_{Yi}&a_{Zi}\\
 b_i&b_{Xi}&c_{Zi}\\
 c_{Y Z i}&a_{Zi}&e_{Yi}\\
 d_{p Y p Z i}&e_{Zi}&b_{Xi}\\
 e_i&d_{p Y p i}&d_{X p i}\\
 f_i&f_{X p^{-1}i}&f_{pY p^{-1}i}
\end{array}
$$
Thus $B_0$ has $2r+c(X)+c(X p^{-1})$ cycles. The permutation
$C_0$ returns to $c_i$ in four steps by
$$
 Z X Z^{-1} p^{-1} Y^{-1}p^{-1} X p Y Z^{-1}Y^{-1}
                         = A B^{-1} E C^{-1}.
$$
Its remaining cycles number $c(Z)+c(Y)$. Since $E$ is conjugate
to $X p^{-1}$, the two-bank cycle count is (2).

For transitivity, use the steps of $Q_R$ from $c_i$ to $e_i$
and $d_i$ to $f_i$, those of $B_0$ from $a_i$ to $c_{Yi}$ and
$e_i$ to $d_{p Y p i}$, and those of $s^{-1} Q_S s$ from $b_i$
to $d_{p Y p Z i}$. They identify each role with one $c$ role
and do not identify two distinct $c$ roles. On those names
the remaining steps are as follows.
* The $b$ steps of $B_0$ give $A$.
* The $f$ steps of $B_0$ give
  $(p Y p)^{-1}(X p^{-1})(p Y p)=B^{-1} E B$.
* The $a$ steps of $s^{-1} Q_S s$ give $C$.
* Its $e_i$ to $f_{p^2 i}$ steps give $B^{-1}$.

Thus joint transitivity is exactly the required one.

For the group, use $y_i=z_{-i}$ in the two-bank notation.
The rows at $-i$ give
$$
        y_i=y_{X^{-1}i} z_{+Y^{-1} p^{-1}i}^{-1},
        \qquad z_{+j}=y_{p Y j}^{-1} y_{X^{-1}p Y j}=x_{Y j}.
$$
The rows at $+Z i$ give
$$
        x_{Y Z i}=x_{Y i} y_i^{-1} x_{Zi},
$$
as required. In recovery mark $+,-$ on the two-bank indices.
The matching $H$ pairs their names, $I$ gives $p$ and $t$
recovers $X,Y,Z$. Thus the exponential naming cost in the
two-bank bound proves (4).

## Three conjugations

Setting $E=1$ forces $L=X^{-1}$, also on labels. The remaining
coefficients are $Z X Z^{-1},X^{-1}Y X,Y Z Y^{-1}$ and
equation (3) uses $x_i=y_{Xi}^{-1}y_i$. If $A,B,C$ are
involutions, so are $X,Y,Z$. Moreover the labels of each such
unknown are inverse on a paired set of sites and one at a
fixed site by conjugacy to a coefficient with trivial labels.

A direct construction problem then uses just one unknown
matching $X$, allowing fixed points. Set $Y=X B X$ and
$Z=Y C Y$. Require the numerical equation $X=Z A Z$.
Give $X$ matching labels, calculate $Y,Z$ by the same formulas
with bare $B,C$, and require that the label equations in
$X=Z A Z$ present a finite group of order $d$. This is equivalent
to the three-conjugation test by the reversible eliminations.
In particular the test uses the full group even when all the
coefficients are involutions.

[Checks of bank substitutions, coefficient orbits and labels](verify_all_paired_exchanges.py)
