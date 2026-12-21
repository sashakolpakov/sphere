# Joining at arbitrary fixed cosets of the four-block action

In the [four-block action](two-squares-on-four-blocks-in-the-flag-mother.md)
of $\Gamma=A_4*_{C_3}S_3$, take $m$ disjoint inputs on $d$ names
in total, with $T$ full within each input. Select **any** nonempty
set of fixed points of $a$ and permute them by $\sigma$.
The [join](permuting-selected-sites-in-the-four-block-actions.md)
has
$$
 a'=a\sigma,\quad T'=T\sigma,\quad P'=P\sigma^{-1},
 \quad D'=D\sigma^{-1},\quad L'=\sigma L\sigma,\qquad L=D^{-1}T.
$$
Require $T'$ full, $P'\le D'\le T'$ and only constant rational
solutions of the switched equations on all sites. The last
condition is necessary for a pass.

**Theorem.** Exactly $m-1$ cycles of $\sigma$ are even. For any
fixed finite list of input types, allowing arbitrary repetitions,
the number of resulting actions up to simultaneous conjugacy is
at most $\exp(O(d))$. There is no restriction on how many fixed
points are selected on any cycle of $P$ or $L$.

## Two orders on three cosets

Let $\mu,\lambda$ denote the first returns of $P,L$ on the
selected set, of size $b$. Their supports are disjoint.

Indeed suppose $i,j$ lie on one $P$ cycle and $i,k$ on one
$L$ cycle, for selected $j,k$ different from $i$. Since $P\le D$
and $D L=T$ is shortest, the incidence of $D,L$ cycles is a tree
per input. Hence $j,k$ are distinct. On the three sites the first
return of $T$ is $(i,j)(i,k)$. To see this, the first returns
of $D,L$ on the three sites are respectively $(i,j),(i,k)$.
In the product the omitted branches of their incidence tree
can be removed one leaf edge at a time. A leaf edge is fixed by
one permutation, so removing it from the other by first return
removes it by first return in the product as well.

On the other hand the [second factorization](a-free-group-automorphism-from-the-four-block-action.md#the-second-full-cycle)
is $aTa^{-1}=L K F$ with additive lengths and $F=a^{-1}P a$.
Thus $i,j$ lie on one $F$ cycle and hence on one $KF$ cycle.
The same argument on $L,KF$ gives first return $(i,k)(i,j)$.
But conjugation by $a$ fixes all three sites, a contradiction.

## Splitting the count

Write $\nu$ for cycle count and $o$ for joint orbit count.
Split the selected set into $A,B$ with $\lambda$ trivial on $A$
and $\mu$ trivial on $B$. For example take $B$ to be the support
of $\lambda$. Write $\tau,\rho$ for the first returns of $\sigma$
on $A,B$. Set
$$
 \begin{aligned}
 r_A&=\nu(\mu_A)-o(\mu_A,\tau),\\
 r_B&=\nu(\lambda_B)-o(\lambda_B,\rho).
 \end{aligned}
$$
Use zero counts on empty sets. Let $t$ count mixed cycles of
$\sigma$, and $s_A,s_B$ its cycles entirely on the indicated side.
The [rank theorem](simultaneous-joins-with-repeated-cycles-in-the-four-block-action.md)
gives
$$
 \begin{aligned}
 r_P&=r_A+|B|-s_B,&r_L&=r_B+|A|-s_A,\\
 r_A+r_B+t&=m-1 .                                             \tag{1}
 \end{aligned}
$$
Indeed the first line follows by first return, and the second by
$r_P+r_L=|\sigma|+m-1$. Also $\mu_A,\tau$ satisfy the cycle
equality in the difference convention. This is the equality for
$\mu,\sigma$ with the $\mu$-fixed sites of $B$ suppressed.

Let $e_A$ count even cycles entirely on $A$. By the
[alternating character](permuting-selected-sites-in-the-four-block-actions.md#a-character-of-the-switched-products),
$$
                         e_A\le r_A .                          \tag{2}
$$
In fact give alternating values only to those cycles. The
zero-sum constraints on $\mu_A$ have rank at most $r_A$, since
the sum on every joint orbit of $\mu_A,\tau$ is already zero.
The character proof works here because $a$ fixes every selected
site, so $f_{a i}=f_i$ there without any separation assumption.

## What squaring can separate

Write $e$ for all even cycles and
$v=o(\lambda,\sigma^2)$, $w=o(\lambda,\sigma)$. Since
$\nu(P')-\nu(P)=|\sigma|-2r_P$ by cycle equality, the prefix
conditions give
$$
       \nu(\lambda\sigma^2)=\nu(\lambda)+r_P-r_L=w+r_P .
$$
Thus the cycle inequality for $\lambda,\sigma^{-2}$ reads
$$
 0\le b+2v-\nu(\lambda)-\nu(\sigma^2)-\nu(\lambda\sigma^2)
     =2(v-w)-e-m+1 .                                         \tag{3}
$$

Let $\delta$ be the first return of $\sigma^2$ to $B$.
Of the mixed cycles let $t_1$ be the number of even ones that
meet $B$ in only one parity class. Put
$$
 h=o(\lambda_B,\delta)-o(\lambda_B,\rho).
$$
Then
$$
 v-w=e_A+t_1+h,\qquad
 h\le \min(r_B,e-e_A-t_1).
$$
Indeed the extra orbits avoiding $B$ are exactly the $e_A+t_1$
new cycles wholly on $A$. On $B$, squaring splits at most one
part per remaining even cycle and can increase the orbit count
at most up to $\nu(\lambda_B)$. Consequently
$$
 m-1\le 2(v-w)-e
       \le e_A+t_1+h\le r_A+t+r_B=m-1 .
$$
All are equalities. Thus $v-w=e=m-1$, $e_A=r_A$, $t_1=t$,
$h=r_B$, and (3) is equality.

## Counting the simultaneous classes

Each orbit of $\mu_A,\tau$ costs linear bits by cycle equality.
For $B$, suppress the $\lambda$-fixed sites of $A$ in (3).
This gives cycle equality for $\lambda_B,\delta^{-1}$.
Moreover $o(\lambda_B,\delta)=\nu(\lambda_B)$, so
$\delta^{-1}$ is a shortest prefix of $\lambda_B$.

Mark the $\delta$ cycles contributed by mixed cycles. On these
cycles $\rho=\delta$, since all visits to $B$ have the same
parity. On the remaining cycles $\delta=\rho^2$. Each original
even cycle wholly in $B$ pairs two cycles of $\delta$. These
pairings form a forest on the $\lambda_B$ cycles, since exactly
$h$ such pairings reduce the component count by $h$. Thus we can
encode each joint orbit of $\lambda_B,\rho$ in linear bits by the
[tree and offset count](permuting-selected-sites-in-the-four-block-actions.md#allowing-all-the-sites-of-both-six-sheet-inputs).
This recovers $\rho$ including the mixed cycles' restrictions.

Finally use one vertex per input and one per joint orbit on
either side. Put in one edge per $\mu_A$ or $\lambda_B$ cycle
from its input to its orbit. Put one edge per mixed cycle
between its two orbits. This graph is connected by fullness of
$T\sigma$, and (1) says it is a tree. Each vertex has a local
description with slots for its incident edges. Root at an input,
record parent slots and traverse children in local slot order.
For a cycle shared with an input, one offset suffices. For a
mixed cycle, record the cyclic interleaving of its two restrictions
by a bitmap and offsets. These costs sum to $O(d)$ bits. The
local input descriptions include their types and the selected
subsets. This reconstructs $\sigma$ and the joined permutations
without any factorial choice of names.

[Checks](verify_fixed_coset_joins.py) verify the disjoint supports,
orbit equalities, parity of mixed cycles and shortest prefixes.
