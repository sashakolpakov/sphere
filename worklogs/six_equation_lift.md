# Six product equations lifted to a permutation equation

Use the [balanced involution test](balancing-the-free-involution-by-erasing-a-tree.md)
with rightmost-first composition. The six pairs of the
[example without an initial identification](path-queries-in-the-flag-mother.md)
have a lift with one unknown permutation. Even connected examples
of arbitrarily large size can leave all the individual letters
unidentified by the initial product equalities.

## The lower criterion

Take $m\ge1$, fix $\tau=(1\,2\,\ldots\,m)$ and choose three
permutations $q,\ell,e$ on these indices. Impose two noncrossing
conditions. In each list concatenate the indicated chunks in
$\tau$ order and use the cyclic order of the result. A name $j_i$
is symbol $j$ at index $i$.

| Chunks | Chords |
|---|---|
| $5_i,6_i,7_i,8_i,11_i,3_i$ | $(5_i,8_{qi}), (6_i,7_{qi}), (3_i,11_{\ell i})$ |
| $10_i,8_i,3_i,11_{ei},5_{ei},2_{ei}$ | $(2_i,10_i), (3_i,11_{ei}), (5_i,8_{e^{-1}i})$ |

Require the chords in each line to be noncrossing. In the second
line the two chords inside each chunk nest, so it suffices that
$e$ be a noncrossing prefix of $\tau$.

Count permutations $T$ satisfying
$$
                         T=q T^{-3}\ell T^3 e,                  \tag{1}
$$
with the following group test. For one letter $z_i$ per index put
$D_i=z_i z_{T^{-1}i} z_{T^{-2}i}$. Require
$$
           D_i z_{q T^{-3} i}=D_{\ell^{-1}i}\quad(1\le i\le m)
             \quad\Longrightarrow\quad z_i=1\text{ for all }i    \tag{2}
$$
in every group. At fixed $m$, even allowing all choices of
$q,\ell,e$ meeting the two conditions, the number of **distinct**
such $T$ is bounded above by
$$
                         576 m\, S_{24m}.                      \tag{3}
$$
Thus growth faster than every fixed exponential for this permutation
count would suffice. The same coefficients need not be used for
different $T$.

## The three permutations in the flag mother

Use all $12m$ names $0_i,\ldots,11_i$. The first permutation $A$
has one long cycle formed by concatenating
$(0_i,1_i,2_i,3_i)$ in $\tau$ order, with the remaining cycles
$$
           (4_i\,5_i\,6_i),\qquad (7_i\,8_i\,9_i),\qquad
           (10_i\,11_i).
$$
The second $B$ has the long cycle with chunks $(0_i,6_i)$ in the
same order, and cycles
$$
       (1_i\,7_i\,11_i\,5_i),\qquad(2_i\,9_i),\qquad
       (3_i\,4_i\,10_i\,8_i).
$$
Thus $c(A)=c(B)=3m+1$. On one copy the two lists act transitively
and the product $AB^{-1}$ has six cycles by multiplication.
Joining the copies amounts to left multiplying both permutations
by the rotation of their $0_i$ sites. This preserves the product
cycle count by conjugacy, and connects the pairs. Thus $A,B$ are
compatible.

Set
$$
                 U=T^2,\quad V=T^3q^{-1},\quad W=T^{-1}\ell^{-1}.
$$
Use the following matching $C$. In each row pair $j_i$ with
$k_{\pi i}$, using the indicated $\pi$.

| $j$ | $k$ | $\pi$ |
|---|---|---|
| 0 | 4 | $U$ |
| 1 | 9 | $V$ |
| 2 | 10 | $W$ |
| 3 | 11 | $W\ell$ |
| 5 | 8 | $T$ |
| 6 | 7 | $T$ |

For compatibility with $A$, rename the labels of its three short
cycle types by using $U,V,W$, respectively, as the maps **from**
the new indices to the old. The first three rows of $C$ now
have identity transport and attach all short cycles to the long
one in a tree. Contract them by splicing the orders and erasing
both ends of each tree edge. This keeps the number of cycles of
$AC$ by first return. The remaining transports are $\ell,q,q$
since $V^{-1} T U=q$. The resulting order and matching are the
first line of the chord table.

For $B$ the corresponding three maps are
$$
                       L=T e^{-1},\qquad M=VL,\qquad N=U .
$$
The equality $W=NM^{-1}$ is exactly (1). In the renamed lists
the six matching transports in table order are
$$
              1,\quad 1,\quad 1,\quad e,\quad e^{-1},\quad e .
$$
For example $L^{-1}W\ell N=e$ and $N^{-1}TL=e^{-1}$.
Contract the rows starting at $0,6,1$, in this order. They are a
tree, with $0,6$ attaching the third and first short cycle types
and $1$ attaching the second to the first. The resulting order
and chords are the second line of the table.

In either calculation a noncrossing matching on the single
remaining cycle splits a cycle at each chord. The number of
cycles in each of $AC,BC$ is therefore $3m+1$, as required.
The two trees already give both transitivity conditions.

## Group elimination

Pin both long-cycle letters at one. In original numerical names
write $x_i,y_i,w_i$ for the three short $A$ letters and
$z_i,b_i,c_i$ for the three short $B$ letters, in the orders
displayed above. The six matching rows are
$$
\begin{aligned}
  1&=x_{Ui}c_{Ui},&
  z_i&=y_{Vi}b_{Vi},&
  b_i&=w_{Wi}c_{Wi},\\
  c_i&=w_{W\ell i}z_{W\ell i},&
  x_i z_i&=y_{Ti}c_{Ti},&
  x_i&=y_{Ti}z_{Ti}.
\end{aligned}
$$
The last two equations imply $c_i=z_i z_{T^{-1}i}$.
Together with the first they give
$$
                   x_i=c_i^{-1},\qquad y_i^{-1}=D_i .
$$
The fourth row determines $w_{Wi}=c_{\ell^{-1}i}z_{Wi}^{-1}$.
Thus the third gives
$$
 b_i=c_{\ell^{-1}i}z_{Wi}^{-1}c_{Wi}
     =c_{\ell^{-1}i}z_{T^{-2}\ell^{-1}i}=D_{\ell^{-1}i}.
$$
The second row now reads $D_i z_{V^{-1}i}=D_{\ell^{-1}i}$,
which is precisely (2). Each substitution is reversible in every
group. Balance holds since $6m=(3m+1)+(3m+1)-2$, and $C$ recovers
$T$ from the last row. The balanced comparison gives (3).

## A connected family with no initial identifications

Take $q=e=1$ and $\ell=T=\tau$. Both chord tests hold, and the
left side of (2) is $z_i D_{T^{-1}i}$. Hence (2) forces all
$z_i=1$ by cancellation.

In the graph joining any two unpinned letters occurring in one
matching equation, the first, fifth and sixth rows connect
$x_i,c_i,z_i,y_{Ti}$ across the full shift $T$ via $c_{Ti}$.
The remaining letters attach by the second and third rows. Thus
the graph is connected.

Yet initially no matching pair shares either coordinate. The only
repeated ordered product of the two formal coordinates is the
product of the two long-cycle letters at the $0_i$. All its mates
$x_{Ui}c_{Ui}$ have mutually disjoint coordinates. Closing
equalities of the ordered products transitively therefore gives
no initial identification of individual letters.

## A restriction at order seven

Suppose $q=1$, $e$ is full, $\ell$ an involution and $T^7=1$.
There are at most exponentially many such passing $T$.
Write
$$
       p=T e^{-1},\quad X=T^4,\quad R=pX .
$$
Then $p$ is an involution by (1), and
$\ell=X^{-1}pX$, $e=p X^2$, $R\ell=X$, $R^2=e\ell$.
Since $\ell$ is noncrossing in the order $\tau=e$ by the chord
tests, $c(R^2)=1+|\ell|$ where $|\ell|=m-c(\ell)$.

For the rank argument let $P_t$ act on functions by
$(P_t f)_i=f_{ti}$. Substituting $i=T^3 j$ in (2) gives the
invertible rational operator
$$
       M=I+(I-P_p)(P_T+P_T^2+P_T^3).
$$
Indeed the group test applies to the additive rationals. Since
$X=T^4$ and $T^7=1$,
$$
       M(I+P_X)
          = I+P_p P_X+(I-P_p)\sum_{j=0}^6 P_X^j .
$$
The left side is invertible by odd order of $X$. The sum on the
right has rank $c(X)$. The nullity of $I+P_pP_X$ equals the number
$t$ of even cycles of $R$, since $Xp$ is conjugate to $pX$.
It follows that $t\le c(X)$.

Now $c(R)=c(R^2)-t$, so
$$
          c(R)+c(\ell)+c(R\ell)=m+1-t+c(X).
$$
The pair $R,\ell$ is transitive since it generates $e$. Its
cycle deficit is nonnegative and even. Thus $t=c(X)-1$ and the
pair is plane. By the
[plane pair code](arbitrary-orders-in-the-four-block-mother.md#a-bound-by-the-transposition-length-of-the-square)
there are exponentially many such pairs up to renaming. The
known full order $e=R^2\ell$ restores the names at cost at most
$m$, and $T=X^2$ is determined.

[Checks of the lifts, eliminations and the order-seven identity](verify_six_equation_lift.py).
