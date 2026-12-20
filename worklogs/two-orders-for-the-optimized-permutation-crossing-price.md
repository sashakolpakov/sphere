# Two orders for the optimized permutation crossing price

Let $t_1,\ldots,t_m$ be a permutation of $1,\ldots,m$ with
$m\ge2$, and let $s$ be its inverse. Use the rank $m-1$ price
$T_0(t)$ of the
[permutation crossing test](free-products-at-the-crossings-of-a-permutation-and-its-inverse.md#only-the-crossing-generators-need-be-independent).
The following equivalent price uses a walk in time order and a walk
in position order. Their relation is an explicit product over a
rectangle of the permutation.

## Data and costs

Take a free basis $C_1,\ldots,C_{m-1}$ of a free group of rank
$m-1$. Measure reduced lengths in any common free basis. Take
$P_1=1$ and arbitrary words $P_2,\ldots,P_m$. Define
$$
 H_i=\prod_{\substack{j<i\\t_j<t_i}}^{\text{decreasing }j} C_j,
 \qquad S_{t_i}=H_i^{-1}P_i,\qquad
 x_i=P_i^{-1}C_iP_i\quad(i<m).
$$
Here $H_m,S_{t_m}$ are defined as well. Impose just
$$
                   S_{t_1+1}=1 \quad\text{if }t_1<m.             \tag{1}
$$
We already have $S_{t_1}=1$. Write
$$
 \begin{aligned}
 X&=\sum_{i<m}|x_i|,\\
 D&=\sum_{i<m}|P_i^{-1}P_{i+1}|,\qquad
 E=\sum_{p<m}|S_p^{-1}S_{p+1}|,\\
 B&=X+D+E.
 \end{aligned}
$$
For the minimum $B_0(t)$ the comparison is
$$
                B_0(t)\le 3T_0(t),\qquad T_0(t)\le4B_0(t).     \tag{2}
$$
Only the conjugates $x_i$ are charged directly. In particular a
long common prefix of consecutive $P$ values costs nothing in $D$.

## Reading the two walks

Use $A_i,B_i,z_i$ and the vertical triples $(a_i,c_i,b_i)$
of the crossing test, with $A_1=B_1=1$. The horizontal process
has a vacancy at $t_i$, inserts $u_i$ there and removes $v_i$ at
$t_{i+1}$ for $i<m$. Put $v_0=1$. Thus the old entry at $t_i$
is $v_{i-1}$, including the initial vacancy. Let $F_{i,k}$ be
the horizontal product from the vacancy at time $i$ to the gap
after position $k$, reading inverses to the left. This is the
quantity denoted $P_{i,k}$ in the crossing test.

Put
$$
 Z_0=1,\qquad Z_i=z_i^{\operatorname{sign}(t_{i+1}-t_i)},
 \qquad C_i=Z_i Z_{i-1}^{-1} \quad (1\le i<m).
$$
The $C_i$ are a basis exactly when the $z_i$ are, since
$Z_i=C_i\cdots C_1$. For both directions of a step, equations
(4) and (6) of the crossing test give
$$
          Z_i=A_i^{-1}u_i B_i=A_{i+1}^{-1}v_i B_{i+1}.          \tag{3}
$$
In fact on a rise both expressions equal $A_{i+1}^{-1}c_i B_i$.
On a fall they equal $A_i^{-1}c_i^{-1} B_{i+1}$. Consequently
$$
 P_i=A_i^{-1}=F_{1,0}F_{i,0}^{-1},\qquad
 C_i=P_i(u_i v_{i-1}^{-1})P_i^{-1}.                            \tag{4}
$$
The first equality with the horizontal products follows by
telescoping $a_i=F_{i+1,0}F_{i,0}^{-1}$.

Let $S_p=F_{1,p-1}$ for $1\le p\le m+1$. These are the initial
prefixes, based at the initial vacancy, giving (1) and $S_{t_1}=1$.
To track them, temporarily keep the old factors in the list until
their own replacement. Immediately before step $i$, positions $t_j$
with $j<i$ have entry $u_j$ and the rest have entry $v_{j-1}$.
Compute prefixes in increasing position order with the fixed
left multiplier $F_{1,0}$. The prefix just before $t_i$ is $P_i$
by (4), since putting back $v_{i-1}$ there does not change that
prefix. Replacing $v_{i-1}$ by $u_i$ multiplies every prefix
strictly after that position on the left by $C_i$. Therefore
$P_i=H_i S_{t_i}$, including at $i=m$ before the final vacancy.
This proves the claimed data formulas with $x_i=u_i v_{i-1}^{-1}$.

In the following bounds let $U,V$ be the total lengths of all
$u_i,v_i$ respectively, and $T$ the sum of the triple lengths.
We have $X\le U+V$, $D=\sum |a_i|$ and $E\le V$. Thus
$B\le U+2V+D$. The contribution of each step satisfies
$$
 |u_i|+2|v_i|+|a_i|\le
 \begin{cases}
   2|a_i|+3|c_i|+2|b_i| & t_i<t_{i+1},\\
   3|a_i|+3|c_i|+|b_i| & t_i>t_{i+1}
 \end{cases}
$$
by the two rows of the horizontal formula. This gives $B\le3T$.

## Constructing the triples

Conversely start with the two walks. Extend $S$ by $S_{m+1}=S_m$
and take
$$
 v_{i-1}=S_{t_i}^{-1}S_{t_i+1}\quad(1\le i\le m),\qquad
 u_i=x_i v_{i-1}\quad(i<m).
$$
We have $v_0=1$ by (1) or the extension at the right
boundary. The prefixes from the initial vacancy therefore agree
with $S$. In the temporary list above, induction gives prefix
$P_i=H_i S_{t_i}$ at the next replacement, which then acts by
$P_i x_i P_i^{-1}=C_i$ on all later positions. Thus reading the
horizontal process gives $A_i=P_i^{-1}$ and recovers the prescribed
$C_i$ by (3) and (4). The vertical equations hold because the
triples came from a row, and the recovered $z_i$ are a free basis.
Choosing $S_{m+1}=S_m$ only fixes an unused endpoint parameter.
The other direction of the calculation works with any last
prefix if $t_1<m$.

Here $V=E$ and $U\le X+E$. On a rise $c_i=a_i u_i$ and
$b_i=v_i^{-1}c_i$. On a fall $c_i=v_i^{-1}a_i$ and $b_i=c_i u_i$.
It follows that
$$
                  T\le3D+2U+2V\le3D+2X+4E\le4B,
$$
proving (2).

## The free identity and the cost of short conjugates

There is a direct
[one-walk certificate](one-walk-in-a-free-group-for-the-unrestricted-mother.md)
with $m-1$ pairs. It uses
$$
       C_{m-1}\cdots C_1
        =\prod_{\substack{p=1,\ldots,m\\p\ne t_m}}^{\text{increasing }p}
                            S_p x_{s_p} S_p^{-1}.                \tag{5}
$$
Insert $C_i$ on the left at step $i$. The product of the already
inserted factors with positions below $t_i$ is $H_i$. To see this
last claim inductively, maintain the identity for every initial
segment of positions. In a segment containing $t_i$ the inserted
factor moves past precisely that prefix $H_i$, becoming
$H_i^{-1}C_i H_i=S_{t_i} x_i S_{t_i}^{-1}$. Segments not containing
$t_i$ are unchanged. This proves (5).

Take sources in decreasing time with walk values $P_{m-1},\ldots,P_1$
and targets in increasing position with values $S_p$ omitting $t_m$.
Use active words $x_i$ and translate the whole walk on the left by
$P_{m-1}^{-1}$. The source conjugates are a simultaneous conjugate
of a free basis, giving generation and normal generation. The walk
with its active words costs at most $X+D+2E$. Indeed $P_1=S_{t_1}=1$
pays at most $E$ to reach the first target, and skipping one
position cannot increase the remaining variation.

The pairing recovers the relative order of $t_1,\ldots,t_{m-1}$.
For each fixed final position $t_m$ this determines $t$ exactly.
Allowing it to vary costs at most $m$ readings. Thus among
permutations admitting triples with $T\le b$ in rank $m-1$, if at
most $k$ of the $C_i$ have cyclically reduced length at least three,
the count is at most
$$
                              e^{O(b)} k! .                      \tag{6}
$$
This follows from the short-pair bound in the one-walk test,
since $C_i$ and $x_i$ are conjugate and $m-1\le X\le3b$.
In particular assigning one letter or the identity to each
horizontal $u_i,v_i$ allows at most exponentially many orders
at linear total price.

## Removing both endpoint conventions for a lower construction

Take a permutation $t$ on $n$ positions, a basis $C_1,\ldots,C_n$,
and $P_1=1,P_2,\ldots,P_n$ with no condition (1). Use the
same $H,S,x$ formulas at **all** $n$ sites and let $B$ include
all $n$ conjugates and both variations. For a fresh letter $g$
use
$$
 \begin{aligned}
 t'&=(1,t_1+2,\ldots,t_n+2,2),\\
 C'&=(g,C_1,\ldots,C_n),\qquad
 P'=(1,P_1,\ldots,P_n,g).
 \end{aligned}
$$
The last $H'$ is $g$, and $S'_1=S'_2=1$.
At each old site $H'_{i+1}=H_i g$, so $S'_{p+2}=g^{-1}S_p$.
Thus $X'=X+1$, $D'\le2D+1$ and $E'\le2E+1$ since
$P_1=S_{t_1}=1$. This gives $T_0(t')\le4(2B+3)$.
Alternatively (5) and its one-walk proof apply directly to
all $n$ pairs. The two added positions are only needed to
return to the stated vertical convention. In either case, a family
of distinct orders whose logarithmic count divided by its price
bound is unbounded would give the superexponential sphere bound.

[Checks of the coordinates, both directions, endpoint conventions and free walk](verify_two_order_crossing_price.py)
