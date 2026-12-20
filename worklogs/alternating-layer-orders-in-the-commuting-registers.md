# Alternating layer orders in the commuting registers

This is a construction for the
[primitive relation in the commuting mother](commuting-permutations-and-signed-packets-in-the-braid-mother.md).
It uses a fixed cyclic shift between layers. The group test below is
over arbitrary groups, including the final relation. Compose
permutations rightmost first.

## Data on the rows

Use $m$ rows in a fixed full order $S$, with a distinguished first
row $o$. Take $h\ge1$ pairs of layers indexed by $j$ modulo $h$.
Choose permutations $A_j,B_j$ on the rows. Put
$$
\begin{aligned}
 G_j&=A_j^{-1}S^{-1}, & D_j&=B_j^{-1}S^{-1},\\
 L_j&=B_j^{-1}A_j,    & M_j&=B_{j-1}^{-1}A_j .
\end{aligned}
$$
Require $A_j,D_j$ full and
$$
 c(B_j)+c(L_j)=c(G_j)+c(M_j)=m+1.                            \tag{1}
$$
Equivalently $B_j$ is a noncrossing prefix of $A_j$ and $G_j$
one of $D_{j-1}$. Choose one omitted row on each $G_j$ cycle and
each $B_j$ cycle. Write $g_j(i),b_j(i)$ for the chosen rows of
the cycles containing $i$.

In fact all $c(B_j),c(G_j)$ are equal. Since
$D_j=L_j G_j$ and $A_j=B_{j-1}M_j$ are full,
$$
        c(G_j)\le c(B_j),\qquad c(B_{j-1})\le c(G_j).
$$
Chaining around the indices proves equality. Thus each consecutive
pair in $B_j,L_j,G_j$ or $B_{j-1},M_j,G_j$ has a tree as its
cycle incidence graph.

## The action on $n=8hm$ names

Use the full order $C$ with layers
$W_0,N_0,W_1,N_1,\ldots,W_{h-1},N_{h-1}$, each in row order $S$
starting at $o$. Each row has four consecutive slots displayed below.
Set $k=4m$, $\rho=C^k$, $\sigma=C^{k+1}$. Thus $\rho$ moves
to the same slot of the next layer. With the layer number understood
the slots are
$$
\begin{array}{c|cccc}
       &0&1&2&3\\ \hline
 W_j   &\mathsf X_i&\rho\mathsf x_{j-1,i}&
               \rho\mathsf y_{j-1,i}&\mathsf Y_i\\
 N_j   &\rho\mathsf X_i&\mathsf x_i&\mathsf y_i&\rho\mathsf Y_i .
\end{array}
$$
On $W_j$ give $U$ the pairs
$(\mathsf X_i,\mathsf Y_{A_j i})$ for $i\ne g_j(i)$.
On $N_j$ give it $(\mathsf x_i,\mathsf y_{B_j i})$ for
$i\ne b_j(i)$. Fix all remaining names.
Then
$$
     F=\rho U\rho^{-1} C^{-1}\text{ is full},\qquad
     \Delta=FU,\qquad c(U)+c(\Delta)=n+1.                       \tag{2}
$$

Here is the exact test. Introduce values $x^j_i$ constant on
$M_j$ cycles and $y^j_i$ constant on $L_j$ cycles. Identify
$$
     x^j_{g_j(o)}=y^j_{g_j(o)}=t\qquad (0\le j<h),                    \tag{3}
$$
using one common $t$. Impose
$$
 \begin{aligned}
   x^j_i y^j_i &\text{ constant on each }G_j\text{ cycle},\\
   y^j_i x^{j+1}_i &\text{ constant on each }B_j\text{ cycle}.
 \end{aligned}                                                 \tag{4}
$$
Finally at **one** $j$ list all rows in reverse $S$ order,
starting with $S^{-1}o$ and ending at $o$. Write
$H_i=(x^j_i)^{-1}x^j_{g_j(i)}$. Impose
$$
                     t\prod_i (H_{A_j^{-1} i}^{-1} H_i)=1       \tag{5}
$$
in that order. Triviality of this group is equivalent to
triviality in the primitive word test at $k=4m$.

## First returns before joining the layers

Temporarily split $C$ into the separate layer orders in the
right side of (2), keeping $\rho$ unchanged. Write $F_0,\Delta_0$
for the resulting permutations. They preserve each layer.
In $W_j$ take first return to the $\mathsf X,\mathsf Y$ slots.
In $N_j$ take first return to $\mathsf x,\mathsf y$.
On the respective sets the $F_0$ returns are
$$
 \begin{array}{c|cc}
 W_j &\mathsf X_i\mapsto \mathsf Y_{S^{-1}i}&
       \mathsf Y_i\mapsto \mathsf X_{B_{j-1}^{-1}i}\\
 N_j &\mathsf y_i\mapsto\mathsf x_i&
       \mathsf x_i\mapsto\mathsf y_{A_j i}.
 \end{array}                                                  \tag{6}
$$
Indeed in $W_j$ write $B=B_{j-1}$.
From $\mathsf Y_{B i}$ the preceding slot is $\rho\mathsf y_{j-1,B i}$.
When $i$ is used by the matching, the next image is
$\rho\mathsf x_{j-1,i}$, followed by $\mathsf X_i$. When $i$
is omitted the path goes through the slots
$\rho\mathsf y_{j-1,B i},\rho\mathsf y_{j-1,B^2 i},\ldots,
\rho\mathsf y_{j-1,i}$ before that same $\rho\mathsf x_{j-1,i}$.
In $N_j$ the path from $\mathsf x_i$ goes through
$\rho\mathsf Y_{A_j i}$ to $\mathsf y_{A_j i}$. If $i$ is
omitted it first goes through
$\rho\mathsf X_i,\rho\mathsf X_{G_j i},\ldots,
\rho\mathsf X_{G_j^{-1}i}$, since $A_j G_j=S^{-1}$.
These disjoint paths use every intervening slot, also for
singleton cycles. In particular there is no further return.
Each layer gives one $F_0$ cycle by fullness of $D_{j-1},A_j$.

The $\Delta_0$ returns are (6) multiplied on the right by the
corresponding matching $U$. With every pair present on $W_j$
this last formula would give $M_j$ on $\mathsf X_i$ and
$G_j$ on $\mathsf Y_{A_j i}$, indexed by $i$ in both cases.
Omitting a pair exchanges those two outgoing arrows. Since one
is omitted per $G_j$ cycle, each $G_j$ cycle is inserted into
one $M_j$ cycle. Similarly in $N_j$ the two permutations
before exchanging outgoing arrows are $B_j$ on
$\mathsf x_i$ and $L_j$ on $\mathsf y_{B_j i}$. Each $B_j$ cycle
is inserted into one $L_j$ cycle. This is a computation on the
return lists (6), which already include the omissions in the
preceding layer.

Consequently $c(\Delta_0|_{W_j})=c(M_j)$ and
$c(\Delta_0|_{N_j})=c(L_j)$. These are one plus the numbers of
pairs of $U$ in the respective layers by (1). Write $d_s$ for
a value constant on each $\Delta_0$ cycle. Its independent
values are exactly $x^j_i,y^j_i$ above before (3), with
$$
\begin{array}{c|cccc}
            &0&1&2&3\\ \hline
 W_j&x^j_i&x^j_i&x^j_{b_{j-1}(i)}
                  &x^j_{g_j(A_j^{-1} i)}\\
 N_j&y^j_{g_j(i)}&y^j_{b_j(i)}&y^j_{B_j^{-1}i}&y^j_{B_j^{-1}i}.
\end{array}                                                   \tag{7}
$$
For example $\rho\mathsf X_i$ has the value of
$\mathsf y_{A_j g_j(i)}$, namely $y^j_{L_j g_j(i)}=y^j_{g_j(i)}$.

Restore $C$. In $F_0$ this cyclically reassigns the outgoing
arrows of the $2h$ first slots of the layers, joining one cycle
from each into a single cycle. In $\Delta_0$ the affected sources
are their $U$ partners, still one per layer. In $W_j$ the
partner of $\mathsf X_o$ has value $x^j_{g_j(o)}$ whether
$o$ was omitted or included. In $N_j$ the first slot
$\rho\mathsf X_o$ is fixed by $U$ and has value $y^j_{g_j(o)}$.
Hence the only additional identifications are (3) and
$c(\Delta)=c(\Delta_0)-2h+1$, proving (2).

## Equations and counting

After (3) the table (7) gives exactly the $\Delta$-constant
$d_s$. The group before the last word requires
$d_s d_{\rho U s}$ constant on each $U$ cycle.
On an included pair in $W_j$ this says
$x^j_i y^j_i=x^j_{g_j(i)}y^j_{g_j(i)}$. On an included pair in
$N_j$ it says $y^j_i x^{j+1}_i=y^j_{b_j(i)}x^{j+1}_{b_j(i)}$.
This proves (4).

The last word can start at the first slot $p$ of $N_j$. In the
notation of the primitive relation its value is
$$
     d_p\prod_{a=0}^k
            \left(d_{C^{-a}p}^{-1} d_{U C^{-a}p}\right).
$$
The first factor in the product is one, $d_p=t$, and the rest
range through $W_j$ in reverse order. In each row only
$\mathsf Y_i$ then $\mathsf X_i$ contribute, giving exactly (5).

If the group is trivial the action transfers at size
$36n+32m+4$ by the primitive word result. Fix $S,o,h,m$.
In a simultaneous class number along $C$ starting at one of
$n$ names. This recovers all partial matchings, and the original
row permutations are recovered by (6). To see this directly,
split $C$ again, form $F_0$ from $\rho,U$, read $A_j$ in $N_j$
and $B_j$ in $W_{j+1}$. The omissions are then known too.
Thus the number of passing named data sets at these parameters
is bounded by $48n\cdot 6^{3n} S_{36n+32m+4}$.

For $h=1$ the exact remaining abelian rank is $c(L_0)-1$.
Indeed $M_0=L_0$ and both $x_i,y_i$ are constant on $L_0$ cycles.
The sums $x_i+y_i$ must be globally constant by the $L_0,G_0$
tree. The contribution of each $H_i$ cancels in (5), so $t=0$
and the shared sum is zero. Conversely every choice of $x_i$
on the other $L_0$ cycles works with $y_i=-x_i$. For more layers
both the changed cycle partitions and the last word matter.

[Checks of the first returns, identifications and ordered words](verify_alternating_register_layers.py)
