# Independent moves at a repeatedly selected site in the free mother

In [decreasing batches](resetting-a-path-by-decreasing-batches-in-the-free-mother.md)
the sampled endpoint was copied from a base site. Here a singleton
round can leave its selected site **anywhere** after the visit. We
charge just the distance moved there. This removes the copying rule
for arbitrary repeated visits at constant factors.

Fix any word $a_1,\ldots,a_n$ on sites $1,\ldots,m$, $m,n\ge1$.
Use a free basis $V_1,\ldots,V_n$ and measure in any common basis.
Start with arbitrary states $A_1,\ldots,A_m$. At visit $t$ to
$i=a_t$ record $K_t=A_i$ and perform these operations.

* Translate all $A_j$ with $j>i$ on the left by $V_t^{-1}$.
* Replace $A_i$ by any $B_t$. Leave $A_j$ with $j<i$ unchanged.

Initial and replacement states may depend on the whole future.
For $d(u,v)=|u^{-1}v|$ and consecutive variation, set
$$
 \begin{aligned}
 M={}&\operatorname{Var}(1,A_1,\ldots,A_m)_{\rm initial}
           +\operatorname{Var}(1,K_1,\ldots,K_n)\\
     &+\sum_t\bigl(|K_t^{-1}V_t K_t|+d(K_t,B_t)\bigr).
 \end{aligned}                                                     \tag{1}
$$
Write $M_*$ for the minimum.

Use the [all-site price](two-orders-for-the-optimized-permutation-crossing-price.md#removing-both-endpoint-conventions-for-a-lower-construction)
$B=X+D+E$ on two orders. Start with $m$ decreasing values and
insert a new largest value immediately after base site $a_t$ at
each visit $t$. Base sites are indexed in their time order. Let
$B_{\rm full}$ be the unrestricted minimum for this permutation
and $B_{\rm del}$ the unrestricted minimum after deleting the base
sites and ranking again. Then
$$
 \begin{aligned}
 M_* &\le 2B_{\rm full}, & B_{\rm full}&\le 3m+2M_*,\\
 M_* &\le 2B_{\rm del},  & B_{\rm del}&\le 2M_* .                  \tag{2}
 \end{aligned}
$$
The full permutation recovers the word exactly. Locate the value
$m+t$ and count preceding base sites. In the shorter permutation
one also needs the multiplicities of all sites. These take at most
$m+n$ bits as a weak composition. Thus for $m=O(n)$ the shorter
version preserves an unbounded logarithmic rate if achieved.

## Eliminating the states

Put
$$
        L_i(t)=\prod_{\substack{u<t\\a_u<i}}^{\text{increasing }u} V_u,
        \qquad Z_t=L_{a_t}(t)K_t .
$$
The variable $L_i(t)A_i$ stays fixed until a visit to $i$.
Indeed the update on the left of $A_i$ exactly cancels the new
factor on the right of $L_i$. At a visit $t$ to $i$ the change in
this variable costs $d(K_t,B_t)$. So for prescribed $K,V$, the
optimal cost of the first and last terms of (1) is
$$
 \operatorname{Var}(1,F_1,\ldots,F_h) + J,\qquad
 J=\sum_{i=1}^m \operatorname{Var}\bigl((Z_t)_{a_t=i}\bigr),        \tag{3}
$$
where $F_1,\ldots,F_h$ are the first $Z$ values of the occupied
sites listed in increasing site order. The initial states at
occupied sites have to be these first values. At unoccupied sites
repeat the preceding value, using one at the start. For successive
visits $t,t'$ to $i$ use $B_t=L_i(t)^{-1} Z_{t'}$ and at the last
visit use $B_t=K_t$. This proves exact attainment.

## Deleting the base sites

The time order after deletion groups the visits by increasing site,
and within one site by **decreasing visit number**. Positions are
the visit numbers themselves. Put the following two-order data
at visit $t$ with $i=a_t$:
$$
      P(t)=Z_t,\qquad C(t)=L_i(t) V_t L_i(t)^{-1}.                 \tag{4}
$$
These $C$ form a basis by increasing $t$. Among visits before $t$
in numerical order, the product of the $C$ at sites below $i$, in
reverse time order, is $L_i(t)$. To see this maintain all strict
site thresholds as visits are inserted. The new value is the
first in time at its own site. For each threshold above that site
the old product ends in the factor $L_i(t)$. Inserting (4) just
before that factor appends $V_t$ on the right. The other thresholds
are unchanged. This proves the product assertion by induction.
In the rectangle defining $H$ at visit $t$, no earlier numerical
visit to the same site precedes $t$ in time. Thus $H(t)=L_i(t)$
and $S_t=K_t$. The inverse of (4) reads $V_t$ by conjugating
$C(t)$ back in increasing visit order, and $K_t=L_i(t)^{-1}P(t)$.

Consequently $X=\sum |K_t^{-1}V_tK_t|$, $E=\operatorname{Var}(K)$
and $D$ is the variation of the concatenation of the reversed $Z$
lists. This time walk contains the $F$ list as a subsequence and
charges all of $J$. Conversely its between-site connections cost
at most $\operatorname{Var}(F)+J$ by going via the first $Z$ at
the next site. Therefore $B_{\rm del}\le 2M_*$.

In the other direction translate the two walks to make $K_1=1$
and conjugate $C$ accordingly, preserving the price. The first
occupied site has $L_i(t)=1$, so $|F_1|\le E$. Equations (1) and
(3) give $M_*\le X+2D+2E$, as required.

## Keeping the base sites

For the upper estimate on $B_{\rm full}$ take a minimizing record
from (3). Put fresh letters $p_i$ on the base and use
$P_i=p_1\cdots p_i$, $U_i=P_i A_i^{-1}$, $C_i=U_iU_{i-1}^{-1}$,
where $A_i$ is initial and $U_0=1$. As in the decreasing-batch
calculation, this is a basis together with the $V_t$ and costs
$3m-2+\operatorname{Var}(1,A_1,\ldots,A_m)$. When inserting
$t$ the product through base site $i=a_t$ is $U_i L_i(t)$.
Indeed each insertion below $i$ appends its $V$ on the right
and the others leave that product alone. Apply formula (1) of
the decreasing-batch calculation with this prefix, $K_t$ and
$V_t$. Thus the inserted $P$ is $U_i Z_t$, the added conjugate
has length $|K_t^{-1} V_t K_t|$, and $S$ appends $K_t$.

Within each site the first inserted $P$ equals the base $P_i$
because $Z_{\rm first}=A_i$. In the final time order one goes
from $P_i$ to the last insertion there, then back through the
insertions to the first. This excursion costs at most twice that
site's contribution to $J$. The spatial connector from $p_1$ to
$K_1$ costs at most $1+|K_1|$. This proves the upper bound on
$B_{\rm full}$.

Conversely take any full witness, normalized to start at $P_1=1$.
Strip the insertions in reverse order as in that calculation, so
that the base $C$ and the $V_t$ form a basis together. The inserted
$P$ values have the form $U_i Z_t$ as before. At each base site
let $R_i$ be its first inserted $P$ or the base $P_i$ if unvisited.
Thus the time block starts with $P_i$ and ends with $R_i$.
Take initial states $U_i^{-1}R_i$, which agree with $Z_{\rm first}$
at occupied sites. Writing $U_0=R_0=1$ gives
$$
 d(U_{i-1}^{-1}R_{i-1},U_i^{-1}R_i)
 \le d(R_{i-1},P_i)+|P_i^{-1}C_iP_i|+d(P_i,R_i).
$$
The first and last distances summed over $i$ cost at most $D$,
by the between-block and within-block portions respectively.
Also $J\le D$. The $K$ list follows the last base $S$ value
$P_1=1$, giving $\operatorname{Var}(1,K)\le E$. Thus the total
cost of (1) in the full ambient group is at most $X+2D+E$.
Use the same equivariant right-coset projection as in the
[decreasing-batch proof](resetting-a-path-by-decreasing-batches-in-the-free-mother.md#starting-with-a-prescribed-list-of-future-words)
on the subgroup generated by the $V$. The path distances and
updates survive with no increase. In particular the conjugate
charge is the distance $d(K_t,V_t^{-1}K_t)$, so it also cannot
increase. This proves (2).

[Checks of arbitrary repeated visits, the state inverse and both orders](verify_independent_site_moves.py)
