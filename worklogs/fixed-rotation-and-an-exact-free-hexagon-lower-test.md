# One fixed rotation and an exact free-hexagon lower test

Use the [triangular return problem](only-triples-in-the-expanding-return-blocks.md).
There is a version with a numerical Euler equality which works
in **both directions**. Its mother is
$$
 \Lambda=\langle V,T,R\mid V^2=T^2=R^2=(VT)^3=1\rangle=S_3*C_2.
$$
Use the same letters for the permutations and compose rightmost first.
On $6t$ named ports fix $V$ and $\rho$. Here $V$ exchanges the ends
of each directed link and $\rho$ is the rotation of the ports at
each star. Fix the head and tail marks too. Require
$$
 \langle V,\rho\rangle\ \text{transitive},\qquad
 c(V)+c(\rho)+c(V\rho)=6t+2,\qquad c(\rho)=2r .                  \tag{1}
$$
Write $c$ for the cycle count. Count involutions $T$ pairing the
stars in reverse order, exchanging heads and tails, with only
three-cycles for $TV$ on the tails. A star is always paired to
a different star. Require that the triangular words normally
generate the free group on the $r$ pairs. Set $R=T\rho$.
Require **$r=t$**, so $c(V\rho)=t+2$.
Write $B_t$ for the maximum number of such $T$ on **one fixed**
set of data. There is no expansion hypothesis in this maximum.

**Theorem.** For an absolute $C$,
$$
       \frac{B_t}{288t}\ \le\ S_{12t}, \qquad
       S_N\ \le\ C^N
          \max_{\sum_i t_i\le N+1}\prod_i \max(1,B_{t_i}) .       \tag{2}
$$
In particular the sought lower bound is equivalent to
$\sup_t \log\max(1,B_t)/t=\infty$. A single family with
unbounded log count per triple on balanced fixed data satisfying (1)
would suffice without any further extension or marking argument.
For the expanding version we give a separate bound (5) below.

## From the permutations to unmarked objects

Both $V,T$ are fixed-point-free involutions and their alternating
components are hexagons by the three-cycle test. Also
$T\rho T=\rho^{-1}$, so $R$ is an involution and it is
fixed-point-free because it exchanges paired stars. Use the
[free-hexagon calculation](one-moving-involution-over-free-hexagons.md)
on these $6t$ names. The four matchings are precisely
$$
                           (1,V,T,\rho).
$$
The coefficient action $\langle V,TR\rangle$ is transitive with
the required cycle equality, so the graph of coefficient orbits
has one vertex. Its letters are the paired $\rho$-cycles.
Starting at a head $x$, the turn $T$ reads the letter on that
star in its chosen direction, and $V$ takes the new tail to
the next head. Thus the words around $VT$ on heads are exactly
the triangular words. The free-hexagon criterion gives the
sphere predicate on $12t$ tetrahedra.

Forgetting the four colours and shores costs at most $48$.
Indeed a connected unmarked table determines a colouring from
the choice at one tetrahedron, and has at most two shore choices.
With the first matching normalized to the identity, isomorphisms
of coloured shore-preserving tables act by simultaneous
conjugation. Those between our choices must centralize $V,\rho$.
The centralizer of a transitive action on $6t$ names has order
at most $6t$, since a single point image determines the map.
This proves the first half of (2).

## Cycle bookkeeping for the reduction from the flag mother

For a rotation $\sigma$ and a fixed-point-free link involution
$L$ on $2m$ ports let $o$ be their joint orbit count. Use
$$
          d(\sigma,L)=o+\tfrac12(m-c(\sigma)-c(\sigma L)).       \tag{3}
$$
This is additive over orbits and nonnegative by the permutation
cycle inequality. Call a pair plane when $d=0$. All operations
below allow repeated incidences. Empty components have charge
zero.

We use the following elementary operations.

* Removing a link and its two ports from the rotation cannot
  increase $d$. In reverse, insert two ports in existing
  cyclic lists. The two face successors in $\sigma L$ at the
  insertion positions are exchanged through the new ports.
  This either joins two face cycles or splits one. Inserting
  in the same gap gives one extra face cycle. If two components
  join, two face cycles necessarily join and $d$ is unchanged.
  With a new vertex at one end this is a leaf insertion, preserving
  $d$. A new isolated link or a loop on a new vertex has $d=0$.
* Contracting a link between different stars splices their two
  cyclic lists at the removed ports and preserves $d$. The face
  successors bypass the removed ports and both the link count and
  star count drop by one. An isolated link can be dropped outright.
* Suppressing a two-port star and joining the two links passing
  through it preserves $d$ by contraction. A component made
  entirely of such stars has $d=0$ and may be dropped.

Here is the initial rotation for
$\Gamma=A_4*_{C_3}S_3$, with $p=b^{-1}t_0$ and $u=ab$.
Use $t_0$ for the involution of this mother to distinguish it
from the number of triples. By the
[cut-kernel equality](disagreement-cycles-of-extensions-in-the-flag-mother.md#two-incidence-graphs)
the rotation $p$ and matching $t_0$ are plane on the names.
Replace each $t_0$ link by two links in opposite directions.
At each old port $i$ put the tail at $i$ followed by the head
at $pi$. Indeed the arrow from $i$ ends at $pt_0 i=b^{-1}i$.
In this cyclic order a head is immediately before the tail at
the same name. Doubling one link adds a two-step face cycle
between its copies and preserves the old face cycles, so
preserves $d$. Retaining just the marked $b^{-1}$ arrows from
the [two-tree presentation](expanding-blocks-of-first-return-pairings.md#reading-a-normal-presentation-from-any-two-trees)
still gives $d=0$ by link deletion.

## Cost of splicing two matched stars

Let $j$ pair stars $X,Y$ of length $k$ in reversed cyclic
order. In their rotation replace the two cycles by the $k$
transpositions $x\leftrightarrow jx$ for $x\in X$, then
suppress the resulting two-port stars. This is exactly the
erasure of the paired letter, as the new links follow the
installed turns.

**Splice lemma.** The increase in total $d$ is at most one.
It is at most zero in each of the following cases.

1. $X,Y$ lie in distinct components.
2. Some link goes from $x$ to $jx$ as an unordered pair.
3. For distinct $x,x'\in X$ there are links
   $\{x,jx'\}$ and $\{x',jx\}$.

Before suppression the replacement of the rotation is left
multiplication by the disjoint transpositions
$$
                         (\sigma x,\ jx),\qquad x\in X .
$$
Indeed $\sigma jx=j\sigma^{-1}x$. These transpositions act on
the left of the face permutation $\sigma L$ as well. The first
one joins two stars and all subsequent ones split a star, since
the final rotation on their ports has $k$ cycles. On joining,
$d$ rises by at most one, and it stays constant for stars in
different components. A split cannot raise $d$. In fact either
the component does not split and the face count changes by one
in either direction, or the component splits and a face must
split as well. For the latter claim undo the operation, joining
two distinct components.

In case 2 take the transposition at $x$ first. Its two symbols
are in the same face since $\sigma L(jx)=\sigma x$. It splits
a face, so the star join has zero cost. In case 3 take the
transpositions at $x,x'$ first. Originally $\sigma x,jx'$ lie
in one face and $\sigma x',jx$ in one face. If the first
transposition does not already split a face, it joins those
two faces and the second splits the result. This second step
cannot disconnect the component. The new star containing $x$
contains $jx$, and the one containing $x'$ contains $jx'$,
since the new successors at $x,x'$ are $jx,jx'$. They are
distinct since the two pieces of the original $X$ cut just
after $x,x'$ are now in different stars. The two cross links
still join them. The second step thus saves one unit, proving
the lemma.

## Erasing and merging classes

First install the tree of $P$. Each splice is between different
components because earlier tree edges connect only vertices
in the corresponding subforest of $P$. If the marked arrows
do not meet a tree pair at all, there is nothing to splice.
All remaining components are therefore plane.

Use the [two-step classes and deletion schedule](only-triples-in-the-expanding-return-blocks.md#the-two-step-circuits).
In any one class choose a spanning tree of the graph on raw
pairs joined by two-step circuits. Contract both links of each
chosen circuit. These links form two disjoint trees of stars
even for a self-paired class. This follows by growing the
quotient tree from a root pair, adding the two stars of each
new pair separately. The two merged cyclic lists are exchanged
in reverse order by $j$. Indeed cutting two rotations at
the ends of one link and concatenating the lists commutes
with reversing both and doing the same contraction on their
mates, up to a cyclic shift. A remaining occurrence of the
class gives a port on each merged star.

The contraction affects only the links and ports of whole
two-step circuits. On every other link the port identification
is unchanged. Hence splicing the merged pair and dropping
closed walks gives the same surviving links and rotations as
erasing all raw pairs of the class. The **entire class** costs
at most one unit of $d$. In the following cases it costs zero.

* A singleton circuit survives the contractions and gives
  case 2 of the splice lemma.
* In a self-paired class the graph of all two-step links on
  its stars was connected. Thus some uncontracted link runs
  between the two merged stars. Its distinct mate in the
  two-step circuit gives case 3.

Every free class of the schedule is covered by these cases.
Indeed a certificate without singleton uses only two-step
links and joins all its stars. In a terminal component, once
there is no free class, **use the contracted rotations** for
the merged lists of the triple problem. Remove all remaining
two-step links there, by ordinary link deletion on both links
of each circuit. The matched reversal survives by restriction.
The encoder can mark the contracted links, the other two-step
links and one corresponding triple port per merged pair in
linear total space. The receiver forms the same merged rotations
before knowing the pairing. As in the triple proof, propagation
on connected two-step links recovers the raw identifications
from the merged ones.

## Why the exact comparison is square

For (2) run just the free deletions until each visible component
is ready for a terminal count. Immediately after the tree of $P$
there are $g=N+1$ rows on $g$ letters. Their binary exponent
matrix has full column rank, so it is square invertible and no
row is empty. In a square state the two-step circuits give a
**forest** on the raw pairs. A loop gives a zero row and a cycle
gives a zero sum. There can be no self-paired class. Each tree
on $s$ raw pairs contributes $s-1$ rows of rank $s-1$, and there
is at most one singleton row on the tree. Two singletons would
give a dependence using the path between them.

A free class therefore has exactly $s$ independent certifying
rows supported there. No other row can be supported entirely
there. After deleting the class we retain an invertible square
by block triangularity. Splitting by visible components also
leaves invertible squares since the matrix becomes block diagonal.
At a terminal count on $R_0$ raw pairs and $r$ classes the
$R_0-r$ forest rows leave $t=r$ triples. All rotations are still plane.
Each merged graph is connected, since the original class graph
was connected and the triple words still have full column rank.
Equivalently apply the component lemma again after merging.
Thus every terminal problem satisfies (1). The linear-cost
schedule and the disjoint triple budget give the upper bound
of (2). This direction uses an arbitrary input in $\Gamma$,
while the lower direction uses the fixed coefficient action
in $\Lambda$.

## When expansion is imposed as well

Write $B_\epsilon(t,r,h)$ for the same fixed-input maximum
allowing $t\ge r$ and $d(\rho,V)=h$, and with the
[expansion inequality](only-triples-in-the-expanding-return-blocks.md#a-fixed-permutation-problem).
Require the same connectivity and normal generation. For the
full recursive procedure each boundary erasure of $z$ classes
adds at most $z$ to the sum of the charges (3). Free operations
never increase the sum. A cut made with $r$ classes has only
descendants of class count at most $r$. Therefore, if terminal
components have charges $h_i$ and class counts $r_i$,
$$
 \sum_i (h_i+t_i-r_i)\log_2(2r_i)
    \le 2\sum_{\text{cuts}}z\log_2(2r)
    \le C_\epsilon N .                                         \tag{4}
$$
One can see the first inequality by carrying the potential
$(d+e)\log_2(2r)$ on each current component, with $e$ the number
of nonempty rows minus the number of raw pairs. This surplus is
nonnegative by rank. A free class on $s$ pairs uses at least $s$
internal rows, since their links connect $2s$ stars and each row
has at most two links. A paid class uses at least $s-1$ internal
rows from its tree. Thus the surplus can grow by at most one
per paid class, and never grows on a free deletion. At a terminal
count the forest contractions and deletion of all remaining binary
rows leave $t-r\le e$. On a split the class counts do not increase,
and the unweighted charges are subadditive up to the stated cost.
The second inequality is the
dyadic sum of the triple proof.

Consequently
$$
 \log S_N\le O_\epsilon(N)+
      \max\sum_i\log\max(1,B_\epsilon(t_i,r_i,h_i)),             \tag{5}
$$
where $\sum_i t_i\le N+1$ and (4) holds.
A bound of $O_\epsilon(t+(h+t-r)\log(2r))$ on the local logarithm
would suffice. In the other direction any unbounded log count
per tetrahedron forces unbounded local log count divided by
$t+(h+t-r)\log(2r)$ along some sequence. Since the local log
count is at most $O(t+r\log(2r))$, that sequence must have
$t/r\to1$ and $h=o(r)$. Only the exact equality $h=0$
is used in the lower transfer of (2).

[Checks of the rotations, class contractions and splice costs](verify_return_rotation_defect.py)
