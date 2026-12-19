# Inserting across arbitrarily many old blue pairs

Fix one passing pair of [interval orders](two-systems-of-interval-words-in-the-modular-mother.md)
on $4g_0$ marks, $g_0\ge1$. The following steps, mixed arbitrarily
with the [free-end steps](an-unrestricted-interval-end-in-two-modular-orders.md)
and allowing either exchange of lists or colours at each step, give
at most $C^{g_0+n}$ simultaneous classes after $n$ steps.

Name each slot by the mark before it. Put $\gamma=P^{-1}Q$ with
products acting rightmost first.

1. Add blue $v,u$ after $a$ in $P$ and either $v,u$ or $u,v$
   after $b$ in $Q$. Write $P_0,Q_0$ for the resulting orders
   and $\delta=P_0^{-1}Q_0$.
2. In $P_0$ add red $x$ after $v$ and red $y$ after any $p\ne v$
   compatible with red noncrossing. In $Q_0$ add the red pair
   consecutively in either order after any mark $r$, including
   between the two new blue marks.
3. Keep the step if the relative cycle count increases by two overall.

The blue pairs stay noncrossing. The new blue relation kills the
new red generator since the interval from $v$ to $u$ reads just $x$
in the first list and freely reduces to 1 in the second. Thus the
old group is preserved even though the new red pair can cross many
old blue pairs.

For example take old red pairs $A_i,a_i$ and blue pairs $B_i,b_i$.
Use the orders
$$
 P=(a_1 A_1\cdots a_g A_g B_g\cdots B_1 b_1\cdots b_g),\qquad
 Q=(A_1 B_1 a_1 b_1\cdots A_g B_g a_g b_g).
$$
The equations kill the letters individually. The relative cycles
are $(B_1\,b_g\,a_1)$, $(A_g)$ and
$(A_i\,B_{i+1}),(b_i\,a_{i+1})$ for $i<g$. Set $a=A_g$, $b=p=B_1$,
use $u,v$ in the second order, and take $r=v$ followed by $x,y$.
The new red chord crosses all $g$ old blue pairs in $P$. Both red
insertions split cycles as seen below.

## Cost from any old slot

Use the [potential and stack code](encoding-iterated-free-end-insertions.md).
The potential $\Phi$ sums $\log_2 L$ on the lengths of relative cycles
and on region sizes for both colours in each list. A region consists
of the slots joinable to one another by a chord of its colour without
crossing an old chord of that colour. Read the slots in their cyclic
list order. The four old participants, with repetitions allowed, are
$$
  a,\ p_0=\begin{cases}a&p=u\\p&\text{otherwise}\end{cases}
  \quad\text{in }P,\qquad
  b,\ r_0=\begin{cases}b&r\in\{u,v\}\\r&\text{otherwise}\end{cases}
  \quad\text{in }Q .
$$
Record the local orders and the cases of temporary slots explicitly.
Always store the signed shorter distance from $a$ to $p_0$ in the
old red region in $P$. This works in either direction. Splitting
the region pays for the logarithm of one plus its absolute value
up to an additive constant. Other regions do not decrease the
potential in total.

For cycles, adding a mark $z$ at $s,t$ changes the relative
permutation $D$ to $(s\,z)D(t\,z)$ with $z$ initially fixed.
It splits a cycle if $s,t$ are on the same cycle and joins two
otherwise. A split at shorter distance $k$ increases the cycle
potential by at least $\log_2(1+k)-2$. A join involving a singleton
does not decrease it.

### Same blue order

Here $\delta$ fixes $v$ and on the other marks is
$(a\,u)\gamma(b\,u)$. In the red step add $y$ first if $r\ne v$.
Then $x$ at $v$ and either $r$ or $y$ joins the singleton $v$.
If $r=v$, add $x$ first at $v,v$, splitting into two singletons,
and $y$ then joins one to the cycle of $p$. Thus the red gain
is at most zero. For total gain two, $a,b$ must split a cycle
and, when $r\ne v$, $p,r$ must split a cycle of $\delta$.

Store the signed shorter distances $a$ to $b$ in $\gamma$ and,
if $r\ne v$, $r$ to $p$ in $\delta$. Both are paid for by splits.
From $a,b$ or $p_0$ one recovers all three using the old distances,
then constructs $\delta$ and reads $r$ backwards from $p$.

Starting at $r_0$, a temporary $r$ gives $b$ immediately.
Otherwise follow the prescribed signed walk from $r$ to $p$.
If it agrees throughout with the old walk, its end gives $p_0$.
At a discrepancy, store the number of agreeing steps and one bit.
In the forward direction the current old mark is $b$ or its old
successor is $a$. In reverse the current mark is $a$ or its old
predecessor is $b$. This follows from the two transpositions and
covers a walk ending at $u$. The discrepancy record costs at most
another copy of the distance cost up to constants.

### Reversed blue order

Now $\delta$ inserts $v$ after $b$ and $u$ before $a$ in $\gamma$,
in the order $b,v,u,a$ when $\gamma b=a$. This follows by taking
the $P_0$ predecessor of each $Q_0$ successor. There is no cycle
gain and both red insertions must split.

Add the two red marks last-to-first in their $Q$ order, using
the same second-list slot $r$ each time. Call their first-list slots
$t_1,t_2$ in this sequence, so $\{t_1,t_2\}=\{v,p\}$. Write
$k_1,k_2$ for the shorter distances in the two splits, each measured
immediately before its insertion. In $\delta$ all of $v,p,r$
belong to a common cycle. The first split leaves the cycle of
$r$ running from $t_1$ through $r$ and straight back to $t_1$.
Thus the second walk from $t_2$ to $r$ uses at most one shortcut.
Replace that shortcut, in either direction, by a shorter walk in
$\delta$ of length $k_1$. Every two of $v,p,r$ are therefore at
distance at most $2k_1+k_2$ in $\delta$.

Project $v$ to $b$, $u$ to $a$, and keep old marks unchanged.
Each step projects to a step of $\gamma$ or a repetition, even
when $v,u$ occur consecutively. The projections are $b,p_0,\hat r$,
where $\hat r=a$ if $r=u$, $b$ if $r=v$, and $r$ otherwise.
Store signed shorter distances in **old** $\gamma$ from $b$ to
$p_0$ and from $b$ to $\hat r$. Their combined bit cost is
$O(1+\log(1+k_1)+\log(1+k_2))$. From $a,p_0$ or $b$ these
distances and the red region distance recover the others. From
$r_0$ a temporary $r$ gives $b$, even when its projection is $a$.
An old $r$ gives $\hat r$ and hence $b$.

## Iteration

In both cases the total gain in cycles is at most two even without
the test in step 3. Deleting such a pattern from a passing child
therefore gives a passing parent. Indeed the group stays trivial,
so the parent's count is at most twice its size parameter by the
connected permutation pair inequality, and the gain bound forces
equality. The same inverse property holds for a free-end step.

Consequently unrelated insertions with disjoint old slots on each
physical list and no use of each other's new marks commute through
passing intermediates. The later step cannot break a required
adjacency of the earlier one, so delete the earlier one first from
the common output. This is precisely the exchange required by the
[stack argument](encoding-iterated-free-end-insertions.md#no-chronological-permutation).
Each step has boundedly many old participants and the distances can
be decoded from any of them. The code thus uses $O(g_0+n)$ bits for
the stack and local flags. Over the execution order the distance
costs sum to $O(g_0+n)$ as well, by telescoping $\Phi$, which is
nonnegative and bounded by five times the current mark count.

[Cycle changes, anchors and the many-crossing example](verify_crossing_insertions.py)
