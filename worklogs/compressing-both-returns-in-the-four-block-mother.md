# Compressing both returns in the four-block mother

Use the [full return in the four-block action](a-universal-four-block-quotient-with-one-full-return.md),
with arbitrary overlaps and arbitrary vertex degrees. Products act
from left to right. On $d$ letters fix $P,X$, and consider $Q$ with
$$
    S=QX\text{ full},\qquad Q'=PQP^{-1},\qquad
    c(Q)+c(X)=c(Q')+c(Q'^{-1}S)=d+1 .
$$
Let $v(i)$ denote the $X$ cycle of $i$, let $a(i)=v(iP^{-1})$, and
use the [tree substitution](first-returns-for-square-zero-tree-substitutions.md)
on the free group $F$ of differences in independent letters $z_V$,
$$
    \Phi(z_{v(i)}^{-1} z_{v(iQ)})=z_{a(i)}^{-1} z_{a(iQ)}.
$$
Write $K=\Phi^2(F)$ and $t=\operatorname{rank}(K)$. None of the
following bounds requires the normal generation test.

**Bound.** For any integer $L\ge1$, the log count at rank $t$ is
$$
   O\big(d\log(L+1)+(d/L+tL)\log(d+1)\big).                     \tag{1}
$$
In particular rank $o(d)$ gives $\exp(o(d\log d))$ possibilities
even with unbounded degrees. Take $L$ of order
$\min(\log(d+1),\sqrt{d/(t+1)})$, rounded up. At
$t=O(d/\log^2(d+1))$ the log count is $O(d\log\log(d+3))$.
The bounds hold also for anonymous triples when $(P,X)$ is transitive
plane, since that initial chart costs $O(d)$ bits.

For square-zero substitutions, writing $h_r$ for the number of $X$
cycles of length $r$, the more precise log bound is
$$
        O(d)+\sum_r \min\{\log(h_r!),\ 2h_r\log(r!)\}.            \tag{2}
$$
In particular one can allow a bounded number of exceptional vertices
of any sizes, or $O(d/\log(d+1))$ such vertices on top of a bounded
degree chart, at exponential cost. Formula (2) still allows a
superexponential count at intermediate degrees.

## Two primitive returns

Fix a vertex $o$ and write $F_V=\Phi(z_o^{-1}z_V)$. Start with a
negative position $i^-$, go to $(iQ)^+$, then go from a positive
position $j^+$ to $(jX)^-$. This is one cycle on $2d$ positions.
Read $z_{a(i)}^{-1}$ at $i^-$ and $z_{a(i)}$ at $i^+$. Just before
$i^-$ the state is $F_{v(i)}$, and just before $j^+$ it is
$F_{v(j)} z_{a(j)}^{-1}$. Indeed the substitution equates the
two intermediate expressions at a $Q$ step. Thus the cycle is a
closed walk on a finite subtree $U$ of the free Cayley tree. Every
edge occurs equally often in both directions.

From any position take the shortest nonempty interval starting there
whose word reduces to one. Its first and last letters must cancel
against each other, since the first cancellation partner would
otherwise end a shorter trivial prefix. Call the endpoints
$$
             i^- \leadsto (i\tau)^+,\qquad
             j^+ \leadsto (j\lambda)^- .
$$
Both maps are permutations preserving $a$. On any one edge of $U$
its two directions alternate around the closed walk, and each
traversal is paired with the next traversal of that edge. In
particular $T=\tau X$ gives the first return of $S$ to each state
$F_{v(i)}$.

## Two records with different names

Choose a set $H$ of high labels, i.e. some of the $X$ cycles.
The others are low. A position is high if its label $a(i)$ belongs
to $H$. Record the following data.

* In the given names send $H$ and $\tau$ restricted to low labels.
* In anonymous $S$ order send $X,Q'$ as two noncrossing partitions,
  with each block oriented in the forward order. Both are
  noncrossing by the cycle equalities, since $SX^{-1}=Q$ and
  $X^{-1}S$ is conjugate to $Q$. Mark the copies of $H$ here too.
  At the low vertices in this record send $P\lambda P^{-1}$,
  separately on each $X$ cycle.
* Identify the high vertices between the two records, with cyclic
  phase. This identifies each high position $i$ in the first
  record with $iP^{-1}$ in the second.

For $h_r^+$ high vertices of degree $r$, the cost in bits is at most
$$
    O(d)+\sum_r \log_2(h_r^+!)+
                   2\sum_{V\notin H}\log_2(|V|!).                \tag{3}
$$
The phases cost at most $\sum_V \log_2 |V|$. No alignment of the low
vertices is sent.

Starting at a high negative position follow $Q$ to a positive
position. As long as this is low, take its $\lambda$ turn and follow
$Q$ again. The result $Q_H$ is a bijection to high positive positions
and is computable in the second record using $Q'$ and the transported
turns. Likewise $X_H$ takes a high positive position to a high negative
position by following $X$, bypassing low positions with $\tau$.
This uses the first record. Both are bijections by following disjoint
paths in partial permutations.

These two maps recover both remaining turn permutations. To recover
$i\tau$ start with $iQ_H$. If the label there is $a(i)$, stop.
Otherwise use the high $\lambda$ turn there, waiting if it is still
unknown, and follow $Q_H$ again. For $j\lambda$ interchange signs,
$Q_H$ with $X_H$, and $\lambda$ with $\tau$. Repeat until done.
Indeed after the first letter of a primitive interval, each next
letter either cancels that first letter immediately or starts a
strictly shorter primitive interval inside it. This follows by
following the walk away from the first edge and back to its endpoint.
Thus every bypass is valid, and induction on interval length proves
that waiting cannot cause a deadlock.

There is a useful stronger interpretation. Keep only the edges
of $U$ labelled in $H$, omitting isolated vertices. Each component
of this forest $U_H$ has a single alternating contour given by
$Q_H,X_H$, in exactly the order induced by the original walk.
Indeed on leaving the component by a low edge, the walk must first
come back by that same edge before it can use another edge there.
The two bypass rules skip precisely such excursions. We can therefore
reconstruct each component as a labelled tree. Start the compressed
walk at the identity, reduce prefixes, and identify equal states
within that walk. This recovers the true states up to common left
translation in each component.

If $K=1$, we already know $T$. Each $Q'$ cycle lies in a $T$ cycle,
since $F_{a(i)}^{-1}F_{a(iQ)}$ belongs to $K$. Send $Q'$ by a
noncrossing partition per $T$ cycle at total cost at most $2d$ bits,
as in the [one-return decoder](first-returns-for-square-zero-tree-substitutions.md).
This recovers $Q$. Selecting all or none of the vertices of each
degree as high in (3) gives (2).

## Returning to a coset

For $t>0$ form the finite rooted graph of reduced loops for $K$ as in
the [second-image calculation](first-letters-of-the-second-image-in-the-four-block-mother.md).
Keep the root and vertices of degree at least three and suppress
the remaining degree-two vertices to obtain arcs, allowing loops.
The graph has rank $t$, at most $2t$ retained vertices, and at most
$3t-1$ arcs, by the degree sum. All labels leaving the root are
negative letters.

Choose $H$ to contain the labels of all root edges, at most $2t$,
and every vertex of degree greater than $L$. Thus (3) costs at most
the order in (1). We need the first return $\widehat T$ of $S$ to
the classes of the left cosets $F_{v(i)}K$. At every low $i$ it
equals $T$. Otherwise a strictly earlier return gives a nonidentity
reduced word in $K$ whose first letter survives, since cancelling
it would end a shorter trivial prefix. Its label would be high.

It suffices to recover the order of high negative positions within
each coset. Indeed keep every arrow of $T$ out of a low position.
The remaining paths end at high positions, one path per high
position including paths of length zero. Join each high position
to the start of the path ending at its next high position in the
coset. Cycles using only low positions stay unchanged.

## Lifting the suppressed arcs

Send the unlabelled rooted graph of arcs with one orientation per
arc. This costs $O(t\log(d+1))$ bits. Consider the graph whose
vertices are pairs $(u,p)$ of a state of $U$ and a retained vertex
of the rooted graph. For an arc from $p$ to $q$ put an edge from
$(u,p)$ to $(w,q)$ whenever the arc word reads along a path from
$u$ to $w$ in $U$.

Each component projects injectively to $U$, even after subdividing
its arcs at intermediate letters. Indeed a reduced path stays reduced
under projection. At the retained vertices distinct outgoing arc
directions have distinct first letters, and each arc word is reduced.
A nonempty reduced path cannot return to its starting point in $U$.
In particular the graph is a forest. Two states represented at the
root occur in the same component precisely when they have the same
left coset. In one direction a connecting path reads a based loop.
Conversely the reduced word from $u$ to $w$ in $U$ for two such
states reads a based loop and decomposes into whole arcs because
the root was retained.

The decoder only needs this forest and the positions of the states
already visible in $U_H$. Give any other states arbitrary distinct
numbers from an extra range of $2d+1$ names. Isolated extra states
can be ignored. The following records suffice.

* For an arc with only high letters, send its word by giving the two
  endpoints of one occurrence in $U_H$. Such an occurrence exists.
  The subgroup is generated by the reduced words
  $F_{a(i)}^{-1}F_{a(iQ)}$, which are paths in $U$. Every edge of
  the rooted graph occurs on one of these reduced loops, since
  concatenating them and their inverses followed by reduction uses
  no new edges. A loop using part of an arc must traverse the whole
  arc in one direction. From the word the decoder finds every
  occurrence in the recovered high forest.
* For each other arc fix one position with a low letter. Send the
  endpoint pairs of all occurrences of the arc in $U$. There are
  at most $L$. Different occurrences use different oriented edges
  at that fixed position, since all preceding and following letters
  determine the rest of the path uniquely. In fact the sum over
  those edges of their traversal counts **in one direction** in
  the original walk is at most $L$, since a low label occurs at
  most $L$ times in each sign.

These records use $O(tL\log(d+1))$ bits. They do not require the
low words or a full description of $U$.

## Recovering cyclic orders

In each component consider the high negative positions whose states
occur there at the root. Split the component recursively by deleting
an edge representing an arc with a low letter, using any deterministic
order. Each final piece lies within a single component of $U_H$
when it has high positions. Their order is already known by the
compressed walk.

At a merge, the two child lists lie on opposite sides of the marked
low edge in $U$ used by that arc occurrence. This follows from
injectivity of the subdivided component in the tree. If the walk
traverses that low edge $b$ times in each direction, the two cyclic
lists can alternate at most $2b$ times in their joint order.
When both lists are nonempty, send the starting positions of their
successive runs in joint cyclic order. These determine each run up
to the next start in its own cyclic list, including a whole list
when there is a single run on its side. Empty lists need no merge
data. The traversal estimate above bounds the total cost by
$O(tL\log(d+1))$ bits.

This reconstructs $\widehat T$. Each $Q'$ cycle is internal to a
coset since $F_{a(i)}^{-1}F_{a(iQ)}\in K$. The same noncrossing
partition record on each $\widehat T$ cycle now recovers $Q$,
proving (1).

[Checker for both returns, lifted arcs, and cyclic merges](verify_compressed_four_block_returns.py)
