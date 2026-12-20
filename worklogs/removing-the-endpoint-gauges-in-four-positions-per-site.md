# Removing both endpoint gauges in four positions per site

Take the [permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md)
for the six-return mother $F(t,p,q)$. For a permutation $t$ of
size $m\ge2$ write $B(t)$ for the minimum direct price (2)
there and $T_0(t)$ for the minimum price with two variable
representatives in the crossing subgroup. All lengths below are
ordinary reduced lengths in a common free basis for each test.

Write $s=t^{-1}$. Make a permutation $\Phi(t)$ by concatenating,
for $j=1,\ldots,m$, the four entries
$$
             2m+2j-1,\quad m+s_j,\quad 2m+2j,\quad j .          \tag{1}
$$
Then
$$
       T_0(t)\le16 B(\Phi(t)),\qquad
       B(\Phi(t))\le 12\big(6T_0(t)+36(m-1)+5\big).             \tag{2}
$$
Thus the two tests give equivalent searches for an unbounded
count rate. In fact the arbitrary endpoint shifts can be removed
by a fixed permutation pattern with only one varying entry per
four positions. The basis can still depend on the input.
Reading the second entry of each block recovers the entire input.

This concerns the permutation criterion. It does not assume that
all actions of the mother arise in that criterion.

## The auxiliary order

In order $u_1,\ldots,u_n$ insert letters $w_1,\ldots,w_n$ at the
indicated positions of an initially empty row. These letters are
a free basis. Let $P_i$ be the product of earlier letters at
positions strictly below $u_i$, sorted by position. Put
$$
 W=\sum_i |w_i|,\quad R=\sum_{i<n}|P_i^{-1}P_{i+1}|,\qquad
 I(u)=\min(W+R).
$$
Let $J_i$ be the product of the earlier letters strictly between
$u_i$ and $u_{i+1}$, again sorted by position. A rise charges
$|w_i J_i|$ in $R$ and a fall charges $|J_i|$. Thus
$$
                  \left|R-\sum_{i<n}|J_i|\right|\le W.          \tag{3}
$$
The price is the [insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md)
with a final left-to-right deletion, up to the return to the start.

## Adding fixed entries to control individual time words

For $a=u^{-1}$ define the permutation $F(u)$ of size $2n$ by
putting $(n+j,a_j)$ at positions $2j-1,2j$. Then
$$
                         I(u)\le4B(F(u)),\qquad
                  B(F(u))\le12I(u).                             \tag{4}
$$

Use the [two projected products](projecting-two-gap-words-through-arbitrary-cuts.md)
for $F(u)$. The oriented time words $x_1,\ldots,x_{2n-1}$
have total length $X$, and the oriented value words have total
length $Y$. Between the positions of $k$ and $k+1$, let $D_k$
be the product in increasing position order of $x_{i-1}x_i^{-1}$
at the strictly intervening positions $i$ with entry smaller
than $k$. Thus
$$
                         \left|\sum_k |D_k|-Y\right|\le2X.
$$

Take independent letters $f_1,\ldots,f_{n-1}$ and put $f_n=1$.
Use the change of basis
$$
              x_{2j-1}=w_{a_j} f_j,\qquad
              x_{2j}=f_j\quad(j<n \text{ for the even indices}).
$$
The even words and the differences $x_{2j-1}x_{2j}^{-1}$,
with $x_{2n}=1$, are the inverse coordinates. For $k<n$
the fixed entries of $F(u)$ are all omitted by the threshold.
The surviving product is exactly $J_k$. The transition at $n$
costs at most $W$ since only even positions can occur and each
contributes at most once. Between consecutive fixed entries
there is just one even position, so all those products cost at
most $W$ together. Taking the $f_j$ as additional unit letters,
$$
 X\le W+2(n-1),\qquad
 X+Y\le3X+R+3W\le12(W+R).
$$

Conversely start with any basis measuring $X+Y$. The recovered
$w_i$ have total length at most $X$. The same product calculation
and (3) give $W+R\le 2X+\sum |D_k|\le4X+Y$.
These lengths were measured in a group larger than the one
on the $w_i$. Read loops of the subgroup on the $w_i$ in
its right coset graph and erase a spanning tree. This preserves
the basis property of the $w_i$ and cannot increase any of the
charged lengths. This proves (4).


## Writing a replacement as two insertions

Make the order
$$
             G(t)=(2,4,\ldots,2m,\ 2t_1-1,\ldots,2t_m-1).
$$
We prove
$$
             T_0(t)\le4I(G(t)),\qquad
             I(G(t))\le6T_0(t)+36(m-1)+5.                       \tag{5}
$$
In the one-vacancy formulation take a full-rank witness
of price $T=T_*$ on the $2m-2$ initial and replacement factors.
By [Schreier rewriting and lifting](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md#only-the-crossing-generators-need-be-independent)
this costs at most $T_0+6(m-1)$.

Call the old factor at site $j$ $e_j$, the new one $f_j$,
using two extra unit letters for the missing $e_{t_1}$ and
$f_{t_m}$. Put
$$
            V=\sum_{j\ne t_1}|e_j|,\qquad
            U=\sum_{j\ne t_m}|f_j|.
$$
First insert the $e_j$ at even positions in increasing order.
Then at site $j=t_i$ insert $f_j e_j^{-1}$ just before $e_j$.
The product there becomes $f_j$. These are inverse free
substitutions, since multiplying back by $e_j$ recovers $f_j$.

The variation during the last $m$ insertions is
$D=\sum_{i<m}|a_i|$ for the left vertical words of the
crossing test. Indeed just before the insertion at $t_i$,
the product strictly to its left equals the prefix to the left
of the vacancy in the original process. The old letter at that
site has no effect on this prefix. The left vertical word is
the inverse of the next prefix times the current prefix.
The first $m$ insertions and the move to the first update
cost at most $2(V+1)$ in variation. Hence
$$
             W\le U+2V+3,\qquad
             W+R\le U+4V+D+5\le 6T+5.
$$
Here $U,V,D$ are individually at most $T$ by the vertical
formula for the old and new factors.

For the converse take any basis at $G(t)$ and recover $e_j,f_j$.
Ignore the two unused factors and read the row in the remaining
free subgroup. In the original metric $D\le R$ by the same
prefix calculation, and $U,V\le W$ by the inverse substitution.
On a rise the middle and right vertical words are
$c_i=a_i f_{t_i}$ and $b_i=e_{t_{i+1}}^{-1}c_i$.
On a fall they are $c_i=e_{t_{i+1}}^{-1}a_i$ and
$b_i=c_i f_{t_i}$. Thus
$$
                       T\le3D+2U+2V\le4(W+R).
$$
Erasing a tree in the right coset graph of the remaining
subgroup gives the required full-rank metric without increasing
the three lengths. Now $T_0\le T_*$ gives (5).

Finally $F(G(t))=\Phi(t)$, proving (2). The linear term can
always be included in the price, since $m-1\le U\le T_*$
and in the reduced group the $m-1$ basis words of the
[two-order calculation](two-orders-for-the-optimized-permutation-crossing-price.md)
give $m-1\le 3T_0$. In the other direction $T_0(t)\le9B(t)$
already by the original crossing test. No factorial loss occurs
in either transfer.

[Checks of both insertions, both inverses, the projected products and the cost inequalities](verify_four_positions_per_site.py)
