# Two cubic permutations and common prefixes in the Klein mother

In the [positive cube on four blocks](a-positive-cube-equation-in-the-klein-mother.md)
take $2m$ sites $x_i,y_i$. Let $W$ exchange the two sets and
$C$ preserve them. Suppose
$$
                            (C W^2)^3=1 .                        \tag{1}
$$
The following bound includes fixed points on both parts, any
numbers of joint cycles, and any finite label group of order $h$.
The number of such triples $C,D,W$ up to simultaneous conjugation
is at most
$$
                         e^{O(m)} m^{O(h^3)}.          \tag{2}
$$
In particular $h^3\log m=O(m)$ leaves an exponential
bound. At order three the two incidence graphs described below
are plane on every component and their components form a tree.

## The permutations

Normalize $W x_i=y_i$, $W y_i=x_{\rho i}$. Write
$$
 \begin{aligned}
 C&=(A\rho^{-1},B\rho^{-1}),& A^3&=B^3=1,\\
 J&=A^{-1}B^{-1}\rho^{-1},& K&=A J A^{-1},\\
 Q&=B^{-1}A,& P&=A^{-1}Q^{-1}A=A B A .
 \end{aligned}                                                 \tag{3}
$$
Conversely $A,B,J$ suffice, since $\rho=J^{-1}A^{-1}B^{-1}$.
Then $C=(P J,Q J)$ and $D=W^2 C W$ gives
$$
 D x_i=y_{\rho B\rho^{-1}i},\quad D y_i=x_{\rho A i},\qquad
 CD x_i=y_{A J i},\quad CD y_i=x_{A^{-1} i}.
$$
Hence $c(D)=c(CD)=c(J)$. For $D$ use its square on the first
part, conjugate to $A\rho B$ whose inverse is conjugate to $J$.
Transitivity of $C,D$ is equivalent to transitivity of
$$
                       P,\ J,\ A^{-1} J A                       \tag{4}
$$
on $m$ names. Indeed identify $y_{A i}$ with the second copy of
$i$. The $CD$ arrows return from the second copy with no change
of index. The $C$ actions become $P J$ and $P^{-1} A^{-1}J A$.
In particular $A,B$ need not a priori be transitive.
The cycle requirement is exactly
$$
                 c(P J)+c(Q J)+2c(J)=2m+2.                      \tag{5}
$$

When $Q$ is full, (4) is automatic and (5) is exactly the pair
of prefix requirements
$$
              J\le Q^{-1},\qquad K\le Q .
$$
Indeed the two sums with $c(J)$ are at most $m+1$ separately,
with equality exactly at the two shortest factorizations.
In general use the transposition metric $d(U,V)=m-c(U^{-1}V)$.
Since $Q P^{-1}=B A^{-1}$ is conjugate to $Q^{-1}$,
$$
 \begin{aligned}
       d(Q^{-1},P^{-1})&=m-c(Q),\\
       d(Q^{-1},J)+d(J,P^{-1})&=2c(J)-2 .
 \end{aligned}                                                 \tag{6}
$$

## The group

Use the letters $z$ of the positive cube, with
$r_i=z_{x_{\rho i}}$ and $s_i=z_{y_{\rho B i}}^{-1}$. Its rows
are precisely
$$
          r_i=s_{B i}s_{B^{-1} i},\qquad
          s_{K i}=r_{A^{-1} i}r_{A i}.                          \tag{7}
$$
For the first use $z_{C^{-1}y_i} z_{W y_i} z_{W^2 y_i}=1$.
The $x_j$ row gives $z_{y_j}^{-1}=r_j r_{A^{-1}j}$.
Set $j=\rho B K i=A^{-1}i$.

There is a direct description of the rational kernel. It consists
of $s=-r$, with $r$ constant on each $K$ cycle and of sum zero
on each $A$ and $B$ cycle. Indeed the map
$r\mapsto(r_{A^{-1} i}+r_{A i})_i$ acts by two on cycle constants
and by minus one on their orthogonal complement. The same holds
for $B$. The two norm inequalities in (7) must be equalities.
These conditions suffice by substitution.

## Two rotation pairs and their common cycles

Use the two permutation pairs $(A,B)$ and $(QJ,PJ)$. In the
first pair the relative permutation $B^{-1}A$ has $c(Q)$ cycles.
In the second take the relative permutation
$R=(QJ)(PJ)^{-1}=Q P^{-1}=B A^{-1}$. This gives exactly the
same number of cycles. The action of $R$ is known on both pairs.
Write $a,b$ for their respective counts of joint orbits and define
$g_1,g_2$ by the two cycle inequalities
$$
 \begin{aligned}
 c(A)+c(B)+c(Q)&=m+2a-2g_1,\\
 c(QJ)+c(PJ)+c(Q)&=m+2b-2g_2 .
 \end{aligned}
$$
In a bipartite graph on these two families of orbits join the
two containing orbits of each $R$ cycle by an edge. This graph
is connected, since the combined permutations generate $A,B,J$
and (4) holds. Put $e=c(Q)-a-b+1$ for its circuit rank.
Adding the two equalities and using (5) gives the identity
$$
                 2c(J)-c(A)-c(B)=2(g_1+g_2+e).                 \tag{8}
$$

## A bound in terms of the label group order

Here are the matrix facts needed from the
[orthogonal calculation](an-orthogonal-matrix-on-two-cubic-permutations.md).
Set $d=c(A)+c(B)$, let $E$ consist of the indicator columns of
the $A$ cycles on the first layer and $B$ cycles on the second,
and $L$ diagonal with entries three divided by cycle length.
Put $F(r,s)=((s_{K i})_i,r)$ on column vectors. A choice of signs
for the integer exponent matrix in (7) is
$$
           M=I+F-E L E^\top,\qquad O=2I+E^\top M^{-1} E L .
$$
If the group is finite of order $h$, then $l=|\det M|$ is the
order of its abelianization, which divides $h$ and is divisible
by three. The matrix $O$ preserves $L$ and its fixed space has
dimension $c(K)=c(J)$. Indeed, putting $U=E\sqrt L$, one has
$U^\top U=3I$. For $X=M^{-1}U$ the equation
$FX=U+(UU^\top-I)X$ and equality of Gram matrices give
orthogonality of $2I+U^\top X$, similar to $O$. The maps
$U^\top$ and $-X$ identify $\ker(I+F)$ with the fixed space
of that orthogonal matrix. The former has one free coordinate
per $K$ cycle.

The two vectors indicating the two layers in the $d$ cycle
coordinates are exchanged with minus signs by $O^\top$. To see this
restrict $M^\top$ to layer constants, where it acts by
$\left(\begin{smallmatrix}-2&1\\1&-2\end{smallmatrix}\right)$,
and use $E^\top E L=3I$. An integral column of $O$ must have
zero diagonal entry. Otherwise its entire squared $L$ norm is
used up by that entry, so the column is a signed coordinate
vector on its own index. This contradicts the exchange of the
two layer indicators by the transpose.

Modulo integer vectors the columns of $O$ belong to a group of
order at most $l$, by taking the image of
$M^{-1}\mathbb Z^{2m}/\mathbb Z^{2m}$ under $E^\top$.
For each nonzero class choose a nonintegral coordinate. Its
absolute value in each of these columns is at least $1/l$.
Each row of $O$ has ordinary squared norm at most three since
$O L^{-1}O^\top=L^{-1}$. Thus at most $3l^2$ columns have
any specified nonzero class. Every diagonal entry is at most
one. By (8) and the spectrum of an orthogonal matrix,
$$
            2(g_1+g_2+e)=2c(J)-d\le\operatorname{tr}O
                                     \le 3l^2(l-1).             \tag{9}
$$
At $l=3$ the trace is zero. Indeed $M\mathbb Z^{2m}$ lies
in the index-three lattice where the two layer sums agree
modulo three, as seen by subtracting the layer sums in (7).
It equals this lattice by the index. Hence $M^{-1} E L$ is
integral since each column of $E L$ sums to three in one layer.

## Counting the actions

The [ordered pair bound](six-occurrences-in-the-index-six-cubic-subgroup.md#using-the-cyclic-orders-at-the-joint-vertices)
on each component gives $e^{O(m)}m^{O(g_1+g_2)}$ choices for the
two families of components up to naming, including a list
of their sizes. To join the families, root a spanning tree of
the bipartite graph in (8). Record the parent cycle locally at
each nonroot vertex and mark the cycles of the $e$ edges outside
the tree. Order the children by the remaining cycles in a local
numbering. Thus the component lists can be used in plane tree
order. Tree shapes, marks and parent choices cost $e^{O(m)}$
since all local sizes sum to $2m$. Matching the exceptional
cycles costs at most $e!$. Along each edge the identification
intertwines the known $R$ actions on the two cycles, hence costs
at most the cycle length. Their product is at most $e^{O(m)}$.
This recovers $A,B,PJ,QJ$ on the same names, hence $J$ and the
whole action (3). Equations (8) and (9) prove (2).

[Checks of the two layers, the ordered words and the trace estimate](verify_two_cubic_permutations.py)
