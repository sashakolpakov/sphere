# Two types of unknown pairs in the folded action

For the [folded action](folding-the-two-commutator-actions-at-a-pin.md)
on $m$ names the number of passing $S$ is at most
$$
                   C_0^m\,\lfloor (m+1)/10\rfloor! .
$$
Only the binary condition and cycle equality are needed.
In fact the factorial can use $\lfloor r/5\rfloor$ as its argument,
with $r$ the sum of the number of $S$ cycles and the number of
exchanged pairs of commutator cycles under the reversing involution.

Use rightmost-first products. Fix the anonymous transitive plane
pair $S,V$ at exponential cost, and write
$$
 B=PS,\quad Y=BSB=B P^{-1},\quad
 V=P^2 S P^{-2}=P B P^{-2},\quad C=SV^{-1},\quad L=S^{-1}CS.
$$
Three identities are
$$
                 B L B=L^{-1},\qquad Y V=S Y,\qquad B Y=S B.
$$
Indeed $L=V^{-1} S=P^2 B P^{-2} B$, and $YV=SY=P^{-2}$.
The first two identities allow one unknown pair per two exchanged
$L$ cycles and one per $V$ cycle. The last is a ternary return.

## Counting by turns

Mark each $L$ cycle mapped to itself and give one $B$ image on it,
so that reversal supplies all its images. In particular the fixed
site of $B$ has been registered. For the remaining cycles mark a
start and direction on each so that $B$ matches equal ordinals
on exchanged cycles. For the $V,S$ cycles mark starts so that
$Y$ likewise matches equal ordinals, using their natural orders.
All marks use $O(m)$ bits since each list of cycles has total
length $m$.

Use one pole for each of the still unknown $L$ cycles and one
for each cycle in the two separate lists $V,S$. Each $V,S$ pole
has one port per site in its cycle. The $L$ poles have four
ports $U,D,F,G$ per site. Crossings on these latter poles
exchange $U,F$ and exchange $D,G$ at equal ordinals.
The two local port conventions can be made to match by a bit
per pole. The known turns are
$$
 \text{$V$ port at }i\ \longleftrightarrow U_i,\qquad
 F_j\ \longleftrightarrow G_{S j},\qquad
 D_k\ \longleftrightarrow \text{$S$ port at }k .
$$
Here temporarily retain also the already registered $L$ sites.
The circuit for $i$ is
$$
 U_i \longrightarrow F_{B i}
 \longrightarrow G_{S B i} \longrightarrow D_{Y i}
 \longrightarrow \text{$S$ port at }Y i
 \longrightarrow \text{$V$ port at }i
 \longrightarrow U_i .
$$
Every port is used once since all index maps are permutations.
Splice the registered crossings before counting the remaining
ones. This just shortens the circuits and does not require
the unknown pairs.

## Full binary rank

Write $b_i$ for the variable on the exchanged pair of $L$ cycles
at $i$, zero on the registered sites, and $y_i$ for the variable
at its $V$ cycle. The circuit rows are
$$
                          b_i+b_{Y i}+y_i=0.
$$
Even allowing a separate variable per $B$ pair we have
$b_{Y i}=b_{P^{-1}i}$ by $B$ invariance. As $V P^2 i=P B i$,
the equality $y_{P^2 i}=y_{P B i}$ becomes
$$
               b_{P^2i}+b_{P i}=b_{P B i}+b_i.
$$
So $z_i=b_{P i}$ satisfies
$z_{B i}=z_{P^{-1}i}+z_i+z_{P i}$ at every site.
Such a binary vector is constant. Indeed add a constant to
make its value at the fixed site of $B$ zero. This then solves
the pinned equations, including the exceptional row.
As $b$ was zero at that site, all $b_i$ and all $y_i$ vanish.

There are $r$ unknown pairs, where
$$
            r\le c(S)+\lfloor c(C)/2\rfloor=(m+1)/2.
$$
If $r$ is small compared with $m$ one must account for high arities.
Here in fact exactly one $L$ cycle is mapped to itself. The two
involutions $P^2 B P^{-2}$ and $B$ have one fixed site each.
Their alternating graph has one path, possibly an isolated site,
and otherwise even alternating circuits. On any such circuit $L$
has two cycles exchanged by $B$, while the path gives one cycle.
Thus $r=(m+1)/2$ and the port count is $O(r)$.
Apply [the fifth bound for supplied turns and full rank](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md).
Recovery of $B$ gives $P=B S^{-1}$, and the fixed site of $B$
determines the origin of its full cycle. The bound follows.


[Checks of the turns, paired cycles and binary rank](verify_folded_ternaries.py).
