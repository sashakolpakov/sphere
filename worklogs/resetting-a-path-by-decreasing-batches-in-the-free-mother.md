# Resetting a path by decreasing batches in the free mother

Use the [two-order price](two-orders-for-the-optimized-permutation-crossing-price.md#removing-both-endpoint-conventions-for-a-lower-construction)
on **all** sites. In a permutation $t_1,\ldots,t_n$ the index is
time and the value is position. Let $C_i$ form a free basis. Use
arbitrary $P_i$ in the same group and set
$$
 H_i=\prod_{a<i,\ t_a<t_i}^{\text{decreasing }a} C_a,\qquad
 S_{t_i}=H_i^{-1}P_i,\qquad x_i=P_i^{-1} C_i P_i.
$$
Use a common measuring basis with $d(a,b)=|a^{-1}b|$ and write
$\operatorname{Var}$ for the sum of successive distances. The price is
$$
 B=X+D+E=\sum |x_i|+\operatorname{Var}(P)+\operatorname{Var}(S).
$$
We can omit $P_1=1$ while calculating. At the end translate all
$P,S$ on the left by $P_1^{-1}$ and conjugate every $C$ by the
same element. This preserves both the basis property and the price.

The reset operation below inserts a decreasing subsequence of new
largest values. It has an inverse for any fixed sequence of batch
sizes. Its price involves only distances in two sampled lists, a
detour and the connections to the previous lists. Even the initial
samples may depend on **all future batches**.

## Path coordinates

Write $U_i=C_i\cdots C_1$, $U_0=1$, and
$$
      q_i^-=U_{i-1}^{-1}P_i,\qquad q_i^+=U_i^{-1}P_i.
$$
The length of the path
$q_1^-,q_1^+,q_2^-,q_2^+,\ldots,q_n^-,q_n^+$ is $X+D$.
Indeed $(q_i^+)^{-1}q_i^-=x_i$ and the step from $q_i^+$ to
$q_{i+1}^-$ has length $d(P_i,P_{i+1})$.

Insert a batch of $k\ge1$ new sites numbered $j=1,\ldots,k$ in
their time order, with positions $n+k+1-j$. Choose weakly increasing
gap numbers $0\le i_1\le\cdots\le i_k\le n$, meaning that $i_j$ old
sites precede new site $j$. Take two lists of words $K_j,Y_j$. Put
$$
                  V_j=K_j Y_j^{-1},\qquad V_0=1 .
$$
Require the $V_j$ and the old $C_i$ together to be a free basis of
the enlarged group. In a sequence of batches it suffices that all
the $V$ lists and the initial $C$ list together form a basis. The
measuring basis may mix any of these generators. Use
$$
 P'_j=U_{i_j}K_j,\qquad
 C'_j=U_{i_j} V_j V_{j-1}^{-1} U_{i_j}^{-1}                     \tag{1}
$$
at the new sites, leaving old $P,C$ unchanged.

Immediately after $i$ old and $j$ new sites the chronological
product is $U_i V_j$. This follows at either kind of step in
(1). The $H$ of every old site is unchanged because all new values
are larger. At new site $j$ the $H$ product is exactly $U_{i_j}$,
because all earlier new values are larger. Consequently the new
$S$ list appends $K_k,\ldots,K_1$ to the old list. The path update
is as follows.

* Translate both ends of each old pair preceded by $j$ new sites
  on the left by $V_j^{-1}$.
* Put $V_{j-1}^{-1}K_j,Y_j$ at new pair $j$.

These rules include the first batch over the empty order. Inverting,
delete the new largest values, keep the old $C,P$ and read
$K_j=U_{i_j}^{-1}P'_j$, $V_j=U_{i_j}^{-1}C'_j U_{i_j}V_{j-1}$,
$Y_j=V_j^{-1}K_j$. These mutually inverse free transformations
also prove the basis assertion. The permutation alone recovers the
gap numbers by deleting batches in reverse order, with no need to
supply the gauges.

## Exact cost

Put $Y_0=K_0=1$. The added $X$ and $E$ are respectively
$$
 \begin{aligned}
 X_*&=\sum_{j=1}^k |Y_j^{-1}Y_{j-1}K_{j-1}^{-1}K_j|,\\
 E_*&=d(S_n,K_k)+\operatorname{Var}(K).
 \end{aligned}                                                   \tag{2}
$$
Omit the connection to $S_n$ for an empty old order. The first
formula uses $(q_j^+)^{-1}q_j^-$ at the inserted sites. For the
added $D$ take each occupied gap $i$ and insert its consecutive $K$
values, in time order, between $q_i^+$ and $q_{i+1}^-$. Charge
the increase in variation there. Omit a missing endpoint and take
the original length to be zero for an exterior gap. Call the sum
of these detours $D_*$. This is exact since all the corresponding
$P$ values in that gap have common left multiplier $U_i$.
In particular the added price lies between $R_*/2$ and $2R_*$ for
$$
 R_*=D_*+d(S_n,K_k)+\operatorname{Var}(K)+
                d(K_1,Y_1)+\operatorname{Var}(Y).                 \tag{3}
$$
Indeed the first summand of $X_*$ is $d(K_1,Y_1)$ and each
remaining summand differs from $d(Y_{j-1},Y_j)$ by at most
$d(K_{j-1},K_j)$.

For a singleton this gives a direct procedure. Pick a point $K$
at the desired gap and a new endpoint $Y$, insert the step $K,Y$,
and translate the entire suffix by $YK^{-1}$. The price is the
detour plus $d(K,Y)+d(S_n,K)$. At an interior gap the detour is
twice the distance of $K$ from the geodesic between its two ends
in the free group tree.

## Sampling outgoing endpoints

Suppose all $i_j\ge1$. Set $K_j=q_{i_j}^+$, copying the preceding
old $P$ value. Then $D_*=0$ even for repeated gaps. In particular
when the $K_j$ are words on the old generators, use distinct fresh
letters $y_j$ and
$$
                          Y_j=K_1 y_j .
$$
The inverse $y_j=K_1^{-1} V_j^{-1}K_j$ gives the basis condition.
The new outgoing endpoints all have distance one from $K_1$.
The added price is at most
$$
                 2k+2\operatorname{Var}(K)+d(S_n,K_k).             \tag{4}
$$
Indeed the first new conjugate has length one and each later
one has length at most $2+d(K_{j-1},K_j)$. Nothing proportional
to $|K_1|$ is charged in addition to the displayed connection.

For example, start with $m$ decreasing sites, all $P_i=1$, and
$U_i=a_i^{-1}$ for independent letters $a_i$. The outgoing
endpoints are $a_i$, the price is $2m-1$ and any $k$ distinct
gaps after these sites can be sampled at added cost at most $6k$.
After that batch, the old endpoints after sample $j$ and up to
the next sample are translated by $Y_j K_j^{-1}$. Thus a later
round cannot automatically reuse the initial two-letter bound
on sample distances.

## Starting with a prescribed list of future words

Here is a version whose initial states are completely free. Start
with $m\ge1$ decreasing base sites. In every later batch choose
gaps immediately after **base sites** and copy the corresponding
$P$ values. Reuse and ties in a batch are allowed. Each later
batch again consists of new largest values in decreasing order.
For any fixed list of batch sizes, these gap selections give
distinct permutations. In particular $r$ batches with $k$ distinct
base sites per batch give $\binom{m}{k}^r$ orders.

Use a free group on all the $V_j$ from the later batches, measured
in any common basis. Start with arbitrary words $A_1,\ldots,A_m$
in this group. Use $A_0=1$ and $s=1$. In a batch selecting base
indices $b_1\le\cdots\le b_k$ set
$$
                 K_j=A_{b_j},\qquad Y_j=V_j^{-1}K_j .
$$
Charge $R_*$ of (3) with $D_*=0$ and $s$ in place of $S_n$.
Set $s=K_1$. For each base site $i$ let $j$ be the number of
selections **strictly before** $i$ in this batch, and update
$A_i\leftarrow V_j^{-1}A_i$ simultaneously. Write
$$
             R=\operatorname{Var}(1,A_1,\ldots,A_m)_{\rm initial}
                       +\sum_{\rm batches} R_* .
$$
If $R_{\min}$ is the minimum of this price and $B_{\rm copy}$ the
minimum two-order price subject to the copying rule, then
$$
       R_{\min}\le 2 B_{\rm copy},\qquad
       B_{\rm copy}\le 3m+2R_{\min}.                               \tag{5}
$$

To construct the walks, take fresh letters $p_i$ for the base,
put $P_0=1$ and set
$$
    P_i=p_1\cdots p_i,\qquad U_i=P_i A_i^{-1},\qquad C_i=U_i U_{i-1}^{-1}.
$$
One recovers every $P_i$ as $U_i A_i$ using all the $V$ words,
then $p_i=P_{i-1}^{-1}P_i$,
so this is a basis even if the $A$ values anticipate the last
batch. The base has $q_i^+=A_i$ and
$x_i=A_i^{-1}A_{i-1}p_i$. Its price is exactly
$3m-2+\operatorname{Var}(1,A_1,\ldots,A_m)$. Its largest-position
$S$ value is $p_1$, increasing the first connection by one.
The path update now gives precisely the stated list dynamics and
(3) gives the second inequality of (5).

For the converse start from the inverse of (1), normalizing the
first $P$ to one. The initial outgoing endpoints are then reached
from one by the path of length $X+D$ on the base. To change
the ambient alphabet, take the right coset graph of the subgroup
$G$ generated by the $V$ lists, based at $G$, with a spanning
tree. Read a word $a$ along its path starting there, deleting
tree edges and writing the other oriented edges as letters with
inverse for reverse traversal. Denote the reduced result by
$\rho(a)$. Adjacent group elements have images at distance at
most one. On $G$ this is the free coordinate isomorphism obtained
by contracting the tree, and for $v\in G$ one has
$\rho(va)=\rho(v)\rho(a)$ because the first path closes.
Thus all the list updates survive unchanged with $\rho(V)$ and
$\rho(A)$, including $Y_j=V_j^{-1}K_j$. The first connector starts
at one, and no distance increases. Using (3) proves the first
inequality.

If each base gap is used at most once in the entire schedule,
one may even start from the unrestricted price $B$. Replace each
inserted $P$ by its preceding base value, leaving $C$ unchanged.
Those incoming edges are disjoint as steps of the final time
list, so the sum of changes is at most $D$. Time variation cannot
increase, and $X,E$ each increase by at most $2D$. This gives
$R_{\min}\le10 B$ in this case.

In the repeated case the list criterion (5) allows arbitrary
future choices of initial words without any extra price for their
absolute lengths beyond the initial path. An unbounded ratio of
logarithmic order count to $m+R$ would suffice by the two-order
transfer. The one-batch estimate (4) alone does not establish
such a ratio.

[Checks of insertion, inversion, the path costs and future words](verify_decreasing_batch_resets.py)
