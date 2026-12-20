# Signed cyclic words by contracting triples in the Klein mother

The [positive cube](a-positive-cube-equation-in-the-klein-mother.md)
with $W^3=1$ can implement signed words of unbounded length. The
cost counts the letters once even though the system uses every
cyclic shift of each word. There is one permutation for the
generators and another for the relators, with a sign per occurrence.

## The data

Take $m$ slots, one distinguished slot $o$, a permutation $P$ of
all slots, and a permutation $T$ of the other slots. Let $r=c(T)$
on these $m-1$ slots. Choose signs $\epsilon_i=\pm1$ on them.
For each cycle of $T$ require

* length at least three,
* signed sum divisible by three,
* two cyclically consecutive equal signs somewhere in the cycle.

Form a rotation graph with two copies of each $P$ cycle in the
**same** cyclic order. At every position use both copies. For
each $i\ne o$ join the positions
$$
                     (i,\epsilon_i),\quad (T i,-\epsilon_{T i}).
$$
Join the two positions at $o$. Write $R$ for this matching on the
$2m$ positions and $P_2$ for the rotation on the two copies.
Require
$$
  \langle R,P_2\rangle\ \text{transitive},\qquad
                 2c(P)+c(P_2 R)=m+2.                            \tag{1}
$$
For letters $x_i$ on the slots, impose
$$
 x_{P^{-1}o}x_o^2=1,\qquad
 x_{P^{-1}i}^{\epsilon_i}\,
       x_{T i}^{\epsilon_{T i}}\cdots
       x_{T^{-1}i}^{\epsilon_{T^{-1}i}}=1
                         \quad(i\ne o).                          \tag{2}
$$
The second word starts by using the predecessor in the generator
cycle instead of $i$, retaining the sign at $i$. All remaining
letters are in the relator cycle, stopping just before $i$.

Let $L_{m,r}$ count these data up to renaming when the group in
(2) is cyclic of order three. With
$$
                  n=1+3(m-1-2r)\le3m
$$
we have for an absolute $K$
$$
                       L_{m,r}\le K^m S_{48n}.                   \tag{3}
$$
In particular unbounded log count per slot suffices even if the
average relator length increases arbitrarily slowly. The rotation
test and the group test operate directly on the shorter data.

## A join of two rows

Use a temporary permutation $C$ for the generator cycles. On two
different relator cycles take a site $i$ of sign $e$ and a site
$j$ of sign $-e$, with $(i,j)$ a whole cycle of $C$. Write the
signed words beginning there as
$$
                         x_i^e U,\quad x_j^{-e} V .
$$
The two equations of (2) for these sites read
$x_j^e U=x_i^{-e} V=1$. Thus $x_j^{-e}=U$ and $x_i^e=V$.
Substitute into the other equations. They are exactly (2) for
the single cyclic word $UV$ after removing the two sites and their
generator cycle. This identifies the full groups over arbitrary
targets, with unique extension of all letter assignments. The
condition that the removed sites form a whole generator cycle
ensures that no other predecessor was changed.

In the rotation graph the two copies of $(i,j)$ are bivalent
vertices. Suppressing both joins the incoming edge at $i$ to
the outgoing edge at $j$ and conversely, exactly the new word
order. Suppression preserves connectivity and the number of
face cycles $c(P_2 R)$ by first return, decreasing the edge and
vertex counts by two each. Thus (1) holds before the join if and
only if it holds afterwards.

## Expansion and the inverse count

A cyclic sign sequence satisfying the three conditions can always
be reduced to a constant-sign triple. If longer than three and
not constant, find a run of equal signs of length at least two
and replace its final two signs $e,e$ by one $-e$. There is a
new equal pair with the next sign. This preserves the sum modulo
three. In a constant sequence longer than three, length is at least
six and the same replacement leaves at least two consecutive signs
unchanged. At length three divisibility forces a constant sign.

Each replacement splits off the constant triple with signs
$(e,e,e)$ whose extra position pairs by a generator two-cycle
with the new $-e$ position of the shortened word. This is the
inverse of the join just proved. A row of length $l$ yields
$l-2$ triples joined by $l-3$ generator pairs forming a tree.
The original $P$ cycles persist in $C$, and the only additions
are those two-cycles. There are exactly $n$ sites in total.

Now fix $o$ by $W$. For each constant-sign triple take its
cyclic order as the $W$ order at positive sign, and the reverse
order at negative sign. The positive rows give precisely the
cube equations
$$
                    x_{C^{-1}i}x_{W i}x_{W^2 i}=1,
$$
and the negative rows give their inverses up to cyclic shift.
The fixed site gives the other equation in (2).
All edges of the expanded graph join opposite signs. An edge
starting at $+i$ ends at $-W i$, even at a negative triple.
Identify this edge by its index $i$. The two rotations on edge
indices are $C$ and $D=W^{-1} C W=W^2 C W$. Thus (1) is exactly
the positive cube cycle and transitivity test.

Given the simultaneous conjugacy class of $C,W$, mark $o$, the
signs of triples and the added two-cycles of $C$. This costs at
most exponentially many choices. The marked pairs specify the
trees, whose joins reconstruct the cyclic words and all original
generator cycles. One can join in any order, since each pair
remains between distinct rows until it is used and the resulting
rotation is given by first return. This also proves recovery when
original generator cycles have size two. The positive cube estimate
at order three costs $48n$ tetrahedra. Its plane coefficient
pairs have only exponentially many classes and its remaining
naming factors are polynomial. This proves (3).

## A determinant independent of the two cyclic orders

When $c(P)=r+1$, form $B$ with one row per $P$ cycle and one
column per signed word, plus a column for $o$. Enter the signed
number of occurrences in the corresponding generator cycle and
use weight one for $o$. Then the absolute determinant of the
exponent matrix in (2) is
$$
                               3(\det B)^2.
$$
Indeed multiply the ordinary rows by $\epsilon_i$. Let $U$ have
one column per word supported on its slots with values their
signs, plus $e_o$. Set $L$ diagonal with entries one except
three at $o$. The resulting matrix is
$P_0-I+U L U^\top$, where $(P_0 x)_i=x_{P^{-1}i}$.
The null directions of $P_0-I$ are the generator cycle indicators.
The update has exactly as many columns as these directions.
Taking the determinant on the complement of the nullspace
and the compressed determinant of the update on the nullspace
gives the formula by the
[incidence determinant argument](a-positive-cube-equation-in-the-klein-mother.md#the-square-incidence-matrix-at-order-three).
This is only a necessary test for order three.

[Exact checks of expansion, first returns and substitution](verify_signed_klein_words.py)
