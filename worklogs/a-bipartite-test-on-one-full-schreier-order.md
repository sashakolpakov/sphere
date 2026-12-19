# A bipartite test on one full Schreier order

Use $G=\mathbb Z*C_2*C_2$ with the [four first returns](two-hamilton-cycles-in-the-four-return-mother.md).
One can eliminate the choice of permutation $A$ altogether in
a count equivalent up to exponential factors. On one fixed cyclic
order take two matchings $X,Y$. All group equations are products
of consecutive letters in one word. The numerical test is just
bipartiteness of a graph on the $X$ pairs.

## The count

Fix $B=(0\,1\,\dots\,2m-1)$. Put slots
$$
             x_s,\ y_s,\ x_{Bs},\ y_{Bs},\ \ldots
$$
in this cyclic order. Pair the $x$ slots by $X$, the $y$ slots
by $Y$, with no fixed points. Read the $y$ slots in order to give
a word $W$, placing a letter and its inverse at the ends of each
$Y$ pair. For each $X$ pair take the subword $W_i$ between its
ends, choosing either forward interval. Require
$$
             \langle Y\text{ letters}\mid W,W_1,\ldots,W_m\rangle=1.
                                                               \tag{1}
$$
Taking the complementary interval is equivalent because of $W$.
Let
$$
                 \begin{pmatrix}L&M\\M^t&N\end{pmatrix}
$$
be the binary alternation matrix of the pairs, with $X$ first.
An entry is one exactly when the two pairs alternate cyclically.
The matrix $M$ must be invertible by abelianizing (1) modulo two.
Require that the graph on the $m$ pairs of $X$ with edge set
$$
          \operatorname{supp} L\ \cup\
          \operatorname{supp} H,\qquad H=M^{-t}NM^{-1},            \tag{2}
$$
is bipartite. Both summands are alternating. Take the union of
the two supports even when a pair belongs to both.

Let $U_m$ count such ordered pairs of matchings on the numbered
slots. With $L_m$ the subgroup count in the two-Hamilton test,
$$
           L_m\ \le\ 2^m U_m,\qquad
           U_m\ \le\ 2m\,2^m\cdot48\, S_{4m}.                    \tag{3}
$$
Hence $\log(1+U_m)/m$ unbounded is necessary and sufficient for
the desired lower bound. Neither alternating polygon is required
to be connected in $U_m$.

## The full order and the group

Starting from a passing two-Hamilton action, join the cycles of
$A$ by a spanning tree of $X$ pairs. Write $X_0$ for their product
and $X_1$ for the complementary product. Then $B=X_0 A$ is full.
Conversely given $B$ and any such partition put $A=X_0 B$.
In the square presentation, $z_s=z_{Xs}$ with one pinned value.
Thus $z_{As}=z_{Bs}$. The row on a $Y$ pair $s,t$ says exactly
$$
                   (z_s z_{Bs}^{-1})(z_t z_{Bt}^{-1})=1.
$$
The factors read off the letters of $W$. They integrate back to
the $z$ values uniquely from the pin precisely when the whole
product is one and the interval products for $X$ are one.
These are inverse substitutions over every group.

The binary rank test for the squares now holds by (1). In
particular all four comparison pairs are transitive by the
[orbit argument](two-hamilton-cycles-in-the-four-return-mother.md#why-test-3-supplies-the-joint-transitivity-conditions).
It uses neither polygon. It remains to make the four cycle
counts sum to $2m+4$.

## Why the change of basis works

For a set of pairs with alternation matrix $K$ on a single
cyclic list, swap the successors at each retained pair.
The cycle count is $1+\operatorname{nullity} K$. Here is a
direct proof. Assign a bit constant on each resulting cycle.
In the original order the change across either end of a pair
is the same bit $d_i$, and the change is zero elsewhere.
Conversely integrate these increments from one arbitrary initial
bit. The swapped successor at the first end of $i$ has the same
value as that end precisely when the changes strictly between
the two ends sum to zero. These equations are $Kd=0$.

Write $I_0,I_1$ for the two index sets of $X$ pairs. The four
cycle counts are those of $X_i B$ and $X_i B Y$ for $i=0,1$,
since cyclically moving the last factor preserves the count.
These are precisely the successor swaps on $I_i$ alone, and on
$I_i$ together with all $Y$ pairs. Indeed on the alternating list
the two-step return from an $x$ slot is $B Y X_i$ when $Y$ is
retained.

The sum for $X_i B$ is
$$
          m+2-\sum_i\operatorname{rank} L[I_i,I_i].
$$
For $X_i B Y$ the sum is at most $m+2$ by transitivity with $X$.
Thus equality first requires $L[I_i,I_i]=0$ for both colours.
Assuming this, the alternation matrix for $I_i$ and all of $Y$
is congruent to
$$
         \begin{pmatrix}0&M[I_i,:]\\M[I_i,:]^t&N\end{pmatrix}
          \ \sim\
         \begin{pmatrix}0&E_i\\E_i^t&H\end{pmatrix},
$$
where $E_i$ selects coordinates $I_i$. Use $M^{-1}$ on the
second block of columns and its transpose on the rows.
A kernel vector $(a,b)$ has $b[I_i]=0$, with $a$ determined
by $b$. The remaining equations involve only
$H[I_{1-i},I_{1-i}]$. In particular we have the exact formula
$$
 c(X_i B Y)=1+|I_{1-i}|-
            \operatorname{rank} H[I_{1-i},I_{1-i}].             \tag{4}
$$
This proves (2), including sufficiency. A graph with $h$ components
and no odd cycle gives $2^h$ distinct assignments $A$ on the
numbered sites.

For (3), the forward construction uses only $X,Y$ and the choice
of $X_0$ to recover the action. Conversely every passing colouring
gives a four-return action, by the square test and the four
transitivity conditions. In its simultaneous class one can mark
$X_0$ in at most $2^m$ ways. Then $B$ is determined and a single
origin numbers all the slots. Apply the
[48-reading bound](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost)
to the four named coordinates $(1,A,AY,X)$. These coordinates
recover $Y$, and the argument needs no further polygon constraint.

## Signed form

Orient every chord by designating one end positive. In a row
sum the signed ends strictly inside its positive-to-negative
interval, using $+1,-1$ for the signs. This gives skew matrices
over the integers with mixed blocks $M,-M^t$. Now (1) forces
$\det M=\pm1$ since the whole word has zero exponent sums.
For the successor-swap proof use increments $d_i,-d_i$ at
the two ends. Over the rationals it gives the very same cycle
formula. With the minus sign on the lower left block, (4) applies
over the rationals as well. Thus a successful binary colouring
also makes the two same-colour blocks of the integral
$M^{-t}NM^{-1}$ vanish exactly. This conclusion already holds
when the signed $M$ is invertible over the rationals and the
binary $M$ is invertible, independently of the full group test.

[Signed intervals, rank identities and cycle checks](verify_one_order_bipartite.py)
