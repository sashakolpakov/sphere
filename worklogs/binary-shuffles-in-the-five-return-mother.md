# Binary shuffles in the five-return mother

Use the [five-return test](five-returns-for-directed-walks-in-the-free-mother.md)
with $M=C$ on the occurrences of a list of cyclic words. The
permutation $J$ advances once in each word. The cycles of $M$
will be the individual letters, ordered on their occurrences.

**Theorem.** For $d\ge2$ the construction below gives
$\binom{2d-2}{d-1}$ distinct subgroup conjugacy classes passing
the five-return test at index $9d+1$. The walks normally generate
a free group of rank $3d$. This is an exponential subfamily.

## The words

Use the letters $u_i,v_i,w_i$ for $1\le i\le d$, with indices read
cyclically. Choose any full cycle $\Lambda$ on the $2d$ letters
$v_i,w_i$ with induced orders
$$
 v_1,v_2,\ldots,v_d,\qquad w_1,w_d,w_{d-1},\ldots,w_2,
 \qquad \Lambda w_1=v_1.
$$
In other words, between the initial $v_1$ and final $w_1$ shuffle
the two remaining lists in their orders. Use three words per index,
$$
 A_i=u_i v_i w_i,\qquad B_i=u_i v_i (\Lambda w_i),\qquad
 C_i=u_i (\Lambda v_i) w_i .
$$
Replace $B_1$ by $u_1v_1^3$. Regard its first and last $v_1$ as
the old two occurrences and call the middle one $P$.

For $t=v_i$ or $w_i$ use $E_t$ for the occurrence of $t$ as a
$\Lambda$ image. The cyclic orders for $M$ at the letters are
$$
\begin{array}{c|c}
 u_i &(A_i,B_i,C_i)\\
 v_i\ (i\ne1)&(A_i,B_i,E_{v_i})\\
 v_1 &(A_1,B_1,P,E_{v_1})\\
 w_i &(A_i,E_{w_i},C_i).
\end{array}                                                       \tag{1}
$$
Here $B_1$ in the $v_1$ row denotes its first $v_1$.

In the presented group comparison of $A_i$ with $B_i,C_i$
cancels equal prefixes or suffixes. This gives $t=\Lambda t$
except at $w_1$, where it gives $w_1=v_1^2$. The remaining
successor equations form a path through all $2d$ letters, so all
are equal. The exceptional equation makes the common value one.
Now every $u_i$ is one. These are nonabelian cancellations.

## The two turn tests

The first pair $(M,C)$ is planar since $M=C$. For the second
pair $(JMJ^{-1},M)$ make a graph on two copies $x^+,x^-$ of
each letter. Use one edge $x^+y^-$ for each succession $xy$,
including the last-to-first turns. At $x^+$ read (1) and at
$x^-$ its inverse, using the occurrence at the relevant end.
These are exactly the rotations $JMJ^{-1},M^{-1}$ when edges
are indexed by the second occurrence. We check connectivity and
the equality of vertices minus edges plus return cycles to two.

First delete one of the two parallel edges $v_1^+v_1^-$ from
the run of three $v_1$'s. These use the first and middle slots
at $+$ and the middle and last slots at $-$. Their orders are
opposite and consecutive, so deletion removes one edge and one
return cycle. Keeping the edge from the first to the middle
slot gives exactly the graph and rotations for the original
three-letter $B_1$, identifying the middle slot at $-$ with the
old last occurrence. We use that shorter list for the turn
calculation only.

There are also opposite consecutive pairs
$u_i^+v_i^-$ from $A_i,B_i$ and $w_i^+u_i^-$ from $A_i,C_i$.
Delete one edge in each such pair. Collapse the remaining edge in
each pair to a degree-two vertex, called $Z_{v_i}$ and $Z_{w_i}$
respectively. The other vertices are $U_{v_i}=v_i^+$ and
$U_{w_i}=w_i^-$. The collapses preserve the return count and
reduce the vertex and edge counts equally.

Write $m$ for the involution $v_i\leftrightarrow w_i$. The edges
$U_{v_i}U_{w_i}$ from $A_i$ remain. Direct the other edges
temporarily according to the following table, obtained from the
two remaining turns of $C_i$ for $t=v_i$ and of $B_i$ for $t=w_i$.
$$
\begin{array}{c|cc}
 &t,\Lambda t\text{ of the same kind}&
      t,\Lambda t\text{ of different kinds}\\\hline
 \text{from }Z_t & Z_{\Lambda t} & U_{\Lambda t}\\
 \text{from }U_{mt} & U_{\Lambda t} & Z_{\Lambda t}
\end{array}                                                       \tag{2}
$$
Thus suppressing the degree-two vertices leaves an arrow from
$U_{mt}$ to $U_{R t}$, where $R$ takes the next letter of the
same kind along $\Lambda$. In the different-kind case the arrow
runs through the intervening run of $Z$ vertices. Every $Z$
is used, since both kinds occur in the full cycle.

At every $U$ vertex the order is now the $A$ edge, the outgoing
arrow and the incoming arrow. This follows from (1), with the
inverse at $w_i^-$. The two arrows between $U_{w_i}$ and
$U_{v_{i+1}}$ run in opposite directions, by the two prescribed
orders. They therefore form another pair of opposite consecutive
edges. Delete one from each pair and the result is a single
cycle of length $2d$ with two return cycles. Reversing the
operations proves the second turn test and connectivity.

In the directed quotient graph there is consequently one right
vertex. Each of the $3d$ left vertices has one incoming and one
outgoing edge. Pin the incoming edges, a spanning tree. The
remaining walks are the stated positive words on the $3d$ other
edges. The cancellation argument proves normal generation.

## Recovering the shuffle

In the anonymous action the $M$ cycles are the unknown letters
and the $J$ cycles give the cyclic words. Assign integers to the
letters with sum one on each word, counting repetitions. The same
comparisons as before give equal values on $v,w$, then value zero
there from $B_1$, and value one on every $u$. This uniquely
recovers the set of $u$ letters.

Root each word at its one $u$. In the three words of a given $u$
the repeated immediate successor is its $v$ and the repeated
immediate predecessor is its $w$. The cycle $\Lambda$ has no
fixed points, so these identifications are unique. The two
remaining positions give $\Lambda w$ and $\Lambda v$, also in
the exceptional word using its last slot. The unique four-letter
word singles out index one, and the induced $v$ order names all
other pairs. Thus all the binary shuffles are distinct up to
simultaneous conjugation.

[Checks of the rotations, group eliminations and anonymous recovery](verify_five_return_shuffles.py)
