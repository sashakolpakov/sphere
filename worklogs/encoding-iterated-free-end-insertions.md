# Encoding iterated free-end insertions

Take any one passing [pair of interval orders](two-systems-of-interval-words-in-the-modular-mother.md)
with $4g_0$ marks, $g_0\ge1$. All descendants obtained by $n$
[free-end insertions](an-unrestricted-interval-end-in-two-modular-orders.md)
have at most
$$
                               C^{g_0+n}
$$
simultaneous isomorphism classes, for an absolute $C$. One can
interchange the two lists or the two colours independently at each
step. All the choices of the mobile end are included. This counts
outputs. The number of histories can be much larger. The same bound also
allows [insertions crossing arbitrarily many old pairs](iterated-insertions-across-many-old-blue-pairs.md)
with the second-list adjacencies specified there.

## Four short distances

In the convention of the insertion, write $P,Q$ for the current
orders, $\gamma=P^{-1}Q$, and take a slot's name to be the mark
immediately before it. For either colour, the regions are the classes
of slots such that a chord of that colour can join two slots in the
same class without crossing an old chord of the colour. Equivalently,
walking between the slots traverses both or neither of the ends of
every old chord of that colour. Order each region cyclically by
restricting the original order.

* Insert $v$ at $a,b$ in the two lists. These marks lie in one
  $\gamma$ cycle. Write $\gamma_1=(a\ v)\gamma(b\ v)$, extending
  $\gamma$ by the fixed point $v$.
* Insert a temporary $y$ at $p,r$ in the new lists. Here $p,r$ lie
  in one $\gamma_1$ cycle. Let $p_0=p$ except that $v$ collapses
  to $a$, and $r_0=r$ except that $v$ collapses to $b$.
* Expand $y$ to $x,u,y$ in the first list and $x,y$ in the second.
  Insert $u$ in the second list outside $x,y$, possibly immediately
  after $y$. Its predecessor is an old mark $d$, or $v$, or $y$.
  Write $d_0$ for the old slot, respectively $d,b,r_0$.
  Pair $x,y$ in red and $u,v$ in blue.

The five old participants are $a,p_0$ in the first list and
$b,r_0,d_0$ in the second, with repetitions allowed. Use the shorter
cyclic distance, measured in steps, for each entry below.
$$
\begin{array}{c|c}
  \text{ends}&\text{circle}\\\hline
  a,b&\gamma\text{ cycle}\\
  p,r&\gamma_1\text{ cycle}\\
  a,p_0&\text{old blue region in }P\\
  b,d_0&\text{old blue region in }Q
\end{array}                                                        \tag{1}
$$
Both blue regions exist by noncrossing. Write $k$ for an individual
distance. Over any legal history,
$$
                      \sum\log_2(1+k)=O(g_0+n).                     \tag{2}
$$
Indeed sum $\log_2 L$ over the sizes $L$ of the relative cycles
and of all regions of both colours in both lists. This potential
is nonnegative and at most five times the current mark count.
Interchanging the lists inverts the relative permutation.

Each of the first two steps splits a cycle of size $L$ into two
positive cycles of total size $L+1$. For a directed distance $j$
from the first slot to the second, $0\le j<L$, their sizes are
$j+1,L-j$, directly from the transposition formula. The final
expansion adds two visits to one relative cycle by the
[splice calculation](an-unrestricted-interval-end-in-two-modular-orders.md#why-the-cycle-count-works).
In each list the blue chord splits its old region of size $L$ into
two regions, retaining at least $j$ and $L-j$ old slots on the
respective sides and adding one new blue slot to each. This includes
a repeated old slot. The extra red marks only add slots for this
calculation. For any such split, the larger child has size at least
$L/2$, the smaller at least $\max(1,k)$. The potential increases
by at least $\log_2(1+k)-2$. The analogous split for the red chord
cannot decrease the potential since the child sizes are positive
with sum at least $L+2$. Other regions only gain slots. Summing
proves (2).

## Reading from any participant

Given **any one** of the five old participants with its role,
the insertion costs $O(1+\sum\log(1+k))$ bits. Record direction
bits, self-delimiting distances and the local choices of old or
new predecessors. From $a$ or $b$ read the other, then $p_0,d_0$
by the region orders. Recover $p$ and then $r$ on the new cycle.
From $p_0$ or $d_0$ first read backwards in its old region to
$a$ or $b$.

The remaining case starts from $r_0$. If $r=v$ then $b=r_0$.
Otherwise start at the old mark $r$ and consider the prescribed
walk from $r$ back to $p$ on $\gamma_1$. Its length is the
second distance $k$. If this whole walk agrees with the old
$\gamma$ walk then $p$ is old and known. Otherwise record the
number of agreeing steps before the first discrepancy, at cost
$O(1+\log(1+k))$. At a forward discrepancy either the current
old mark is $b$ or its old successor is $a$. At a backward
discrepancy either the current old mark is $a$ or its old
predecessor is $b$. This follows also for $a=b$ from
$\gamma_1^{-1}=(b\ v)\gamma^{-1}(a\ v)$. One bit specifies which
old endpoint to recover. This rule includes a walk ending at $v$.
The rest of the reading now starts from $a$ or $b$ as above.

## No chronological permutation

Use persistent mark names temporarily in one construction history.
Put a precedence arrow from an earlier step to a later one whenever
the later step uses a mark created by the earlier step as an old
slot, or they use the same old slot in the same list. Compare on
the physical lists, before any local convention of interchanging
them. A step inserts a string at each of its distinct old slots.

**Every topological order of these arrows works.** Consider two
adjacent unrelated steps. Their inserted strings commute as list
operations, because their old slots are disjoint in each list and
the second uses no mark of the first. The first step's consecutive
$x,u,y$ and $x,y$ survive the second step. Thus the earlier step can
be removed first from the common child by the inverse insertion
rule. To recall the rule, removing the two pairs preserves the
older equations after free reduction and eliminates a generator
occurring just once in the new equation. The smaller lists have
trivial group. Their relative cycle count is at most twice the
smaller size parameter by the connected permutation pair argument.
The two single insertions can each increase it by at most one and
the last splice by zero, so both must split. This works with
either colour as the eliminated one by the symmetric interval test.
Consequently the intermediate lists after the exchange pass and
both insertions are legal. Adjacent exchanges suffice for any
topological order.

Use a stack to order the ready steps, those whose predecessors
have all been read. Initially they have disjoint old slots in the
first physical list. Mark one slot for each on a fixed representative
of the seed, record its role, and push in slot order. This costs
$O(g_0)$ bits. Whenever a step is popped, perform it, and push
all steps newly ready in any chosen order. Each newly ready step
has the step just performed as a predecessor. It therefore has an
anchor among that step's four new marks or its at most five old
slots. Record which one and its role in the waiting step, using
a constant number of bits. Store the number pushed in unary.

The decoder needs no precedence graph. It uses the stored stack
of anchors, gives fresh names in execution order, and reads all
distances at execution time. The encoder computes these distances
in this same topological order, which is legal by the exchange
argument. Hence (2) applies even if other insertions intervened
after an anchor was pushed. The stack metadata total $O(g_0+n)$
bits, completing the count.

[Distance reversal, potentials and stack replay](verify_free_end_stack.py)
