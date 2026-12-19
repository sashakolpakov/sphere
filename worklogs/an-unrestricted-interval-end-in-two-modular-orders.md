# A free choice of one interval end in the two modular orders

Use the [two lists of interval words](two-systems-of-interval-words-in-the-modular-mother.md).
A template here is a passing pair of cyclic orders $P,Q$ on $4g$
marks paired in red and blue, with $g\ge1$. All permutation products
act rightmost first. Put $\gamma=P^{-1}Q$.

The following insertion has two independent features. One new blue
end can move through the old red word without affecting the relative
cycle count. The group test is inherited even when this changes the
new relator. The number of inverse readings is linear in the number
of pairs. This gives an exact growth formula below.

## Inserting two pairs

A slot is named by the mark immediately before it. For a blue
matching in a circle $C$, let $D_C(i)$ consist of the slots in
which one can end a new blue chord started at slot $i$ without
crossing any old blue chord. Include $i$ itself. Equivalently
every old blue pair must be wholly inside or wholly outside the
interval from the first cut to the second.

1. Choose any two marks $a,b$ in the same $\gamma$ cycle. Insert
   a new blue end $v$ after $a$ in $P$ and after $b$ in $Q$.
   Write $P_1,Q_1$ for the orders and $\gamma_1=P_1^{-1}Q_1$.
2. Choose a slot $p$ of $P_1$ lying over $D_P(a)$ and any slot $r$
   in its $\gamma_1$ cycle in $Q_1$. Here the slots $a,v$ in $P_1$
   both lie over $a$. Insert the new mark $x$ at $p,r$ respectively.
3. Replace this occurrence of $x$ in the first list by $x,u,y$,
   and in the second list by $x,y$. Pair $x,y$ in red. In the
   second list place $u$ at any slot over $D_Q(b)$, except for
   the interior of $x,y$. Pair $u,v$ in blue.

Both colours stay noncrossing. No old blue interval contains
exactly one of $x,y$ in either circle. Consequently the old
relations are unchanged after free reduction. In the new blue equation the new red letter occurs once on the
first side and disappears on the second. This is a reversible free elimination,
even when the two old interval products are different.

## Why the cycle count works

Inserting one common name $v$ changes the relative permutation to
$(a\,v)\gamma(b\,v)$ with $v$ originally fixed. This adds one cycle
to the old count if $a,b$ belong to one cycle, and subtracts one
otherwise. The same rule applies to inserting $x$. These two steps
therefore add two cycles.

The third step has **zero** effect on that count. Temporarily rename
the inserted $x$ from step 2 as $y$. The first order now acquires
$x,u$ immediately before $y$. The second acquires $x$ immediately
before $y$ and $u$ elsewhere. Denote the expanded orders by $P',Q'$.
In the new relative permutation $x$ goes to $u$. The step entering
$u$ in the second order now gives the relative step to $x$, which
continues through $u$ to the old destination. In detail, for any
old mark, follow $Q'$ and then the predecessor under $P'$. A
$Q'$ step to $u$ gives the two extra visits $x,u$ and resumes with
$Q'u$. In that calculation any arrival at $x$ in the second order
uses the old predecessor of $y$ in the first order. Only $x$ can
arrive at $y$ in the second order. Thus skipping the two new names
restores the old relative permutation, and the inserted visits have
a predecessor outside $\{x,u\}$. This covers $u$ immediately before
$x$ or immediately after $y$.

Conversely, in this pattern both of the first two insertions must
add a cycle, because the final increase is two. The tests above
give exactly those insertions.

## Exact incidence identity

Write $d_Q(b)=|D_Q(b)|$. Let $J_a=D_P(a)\cup\{v\}$.
Starting from $d_Q(b)$ slots for $u$, the insertion of $v$ gives
one extra eligible slot and the insertion of the adjacent $x,y$ gives another **if**
$r$ lies over $D_Q(b)$. More precisely the total number of
insertions on a fixed representative is
$$
 H(P,Q)=\sum_{a\sim_\gamma b}\ \sum_{p\in J_a}
    \sum_{r\sim_{\gamma_1}p}
    \left(d_Q(b)+1+\mathbf1_{\{r\in D_Q(b)\cup\{v\}\}}\right).
$$

Let $d(P',Q')$ count red pairs with the form $x,u,y$ consecutively
in the first order and $x,y$ consecutively in the second, with
$u$ blue. A pair has at most one such direction since the new
circle has at least eight marks. The blue mate of $u$ determines
$v$. Deleting both pairs gives a passing parent by the group
elimination and the relative-cycle calculation. Given the child
and this red pair all four insertion slots and the location of $u$
are recovered. Thus with $w=1/|\mathrm{Aut}|$ on simultaneous classes,
$$
              \sum_{E_g}wH=\sum_{E_{g+1}}wd .
$$
Indeed both sides count insertions with a distinguished new red
pair modulo isomorphism. Marking the insertion fixes a mark in
a full cycle, so its stabilizer is trivial.

In particular, writing $W_g=\sum_{E_g}w$ gives
$$
          W_{g+1}\ge W_g\frac{\mathbb E_w H}{g+1}.
$$
An unbounded geometric mean of these factors would give the
requested gain. Large values on a few parents alone do not imply
the needed weighted mean.

[Slot counts and reverse readings](verify_modular_interval_insertions.py)
